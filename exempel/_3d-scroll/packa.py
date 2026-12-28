# packar Blender-rutor till webben: python3 packa.py <Bmapp> <sim-start> <sim-slut> <topp-ruta(sim)>
import sys,json,re,os,shutil
from PIL import Image,ImageFilter
import numpy as np
ARB=os.environ.get('ARB','/tmp/k');U=ARB+'/ut/';D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kaffebar','3d','');bm,s0,s1,tp=sys.argv[1],*map(int,sys.argv[2:5])
for m in('d','m'):shutil.rmtree(D+m,ignore_errors=True);os.makedirs(D+m)
def rgba(p):
    a=np.asarray(Image.open(p).convert('RGBA')).copy();a[a[...,3]<3]=0;return Image.fromarray(a)
def kant(im):
    a=np.asarray(im).astype(float).copy();w=a.shape[1];n=int(w*.13);r=np.ones(w);u=np.linspace(0,1,n);r[:n]=u*u*(3-2*u);r[-n:]=r[:n][::-1];h=a.shape[0];m=int(h*.07);q=np.ones(h);q[:m]=np.linspace(0,1,m)
    a[...,3]*=r[None]*q[:,None];return Image.fromarray(a.astype('uint8'))
def spara(im,namn,wd,wm,qd=82,qm=76):
    for m,w,q in(('d',wd,qd),('m',wm,qm)):
        i=im if im.width==w else im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
        i.save(f'{D}{m}/{namn}.webp',quality=q,alpha_quality=88,method=5)
box=json.loads(re.search(r'BOX (\{.*\})',open(ARB+'/box.txt').read())[1])
na=len([f for f in os.listdir(U) if re.match(r'a\d\d\.png',f)])
for i in range(na):spara(rgba(f'{U}a{i:02d}.png'),f'a{i:02d}',box['px'][0],round(box['px'][0]*.52))
al=np.asarray(Image.open(U+'a00.png'))[...,3];top=np.where(al.max(1)>40)[0][0]
W=box['px'][0]/box['w'];kopp=(box['fot'][1]-box['y'])*.8-top/W
fr=[f for f in range(s0,s1+1) if os.path.exists(f'{bm}/b{f:03d}.png')]
spara(rgba(f'{bm}/b000.png'),'fat',1120,700)
for i,f in enumerate(fr):spara(kant(rgba(f'{bm}/b{f:03d}.png')),f'b{i:02d}',1120,700,80,74)
def ark(vad,n,kol,ut,px,mjuk=0,steg=1):
    k=list(range(0,n,steg));W=Image.new('RGBA',(kol*px,-(-len(k)//kol)*px))
    for j,i in enumerate(k):
        a=rgba(f'{U}{vad}{i:02d}.png')
        if mjuk:
            b=Image.new('RGBA',a.size);q=a.resize((round(a.width*.8),)*2);b.paste(q,((a.width-q.width)//2,)*2);f=np.asarray(b).astype(float);f[...,:3]*=f[...,3:]/255
            ch=[Image.fromarray(f[...,c].astype('uint8')).filter(ImageFilter.GaussianBlur(mjuk)) for c in range(4)];f=np.stack([np.asarray(c) for c in ch],-1).astype(float);f[...,:3]=np.clip(f[...,:3]/np.maximum(f[...,3:],1)*255,0,255);a=Image.fromarray(f.astype('uint8'))
        a=a.resize((px,px),Image.LANCZOS);W.paste(a,(j%kol*px,j//kol*px))
    W.save(D+ut+'.webp',quality=82,alpha_quality=88,method=5)
ark('bona',32,8,'bona',240);ark('bona',32,4,'bona-mjuk',220,9,4)
if os.path.exists(U+'is23.png'):ark('is',24,6,'is',280)
G=dict(na=na,nb=len(fr),topp=min(range(len(fr)),key=lambda i:abs(fr[i]-tp)),kopp=round(kopp,4),x=box['x'],y=box['y'],w=box['w'],h=box['h'],fot=box['fot'])
G={k:(round(v,4) if isinstance(v,float) else [round(q,4) for q in v] if isinstance(v,list) else v) for k,v in G.items()}
p=D+'../scen.js';s=open(p).read();s=re.sub(r'const G = \{.*?\};','const G = '+json.dumps(G)+';',s,count=1);open(p,'w').write(s);print(G)
for m in('d','m'):print(m,round(sum(os.path.getsize(f'{D}{m}/{f}') for f in os.listdir(D+m))/1e6,2),'MB')
