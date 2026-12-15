import numpy as np, trimesh, glob, os
from pathlib import Path
from PIL import Image
from numba import njit
@njit(cache=True)
def raster(p,f,attrs,w,h):
    depth=np.full((h,w),-1e10,np.float32); out=np.zeros((h,w,attrs.shape[1]),np.float32)
    for t in f:
        a,b,c=p[t[0]],p[t[1]],p[t[2]]
        xmin=max(0,int(np.floor(min(a[0],b[0],c[0]))));xmax=min(w-1,int(np.ceil(max(a[0],b[0],c[0]))))
        ymin=max(0,int(np.floor(min(a[1],b[1],c[1]))));ymax=min(h-1,int(np.ceil(max(a[1],b[1],c[1]))))
        den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(den)<1e-10:continue
        for y in range(ymin,ymax+1):
            for x in range(xmin,xmax+1):
                u=((b[1]-c[1])*(x+.5-c[0])+(c[0]-b[0])*(y+.5-c[1]))/den
                v=((c[1]-a[1])*(x+.5-c[0])+(a[0]-c[0])*(y+.5-c[1]))/den
                q=1-u-v
                if min(u,v,q)<-1e-5:continue
                z=u*a[2]+v*b[2]+q*c[2]
                if z>depth[y,x]:
                    depth[y,x]=z
                    for k in range(attrs.shape[1]):out[y,x,k]=u*attrs[t[0],k]+v*attrs[t[1],k]+q*attrs[t[2],k]
    return depth,out

def get(name):
    path=glob.glob(str(Path(__file__).resolve().parent/'GLB'/'*')+('Soft_Beige' if name=='Hael' else 'Pink_Daisy')+'*')[0]
    m=trimesh.load(path,force='mesh',process=False)
    v=np.array(m.vertices); v[:,1]-=v[:,1].min(); v/=v[:,1].max(); return m,v
