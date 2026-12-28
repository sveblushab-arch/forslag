import sys;import os;ARB=os.environ.get('ARB','/tmp/k');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math,json;from lib import *
from bpy_extras.object_utils import world_to_camera_view as wc
a=sys.argv[sys.argv.index('--')+1:] # ut W samples n [ramar]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
W=int(a[1]);H=int(W*.8);n=int(a[3]);sel=list(map(int,a[4:])) or range(n)
P=cup(ARB+'/img/skum.jpg');studio();c=camera((W,H),target=(0,0,.80),dist=7.7);setup(int(a[2]));S.cycles.max_bounces=10;S.cycles.transmission_bounces=9;S.cycles.diffuse_bounces=3;P.location=(0,0,.02)
bpy.context.view_layer.update()
pts=[wc(S,c,Vector((r*math.cos(t/20*math.pi),r*math.sin(t/20*math.pi),z))) for r,z in((.43,0),(.43,1.0),(.71,.2),(.71,.8)) for t in range(40)]
x0,x1,y0,y1=min(p.x for p in pts),max(p.x for p in pts),min(p.y for p in pts),max(p.y for p in pts)
R=S.render;R.use_border=R.use_crop_to_border=True;R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=x0,x1,y0,y1
o=wc(S,c,Vector((0,0,.02)));print('BOX',json.dumps(dict(x=x0,y=1-y1,w=x1-x0,h=y1-y0,fot=[o.x,1-o.y],px=[round((x1-x0)*W),round((y1-y0)*H)])))
for i in sel:
    P.rotation_euler=(0,0,math.radians(-20)+2*math.pi*i/n);R.filepath=f'{a[0]}/a{i:02d}.png';bpy.ops.render.render(write_still=True)
