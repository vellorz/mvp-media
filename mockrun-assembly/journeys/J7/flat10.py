"""flat10.py: S22_crowd_10 stays on the street (the step up put its foot on the side of the curb): keeps 40 % of the lift as nothing, the hop itself is dropped"""
import bpy, sys, os
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); o = bpy.data.objects['S22_crowd_10_whole']
fc = o.animation_data.action.fcurves.find('location', index=2); print('BEFORE', [(round(k.co.x), round(k.co.y, 3)) for k in fc.keyframe_points][:40])
z0 = fc.evaluate(1600)
for k in fc.keyframe_points: k.co.y = z0; k.handle_left.y = z0; k.handle_right.y = z0
bpy.ops.wm.save_as_mainfile(filepath=a[1]); os._exit(0)
