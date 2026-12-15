# Usage: blender -b coach_{who}.blend --python squat.py -- who out_dir [stills]
import bpy,sys,math
from mathutils import Vector
who,out=sys.argv[sys.argv.index('--')+1:][:2]
stills='stills' in sys.argv
a=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
bpy.context.view_layer.objects.active=a;bpy.ops.object.mode_set(mode='POSE')
P=a.pose.bones
for p in P: p.rotation_mode='XYZ'
AX=float(sys.argv[sys.argv.index('--AX')+1]) if '--AX' in sys.argv else 1.0
ARM=1;ARMR=float(sys.argv[sys.argv.index('--armr')+1]) if '--armr' in sys.argv else 1;
for o in bpy.data.objects:
    if o.name.startswith('logo_'): o.hide_render=True
a_rest=a.data.bones['root'].matrix_local.to_3x3()
SHOES=[o for o in bpy.data.objects if o.type=='MESH' and 'shoes' in o.name]
def minz():
    dg=bpy.context.evaluated_depsgraph_get();m=1e9
    for o in SHOES:
        e=o.evaluated_get(dg);me=e.to_mesh()
        m=min(m,min((e.matrix_world@v.co).z for v in me.vertices));e.to_mesh_clear()
    return m
def ground():
    for _ in range(2):
        d=minz()-0.0
        P['root'].location=P['root'].location-a_rest.inverted()@Vector((0,0,d))
        bpy.context.view_layer.update()
def pose(t,amp=1.0):  # t 0..1 (0 debout, 0.5 bas, 1 debout)
    def ss(x): x=min(1,max(0,x));return x*x*x*(x*(6*x-15)+10)
    # 0-0.12 debout, 0.12-0.50 descente lente, 0.50-0.60 bas, 0.60-0.88 montée, 0.88-1 debout
    if t<0.12: k=0
    elif t<0.50: k=ss((t-0.12)/0.38)
    elif t<0.60: k=1.0+0.015*math.sin((t-0.5)*math.pi/0.1)
    elif t<0.88: k=1-ss((t-0.60)/0.28)
    else: k=0
    kb=ss(min(1,k*1.0))
    a=math.radians(78)*k*amp;sh=math.radians(30)*k*amp;lean=math.radians(32)*k*amp
    for s in 'LR':
        P[f'upperleg01.{s}'].rotation_euler=(-a,0,0)
        P[f'lowerleg01.{s}'].rotation_euler=(a+sh,0,0)
        P[f'foot.{s}'].rotation_euler=(-sh,0,0)
        P[f'upperarm01.{s}'].rotation_euler=((1 if s=='L' else ARMR)*math.radians(48)*k,0,0)
    P['spine05'].rotation_euler=(lean*0.8,0,0)
    for nb in ('spine04','spine03','spine02','spine01'):
        if nb in P: P[nb].rotation_euler=(lean*0.1,0,0)
    for nb in ('neck01','neck02','neck03'):
        if nb in P: P[nb].rotation_euler=(-lean*0.18,0,0)
    P['head'].rotation_euler=(-lean*0.12,0,0)
    wd=Vector((0,0.21*k,-0.43*k));P['root'].location=a_rest.inverted()@wd
    bpy.context.view_layer.update()
    ground()
    for p in P: p.keyframe_insert('rotation_euler')
    P['root'].keyframe_insert('location')
if '--clay' in sys.argv or True:
    mat=bpy.data.materials.new('clay');mat.use_nodes=True;mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.55,0.55,0.58,1);mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.8
    bpy.context.view_layer.material_override=mat
    for o in bpy.data.objects:
        if o.name in('montre',) or o.name.startswith(('Human.eyebrow','Human.eyelash','Human.high-poly','Human.teeth')): o.hide_render=True
if stills:
    for t,name in ((0,'debout'),(0.5,'bas')):
        pose(t);bpy.context.view_layer.update()
        s=bpy.context.scene
        cam=s.camera
        cam.location=(4.6,0,0.85);cam.rotation_euler=(Vector((0,0,0.88))-Vector(cam.location)).to_track_quat('-Z','Y').to_euler()
        s.render.resolution_x,s.render.resolution_y=540,960;s.cycles.samples=24
        s.render.filepath=f'{out}/sq_{who}_{name}.png';bpy.ops.render.render(write_still=True)

if '--video' in sys.argv:
    import os
    os.makedirs(out+'/frames',exist_ok=True)
    s=bpy.context.scene;cam=s.camera
    az=float(sys.argv[sys.argv.index('--az')+1]);N=int(sys.argv[sys.argv.index('--n')+1])
    D=3.5;cam.location=(D*math.sin(math.radians(az)),-D*math.cos(math.radians(az)),0.95)
    cam.rotation_euler=(Vector((0,0,0.9))-Vector(cam.location)).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=40
    s.render.resolution_x,s.render.resolution_y=480,832;s.cycles.samples=16
    for f in range(N):
        pose(f/N);bpy.context.view_layer.update()
        s.render.filepath=f"{out}/frames/{who}_{az:.0f}_{f:03d}.png";bpy.ops.render.render(write_still=True)
