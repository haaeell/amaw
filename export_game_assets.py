"""Export the detailed GLB characters to the game's non-indexed binary format.

Coordinates are converted from Blender (x side, y depth, z up) to the game
(x side, y up, z depth, front = -z).  Limb vertices are stored in character
space and each group gets a pivot used by the loader for swing rotation.
"""
import array
import bpy
import json
import math
import sys
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
CX = {'Amaw': -0.568, 'Hael': 0.572}
TARGET_HEIGHT = {'Amaw': 3.2, 'Hael': 3.6}
GROUPS = ['body', 'leftLeg', 'rightLeg', 'leftArm', 'rightArm']
ARM_CAPSULE = {
    'Amaw': ([(0.19, 1.28), (0.255, 1.10), (0.31, 0.96), (0.355, 0.86), (0.375, 0.78)], 0.095, 0.70),
    'Hael': ([(0.20, 1.42), (0.25, 1.28), (0.27, 1.12), (0.26, 0.98), (0.24, 0.90)], 0.105, 0.82),
}
ARM_YMAX = {'Amaw': 0.16, 'Hael': 0.10}
LEG_TOP = {'Amaw': 0.82, 'Hael': 1.08}
LEG_CENTER = {'Amaw': 0.09, 'Hael': 0.10}
LEG_RADIUS = {'Amaw': 0.12, 'Hael': 0.15}
SHOULDER = {'Amaw': (0.19, 1.28), 'Hael': (0.20, 1.42)}
HEAD_ZONE = {'Amaw': (1.28, 0.65, 0.16), 'Hael': (1.40, 0.70, 0.20)}


def lin_to_srgb(c):
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055


def capsule_dist(dx, z, pts):
    ax = abs(dx)
    best = 1e9
    for (x1, z1), (x2, z2) in zip(pts, pts[1:]):
        vx, vz = x2 - x1, z2 - z1
        wx, wz = ax - x1, z - z1
        denom = vx * vx + vz * vz
        t = 0.0 if denom == 0 else max(0.0, min(1.0, (wx * vx + wz * vz) / denom))
        best = min(best, math.hypot(ax - (x1 + t * vx), z - (z1 + t * vz)))
    return best


def base_group(who, center):
    dx = center.x - CX[who]
    y, z = center.y, center.z
    pts, radius, zmin = ARM_CAPSULE[who]
    hem_guard = who == 'Hael' and z < 1.08 and abs(dx) > 0.265
    if (abs(dx) > 0.13 and zmin < z < 1.50 and abs(y) < ARM_YMAX[who]
            and capsule_dist(dx, z, pts) < radius * 0.92 and not hem_guard):
        return 'leftArm' if dx < 0 else 'rightArm'
    if z < LEG_TOP[who]:
        if z < 0.22:
            if abs(dx) < 0.24:
                return 'leftLeg' if dx < 0 else 'rightLeg'
        else:
            c = LEG_CENTER[who]
            axis = -c if dx < 0 else c
            if math.hypot(dx - axis, y) < LEG_RADIUS[who]:
                return 'leftLeg' if dx < 0 else 'rightLeg'
    return 'body'


def decimated_copy(src, ratio, collection):
    obj = src.copy()
    obj.data = src.data.copy()
    obj.name = src.name + '_exporttmp'
    collection.objects.link(obj)
    if ratio < 1.0:
        bpy.ops.object.select_all(action='DESELECT')
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        mod = obj.modifiers.new('Decimate', 'DECIMATE')
        mod.ratio = ratio
        mod.use_collapse_triangulate = True
        bpy.ops.object.modifier_apply(modifier=mod.name)
    return obj


def zone_copy(src, who, head, collection):
    import bmesh
    zmin, head_ratio, body_ratio = HEAD_ZONE[who]
    obj = src.copy()
    obj.data = src.data.copy()
    obj.name = src.name + ('_headtmp' if head else '_bodytmp')
    collection.objects.link(obj)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    kill = []
    for f in bm.faces:
        center = obj.matrix_world @ f.calc_center_median()
        if (center.z >= zmin) != head:
            kill.append(f)
    if kill:
        bmesh.ops.delete(bm, geom=kill, context='FACES')
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    ratio = head_ratio if head else body_ratio
    if ratio < 1.0 and obj.data.polygons:
        bpy.ops.object.select_all(action='DESELECT')
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        mod = obj.modifiers.new('Decimate', 'DECIMATE')
        mod.ratio = ratio
        mod.use_collapse_triangulate = True
        bpy.ops.object.modifier_apply(modifier=mod.name)
    return obj


def remove_temp(obj):
    data = obj.data
    bpy.data.objects.remove(obj, do_unlink=True)
    if data and data.users == 0:
        bpy.data.meshes.remove(data)


def export_character(who, temp_collection):
    base_src = bpy.data.objects[f'{who}_GLB']
    zs = [(base_src.matrix_world @ v.co).z for v in base_src.data.vertices]
    height = max(zs) - min(zs)
    scale = TARGET_HEIGHT[who] / height

    detail_col = bpy.data.collections['Character detail']
    sources = [(base_src, 1.0, True, True), (base_src, 1.0, True, False)]
    for obj in detail_col.objects:
        if not obj.name.startswith(who + '_') or obj.name.endswith('_face'):
            continue
        sources.append((obj, 1.0, False, None))

    arrays = {g: [] for g in GROUPS}
    for src, ratio, is_base, zone in sources:
        if zone is not None:
            tmp = zone_copy(src, who, zone, temp_collection)
        else:
            tmp = decimated_copy(src, ratio, temp_collection)
        me = tmp.data
        me.calc_loop_triangles()
        ca = me.color_attributes.get('ReferenceColor')
        mw = tmp.matrix_world
        nm = mw.to_3x3()
        detail_group = tmp.get('group', 'body')
        if detail_group not in GROUPS:
            detail_group = 'body'
        for tri in me.loop_triangles:
            if is_base:
                group = base_group(who, mw @ me.polygons[tri.polygon_index].center)
            else:
                group = detail_group
            arr = arrays[group]
            for li in tri.loops:
                loop = me.loops[li]
                vi = loop.vertex_index
                co = mw @ me.vertices[vi].co
                n = nm @ loop.normal
                if not n.length:
                    n = nm @ me.vertices[vi].normal
                if n.length:
                    n.normalize()
                else:
                    n = Vector((0, 0, 1))
                arr.extend(((co.x - CX[who]) * scale, co.z * scale, co.y * scale,
                            n.x, n.z, n.y))
                if ca:
                    c = ca.data[li].color if ca.domain == 'CORNER' else ca.data[vi].color
                    arr.extend((lin_to_srgb(c[0]), lin_to_srgb(c[1]), lin_to_srgb(c[2])))
                else:
                    arr.extend((1.0, 1.0, 1.0))
        remove_temp(tmp)

    pivots = {
        'body': [0.0, 0.0, 0.0],
        'leftLeg': [-LEG_CENTER[who] * scale, LEG_TOP[who] * scale, 0.0],
        'rightLeg': [LEG_CENTER[who] * scale, LEG_TOP[who] * scale, 0.0],
        'leftArm': [-SHOULDER[who][0] * scale, SHOULDER[who][1] * scale, 0.0],
        'rightArm': [SHOULDER[who][0] * scale, SHOULDER[who][1] * scale, 0.0],
    }
    groups = {}
    start = 0
    all_data = []
    for group in GROUPS:
        arr = arrays[group]
        count = len(arr) // 9
        if count <= 0 or count % 3:
            raise RuntimeError(f'{who} {group}: invalid export count {count}')
        groups[group] = {'start': start, 'count': count,
                         'pivot': [round(float(v), 5) for v in pivots[group]]}
        start += count
        all_data.extend(arr)
    data = array.array('f', all_data)
    if sys.byteorder == 'big':
        data.byteswap()
    (ROOT / f'{who.lower()}.bin').write_bytes(data.tobytes())
    (ROOT / f'{who.lower()}.json').write_text(json.dumps(groups, separators=(',', ':')))
    print(who, 'scale', round(scale, 4), 'vertices', start, 'bytes', len(data) * 4,
          {g: groups[g]['count'] for g in GROUPS})


def main():
    temp_collection = bpy.data.collections.new('ExportTemp')
    bpy.context.scene.collection.children.link(temp_collection)
    try:
        export_character('Amaw', temp_collection)
        export_character('Hael', temp_collection)
    finally:
        for obj in list(temp_collection.objects):
            remove_temp(obj)
        bpy.data.collections.remove(temp_collection)


main()
