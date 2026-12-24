import bpy,time,sys
from bl_ext.user_default.mpfb.services.humanservice import HumanService
t=time.time()
h=HumanService.create_human(scale=0.1)
print("HUMAN",h.name,len(h.data.vertices),round(time.time()-t,1))
try:
    HumanService.add_builtin_rig(h,"default_no_toes",import_weights=True)
    print("RIG ok")
except Exception as e: print("RIG fail",e)
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=64;s.cycles.device='CPU';s.render.resolution_x=540;s.render.resolution_y=960
bpy.ops.object.light_add(type='AREA',location=(2,-3,3));bpy.context.object.data.energy=500
bpy.ops.object.camera_add(location=(0,-5,0.9),rotation=(1.5708,0,0));s.camera=bpy.context.object
s.render.filepath='/tmp/smoke.png';t=time.time();bpy.ops.render.render(write_still=True);print("RENDER s",round(time.time()-t,1))
