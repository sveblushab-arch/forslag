import sys;import os;ARB=os.environ.get('ARB','/tmp/k');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math;from lib import *
a=sys.argv[sys.argv.index('--')+1:]   # blend, ut, bredd, samples, ramar...
bpy.ops.wm.open_mainfile(filepath=a[0]);S=bpy.context.scene
for o in list(bpy.data.objects):
    if o.name in('pool','floor','Torus') or o.name.startswith('jet'): o.hide_render=True
hull=bpy.data.objects['cup'];hull.hide_render=True;D=bpy.data.objects['Cube']
W=int(a[2]);PW=1.0;P=cup(ARB+'/img/skum.jpg');studio();camera((W,int(W*.8)),target=(0,0,.80),dist=7.7);S.camera.data.shift_y=-.065;setup(int(a[3]));S.cycles.max_bounces=9;S.cycles.transmission_bounces=9;S.cycles.diffuse_bounces=3
def spegelfri(m):
    # mjölk och fat syns genom glaset men speglas inte i dess framsida: annars blir kaffet blekt
    N=m.node_tree;n=N.nodes.new;L=N.links.new;ut=N.nodes['Material Output'];bs=N.nodes['Principled BSDF']
    ge=n('ShaderNodeNewGeometry');dt=n('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';dt.inputs[1].default_value=(0,-math.cos(math.radians(24)),math.sin(math.radians(24)));L(ge.outputs['Incoming'],dt.inputs[0])
    lt=n('ShaderNodeMath');lt.operation='LESS_THAN';lt.inputs[1].default_value=.25;L(dt.outputs['Value'],lt.inputs[0])
    lp=n('ShaderNodeLightPath');g=n('ShaderNodeMath');g.operation='MAXIMUM';L(lp.outputs['Is Glossy Ray'],g.inputs[0]);L(lp.outputs['Is Transmission Ray'],g.inputs[1])
    dj=n('ShaderNodeMath');dj.operation='LESS_THAN';dj.inputs[1].default_value=.5;L(lp.outputs['Is Diffuse Ray'],dj.inputs[0])
    a=n('ShaderNodeMath');a.operation='MULTIPLY';L(lt.outputs[0],a.inputs[0]);L(g.outputs[0],a.inputs[1]);b=n('ShaderNodeMath');b.operation='MULTIPLY';L(a.outputs[0],b.inputs[0]);L(dj.outputs[0],b.inputs[1])
    mx=n('ShaderNodeMixShader');tr=n('ShaderNodeBsdfTransparent');L(b.outputs[0],mx.inputs[0]);L(bs.outputs[0],mx.inputs[1]);L(tr.outputs[0],mx.inputs[2]);L(mx.outputs[0],ut.inputs['Surface'])
LN=bpy.data.materials['latte'].node_tree;LB=LN.nodes['Principled BSDF'];RA=[n for n in LN.nodes if n.type=='VALTORGB'][0]
DM=LN.nodes.new('ShaderNodeMix');DM.data_type='RGBA';DM.blend_type='MULTIPLY';DM.inputs[0].default_value=1;DM.inputs[7].default_value=(.30,.27,.24,1)
LN.links.new(RA.outputs[0],DM.inputs[6]);LN.links.new(DM.outputs[2],LB.inputs['Base Color'])
LN.links.new(RA.outputs[0],LB.inputs['Emission Color']);LB.inputs['Emission Strength'].default_value=.62;LB.inputs['Subsurface Weight'].default_value=0;LB.inputs['Specular IOR Level'].default_value=.05
milk=mat('mjolk',Base_Color=(1,.95,.86,1),Roughness=.16,Specular_IOR_Level=.5)
milk.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.90,.76,1);milk.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.17
milk.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(1,.75,.5)
D.data.materials.clear();D.data.materials.append(milk)
for p in D.data.polygons:p.use_smooth=True
D.modifiers['f'].domain_settings.use_mesh=True
sm=D.modifiers.new('s','CORRECTIVE_SMOOTH') if False else D.modifiers.new('s','SMOOTH');sm.factor=.5;sm.iterations=4
import os
if os.environ.get('RUTA'):
    R_=S.render;R_.use_border=True;R_.use_crop_to_border=True;R_.border_min_x,R_.border_max_x,R_.border_min_y,R_.border_max_y=.33,.75,.27,.82
karamell=mat('fat',Base_Color=(.36,.175,.07,1),Roughness=.28,Coat_Weight=.6,Coat_Roughness=.12)
guld=mat('guld',Base_Color=(.86,.56,.24,1),Metallic=1.0,Roughness=.2)
FO=lathe('fat',[(0,-.12)]+[(1.25,-.12)]+arc(1.29,-.06,.06,-90,0,6)+arc(1.27,.055,.08,0,180,14)+[(1.17,.0),(1.1,-.005),(0,-.005)],karamell)
bpy.ops.mesh.primitive_torus_add(major_radius=1.35,minor_radius=.012,major_segments=160,location=(0,0,-.03));bpy.context.object.data.materials.append(guld)
for p in bpy.context.object.data.polygons:p.use_smooth=True
for m_ in(milk,karamell,guld):spegelfri(m_)
for f in map(int,a[4:]):
    nk=f==0;f=max(1,f)
    for o in P.children:o.hide_render=nk
    S.frame_set(f);h=hull.matrix_world.copy();P.matrix_world=h@Matrix.Rotation(math.radians(-20),4,'Z')
    S.render.filepath=f'{a[1]}/b{0 if nk else f:03d}.png';bpy.ops.render.render(write_still=True)
