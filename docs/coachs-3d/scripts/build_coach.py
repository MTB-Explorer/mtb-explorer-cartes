# Usage: blender -b --python build_coach.py -- male|female <out_dir>
import bpy,sys,os,math,time
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from mathutils import Vector,Matrix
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
cl=[("clothes/elvs_crude_t-shirt_male/elvs_crude_t-shirt_male.mhclo","Clothes"),("clothes/toigo_wool_pants/toigo_wool_pants.mhclo","Clothes"),("clothes/shoes06/shoes06.mhclo","Clothes")] if M else \
    [("clothes/joepal_crude_t-shirt_female/joepal_crude_t-shirt_female.mhclo","Clothes"),("clothes/toigo_wool_pants/toigo_wool_pants.mhclo","Clothes"),("clothes/shoes06/shoes06.mhclo","Clothes")]
parts=[("hair/short02/short02.mhclo","Hair") if M else ("hair/ponytail01/ponytail01.mhclo","Hair"),
 ("eyelashes/eyelashes01/eyelashes01.mhclo","Eyelashes"),("eyes/high-poly/high-poly.mhclo","Eyes"),("teeth/teeth_base/teeth_base.mhclo","Teeth")]
objs=[]
for p,t in parts+cl:
    try: objs.append((p,asset(p,t,"PROCEDURAL_EYES" if t=="Eyes" else "MAKESKIN")))
    except Exception as e: print("ASSETFAIL",p,e)
try: HumanService.set_character_skin(f"{D}/skins/young_caucasian_{'male' if M else 'female'}/young_caucasian_{'male' if M else 'female'}.mhmat",h)
except Exception as e: print("SKINFAIL",e)

import json
from mathutils import Vector,Matrix
from bl_ext.user_default.mpfb.services.faceservice import FaceService
def bsdf_nodes(obj):
    seen=set();out=[]
    def walk(nt):
        if nt.name in seen: return
        seen.add(nt.name)
        for n in nt.nodes:
            if n.type=='BSDF_PRINCIPLED': out.append((nt,n))
            elif n.type=='GROUP' and n.node_tree: walk(n.node_tree)
    for sl in obj.material_slots:
        m=sl.material
        if m and m.use_nodes: walk(m.node_tree)
    return out
def tint(obj,color,fac=1.0):
    for nt,n in bsdf_nodes(obj):
        if True:
            if True:
                bc=n.inputs['Base Color']
                src=[l for l in nt.links if l.to_socket==bc]
                mix=nt.nodes.new('ShaderNodeMix');mix.data_type='RGBA';mix.blend_type='MULTIPLY';mix.inputs[0].default_value=fac
                mix.inputs[7].default_value=color
                if src:
                    nt.links.new(src[0].from_socket,mix.inputs[6]);nt.links.remove(src[0])
                else:
                    mix.inputs[6].default_value=bc.default_value
                nt.links.new(mix.outputs[2],bc)
def stubble(obj):
    for nt,n in bsdf_nodes(obj):
        if True:
            if True:
                bc=n.inputs['Base Color'];src=[l for l in nt.links if l.to_socket==bc]
                if not src: continue
                tc=nt.nodes.new('ShaderNodeTexCoord');sep=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sep.inputs[0])
                # zone barbe : z 1.50..1.625, |x|<0.075 (mâchoire/menton/joues), y avant, exclut zone bouche par masque
                def rng(inp,lo,hi,sm=0.012):
                    a=nt.nodes.new('ShaderNodeMath');a.operation='SUBTRACT';a.inputs[1].default_value=lo;nt.links.new(inp,a.inputs[0])
                    b=nt.nodes.new('ShaderNodeMath');b.operation='SUBTRACT';b.inputs[0].default_value=hi;nt.links.new(inp,b.inputs[1])
                    a2=nt.nodes.new('ShaderNodeMath');a2.operation='DIVIDE';a2.inputs[1].default_value=sm;nt.links.new(a.outputs[0],a2.inputs[0]);a2.use_clamp=True
                    b2=nt.nodes.new('ShaderNodeMath');b2.operation='DIVIDE';b2.inputs[1].default_value=sm;nt.links.new(b.outputs[0],b2.inputs[0]);b2.use_clamp=True
                    mm=nt.nodes.new('ShaderNodeMath');mm.operation='MULTIPLY';nt.links.new(a2.outputs[0],mm.inputs[0]);nt.links.new(b2.outputs[0],mm.inputs[1]);return mm.outputs[0]
                zz=rng(sep.outputs[2],1.558,1.640,0.01)
                ab=nt.nodes.new('ShaderNodeMath');ab.operation='ABSOLUTE';nt.links.new(sep.outputs[0],ab.inputs[0])
                xx=rng(ab.outputs[0],-0.01,0.072,0.02)
                yy=rng(sep.outputs[1],-1,0.0,0.02) # vers l'avant (y<0)
                m1=nt.nodes.new('ShaderNodeMath');m1.operation='MULTIPLY';nt.links.new(zz,m1.inputs[0]);nt.links.new(xx,m1.inputs[1])
                m2=nt.nodes.new('ShaderNodeMath');m2.operation='MULTIPLY';nt.links.new(m1.outputs[0],m2.inputs[0]);nt.links.new(yy,m2.inputs[1])
                # trou bouche : enlève z 1.585..1.602 et |x|<0.03
                mz=rng(sep.outputs[2],1.598,1.618,0.004);mx=rng(ab.outputs[0],-0.01,0.034,0.006)
                mouth=nt.nodes.new('ShaderNodeMath');mouth.operation='MULTIPLY';nt.links.new(mz,mouth.inputs[0]);nt.links.new(mx,mouth.inputs[1])
                nm=nt.nodes.new('ShaderNodeMath');nm.operation='SUBTRACT';nm.inputs[0].default_value=1.0;nt.links.new(mouth.outputs[0],nm.inputs[1])
                m3=nt.nodes.new('ShaderNodeMath');m3.operation='MULTIPLY';nt.links.new(m2.outputs[0],m3.inputs[0]);nt.links.new(nm.outputs[0],m3.inputs[1])
                no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=900;no.inputs['Detail'].default_value=2;nt.links.new(tc.outputs['Object'],no.inputs[0])
                cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=0.38;cr.color_ramp.elements[1].position=0.55;nt.links.new(no.outputs[0],cr.inputs[0])
                m4=nt.nodes.new('ShaderNodeMath');m4.operation='MULTIPLY';nt.links.new(m3.outputs[0],m4.inputs[0]);nt.links.new(cr.outputs[0],m4.inputs[1]);m4.inputs[1].default_value=1
                m5=nt.nodes.new('ShaderNodeMath');m5.operation='MULTIPLY';m5.inputs[1].default_value=0.8;nt.links.new(m4.outputs[0],m5.inputs[0])
                mix=nt.nodes.new('ShaderNodeMix');mix.data_type='RGBA';mix.inputs[7].default_value=(0.035,0.022,0.015,1)
                nt.links.new(m5.outputs[0],mix.inputs[0]);nt.links.new(src[0].from_socket,mix.inputs[6]);nt.links.remove(src[0]);nt.links.new(mix.outputs[2],bc)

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
                    n.inputs['Base Color'].default_value=c;n.inputs['Roughness'].default_value=0.92;n.inputs['Specular IOR Level'].default_value=0.15


def photo_face():
    import json,bmesh
    info=json.load(open(f'/tmp/work/face_{who}.json'));W,H=info['W'],info['H'];E=info['E'];d=info['d'];Mp=info['M']
    arm0=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
    eL=arm0.matrix_world@arm0.data.bones['eye.L'].head_local;eR=arm0.matrix_world@arm0.data.bones['eye.R'].head_local
    ex=(eL.x+eR.x)/2;ez=(eL.z+eR.z)/2;dw=abs(eL.x-eR.x)
    # bouche : centre des polygones du matériau lèvres
    mi=[i for i,sl in enumerate(h.material_slots) if sl.material and 'lips' in sl.material.name]
    dg0=bpy.context.evaluated_depsgraph_get();ev=h.evaluated_get(dg0);mesh=h.data;pts=[]
    mz=ez-0.062
    print("LANDMARKS",ex,ez,dw,mz)
    kx=dw/d;kz=(ez-mz)/(Mp[1]-E[1])
    PV=[v.co.copy() for v in mesh.vertices]
    sk=mesh.shape_keys
    if sk:
        basis=sk.reference_key
        for kb in sk.key_blocks:
            if kb==basis or kb.mute or abs(kb.value)<1e-6 or kb.relative_key!=basis: continue
            for i in range(len(PV)): PV[i]+=(kb.data[i].co-basis.data[i].co)*kb.value
    print("TOPZ",max(v.z for v in PV))
    uv=mesh.uv_layers.new(name="face")
    for poly in mesh.polygons:
        for li in poly.loop_indices:
            co=h.matrix_world@PV[mesh.loops[li].vertex_index]
            px=E[0]+(co.x-ex)/kx;py=E[1]-(co.z-ez)/kz
            uv.data[li].uv=(px/W,1-py/H)
    img=bpy.data.images.load(f'/tmp/work/face_{who}.png');img.alpha_mode='STRAIGHT'
    for nt,n in bsdf_nodes(h):
        bc=n.inputs['Base Color'];src=[l for l in nt.links if l.to_socket==bc]
        if not src: continue
        um=nt.nodes.new('ShaderNodeUVMap');um.uv_map='face'
        tx=nt.nodes.new('ShaderNodeTexImage');tx.image=img;tx.extension='CLIP';nt.links.new(um.outputs[0],tx.inputs[0])
        geo=nt.nodes.new('ShaderNodeNewGeometry');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(geo.outputs['Normal'],sp.inputs[0])
        fr=nt.nodes.new('ShaderNodeMath');fr.operation='MULTIPLY';fr.use_clamp=True;fr.inputs[1].default_value=-2.5;nt.links.new(sp.outputs[1],fr.inputs[0])
        fa=nt.nodes.new('ShaderNodeMath');fa.operation='MULTIPLY';nt.links.new(tx.outputs[1],fa.inputs[0]);nt.links.new(fr.outputs[0],fa.inputs[1])
        mix=nt.nodes.new('ShaderNodeMix');mix.data_type='RGBA'
        nt.links.new(fa.outputs[0],mix.inputs[0]);nt.links.new(src[0].from_socket,mix.inputs[6]);nt.links.new(tx.outputs[0],mix.inputs[7]);nt.links.remove(src[0]);nt.links.new(mix.outputs[2],bc)

# yeux marron (iris)
for p,o in objs:
    if p.startswith("eyes"):
        for sl in o.material_slots:
            for n in sl.material.node_tree.nodes:
                if n.type=='GROUP':
                    for k,v in (('IrisMajorColor',(0.10,0.045,0.015,1)),('IrisMinorColor',(0.20,0.10,0.04,1)),('IrisSection4Color',(0.05,0.025,0.01,1))):
                        if k in n.inputs: n.inputs[k].default_value=v
# teint, cheveux
for p,o in objs:
    if p.startswith("hair"): tint(o,(0.20,0.11,0.06,1) if M else (0.50,0.40,0.28,1),1.0)
    if p.startswith("eyebrows"): tint(o,(0.25,0.15,0.08,1),1.0)
tint(h,(1.0,0.86,0.76,1),1.0)

# sourire
photo_face()
try:
    pass #FaceService.set_expression(h,{"mouthSmileLeft":0.75,"mouthSmileRight":0.75,"cheekSquintLeft":0.4,"cheekSquintRight":0.4,"eyeSquintLeft":0.2,"eyeSquintRight":0.2,"browInnerUp":0.1})
except Exception as e: print("EXPRFAIL",e)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
print("BONES",[b.name for b in arm.data.bones if any(k in b.name for k in('wrist','spine','lowerarm'))])
dg=bpy.context.evaluated_depsgraph_get()
shirt=[o for p,o in objs if 't-shirt' in p][0];pants=[o for p,o in objs if 'pants' in p][0]
def decal(target,x,z,w,name,bone):
    mi=target.matrix_world.inverted();hit=target.ray_cast(mi@Vector((x,-1,z)),(mi.to_3x3()@Vector((0,1,0))).normalized())
    ok,loc,nor,_=hit
    loc=target.matrix_world@loc;nor=(target.matrix_world.to_3x3()@nor).normalized()
    print("HIT",name,tuple(round(v,3) for v in loc))
    if not ok: print("DECALFAIL",name);return
    img=bpy.data.images.load('/tmp/work/logo.png');ar=img.size[1]/img.size[0]
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc+nor*0.0015);d=bpy.context.object;d.name=name
    d.scale=(w,w*ar,1);d.rotation_euler=(1.5708,0,0)
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=img
    nt.links.new(t.outputs[0],b.inputs['Base Color']);nt.links.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=0.6
    m.blend_method='BLEND' if hasattr(m,'blend_method') else None
    d.data.materials.append(m)
    # TODO animation : parenter le décalque à l'os du torse (voir NOTES)
decal(shirt,0.075,1.36 if M else 1.14,0.085,"logo_torse","spine03" if "spine03" in arm.data.bones else "spine02")
decal(pants,0.10,0.80,0.075,"logo_cuisse","upperleg01.L" if "upperleg01.L" in arm.data.bones else "upperleg.L")
if M:
    wb=arm.data.bones.get("wrist.L");hd=arm.matrix_world@wb.head_local;tl=arm.matrix_world@wb.tail_local
    ctr=hd+(tl-hd)*0.0;dirv=(tl-hd).normalized()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.026,depth=0.012,location=ctr+Vector((0,0,0.0)));case=bpy.context.object;case.name="montre"
    q=dirv.to_track_quat('Z','Y');case.rotation_euler=q.to_euler()
    bpy.ops.mesh.primitive_torus_add(major_radius=0.027,minor_radius=0.006,location=ctr);strap=bpy.context.object;strap.rotation_euler=q.to_euler();strap.scale=(1,1,1.4)
    mm=bpy.data.materials.new("montre");mm.use_nodes=True;mm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.01,0.01,0.012,1);mm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.35
    for o in (case,strap): o.data.materials.append(mm);o.parent=arm;o.parent_type='BONE';o.parent_bone="wrist.L";o.matrix_parent_inverse=(arm.matrix_world@arm.pose.bones["wrist.L"].matrix@Matrix.Translation((0,arm.data.bones["wrist.L"].length,0))).inverted()

s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=64;s.cycles.use_denoising=True;s.view_settings.exposure=-0.4;s.cycles.device='CPU'
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0.78,0.78,0.8,1);w.node_tree.nodes['Background'].inputs[1].default_value=0.45
def light(loc,e,size=3):
    bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=e;l.data.size=size
    d=Vector((0,0,1.0))-Vector(loc);l.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
light((2.2,-3,2.4),900,2.5);light((-3,-2,1.5),300,3);light((0,3,2.5),350)
bpy.ops.mesh.primitive_plane_add(size=20,location=(0,0,0));bpy.context.object.data.materials.append(bpy.data.materials.new('f'));bpy.context.object.active_material.diffuse_color=(0.7,0.7,0.72,1)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam
def shot(name,loc,tgt,lens,res):
    cam.location=loc;cam.data.lens=lens
    cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res;s.render.filepath=f"{out}/{who}_{name}.png";t=time.time();bpy.ops.render.render(write_still=True);print("SHOT",name,round(time.time()-t))
shot("face",(0,-3.4,0.9),(0,0,0.88),50,(720,1280));shot("profil",(3.4,0,0.9),(0,0,0.88),50,(720,1280));shot("visage",(0.0,-1.4,1.6 if M else 1.52),(0,0,1.6 if M else 1.52),85,(900,900))
bpy.ops.wm.save_as_mainfile(filepath=f"{out}/coach_{who}.blend")
