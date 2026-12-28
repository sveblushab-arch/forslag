import bpy,sys,math,time
sys.argv=["x"]+sys.argv[sys.argv.index("--")+1:]
res=int(sys.argv[1]); out=sys.argv[2]; end=int(sys.argv[3]);UT=float(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.fps=24; S.frame_start=1; S.frame_end=end
def cyl(name,r,d,z,v=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=(0,0,z)); o=bpy.context.object;o.name=name;return o
# pool
p=cyl('pool',1.12,.11,.055); q=p.modifiers.new('f','FLUID');q.fluid_type='FLOW';q.flow_settings.flow_type='LIQUID';q.flow_settings.flow_behavior='GEOMETRY'
# dish floor + rim
f=cyl('floor',1.3,.1,-.05); q=f.modifiers.new('f','FLUID');q.fluid_type='EFFECTOR'
bpy.ops.mesh.primitive_torus_add(major_radius=1.2,minor_radius=.09,major_segments=96,location=(0,0,.07)); r=bpy.context.object
q=r.modifiers.new('f','FLUID');q.fluid_type='EFFECTOR'
# krona: sektorer som skjuter upp mjölk när koppen landar
import random;random.seed(5)
n=9;NAMN=[]
for i in range(n):
    a=2*math.pi*(i+.5*random.random())/n
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=1,location=(.60*math.cos(a),.60*math.sin(a),.115))
    j=bpy.context.object;j.name='jet%d'%i;j.scale=(.07,.125,.06);j.rotation_euler=(0,0,a)
    q=j.modifiers.new('f','FLUID');q.fluid_type='FLOW';fs=q.flow_settings;fs.flow_type='LIQUID';fs.flow_behavior='INFLOW'
    # högst snett bakom till höger och vänster, lågt framför koppen så att den syns
    side=.5+.5*math.sin(a+.35);amp=UT*(.16+.84*min(1,max(0,(math.sin(a)+.55)/1.0))**.8)*(.8+.4*random.random())
    ou,up,ta=.62,1.0,.38
    fs.use_initial_velocity=True;fs.velocity_coord=(amp*(ou*math.cos(a)-ta*math.sin(a)),amp*(ou*math.sin(a)+ta*math.cos(a)),amp*up)
    fs.subframes=2
    L=5+int(2*random.random())
    for fr,v in((1,False),(8,False),(9,True),(9+L,True),(10+L,False)):
        fs.use_inflow=v;fs.keyframe_insert('use_inflow',frame=fr)
# cup hull, tilted, falling
c=cyl('cup',.40,.95,0); c.data.transform(__import__('mathutils').Matrix.Translation((0,0,.475)))
q=c.modifiers.new('f','FLUID');q.fluid_type='EFFECTOR';q.effector_settings.subframes=4;q.effector_settings.surface_distance=.0
z0,land=1.15,9
for fr in range(1,end+1):
    t=(fr-1)/(land-1); z=max(.02,z0*(1-t**1.6)) if t<1 else .02
    k=max(0,1-t)
    c.location=(-.25*k,0,z); c.rotation_euler=(0.0,-.16*k,0)
    c.keyframe_insert('location',frame=fr);c.keyframe_insert('rotation_euler',frame=fr)
# domain 3.2x3.2x2.0
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,1.05)); D=bpy.context.object; D.scale=(3.4,3.4,2.3); bpy.ops.object.transform_apply(scale=True)
m=D.modifiers.new('f','FLUID'); m.fluid_type='DOMAIN'; d=m.domain_settings
d.domain_type='LIQUID'; d.resolution_max=res; d.cache_directory=out; d.cache_type='ALL'
d.cache_frame_start=1; d.cache_frame_end=end
d.use_mesh=True; d.mesh_scale=2; d.mesh_particle_radius=1.6; d.time_scale=.42
d.use_adaptive_timesteps=True; d.cfl_condition=4
d.flip_ratio=.97
d.particle_radius=1.2; d.particle_number=2
d.use_diffusion=True; d.surface_tension=0.0; d.viscosity_base=1; d.viscosity_exponent=6
for a in 'left right front back top'.split(): setattr(d,'use_collision_border_'+a,False)
S.frame_set(1)
bpy.context.view_layer.objects.active=D; D.select_set(True)
bpy.ops.wm.save_as_mainfile(filepath=out+'.blend')
t=time.time()
with bpy.context.temp_override(scene=S,object=D,active_object=D): print(bpy.ops.fluid.bake_all())
print('bake',time.time()-t)
