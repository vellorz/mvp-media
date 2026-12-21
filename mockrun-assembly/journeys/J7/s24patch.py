# same edits as j7_build.py, applied to an already split S24 build blend (saves the 3 min rebuild)
import bpy,sys
from mathutils import Vector
c=bpy.data.objects['cam_S24']; t=Vector((199.18,2.75,0.98)); c.rotation_mode='XYZ'
c.rotation_euler=(t-c.matrix_world.translation).to_track_quat('-Z','Y').to_euler()
for o in bpy.data.objects:
    if o.type=='LIGHT' and o.name.startswith('S2_oven_fire'): o.data.energy*=0.4; print('L',o.name,o.data.energy)
    if o.type=='LIGHT': print('LIGHT',o.name,round(o.data.energy,2),[round(x,2) for x in o.matrix_world.translation],o.hide_render)
    if o.name.startswith('S2_oven_shimmer'): o.hide_render=o.hide_viewport=True
bpy.ops.wm.save_mainfile()
