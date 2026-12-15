# Usage: blender -b --python build_coach.py -- male|female <out_dir>
import bpy,sys,os,math,time
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from mathutils import Vector
for o in list(bpy.data.objects):
    if o.name in ('Cube','Light','Camera'): bpy.data.objects.remove(o)
who,out=sys.argv[sys.argv.index('--')+1:][:2];os.makedirs(out,exist_ok=True)
D=os.path.expanduser('~/.config/blender/4.5/extensions/user_default/mpfb/data')
M=who=='male'
macro={"gender":1.0 if M else 0.0,"age":0.5,"muscle":0.62 if M else 0.5,"weight":0.5,"proportions":0.6,"height":0.55 if M else 0.45,"cupsize":0.5,"firmness":0.5,"race":{"asian":0.05,"caucasian":0.9,"african":0.05}}
h=HumanService.create_human(scale=0.1,macro_detail_dict=macro)
HumanService.add_builtin_rig(h,"default_no_toes",import_weights=True)
def asset(p,t,mat="MAKESKIN"):
    f=f"{D}/{p}"
    return HumanService.add_mhclo_asset(f,h,asset_type=t,material_type=mat)
cl=[("clothes/elvs_crude_t-shirt_male/elvs_crude_t-shirt_male.mhclo","Clothes"),("clothes/cortu_cargo_pants/cortu_cargo_pants.mhclo","Clothes"),("clothes/shoes06/shoes06.mhclo","Clothes")] if M else \
    [("clothes/joepal_crude_t-shirt_female/joepal_crude_t-shirt_female.mhclo","Clothes"),("clothes/toigo_wool_pants/toigo_wool_pants.mhclo","Clothes"),("clothes/shoes06/shoes06.mhclo","Clothes")]
parts=[("hair/short02/short02.mhclo","Hair") if M else ("hair/ponytail01/ponytail01.mhclo","Hair"),
 ("eyebrows/eyebrow001/eyebrow001.mhclo","Eyebrows"),("eyelashes/eyelashes01/eyelashes01.mhclo","Eyelashes"),("eyes/high-poly/high-poly.mhclo","Eyes"),("teeth/teeth_base/teeth_base.mhclo","Teeth")]
objs=[]
for p,t in parts+cl:
    try: objs.append((p,asset(p,t,"PROCEDURAL_EYES" if t=="Eyes" else "MAKESKIN")))
    except Exception as e: print("ASSETFAIL",p,e)
try: HumanService.set_character_skin(f"{D}/skins/young_caucasian_{'male' if M else 'female'}/young_caucasian_{'male' if M else 'female'}.mhmat",h)
except Exception as e: print("SKINFAIL",e)
# noir sur les vêtements
for p,o in objs:
    if p.startswith("clothes/shoes"): c=(0.03,0.03,0.035,1)
    elif p.startswith("clothes"): c=(0.015,0.015,0.018,1)
    else: continue
    for s in o.material_slots:
        m=s.material
        if m and m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED':
                    for l in list(m.node_tree.links):
                        if l.to_node==n and l.to_socket.name=='Base Color': m.node_tree.links.remove(l)
                    n.inputs['Base Color'].default_value=c
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=True;s.cycles.device='CPU'
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0.78,0.78,0.8,1);w.node_tree.nodes['Background'].inputs[1].default_value=0.8
def light(loc,e,size=3):
    bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=e;l.data.size=size
    d=Vector((0,0,1.0))-Vector(loc);l.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
light((2.5,-3,2.5),700);light((-3,-2,1.5),250);light((0,3,2.5),300)
bpy.ops.mesh.primitive_plane_add(size=20,location=(0,0,0));bpy.context.object.data.materials.append(bpy.data.materials.new('f'));bpy.context.object.active_material.diffuse_color=(0.7,0.7,0.72,1)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam
def shot(name,loc,tgt,lens,res):
    cam.location=loc;cam.data.lens=lens
    cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res;s.render.filepath=f"{out}/{who}_{name}.png";t=time.time();bpy.ops.render.render(write_still=True);print("SHOT",name,round(time.time()-t))
shot("face",(0,-3.4,0.9),(0,0,0.88),50,(540,960));shot("profil",(3.4,0,0.9),(0,0,0.88),50,(540,960));shot("visage",(0.0,-1.4,1.6),(0,0,1.6),85,(640,640))
bpy.ops.wm.save_as_mainfile(filepath=f"{out}/coach_{who}.blend")
