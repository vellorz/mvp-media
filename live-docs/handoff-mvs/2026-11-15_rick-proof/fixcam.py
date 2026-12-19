import bpy
c=bpy.data.objects['camD']; RX=-120
for fc in c.animation_data.action.fcurves:
  if fc.data_path=='location':
    for k in fc.keyframe_points:
      if k.co[0]>=299: k.co[1]=(RX+0.08,1.3,3.5)[fc.array_index]; k.handle_left[1]=k.co[1]; k.handle_right[1]=k.co[1]
    fc.update()
bpy.ops.wm.save_mainfile(); print('CAM_OK',[ (k.co[0],k.co[1]) for fc in c.animation_data.action.fcurves if fc.data_path=='location' for k in fc.keyframe_points])
