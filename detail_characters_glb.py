"""Detail pass for the imported Meshy GLBs, using vertex colours and small mesh accents."""
import bpy
import math
import numpy as np
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parent
CX = {'Amaw': -0.568, 'Hael': 0.572}
DETAIL = 'Character detail'
FACE_CROP = {
    'Amaw': (410, 195, 545, 342),
    'Hael': (538, 45, 698, 218),
}
FACE_GEOM = {
    'Amaw': (1.452, 0.060, 0.100, -0.100, 0.018),
    'Hael': (1.655, 0.078, 0.110, -0.098, 0.018),
}
FACE_CUT = {
    'Amaw': (1.443, 0.076, 0.105, -0.095, 1.535),
    'Hael': (1.655, 0.086, 0.112, -0.090, 1.755),
}
_face_pixels = None

PALETTE = {
    'skin': '#efc2ac',
    'hair': '#4e3830',
    'hairlight': '#75584b',
    'pink': '#e79ab4',
    'pinklight': '#f3bfd0',
    'pinkdark': '#c97b98',
    'skirt': '#f4e7e2',
    'sock': '#fbf6f4',
    'shoe': '#f6dfe3',
    'sole': '#fff9f6',
    'glasses': '#6b4a36',
    'button': '#8e5d4a',
    'flower': '#fffaf2',
    'flowercenter': '#e6bf63',
    'lip': '#d69a9a',
    'blush': '#eaa4a3',
    'tee': '#f7f2ea',
    'trouser': '#cbb8a1',
    'beige': '#cdb69d',
    'beigerib': '#bda286',
    'eye': '#fcf8f2',
    'iris': '#5a3b2f',
    'pupil': '#1b1415',
    'highlight': '#ffffff',
    'ribbon': '#e58dab',
    'collar': '#fff8f2',
    'metal': '#82664d',
}

REGIONS = {
    'skin': ('skin', 'Skin', 0.58),
    'hair': ('hair', 'Hair', 0.36),
    'hairlight': ('hairlight', 'Hair highlight', 0.32),
    'pink': ('pink', 'Pink knit', 0.88),
    'pinklight': ('pinklight', 'Pink knit light', 0.86),
    'pinkdark': ('pinkdark', 'Pink trim', 0.9),
    'skirt': ('skirt', 'Pleated skirt', 0.76),
    'sock': ('sock', 'Socks', 0.82),
    'shoe': ('shoe', 'Shoes', 0.6),
    'sole': ('sole', 'Shoe sole', 0.7),
    'glasses': ('glasses', 'Glasses', 0.32),
    'button': ('button', 'Buttons', 0.5),
    'flower': ('flower', 'Daisy petals', 0.72),
    'flowercenter': ('flowercenter', 'Daisy centre', 0.55),
    'lip': ('lip', 'Lips', 0.48),
    'blush': ('blush', 'Blush', 0.65),
    'tee': ('tee', 'White tee', 0.9),
    'trouser': ('trouser', 'Trousers', 0.9),
    'beige': ('beige', 'Beige knit', 0.9),
    'beigerib': ('beigerib', 'Beige ribbing', 0.92),
    'eye': ('eye', 'Eye white', 0.35),
    'iris': ('iris', 'Iris', 0.28),
    'pupil': ('pupil', 'Pupil', 0.22),
    'highlight': ('highlight', 'Eye highlight', 0.2),
    'ribbon': ('ribbon', 'Ribbon', 0.6),
    'collar': ('collar', 'Collar', 0.78),
    'metal': ('metal', 'Metal', 0.28),
}
REGION_IDS = {name: i for i, name in enumerate(REGIONS)}


def srgb_to_linear(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def linear(hex_color):
    h = hex_color.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return (srgb_to_linear(r), srgb_to_linear(g), srgb_to_linear(b), 1.0)


def srgb(hex_color):
    h = hex_color.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (1.0,)


def material(name):
    key = REGIONS[name][1]
    mat = bpy.data.materials.get(key)
    if not mat:
        mat = bpy.data.materials.new(key)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if bsdf is None:
        nt.nodes.clear()
        out = nt.nodes.new('ShaderNodeOutputMaterial')
        bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
        nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    bsdf.inputs['Base Color'].default_value = linear(PALETTE[name])
    bsdf.inputs['Roughness'].default_value = REGIONS[name][2]
    bsdf.inputs['Metallic'].default_value = 0.55 if name in {'glasses', 'metal'} else 0.0
    if 'Sheen Weight' in bsdf.inputs:
        bsdf.inputs['Sheen Weight'].default_value = 0.12 if name in {'pink', 'beige', 'beigerib', 'tee'} else 0.0
    mat.diffuse_color = linear(PALETTE[name])
    return mat


def clear_detail():
    col = bpy.data.collections.get(DETAIL)
    if col:
        for obj in list(col.objects):
            data = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if data and data.users == 0:
                bpy.data.meshes.remove(data)
    else:
        col = bpy.data.collections.new(DETAIL)
        bpy.context.scene.collection.children.link(col)
    return col


def surface_y(bvh, x, z, start=-1.0):
    hit = bvh.ray_cast(Vector((x, start, z)), Vector((0, 1, 0)), 2.0)
    return hit[0].y if hit[0] is not None else None


def surface_x(bvh, x, y, z, side):
    origin = Vector((x + side * 0.6, y, z))
    hit = bvh.ray_cast(origin, Vector((-side, 0, 0)), 0.6)
    return hit[0].x if hit[0] is not None else None


def mesh_from_verts_faces(name, verts, faces, region, collection, group):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    obj = bpy.data.objects.new(name, me)
    collection.objects.link(obj)
    obj['character'] = name.split('_')[0]
    obj['group'] = group
    assign_region(obj, region)
    for p in me.polygons:
        p.use_smooth = True
    return obj


def assign_region(obj, region):
    me = obj.data
    if 'ReferenceColor' in me.color_attributes:
        me.color_attributes.remove(me.color_attributes['ReferenceColor'])
    ca = me.color_attributes.new('ReferenceColor', 'FLOAT_COLOR', 'POINT')
    color = linear(PALETTE[REGIONS[region][0]])
    for v in me.vertices:
        ca.data[v.index].color = color
    if 'region' in me.attributes:
        me.attributes.remove(me.attributes['region'])
    attr = me.attributes.new('region', 'INT', 'FACE')
    ri = REGION_IDS[region]
    for p in me.polygons:
        attr.data[p.index].value = ri
    me.materials.clear()
    me.materials.append(material(region))


def add_uv_sphere(collection, name, loc, scale, region, group, segments=24, rings=16, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, location=loc, rotation=rot)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    collection.objects.link(obj)
    obj['character'] = name.split('_')[0]
    obj['group'] = group
    assign_region(obj, region)
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj


def add_cylinder(collection, name, loc, radius, depth, region, group, rot=(0, 0, 0), vertices=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.object
    obj.name = name
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    collection.objects.link(obj)
    obj['character'] = name.split('_')[0]
    obj['group'] = group
    assign_region(obj, region)
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj


def add_torus(collection, name, loc, major, minor, region, group, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                     major_segments=28, minor_segments=6,
                                     location=loc, rotation=rot)
    obj = bpy.context.object
    obj.name = name
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    collection.objects.link(obj)
    obj['character'] = name.split('_')[0]
    obj['group'] = group
    assign_region(obj, region)
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj


def add_flower(collection, who, index, x, z, group, bvh):
    y = surface_y(bvh, x, z)
    if y is None:
        y = -0.18
    cx = x
    base = y - 0.006
    verts = []
    faces = []
    # Five flattened petals grown from a small central disc.
    for i in range(5):
        a = i * math.tau / 5 - math.pi / 2
        px = cx + math.cos(a) * 0.018
        pz = z + math.sin(a) * 0.018
        for j in range(8):
            t = j * math.tau / 8
            verts.append((px + math.cos(t) * 0.013, base + math.sin(t) * 0.0025,
                          pz + math.sin(t) * 0.008))
        off = i * 8
        for j in range(8):
            faces.append((off + j, off + (j + 1) % 8, off + 8 + (j + 1) % 8, off + 8 + j))
            verts.append((px, base + 0.001, pz))
        faces.append((off + 8, off, off + 1))
    # replace the above by a clean fan per petal: rebuild below
    verts = []
    faces = []
    for i in range(5):
        a = i * math.tau / 5 - math.pi / 2
        center = Vector((cx + math.cos(a) * 0.018, base, z + math.sin(a) * 0.018))
        for j in range(10):
            t = j * math.tau / 10
            verts.append((center.x + math.cos(t) * 0.012,
                          base + math.sin(t) * 0.0022,
                          center.z + math.sin(t) * 0.0075))
        off = i * 10
        for j in range(10):
            faces.append((off + j, off + (j + 1) % 10, off + 10 + (j + 1) % 10, off + 10 + j))
            verts.append((center.x, base + 0.0004, center.z))
        faces.append((off + 10, off, off + 1))
    petal = mesh_from_verts_faces(f'{who}_daisy{index}', verts, faces, 'flower', collection, group)
    add_uv_sphere(collection, f'{who}_daisy{index}_centre', (cx, base - 0.003, z),
                  (0.0075, 0.0035, 0.0075), 'flowercenter', group, 16, 10)
    return petal


def add_eye(collection, who, index, x, z, group, bvh, scale=1.0):
    y = surface_y(bvh, x, z)
    if y is None:
        y = -0.17
    s = scale
    add_uv_sphere(collection, f'{who}_eye{index}', (x, y - 0.002, z),
                  (0.021 * s, 0.010 * s, 0.014 * s), 'eye', group, 24, 16)
    add_uv_sphere(collection, f'{who}_iris{index}', (x, y - 0.010 * s, z),
                  (0.0115 * s, 0.0035 * s, 0.0125 * s), 'iris', group, 20, 14)
    add_uv_sphere(collection, f'{who}_pupil{index}', (x, y - 0.0128 * s, z),
                  (0.0054 * s, 0.0025 * s, 0.0076 * s), 'pupil', group, 16, 12)
    add_uv_sphere(collection, f'{who}_glint{index}', (x - 0.0035 * s, y - 0.0145 * s, z + 0.004),
                  (0.0032 * s, 0.0015 * s, 0.0032 * s), 'highlight', group, 12, 8)


def add_glasses(collection, who, x, y, z, group):
    for side in (-1, 1):
        add_torus(collection, f'{who}_rim_{side}', (x + side * 0.034, y - 0.013, z),
                  0.030, 0.0030, 'glasses', group)
    add_cylinder(collection, f'{who}_bridge', (x, y - 0.013, z + 0.004),
                 0.0022, 0.014, 'glasses', group, rot=(0, math.pi / 2, 0), vertices=10)
    for side in (-1, 1):
        add_cylinder(collection, f'{who}_temple_{side}',
                     (x + side * 0.064, y + 0.010, z + 0.002),
                     0.0020, 0.050, 'glasses', group, rot=(math.pi / 2, 0, 0), vertices=10)


def add_button(collection, who, index, x, y, z, group, radius=0.011, region='button'):
    add_cylinder(collection, f'{who}_button{index}', (x, y - 0.004, z),
                 radius, 0.006, region, group, rot=(math.pi / 2, 0, 0), vertices=20)


def add_hair_cap(collection, who, x, z, sx, sy, sz, group):
    add_uv_sphere(collection, f'{who}_haircap', (x, 0.016, z),
                  (sx, sy, sz), 'hair', group, 32, 20)


def add_brow(collection, who, side, x, y, z, group):
    add_uv_sphere(collection, f'{who}_brow_{side}', (x, y - 0.006, z),
                  (0.026, 0.003, 0.004), 'hair', group, 20, 10, rot=(0, 0, side * 0.10))


def add_lips(collection, who, x, y, z, group, scale=1.0):
    add_uv_sphere(collection, f'{who}_lip', (x, y - 0.004, z),
                  (0.017 * scale, 0.004, 0.006 * scale), 'lip', group, 20, 12)


def add_ribbon(collection, who, x, y, z, group):
    for side in (-1, 1):
        add_uv_sphere(collection, f'{who}_bow_{side}', (x + side * 0.017, y - 0.004, z),
                      (0.018, 0.004, 0.011), 'ribbon', group, 16, 10, rot=(0, 0, side * -0.45))
    add_uv_sphere(collection, f'{who}_bow_knot', (x, y - 0.007, z),
                  (0.006, 0.004, 0.006), 'pinkdark', group, 14, 10)


def add_heart(collection, who, side, x, y, z, group, size=0.019):
    # heart outline in the YZ plane, extruded slightly in X
    pts = []
    for i in range(32):
        t = i * math.tau / 32
        hx = (16 * math.sin(t) ** 3) / 18
        hz = (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 18
        pts.append((y + hx * size, z + hz * size))
    verts = []
    for off in (-0.002, 0.002):
        for py, pz in pts:
            verts.append((x + off, py, pz))
    faces = []
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        faces.append((i, j, len(pts) + j, len(pts) + i))
    faces.append(tuple(range(len(pts))))
    faces.append(tuple(range(len(pts), len(pts) * 2))[::-1])
    return mesh_from_verts_faces(f'{who}_shoeheart_{side}', verts, faces, 'ribbon', collection, group)


def face_pixels():
    global _face_pixels
    if _face_pixels is None:
        img = bpy.data.images.get('couple.png') or bpy.data.images.load(str(ROOT / 'couple.png'), check_existing=True)
        w, h = img.size
        _face_pixels = (np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4), w, h)
    return _face_pixels


def sample_face(crop, u, v):
    px, w, h = face_pixels()
    x0, y0, x1, y1 = crop
    u = max(0.0, min(1.0, u))
    v = max(0.0, min(1.0, v))
    col = x0 + u * (x1 - x0)
    row = y1 - v * (y1 - y0)
    c0 = max(0, min(w - 2, int(col)))
    r0 = max(0, min(h - 2, int(row)))
    tx = max(0.0, min(1.0, col - c0))
    ty = max(0.0, min(1.0, row - r0))
    ri = h - 1 - r0
    p00 = px[ri, c0]
    p10 = px[ri, c0 + 1]
    p01 = px[max(0, ri - 1), c0]
    p11 = px[max(0, ri - 1), c0 + 1]
    if p00[3] < .05:
        return None
    return tuple((p00[i] * (1 - tx) * (1 - ty) + p10[i] * tx * (1 - ty) +
                  p01[i] * (1 - tx) * ty + p11[i] * tx * ty) for i in range(3)) + (1.0,)


def face_material():
    mat = bpy.data.materials.get('Face image')
    if not mat:
        mat = bpy.data.materials.new('Face image')
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    attr = nt.nodes.new('ShaderNodeAttribute')
    attr.attribute_name = 'ReferenceColor'
    nt.links.new(attr.outputs['Color'], bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = .52
    bsdf.inputs['Specular IOR Level'].default_value = .38
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    return mat


def reference_material():
    mat = bpy.data.materials.get('Reference color')
    if not mat:
        mat = bpy.data.materials.new('Reference color')
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    attr = nt.nodes.new('ShaderNodeAttribute')
    attr.attribute_name = 'ReferenceColor'
    nt.links.new(attr.outputs['Color'], bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = .72
    bsdf.inputs['Specular IOR Level'].default_value = .32
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    return mat


def enhance_face_color(c):
    if c is None:
        return None
    r, g, b = c[0], c[1], c[2]
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    f = 0.62 if lum < 0.35 else 1.06
    r, g, b = r * f, g * f, b * f
    if r > 1.12 * g and r > 1.12 * b:
        r, g, b = min(1.0, r * 1.18), g * 0.92, b * 0.92
    return (max(0.0, min(1.0, r)), max(0.0, min(1.0, g)), max(0.0, min(1.0, b)), 1.0)


def add_face_patch(collection, who):
    crop = FACE_CROP[who]
    zc, hw, hh, y0, depth = FACE_GEOM[who]
    cx = CX[who]
    rings, segs = 40, 72
    verts = [(cx, y0 - depth, zc)]
    colors = [enhance_face_color(sample_face(crop, .5, .5)) or linear(PALETTE['skin'])]
    skin = linear(PALETTE['skin'])
    for ring in range(1, rings + 1):
        r = ring / rings
        for seg in range(segs):
            a = seg * math.tau / segs
            x = cx + hw * r * math.cos(a)
            z = zc + hh * r * math.sin(a)
            y = y0 - depth * (1 - r * r)
            verts.append((x, y, z))
            u = (x - cx) / (2 * hw) + .5
            v = (z - zc) / (2 * hh) + .5
            c = enhance_face_color(sample_face(crop, u, v)) or skin
            edge = max(0.0, min(1.0, (r - .78) / .22))
            c = tuple(c[i] * (1 - edge * .92) + skin[i] * edge * .92 for i in range(4))
            colors.append(c)
    faces = []
    for seg in range(segs):
        faces.append((0, 1 + seg, 1 + (seg + 1) % segs))
    for ring in range(1, rings):
        base0 = 1 + (ring - 1) * segs
        base1 = 1 + ring * segs
        for seg in range(segs):
            nxt = (seg + 1) % segs
            faces.append((base0 + seg, base1 + seg, base1 + nxt, base0 + nxt))
    me = bpy.data.meshes.new(f'{who}_face')
    me.from_pydata(verts, [], faces)
    me.update()
    obj = bpy.data.objects.new(f'{who}_face', me)
    collection.objects.link(obj)
    obj['character'] = who
    obj['group'] = 'body'
    obj['color_mode'] = 'VERTEX'
    ca = me.color_attributes.new('ReferenceColor', 'FLOAT_COLOR', 'POINT')
    for i, c in enumerate(colors):
        ca.data[i].color = c
    me.materials.append(face_material())
    if 'region' in me.attributes:
        me.attributes.remove(me.attributes['region'])
    attr = me.attributes.new('region', 'INT', 'FACE')
    for p in me.polygons:
        p.material_index = 0
        p.use_smooth = True
        attr.data[p.index].value = REGION_IDS['skin']
    return obj


def add_hair_helmet(collection, who):
    import bmesh
    cx = CX[who]
    zc, sx, sy, sz, cut_w, cut_h = HAIR_GEOM[who]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32,
                                        location=(cx, .012, zc))
    obj = bpy.context.object
    obj.name = f'{who}_hairhelmet'
    obj.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    kill = []
    for f in bm.faces:
        c = f.calc_center_median()
        dx = c.x - cx
        if c.y < -.030 and ((dx / cut_w) ** 2 + ((c.z - zc) / cut_h) ** 2) < 1.0:
            kill.append(f)
    if kill:
        bmesh.ops.delete(bm, geom=kill, context='FACES')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    collection.objects.link(obj)
    obj['character'] = who
    obj['group'] = 'body'
    assign_region(obj, 'hair')
    obj.data.materials.clear()
    obj.data.materials.append(material('hair'))
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj


def add_fringe(collection, who):
    cx = CX[who]
    if who == 'Amaw':
        tufts = [
            (-.070, 1.555, -.104, .040, .013, .050, .25),
            (-.020, 1.564, -.110, .038, .013, .048, .10),
            (.032, 1.560, -.106, .040, .013, .050, -.10),
            (.078, 1.548, -.100, .033, .012, .044, -.30),
        ]
    else:
        tufts = [
            (-.060, 1.770, -.104, .050, .014, .044, .32),
            (-.005, 1.780, -.110, .048, .014, .040, .14),
            (.052, 1.775, -.105, .046, .014, .042, -.08),
            (.100, 1.762, -.095, .036, .012, .036, -.35),
        ]
    for i, (dx, z, y, sx, sy, sz, rz) in enumerate(tufts):
        add_uv_sphere(collection, f'{who}_fringe{i}', (cx + dx, y, z),
                      (sx, sy, sz), 'hair', 'body', 20, 12, rot=(0, 0, rz))


def replace_face(o, who, collection):
    # Minimal clean face: keep the GLB face itself and colour simple features
    # (glasses/eyes/brows/lips) by region in classify(). The projected photo
    # shell melted in game and showed through the hair, so it stays disabled.
    return None


def smooth_head_geometry(me, who):
    cx = CX[who]
    zmin, half = (1.30, 0.11) if who == 'Amaw' else (1.48, 0.12)
    neigh = [[] for _ in range(len(me.vertices))]
    for e in me.edges:
        a, b = e.vertices
        neigh[a].append(b)
        neigh[b].append(a)
    for _ in range(2):
        coords = [v.co.copy() for v in me.vertices]
        for i, co in enumerate(coords):
            if co.z < zmin or co.y > 0.04 or abs(co.x - cx) > half or not neigh[i]:
                continue
            wf = max(0.0, min(1.0, (0.04 - co.y) / 0.16))
            if wf <= 0:
                continue
            avg = Vector((0, 0, 0))
            for j in neigh[i]:
                avg += coords[j]
            avg /= len(neigh[i])
            strength = 0.38 * wf
            if who == 'Amaw' and 1.42 < co.z < 1.51 and co.y < -0.08:
                strength = min(0.62, strength * 1.6)
            me.vertices[i].co = co + (avg - co) * strength
    me.update()


def flatten_face_geometry(me, who):
    # Blank, smooth face: move front-face vertices toward a simple dome so the
    # molded glasses/nose/lips bumps of the GLB no longer break the surface.
    cx = CX[who]
    if who == 'Amaw':
        zc, hw, hh, y_center, y_edge = 1.452, 0.075, 0.112, -0.118, -0.073
    else:
        zc, hw, hh, y_center, y_edge = 1.655, 0.082, 0.118, -0.115, -0.070
    for v in me.vertices:
        co = v.co
        dx = co.x - cx
        r2 = (dx / hw) ** 2 + ((co.z - zc) / hh) ** 2
        if r2 >= 1.10 or co.y > 0.02:
            continue
        r = math.sqrt(min(r2, 1.0))
        y_target = y_center + (y_edge - y_center) * r2
        w = 0.62 * (1.0 - 0.35 * r)
        v.co.y = co.y + (y_target - co.y) * w
    me.update()


def build_amaw(collection):
    o = bpy.data.objects['Amaw_GLB']
    me = o.data
    cx = CX['Amaw']
    bvh = BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get())
    me.materials.clear()
    me.materials.append(reference_material())

    ca = me.color_attributes.get('ReferenceColor')
    if ca and ca.domain != 'POINT':
        me.color_attributes.remove(ca)
        ca = None
    if ca is None:
        ca = me.color_attributes.new('ReferenceColor', 'FLOAT_COLOR', 'POINT')
    if 'region' in me.attributes:
        me.attributes.remove(me.attributes['region'])
    region_attr = me.attributes.new('region', 'INT', 'FACE')

    def classify(p, normal):
        dx = p.x - cx
        y, z = p.y, p.z
        if z < 0.043:
            return 'sole'
        if z < 0.125:
            return 'shoe'
        if z < 0.205:
            return 'sock'
        # arm capsule in the X/Z plane
        side = -1 if dx < 0 else 1
        pts = [(.19, 1.28), (.255, 1.10), (.31, .96), (.355, .86), (.375, .78)]
        pts = [(side * x, zz) for x, zz in pts]
        arm = False
        if .70 < z < 1.32 and abs(dx) > .15:
            best = 9.0
            for a, b in zip(pts, pts[1:]):
                ax, az = a
                bx, bz = b
                vx, vz = bx - ax, bz - az
                wx, wz = dx - ax, z - az
                t = max(0.0, min(1.0, (wx * vx + wz * vz) / (vx * vx + vz * vz)))
                best = min(best, math.hypot(dx - (ax + t * vx), z - (az + t * vz)))
            arm = best < .085
        if arm:
            if z < .862 and abs(dx) > .286:
                return 'skin'
            return 'pink'
        if z < .78 and abs(dx) < .18:
            return 'skin'
        if .66 < z < .97:
            r = math.hypot(dx, (y + .03) * .82)
            if r > .125:
                return 'skirt'
        if z < .78 and abs(dx) < .18:
            return 'skin'
        if 1.00 < z < 1.34 and y > .045 and abs(dx) < .13:
            return 'hair'
        if 1.20 < z < 1.37 and abs(dx) > .112 and abs(dx) < .19 and y < .02:
            return 'hair'
        if z > 1.34:
            face = ((dx / .070) ** 2 + ((z - 1.452) / .112) ** 2) < 1.0
            if face and y < -.055 and z < 1.505 and normal.y < -.35:
                return 'skin'
            return 'hair'
        if 1.285 < z < 1.365 and abs(dx) < .085 and y < -.10:
            return 'collar'
        if 1.285 < z < 1.345 and abs(dx) < .052 and y < -.155:
            return 'ribbon'
        if .96 < z < 1.325 and abs(dx) < .011 and y < -.192:
            return 'button'
        if z < .96:
            return 'skirt'
        return 'pink'

    for p in me.polygons:
        region = classify(p.center, p.normal)
        region_attr.data[p.index].value = REGION_IDS[region]
        p.material_index = 0
        color = linear(PALETTE[REGIONS[region][0]])
        for vi in p.vertices:
            ca.data[vi].color = color
    smooth_head_geometry(me, 'Amaw')
    flatten_face_geometry(me, 'Amaw')
    for p in me.polygons:
        p.use_smooth = True

    replace_face(o, 'Amaw', collection)

    # Neck ribbon.
    add_ribbon(collection, 'Amaw', cx, surface_y(bvh, cx, 1.319) or -.17, 1.319, 'body')

    # Daisies: two sleeves, two below the cardigan.
    for i, (side, z, xoff, group) in enumerate([
        (-1, 1.045, .272, 'leftArm'), (1, 1.045, .272, 'rightArm'),
        (-1, .935, .165, 'body'), (1, .935, .165, 'body')
    ]):
        add_flower(collection, 'Amaw', i, cx + side * xoff, z, group, bvh)

    # Pink hearts on the outer side of each shoe.
    for side in (-1, 1):
        hx = surface_x(bvh, cx + side * .12, -.10, .105, side)
        if hx is not None:
            add_heart(collection, 'Amaw', side, hx + side * .002, -.10, .105,
                      'leftLeg' if side < 0 else 'rightLeg')
    return o, bvh


def build_hael(collection):
    o = bpy.data.objects['Hael_GLB']
    me = o.data
    cx = CX['Hael']
    bvh = BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get())
    me.materials.clear()
    me.materials.append(reference_material())

    ca = me.color_attributes.get('ReferenceColor')
    if ca and ca.domain != 'POINT':
        me.color_attributes.remove(ca)
        ca = None
    if ca is None:
        ca = me.color_attributes.new('ReferenceColor', 'FLOAT_COLOR', 'POINT')
    if 'region' in me.attributes:
        me.attributes.remove(me.attributes['region'])
    region_attr = me.attributes.new('region', 'INT', 'FACE')

    # The imported mesh has four components: body, cardigan and two hands.
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    seen = set()
    comps = []
    for f in bm.faces:
        if f.index in seen:
            continue
        stack = [f]
        seen.add(f.index)
        faces = []
        while stack:
            cur = stack.pop()
            faces.append(cur)
            for edge in cur.edges:
                for nf in edge.link_faces:
                    if nf.index not in seen:
                        seen.add(nf.index)
                        stack.append(nf)
        comps.append(faces)
    comps.sort(key=len, reverse=True)
    labels = {}
    for rank, faces in enumerate(comps):
        for f in faces:
            labels[f.index] = rank
    bm.free()

    def classify(p, rank, normal):
        dx = p.x - cx
        y, z = p.y, p.z
        if rank == 1:
            if abs(dx) < .027 and y < -.135 and 1.08 < z < 1.47:
                return 'button'
            if z > 1.46:
                return 'beigerib'
            return 'beige'
        if rank >= 2:
            return 'skin'
        if z < .045:
            return 'sole'
        if z < .125:
            return 'shoe'
        if z < .205:
            return 'sock'
        if z < 1.06:
            return 'trouser'
        if z < 1.15:
            return 'beige'
        if z < 1.47:
            if abs(dx) < .16 and y < -.02:
                return 'tee'
            return 'beige'
        face = ((dx / .082) ** 2 + ((z - 1.655) / .118) ** 2) < 1.0
        if face and y < -.055 and z < 1.720 and normal.y < -.35:
            return 'skin'
        return 'hair'

    for p in me.polygons:
        region = classify(p.center, labels.get(p.index, 0), p.normal)
        region_attr.data[p.index].value = REGION_IDS[region]
        p.material_index = 0
        color = linear(PALETTE[REGIONS[region][0]])
        for vi in p.vertices:
            ca.data[vi].color = color
    smooth_head_geometry(me, 'Hael')
    flatten_face_geometry(me, 'Hael')
    for p in me.polygons:
        p.use_smooth = True

    replace_face(o, 'Hael', collection)

    for i, z in enumerate((1.12, 1.245, 1.37, 1.47)):
        y = surface_y(bvh, cx - .055, z)
        if y is not None:
            add_button(collection, 'Hael', i, cx - .055, y, z, 'body', .012)
    return o, bvh


def main():
    bpy.data.objects['Amaw_GLB'].hide_render = False
    bpy.data.objects['Hael_GLB'].hide_render = False
    for name in ('HeadTarget',):
        o = bpy.data.objects.get(name)
        if o:
            bpy.data.objects.remove(o, do_unlink=True)
    collection = clear_detail()
    build_amaw(collection)
    build_hael(collection)

    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 900
    scene.render.resolution_y = 900
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.world.color = (.72, .64, .68)
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / 'characters_detail_master.blend'))
    print('saved detail master', len(collection.objects), 'detail objects')


main()
