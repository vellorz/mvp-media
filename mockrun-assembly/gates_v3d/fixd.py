import bpy, sys
O=bpy.data.objects; sc=bpy.context.scene
# far-leg twins of the walk sit 1.5 cm low (legjoin WALKFEET .026-.029 HW): lift them onto the surface
for n in ('S06_monk_wleg+1F','S06_monk_wleg-1F'):
    if n in O: O[n].location.z += 0.015; print('LIFT', n)
# S05 recipe hold: arm 1 over 1.25 HW on 2 frames -> lower the raised hold keys 4 cm
h=O['S05_monk_h31']; n=0
for fc in h.animation_data.action.fcurves:
    if fc.data_path=='location' and fc.array_index==2:
        ks=[k for k in fc.keyframe_points]; top=max(k.co[1] for k in ks)
        for k in ks:
            if 401<=k.co[0]<=466 and k.co[1]>top-0.03: k.co[1]-=0.04; k.handle_left[1]-=0.04; k.handle_right[1]-=0.04; n+=1
print('RECIPE_KEYS', n)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
