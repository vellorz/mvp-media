"""flatz.py IN OUT NAME,..: drops the up/down keys of _whole for people whose feet jumped 8-12 cm onto the curb in one frame; they stay on the street at their first height"""
import bpy, sys, os
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0])
for n in a[2].split(','):
    o = bpy.data.objects[n + '_whole']; fc = o.animation_data.action.fcurves.find('location', index=2); z = fc.evaluate(1600)
    for k in fc.keyframe_points: k.co.y = k.handle_left.y = k.handle_right.y = z
    d = o.animation_data.action.fcurves.find('delta_location', index=2)
    if d: o.animation_data.action.fcurves.remove(d)
    o.delta_location.z = 0
    print('FLAT', n, round(z, 3))
bpy.ops.wm.save_as_mainfile(filepath=a[1]); os._exit(0)
