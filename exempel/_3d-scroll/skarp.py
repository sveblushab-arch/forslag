# lägger in den omrenderade kopprutan (b.py med RUTA=1) i de färdiga b-rutorna med mjuk kant
import sys,glob,os;import numpy as np;from PIL import Image
B,T,U=sys.argv[1:4];os.makedirs(U,exist_ok=True)
for p in sorted(glob.glob(B+'/b*.png')):
    n=os.path.basename(p);im=np.asarray(Image.open(p).convert('RGBA')).astype(float)
    if os.path.exists(f'{T}/{n}'):
        t=np.asarray(Image.open(f'{T}/{n}').convert('RGBA')).astype(float);h,w=t.shape[:2];H,W=im.shape[:2];x=round(.33*W);y=H-round(.27*H)-h
        k=24;r=np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/k,0,1);q=np.clip(np.minimum(np.arange(h),np.arange(h)[::-1])/k,0,1);m=(r[None]*q[:,None])[...,None]
        s=im[y:y+h,x:x+w];pa=s[...,3:]/255;pt=t[...,3:]/255;al=pa*(1-m)+pt*m;rgb=(s[...,:3]*pa*(1-m)+t[...,:3]*pt*m)/np.maximum(al,1e-4);im[y:y+h,x:x+w]=np.concatenate([rgb,al*255],-1)
    Image.fromarray(np.clip(im+.5,0,255).astype('uint8')).save(f'{U}/{n}')
