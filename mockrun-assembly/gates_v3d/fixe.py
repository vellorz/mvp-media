import bpy, sys
r=bpy.data.objects['S06_monk']; n=0
for fc in r.animation_data.action.fcurves:
    if fc.data_path=='location' and fc.array_index==0:
        for k in fc.keyframe_points:
            if k.co[0]>=526: k.co[1]+=0.05; k.handle_left[1]+=0.05; k.handle_right[1]+=0.05; n+=1
print('ROOTX', n); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
