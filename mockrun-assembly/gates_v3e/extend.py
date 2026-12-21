import bpy, sys
from mathutils import Vector
O=bpy.data.objects; sc=bpy.context.scene
FR={'1':[479,480,524,525,553,554],'-1':[479,480]}; K=float(sys.argv[-2])
for sd,frs in FR.items():
  ap=O['S06_monk_ap%s'%sd]; ctl=[O['S06_monk_%s%s'%(b,sd)] for b in ('h3','b3','b3b')]
  new={}
  for f in frs:
    sc.frame_set(f); S=ap.matrix_world.translation.copy()
    for o in ctl:
      W=S+(o.matrix_world.translation-S)*K
      new[(o.name,f)]=o.parent.matrix_world.inverted()@W - (o.matrix_parent_inverse.to_translation()*0)
  for (n,f),v in new.items():
    o=O[n]
    # local location = inverse(parent_world @ parent_inverse) applied; use matrix_parent_inverse
    sc.frame_set(f); W=O[n].parent.matrix_world @ O[n].matrix_parent_inverse
    loc=W.inverted()@(O[n].parent.matrix_world@v)
    for fc in o.animation_data.action.fcurves:
      if fc.data_path=='location':
        k=fc.keyframe_points.insert(f, loc[fc.array_index]); k.interpolation='LINEAR'
  print('EXTEND',sd,frs)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
