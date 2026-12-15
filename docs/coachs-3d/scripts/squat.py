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
ARM=1;ARMR=float(sys.argv[sys.argv.index('--armr')+1]) if '--armr' in sys.argv else -1;
for o in bpy.data.objects:
    if o.name.startswith('logo_'): o.hide_render=True
a_rest=a.data.bones['root'].matrix_local.to_3x3()
def pose(t,amp=1.0):  # t 0..1 (0 debout, 0.5 bas, 1 debout)
    k=0.5-0.5*math.cos(2*math.pi*t)*1.0
    k=0.5-0.5*math.cos(2*math.pi*t)
    a=math.radians(78)*k*amp;sh=math.radians(30)*k*amp;lean=math.radians(32)*k*amp
    for s in 'LR':
        P[f'upperleg01.{s}'].rotation_euler=(-a,0,0)
        P[f'lowerleg01.{s}'].rotation_euler=(a+sh,0,0)
        P[f'foot.{s}'].rotation_euler=(-sh,0,0)
        P[f'upperarm01.{s}'].rotation_euler=((1 if s=='L' else ARMR)*math.radians(48)*k,0,0)
    P['spine05'].rotation_euler=(lean,0,0)
    wd=Vector((0,0.21*k,-0.43*k));P['root'].location=a_rest.inverted()@wd
    for p in P: p.keyframe_insert('rotation_euler')
    P['root'].keyframe_insert('location')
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
