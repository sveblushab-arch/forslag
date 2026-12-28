import sys;import os;ARB=os.environ.get('ARB','/tmp/k');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math;from lib import *
from mathutils import noise,Euler
a=sys.argv[sys.argv.index('--')+1:]  # vad ut px samples n [ramar]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
vad,ut,px,sm,n=a[0],a[1],int(a[2]),int(a[3]),int(a[4]);sel=list(map(int,a[5:])) or range(n)
if vad=='bona':
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=96,radius=1);o=bpy.context.object
    for v in o.data.vertices:
        x,y,z=v.co
        sq=1-.10*x*x
        X=x*.50;Y=y*.355*sq;Z=z*.27
        if z<0: Z=-(1-(1+z)**2.4)*.13 if z>-1 else -.13   # flat undersida
        # fåran, svagt S-formad
        mid=.022*math.sin(x*3.0);d=abs(Y-mid)
        if z<0:
            g=math.exp(-(d/.030)**2)*.085*max(0,1-(abs(x))**6);lip=math.exp(-((d-.075)/.05)**2)*.014
            Z+=g-lip
        nn=noise.noise(Vector((x*2.2,y*2.2,z*2.2)))*.010+noise.noise(Vector((x*7,y*7,z*7)))*.0035
        v.co=Vector((X,Y,Z))*(1+nn*1.6)
    m=mat('bona',Base_Color=(.10,.038,.016,1),Roughness=.36,Specular_IOR_Level=.55,Coat_Weight=.25,Coat_Roughness=.25);N=m.node_tree;B=N.nodes['Principled BSDF']
    no=N.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=9;no.inputs['Detail'].default_value=8;r=N.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.050,.017,.008,1);r.color_ramp.elements[1].color=(.185,.075,.030,1);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.72
    tc=N.nodes.new('ShaderNodeTexCoord');N.links.new(tc.outputs['Object'],no.inputs['Vector']);N.links.new(no.outputs[0],r.inputs[0]);N.links.new(r.outputs[0],B.inputs['Base Color'])
    n2=N.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=38;n2.inputs['Detail'].default_value=5;bu=N.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.22;bu.inputs['Distance'].default_value=.02;N.links.new(tc.outputs['Object'],n2.inputs['Vector']);N.links.new(n2.outputs[0],bu.inputs['Height']);N.links.new(bu.outputs[0],B.inputs['Normal'])
    rot=lambda t:Euler((2*math.pi*t,.45*math.sin(2*math.pi*t),.5+.35*math.cos(2*math.pi*t)))
    fr=1.16
else:
    bpy.ops.mesh.primitive_cube_add(size=.62);o=bpy.context.object
    bv=o.modifiers.new('b','BEVEL');bv.width=.075;bv.segments=8;ss=o.modifiers.new('s','SUBSURF');ss.levels=ss.render_levels=3
    t=bpy.data.textures.new('c','CLOUDS');t.noise_scale=.28;dp=o.modifiers.new('d','DISPLACE');dp.texture=t;dp.strength=.055
    m=mat('is',Base_Color=(.96,.985,1,1),Roughness=.03,IOR=1.31,Transmission_Weight=1);N=m.node_tree
    n2=N.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=7;n2.inputs['Detail'].default_value=6;bu=N.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.12;N.links.new(n2.outputs[0],bu.inputs['Height']);N.links.new(bu.outputs[0],N.nodes['Principled BSDF'].inputs['Normal'])
    # frostig kärna: små luftbubblor
    import random;random.seed(2);bm=mat('luft',Base_Color=(1,1,1,1),Roughness=.0,IOR=1/1.31,Transmission_Weight=1)
    for i in range(46):
        p=Vector([random.gauss(0,.085) for _ in range(3)]);bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=random.uniform(.006,.02),location=p);c=bpy.context.object;c.scale=(1,1,random.uniform(1,3.5));c.data.materials.append(bm);c.parent=o
        for q in c.data.polygons:q.use_smooth=True
    rot=lambda t:Euler((2*math.pi*t+.5,.7+.5*math.sin(2*math.pi*t),.4))
    fr=1.12
for p in o.data.polygons:p.use_smooth=True
o.data.materials.append(m)
studio();camera((px,px),target=(0,0,0),dist=5,elev=12);S.camera.data.type='ORTHO';S.camera.data.ortho_scale=fr;setup(sm)
if vad!='bona':S.view_settings.exposure=.5
for i in sel:
    o.rotation_euler=rot(i/n);S.render.filepath=f'{ut}/{vad}{i:02d}.png';bpy.ops.render.render(write_still=True)
