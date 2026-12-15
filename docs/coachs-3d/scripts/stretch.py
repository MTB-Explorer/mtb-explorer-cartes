# Étirement du quadriceps debout (jambe droite). Usage: blender -b coach_female.blend --python stretch.py -- who out [stills|--video --az A --n N]
import bpy,sys,math
from mathutils import Vector
who,out=sys.argv[sys.argv.index('--')+1:][:2]
a=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
bpy.context.view_layer.objects.active=a;bpy.ops.object.mode_set(mode='POSE')
P=a.pose.bones
for p in P: p.rotation_mode='XYZ'
R=lambda d:math.radians(d)
E=lambda x,y,z:(R(x),R(y),R(z))
def pose(t):
    k=min(1,max(0,(0.5-0.5*math.cos(2*math.pi*t))*1.6))   # monte, tient, redescend
    # jambe droite : cuisse légèrement en arrière, genou fléchi, pied vers les fessiers
    P['upperleg01.R'].rotation_euler=E(14*k,0,0)
    P['lowerleg01.R'].rotation_euler=E(138*k,0,0)
    P['foot.R'].rotation_euler=E(25*k,0,0)
    # bras droit : attrape la cheville derrière
    P['upperarm01.R'].rotation_euler=E(RX*k,RY*k,RZ*k)
    P['lowerarm01.R'].rotation_euler=E(LX*k,0,0)
    # bras gauche pour l'équilibre (écarté devant)
    P['upperarm01.L'].rotation_euler=E(0,0,-AB*k)
    P['spine05'].rotation_euler=E(-2*k,0,0)
    for p in P: p.keyframe_insert('rotation_euler')
RX,RY,RZ,LX,AB=[float(x) for x in sys.argv[sys.argv.index('--p')+1].split(',')] if '--p' in sys.argv else (-85,0,42,30,30)
for o in bpy.data.objects:
    if o.name.startswith('logo_'): o.hide_render=True
s=bpy.context.scene;cam=s.camera
def shot(name,t,az):
    pose(t);bpy.context.view_layer.update()
    D=3.5;cam.location=(D*math.sin(math.radians(az)),-D*math.cos(math.radians(az)),0.9)
    cam.rotation_euler=(Vector((0,0,0.85))-Vector(cam.location)).to_track_quat('-Z','Y').to_euler();cam.data.lens=40
    s.render.resolution_x,s.render.resolution_y=480,832;s.cycles.samples=20
    s.render.filepath=f'{out}/st_{who}_{name}.png';bpy.ops.render.render(write_still=True)
if 'stills' in sys.argv:
    shot('b',0.5,35);shot('c',0.5,-60)
if '--video' in sys.argv:
    import os;os.makedirs(out+'/frames',exist_ok=True)
    az=float(sys.argv[sys.argv.index('--az')+1]);N=int(sys.argv[sys.argv.index('--n')+1])
    D=3.5;cam.location=(D*math.sin(math.radians(az)),-D*math.cos(math.radians(az)),0.9)
    cam.rotation_euler=(Vector((0,0,0.85))-Vector(cam.location)).to_track_quat('-Z','Y').to_euler();cam.data.lens=40
    s.render.resolution_x,s.render.resolution_y=480,832;s.cycles.samples=16
    for f in range(N):
        pose(f/N);bpy.context.view_layer.update()
        s.render.filepath=f"{out}/frames/{who}_st_{az:.0f}_{f:03d}.png";bpy.ops.render.render(write_still=True)
