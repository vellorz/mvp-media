import bpy,sys
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[-1]); s=bpy.context.scene
if not any(o.name.startswith(('ceil','beams')) for o in s.objects): print('SEAL',sys.argv[-1][-14:],'no ceiling'); sys.exit()
for f in (s.frame_start,(s.frame_start+s.frame_end)//2,s.frame_end-1):
    s.frame_set(f); d=bpy.context.evaluated_depsgraph_get(); c=s.camera; tr,br,bl,tl=[c.matrix_world@v for v in c.data.view_frame(scene=s)]; o0=c.matrix_world.translation; bad=0; cz=max((o.matrix_world@Vector(v)).z for o in s.objects if o.name.startswith('ceil') for v in o.bound_box)
    for j in range(150):
        for i in range(90):
            p=tl.lerp(tr,i/89).lerp(bl.lerp(br,i/89),j/149); v=(p-o0).normalized(); h,l,_,_,o,_=s.ray_cast(d,o0,v); 
            if not h or l.y>6.5 or o.name[0].isdigit():
                # height where this ray crosses the wall line: over 2.6 m means above any window
                t=(l-o0).length if h else 99; q=o0+v*3.6
                if q.z>cz-.30: bad+=1
    print('SEAL',sys.argv[-1][-14:],f,bad)
