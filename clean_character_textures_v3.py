from pathlib import Path
import sys
import numpy as np, cv2
from PIL import Image
import trimesh
root=Path(__file__).resolve().parent; sys.path.insert(0,str(root));from render_character_utils import raster,get
out=root/'characters_v2'
def smooth(a,b,v):
 t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
for name in ['Amaw','Hael']:
 path=out/name.lower(); data=np.fromfile(str(path)+'.vertices',dtype='<f4').reshape(-1,16); tex=np.asarray(Image.open(str(path)+'.png').convert('RGB')).copy(); h,w=tex.shape[:2];uv=data[:,9:11]; base=data[:,6:9].copy();blend=data[:,11].copy();p=data[:,:3];n=data[:,3:6]; height=p[:,1].max();sy=(775-p[:,1]/height*740); front=-n[:,2]
 yy,xx=np.indices((h,w)); l=tex.astype(np.float32)/255.; local=cv2.GaussianBlur(l,(0,0),8); hairregion=(yy<(102 if name=='Hael' else 260)) & ((yy< (91 if name=='Hael' else 110)) | (local[:,:,0]<.55)) & (local[:,:,0]-local[:,:,2]>.025); bright=l.mean(2); localbright=local.mean(2); mask=hairregion*smooth(.025,.18,bright-localbright)*smooth(.30,.65,bright); mask=cv2.GaussianBlur(mask.astype(np.float32),(0,0),1.3); target=np.minimum(l,local*.87+.015); l=l*(1-mask[:,:,None]*.87)+target*mask[:,:,None]*.87; tex=np.clip(l*255,0,255).astype(np.uint8); Image.fromarray(tex).save(str(path)+'.png',optimize=True)
 sample=tex[np.clip(np.rint(uv[:,1]*(h-1)).astype(int),0,h-1),np.clip(np.rint(uv[:,0]*(w-1)).astype(int),0,w-1)]/255.; side=1-smooth(.12,.78,front); hair=(base[:,0]<.36)&(base[:,2]<.25); skin=(base[:,0]>.80)&(base[:,1]>.59)&(base[:,1]<.81)&(base[:,2]<.69)
 if name=='Hael': skin &= (sy<160)|((sy>382)&(sy<452)&(np.abs(p[:,0])/height>.198))
 blend*=1-.78*side*hair; blend*=1-.77*side*skin; brightHair=smooth(.31,.60,sample.mean(1)); blend*=1-.78*hair*brightHair*smooth(.15,.9,side)
 if name=='Amaw':
  locks=(sy>125)&(sy<260)&(sample[:,0]<.46)&(sample[:,1]<.34)&(sample[:,2]<.32)&(blend>.12)
  base[locks]=base[locks]*(1-(side[locks]*.85)[:,None])+sample[locks]*(side[locks]*.85)[:,None]
 data[:,6:9]=base;data[:,11]=blend;data.tofile(str(path)+'.vertices')
 m,v=get(name);f=np.asarray(m.faces,dtype=np.int32); col=base*(1-blend[:,None])+sample*blend[:,None];m.visual=trimesh.visual.ColorVisuals(mesh=m,vertex_colors=np.column_stack([np.clip(col*255,0,255).astype(np.uint8),np.full(len(v),255,np.uint8)]));m.export(str(path)+'_colored.glb')
 for angle,tag in [(0,'front'),(.62,'angle'),(np.pi/2,'side'),(np.pi,'back')]:
  c,s=np.cos(angle),np.sin(angle);rot=np.array([[c,0,-s],[0,1,0],[s,0,c]]);vr=v@rot;nr=np.asarray(m.vertex_normals)@rot;pr=np.column_stack([400+vr[:,0]*740,775-vr[:,1]*740,vr[:,2]]).astype(np.float32);d,a=raster(pr,f,np.column_stack([base,uv,blend,nr]).astype(np.float32),w,h);selected=d>-1e9;photo=cv2.remap(tex,(a[:,:,3]*(w-1)).astype(np.float32),(a[:,:,4]*(h-1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)/255.;b=a[:,:,5:6];color=a[:,:,:3]*(1-b)+photo*b;light=.88+.10*np.clip(a[:,:,6:9]@np.array([-.4,.6,.69]),0,1);im=np.full((h,w,3),[246,243,240],np.uint8);im[selected]=np.clip(color[selected]*light[selected,None]*255,0,255).astype(np.uint8);Image.fromarray(im[:,170:630]).save(out/(name+'_'+tag+'.png'))
 print(name,'updated',flush=True)
