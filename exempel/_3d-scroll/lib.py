import bpy,math,bmesh,os
from mathutils import Vector,Matrix
def mat(name,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items():
        b.inputs[a.replace('_',' ')].default_value=v
    return m
def lathe(name,prof,m,seg=128):
    # prof: lista (r,z), sluten eller från axel till axel
    bm=bmesh.new();rings=[]
    for r,z in prof:
        if r<1e-5: rings.append([bm.verts.new((0,0,z))])
        else: rings.append([bm.verts.new((r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z)) for i in range(seg)])
    for a,b in zip(rings,rings[1:]):
        for i in range(seg):
            j=(i+1)%seg
            if len(a)==1: bm.faces.new((a[0],b[i],b[j]))
            elif len(b)==1: bm.faces.new((a[i],b[0],a[j]))
            else: bm.faces.new((a[i],b[i],b[j],a[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
def arc(cx,cz,r,a0,a1,n=8): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def R(z,r0,r1,h): return r0+(r1-r0)*(z/h)**.8
def cup(art):
    """Dubbelväggigt glas med latte. Höjd .95, radie .40. Returnerar en tom förälder."""
    P=bpy.data.objects.new('kopp',None);bpy.context.collection.objects.link(P)
    glass=mat('glas',Base_Color=(1,1,1,1),Roughness=0.0,IOR=1.45,Transmission_Weight=1)
    N=glass.node_tree;lp=N.nodes.new('ShaderNodeLightPath');tr=N.nodes.new('ShaderNodeBsdfTransparent');mx=N.nodes.new('ShaderNodeMixShader');mm=N.nodes.new('ShaderNodeMath');mm.operation='MAXIMUM'
    N.links.new(lp.outputs['Is Shadow Ray'],mm.inputs[0]);N.links.new(lp.outputs['Is Diffuse Ray'],mm.inputs[1]);N.links.new(mm.outputs[0],mx.inputs[0])
    N.links.new(N.nodes['Principled BSDF'].outputs[0],mx.inputs[1]);N.links.new(tr.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],N.nodes['Material Output'].inputs[0])
    H=.95;t=.014
    # ytterskal + innerskal som en enda sluten glaskropp med luftspalt
    outer=[(0,0)]+arc(.27,.05,.05,-90,-10,6)+[(R(z,.325,.40,H),z) for z in [x*H/24 for x in range(3,24)]]
    outer+=arc(.392,H,.012,0,180,8)
    inn=[(R(z,.29,.375,H),z) for z in [x*H/24 for x in range(23,5,-1)]]
    inn+=arc(.20,.225,.09,0,-90,8)[1:]+[(0,.135)]
    lathe('skal',outer+inn,glass).parent=P
    gap=[(0,.03)]+arc(.255,.07,.04,-90,-10,6)+[(R(z,.325,.40,H)-t,z) for z in [x*H/24 for x in range(3,23)]]
    gap+=[(R(z,.29,.375,H)+t*.9,z) for z in [x*H/24 for x in range(22,5,-1)]]+arc(.205,.215,.095,0,-90,8)[1:]+[(0,.12)]
    g=lathe('spalt',gap,glass);g.parent=P
    # luftspalten ska vara luft: vänd normalerna
    bm=bmesh.new();bm.from_mesh(g.data);bmesh.ops.reverse_faces(bm,faces=bm.faces);bm.to_mesh(g.data);bm.free()
    # handtag
    c=bpy.data.curves.new('h','CURVE');c.dimensions='3D';c.bevel_depth=.034;c.bevel_resolution=10;c.resolution_u=24
    s=c.splines.new('BEZIER');pts=[((.378,0,.76),(.44,0,.79)),((.66,0,.60),(.67,0,.47)),((.345,0,.24),(.42,0,.21))]
    s.bezier_points.add(len(pts)-1)
    for bp,(p,hr) in zip(s.bezier_points,pts):
        bp.co=p;bp.handle_right=hr;bp.handle_left=tuple(2*a-b for a,b in zip(p,hr))
    s.bezier_points[1].handle_left=(.65,0,.74)
    ho=bpy.data.objects.new('handtag',c);bpy.context.collection.objects.link(ho);c.materials.append(glass);ho.parent=P;ho.scale=(1,.72,1)
    # kaffe
    lz=.885; k=mat('latte',Roughness=.32,Specular_IOR_Level=.4,Subsurface_Weight=.25,Subsurface_Scale=.04)
    k.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(1,.5,.25)
    N=k.node_tree;tc=N.nodes.new('ShaderNodeTexCoord');sx=N.nodes.new('ShaderNodeSeparateXYZ');no=N.nodes.new('ShaderNodeTexNoise');ad=N.nodes.new('ShaderNodeMath');ramp=N.nodes.new('ShaderNodeValToRGB')
    no.inputs['Scale'].default_value=5;no.inputs['Detail'].default_value=6;mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3)
    N.links.new(tc.outputs['Object'],mp.inputs[0]);N.links.new(mp.outputs[0],no.inputs['Vector'])
    N.links.new(tc.outputs['Object'],sx.inputs[0]);ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.10
    N.links.new(no.outputs[0],ad.inputs[0]);N.links.new(sx.outputs[2],ad.inputs[2]);N.links.new(ad.outputs[0],ramp.inputs[0])
    e=ramp.color_ramp.elements;e[0].position=.16;e[0].color=(.17,.058,.018,1);e[1].position=.955;e[1].color=(.86,.66,.45,1)
    for p,col in((.45,(.27,.105,.036,1)),(.70,(.40,.185,.075,1)),(.825,(.50,.27,.13,1)),(.86,(.82,.61,.40,1))):
        q=e.new(p);q.color=col
    N.links.new(ramp.outputs[0],N.nodes['Principled BSDF'].inputs['Base Color'])
    pr=[(0,.137)]+arc(.20,.225,.089,-90,0,8)+[(R(z,.29,.375,H)-.0006,z) for z in [x*H/24 for x in range(6,22)]]+[(R(lz,.29,.375,H)-.0006,lz)]
    liq=lathe('latte',pr+[(0,lz)],k);liq.parent=P
    # skumyta med konst
    am=mat('konst',Roughness=.38,Specular_IOR_Level=.35);N=am.node_tree
    im=N.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(art);ga=N.nodes.new('ShaderNodeGamma');ga.inputs[1].default_value=1.55;N.links.new(im.outputs[0],ga.inputs[0]);N.links.new(ga.outputs[0],N.nodes['Principled BSDF'].inputs['Base Color'])
    r=R(lz,.29,.375,H)-.002
    bm=bmesh.new();uv=bm.loops.layers.uv.new();C=bm.verts.new((0,0,.004));rows=[]
    for f,z in((.5,.004),(.85,.003),(.96,.001),(1,.0045)): rows.append([bm.verts.new((r*f*math.cos(2*math.pi*i/128),r*f*math.sin(2*math.pi*i/128),z)) for i in range(128)])
    fs=[]
    for i in range(128):
        j=(i+1)%128;fs.append(bm.faces.new((C,rows[0][i],rows[0][j])))
        for a,b in zip(rows,rows[1:]):fs.append(bm.faces.new((a[i],b[i],b[j],a[j])))
    for f in fs:
        f.smooth=True
        for l in f.loops:l[uv].uv=(.5+l.vert.co.x/r*.497,.5+l.vert.co.y/r*.497)
    me=bpy.data.meshes.new('yta');bm.to_mesh(me);bm.free();y=bpy.data.objects.new('yta',me);bpy.context.collection.objects.link(y);me.materials.append(am);y.location.z=lz+.0005;y.parent=P
    return P
def light(loc,size,power,col=(1,1,1),target=(0,0,.4),sy=None):
    l=bpy.data.lights.new('l','AREA');l.energy=power;l.size=size;l.color=col
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def studio():
    S=bpy.context.scene;w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree
    # mjuk varm studio: mörkare åt sidorna, ljus uppifrån, så att glas får kant
    tc=N.nodes.new('ShaderNodeTexCoord');sx=N.nodes.new('ShaderNodeSeparateXYZ');r=N.nodes.new('ShaderNodeValToRGB');mr=N.nodes.new('ShaderNodeMapRange')
    N.links.new(tc.outputs['Generated'],sx.inputs[0]);N.links.new(sx.outputs[2],mr.inputs[0]);mr.inputs[1].default_value=-1;mr.inputs[2].default_value=1
    N.links.new(mr.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.25;e[0].color=(.10,.055,.03,1);e[1].position=.9;e[1].color=(.95,.86,.75,1);q=e.new(.52);q.color=(.42,.27,.17,1)
    bg=N.nodes['Background'];N.links.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.55
    light((-2.8,-1.9,1.5),1.2,85,(1,.93,.84),sy=2.4)
    light((2.8,.6,1.6),.7,70,(1,.86,.68),sy=2.6)
    light((.4,2.8,2.2),2.2,45,(1,.9,.78))
    light((0,-2.6,3.4),1.6,14,(1,.97,.93))
def camera(res,target=(0,0,.52),dist=6.2,elev=24,lens=85):
    S=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o)
    a=math.radians(elev);o.location=Vector(target)+Vector((0,-dist*math.cos(a),dist*math.sin(a)))
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();S.camera=o
    S.render.resolution_x,S.render.resolution_y=res;return o
def setup(samples=48):
    S=bpy.context.scene;S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=samples;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE'
    C.use_adaptive_sampling=True;C.adaptive_threshold=.03;C.max_bounces=14;C.transmission_bounces=12;C.transparent_max_bounces=12;C.caustics_reflective=False;C.caustics_refractive=False;C.sample_clamp_indirect=4
    C.film_transparent_glass=True;C.film_transparent_roughness=.1
    S.render.film_transparent=True;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
    S.render.use_persistent_data=True
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.1
