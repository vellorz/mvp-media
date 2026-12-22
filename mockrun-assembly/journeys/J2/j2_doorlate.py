"""j2_doorlate.py: the door opened during the second and third knock (A, Dec 22 00:48Z). Door and shop man's entrance move D frames later together;
his keys f(A)..f(B) shift by D, then B..C is squeezed so everything from f(C) on is untouched. In place, run last."""
import bpy
A, B, C, D = 530, 562, 576, 6
t = lambda x: x if x < A or x >= C else x + D if x <= B else (B + D) + (x - B) * (C - B - D) / (C - B)
n = 0; acts = set()
for o in bpy.data.objects:
    if not (o.name.startswith('S06_shopman') or o.name.startswith('shop_doorR_hinge')): continue
    for idb in (o, o.data, getattr(o.data, 'shape_keys', None)):
        ad = getattr(idb, 'animation_data', None)
        if ad and ad.action: acts.add(ad.action)
for a in acts:
    for fc in a.fcurves:
        for k in fc.keyframe_points:
            x = k.co.x; y = t(x)
            if y == x: continue
            k.co.x = y; k.handle_left.x += y - x; k.handle_right.x += y - x; n += 1
        fc.update()
h = bpy.data.objects['shop_doorR_hinge']; ks = [round(k.co.x, 2) for fc in h.animation_data.action.fcurves if fc.data_path == 'rotation_euler' and fc.array_index == 2 for k in fc.keyframe_points]
print('DOORLATE keys', n, 'actions', len(acts), 'door keys', ks); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
