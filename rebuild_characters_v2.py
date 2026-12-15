from pathlib import Path
import numpy as np, cv2, trimesh, json
from PIL import Image
from scipy.ndimage import distance_transform_edt, binary_fill_holes, gaussian_filter1d
from render_character_utils import raster, get
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'characters_v2'; OUT.mkdir(exist_ok=True)
W,H=800,810

def smooth(a,b,x):
 t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def runs(row):
 a=np.flatnonzero(np.diff(np.r_[False,row,False])); parts=[(i,j-1) for i,j in zip(a[::2],a[1::2]) if j-i>=2]; merged=[]
 for a,b in parts:
  if merged and a-merged[-1][1]<5: merged[-1]=(merged[-1][0],b)
  else: merged.append((a,b))
 return merged

def texture_map(name,p,faces):
 ref_path=next((ROOT/'REFERENSI').glob(name+'*.png')); ref=Image.open(ref_path).convert('RGB'); ref.thumbnail((1600,1600)); ref=np.asarray(ref.resize((round(ref.width*800/ref.height),800),Image.Resampling.LANCZOS))
 # References have a nearly white studio background. Keep the largest connected silhouette.
 mask=(ref.min(2)<235)|((ref.max(2)-ref.min(2))>11); mask=cv2.morphologyEx(mask.astype('uint8'),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); _,labs,stats,_=cv2.connectedComponentsWithStats(mask); mask=binary_fill_holes(labs==1+np.argmax(stats[1:,4]));
 # Extend the actual foreground colors beyond the outline, avoiding white halos.
 nearest=distance_transform_edt(~mask,return_distances=False,return_indices=True); src=ref[tuple(nearest)]
 depth,_=raster(p,faces,np.zeros((len(p),1),np.float32),W,H); meshmask=depth>-1e9
 if name=='Hael': ay=[35,60,82,94,108,119,136,159,220,315,351,400,450,570,718,774]; by=[10,34,55,66,81,94,112,141,208,291,333,380,435,559,723,777]
 else: ay=[35,64,85,103,116,126,140,166,183,240,320,367,424,535,670,714,774]; by=[13,43,62,80,92,101,120,148,163,229,321,358,418,531,650,697,773]
 yy=np.interp(np.arange(H),ay,by); mapx=np.zeros((H,W),np.float32); mapy=np.broadcast_to(yy[:,None],(H,W)).astype(np.float32).copy()
 grid=np.arange(W)
 for i in range(H):
  a=runs(meshmask[i]); b=runs(mask[int(round(yy[i]))]);
  if not a or not b:mapx[i]=grid-W/2+ref.shape[1]/2; continue
  if len(a)==len(b):
   xx=[]; zz=[]
   for (l,r),(l2,r2) in zip(a,b):xx.extend([l,r]);zz.extend([l2,r2]);
   mapx[i]=np.interp(grid,xx,zz)
  else:
   l,r=a[0][0],a[-1][1];l2,r2=b[0][0],b[-1][1]; mapx[i]=np.interp(grid,[l,r],[l2,r2])
 # Avoid the abrupt switch from one central pants region to two leg runs at the crotch.
 if name=='Hael':
  for i in range(397,475):
   a=runs(meshmask[i]); b=runs(mask[int(round(yy[i]))]); ac=[r for r in a if r[1]>310 and r[0]<490]; mid=ref.shape[1]/2; bc=[r for r in b if r[1]>mid-85 and r[0]<mid+85]
   if ac and bc:
    lo,hi=ac[0][0],ac[-1][1]; l2,h2=bc[0][0],bc[-1][1]; blendrow=min(1,(i-397)/9,(475-i)/12); active=(grid>=lo)&(grid<=hi); mapping=np.interp(grid,[lo,hi],[l2,h2]); mapx[i,active]=mapx[i,active]*(1-blendrow)+mapping[active]*blendrow
 mapx=gaussian_filter1d(mapx,2.8,axis=0); tex=cv2.remap(src,mapx,mapy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
 # Store a padded front atlas with no white fringe; UVs reference this stable projection.
 nearest=distance_transform_edt(~meshmask,return_distances=False,return_indices=True); tex=tex[tuple(nearest)]
 return tex,depth

def sample(tex,p):
 return cv2.remap(tex,p[:,0].astype(np.float32).reshape(-1,1)[:30000],p[:,1].astype(np.float32).reshape(-1,1)[:30000],cv2.INTER_LINEAR) if False else np.concatenate([cv2.remap(tex,p[i:i+20000,0].astype(np.float32).reshape(-1,1),p[i:i+20000,1].astype(np.float32).reshape(-1,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(-1,3) for i in range(0,len(p),20000)])

def build(name):
 m,v=get(name); faces=np.asarray(m.faces,dtype=np.int32); n=np.asarray(m.vertex_normals); p=np.column_stack([400+v[:,0]*740,775-v[:,1]*740,v[:,2]]).astype(np.float32); tex,dep=texture_map(name,p,faces)
 px=np.clip(np.round(p[:,0]).astype(int),0,W-1); py=np.clip(np.round(p[:,1]).astype(int),0,H-1)
 x,y,z=v.T; ax=np.abs(x); sy=p[:,1]; front=sample(tex,p)/255.;
 # Blend the photographic front into manually colored rear surfaces. Rear detail is an approximation.
 # Normals and visibility prevent eyes/buttons/flowers from appearing on the back.
 # Regions follow the actual mesh, not the proportions of the reference image.
 base=np.zeros_like(front)
 def paint(mask,col):base[mask]=np.array(col)/255.
 if name=='Hael':
  paint(np.ones(len(v),bool),[213,187,157]); paint(sy>398,[219,204,186]); paint(sy>717,[244,234,227]); paint((sy<160),[235,185,157]); paint((sy<90)|((sy<113)&(z<-.035)),[67,44,36]); paint((sy>382)&(sy<452)&(ax>.198),[237,187,160]);
 else:
  paint(np.ones(len(v),bool),[210,117,147]); paint((sy>366)&(sy<425)&(ax<.145),[242,226,223]); paint((sy>=425)&(sy<670),[235,181,156]); paint(sy>=670,[246,226,228]); paint(sy>=711,[233,197,205]); paint((sy>367)&(sy<428)&(ax>.18),[240,187,160]); paint(sy<143,[73,46,39]); paint((sy<255)&(sy>143)&(ax<.081)&(z<.02),[77,48,40]); paint((sy<155)&(sy>108)&(ax<.04)&(z>.0),[236,183,160]);
 # Retain reference color on side surfaces where it is compatible with the region;
 # use a soft visibility transition for the front.
 visible_depth=dep[py,px]; vis=smooth(.009,.045,np.maximum(0,visible_depth-z)); blend=(1-vis)*smooth(-.18,.45,n[:,2]); blend=np.maximum(blend,(1-vis)*.62); blend=np.clip(blend,0,1)
 # Near silhouette, avoid abrupt color jumps for hair, skin and sleeves.
 color=base*(1-blend[:,None])+front*blend[:,None]
 # Four continuous joint weights. Each shared vertex gets identical weights, so no separated triangles.
 if name=='Hael': shoulder_y=.80; shoulder_x=.112; hip=.50; arm_mask=smooth(.106,.153,ax)*smooth(.81,.71,y); leg_mask=smooth(.53,.42,y)*(1-smooth(.14,.18,ax)); arm_mask*=smooth(.40,.45,y); leg_mask*=1-arm_mask; target=3.6
 else: shoulder_y=.80; shoulder_x=.102; hip=.475; arm_mask=smooth(.105,.151,ax)*smooth(.81,.71,y)*smooth(.43,.48,y); leg_mask=smooth(.475,.405,y)*(1-smooth(.12,.17,ax)); leg_mask*=1-arm_mask; target=3.2
 # Hands need full arm weights; pelvis and skirt stay anchored.
 hand=(ax>.19)&(y>.40)&(y<.56); arm_mask[hand]=1;leg_mask[hand]=0
 left=smooth(.025,-.025,x); weights=np.column_stack([leg_mask*left,leg_mask*(1-left),arm_mask*left,arm_mask*(1-left)])
 weights/=np.maximum(1,weights.sum(1))[:,None]
 # glTF +Z faces forward; the game's forward axis is -Z. Rotate 180 degrees, preserving handedness.
 pos=np.column_stack([-x,y,-z])*target; nor=np.column_stack([-n[:,0],n[:,1],-n[:,2]]); weights=weights[:,[1,0,3,2]]
 uv=np.column_stack([p[:,0]/(W-1),p[:,1]/(H-1)])
 data=np.column_stack([pos,nor,base,uv,blend,weights]).astype('<f4'); path=OUT/name.lower(); data.tofile(str(path)+'.vertices'); faces.astype('<u4').tofile(str(path)+'.indices'); Image.fromarray(tex).save(str(path)+'.png',optimize=True)
 piv=[[-.078*target,hip*target,0],[.078*target,hip*target,0],[-shoulder_x*target,shoulder_y*target,0],[shoulder_x*target,shoulder_y*target,0]]
 Path(str(path)+'.json').write_text(json.dumps(dict(vertices=len(v),indices=faces.size,pivots=piv,stride=64)))
 # GLB with the same color approximation, using a material atlas for higher front detail.
 glb=m.copy(); glb.visual=trimesh.visual.ColorVisuals(mesh=glb,vertex_colors=np.column_stack([np.clip(color*255,0,255).astype(np.uint8),np.full(len(v),255,np.uint8)])); glb.export(str(path)+'_colored.glb')
 # Exact software preview of the game's texture and color blending, from front and 3/4.
 for angle,tag in [(0,'front'),(.62,'angle'),(np.pi,'back')]:
  c,s=np.cos(angle),np.sin(angle); rot=np.array([[c,0,-s],[0,1,0],[s,0,c]]); vr=v@rot; nr=n@rot; pr=np.column_stack([400+vr[:,0]*740,775-vr[:,1]*740,vr[:,2]]).astype(np.float32)
  d,a=raster(pr,faces,np.column_stack([base,uv,blend,nr]).astype(np.float32),W,H); selected=d>-1e9; u=a[:,:,3]*(W-1); vv=a[:,:,4]*(H-1); photo=cv2.remap(tex,u.astype(np.float32),vv.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)/255.; b=a[:,:,5:6]; col=a[:,:,:3]*(1-b)+photo*b; light=.88+.16*np.clip(a[:,:,6:9]@np.array([-.4,.6,.69]),0,1); im=np.full((H,W,3),[246,243,240],np.uint8); im[selected]=np.clip(col[selected]*light[selected,None]*255,0,255).astype(np.uint8); Image.fromarray(im[:,170:630]).save(str(OUT/(name+'_'+tag+'.png')))
 print(name,len(v),len(faces),flush=True)
if __name__=='__main__':
 for name in ['Hael','Amaw']:build(name)
