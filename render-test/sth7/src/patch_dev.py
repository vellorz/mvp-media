# r40b: rebuild the join devices on the built blend (no full scene rebuild) + S16 1732 key onto witness A
import bpy
from mathutils import Vector
old=[o for o in bpy.data.objects if o.get('device') or (o.name[:1]=='J' and o.name[1:2].isdigit())]
print('DEL',len(old)); bpy.data.batch_remove(old)
for n,loc in (('cam_S16',(600-1.6,-2.0,1.8)),('tgt_S16',(600-0.1,0.6,1.4))):
    o=bpy.data.objects[n]; o.location=loc; o.keyframe_insert('location',frame=1732)
for n,loc in (('S16_bar0',(602.4,1.8,0)),('S16_bar1',(597.2,-0.6,0))):
    for k in (n,n+'_SHW'):
        o=bpy.data.objects[k]
        if o.animation_data and o.animation_data.action:
            for fc in [f for f in o.animation_data.action.fcurves if f.data_path=='location']: o.animation_data.action.fcurves.remove(fc)
        o.location=loc
exec(open('/root/cc/src/rb/rebuild_b.py').read())
print('DEVICES',len(DEVLOG)); bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath='/root/cc/r40/sth7.blend',compress=True)
