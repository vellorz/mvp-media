# post_J5b.py: run after legfix.sh. Spreads the bakers so heads do not overlap at the stop beat, lifts baker 2's soles onto the floor.
import bpy, math
O = bpy.data.objects; sc = bpy.context.scene; cam = O['cam_S19']
def fc(o, p, i=0): return next(c for c in o.animation_data.action.fcurves if c.data_path == p and c.array_index == i)
def shift(c, d, f0=-1e9):
    for k in c.keyframe_points:
        if k.co.x >= f0: k.co.y += d; k.handle_left.y += d; k.handle_right.y += d
    c.update()
for n, dx in (('S19_baker1', -0.04), ('S20_baker1', -0.13), ('S20_baker2', -0.12), ('S20_baker3', -0.17)):
    shift(fc(O[n], 'location', 0), dx); W = [o for o in O if o.name.startswith(n) and o.parent is None and o.name != n]; [setattr(o.delta_location, 'x', o.delta_location.x + dx) for o in W]; print('LOOSE', n, len(W))   # walk legs are baked in world space
c = fc(O['S20_baker2_whole'], 'location', 2)   # he stands from f1492: one height, soles on the boards
import os
Z = float(os.environ.get('Z2', '-0.0075'))
for k in c.keyframe_points:
    if k.co.x >= 1492: k.co.y = k.handle_left.y = k.handle_right.y = Z
c.update()
rz = fc(cam, 'rotation_euler', 2)
for k in rz.keyframe_points:   # end pan a little further so the shop man sits right and all four heads fit
    if k.co.x >= 1455: u = min(1, (k.co.x - 1455) / 25.0); k.co.y += math.radians(2.0) * u * u * (3 - 2 * u)
rz.update()
# the hand goes to the key and stays on it while it turns: target = where the key's bow is on screen, at arm's reach (line of sight)
from mathutils import Vector
sc.frame_set(1441); C = cam.matrix_world.translation.copy(); B = O['S20_key_bow'].matrix_world.translation.copy(); print('BOW', B[:])
def sm(a, b, f): u = max(0.0, min(1.0, (f - a) / float(b - a))); return u * u * (3 - 2 * u)
N = {n: O['S20_shopman_' + n] for n in ('h31', 'b31', 'b3b1')}; W = {'h31': 1.0, 'b3b1': .62, 'b31': .28}; new = []
for f in range(1424, 1453):
    sc.frame_set(f); w = sm(1427, 1435, f) * (1 - sm(1444, 1451, f)); lean = O['S20_shopman_lean'].matrix_world; h = N['h31'].matrix_world.translation
    T = C.lerp(B, (h.y - C.y) / (B.y - C.y)); t = sm(1438, 1442, f)   # wrist follows the quarter turn
    T += Vector((-0.012 - 0.010 * t, 0, 0.012 - 0.022 * t)); d = lean.inverted().to_3x3() @ ((T - h) * w)
    for n, o in N.items(): new.append((o, f, o.location + d * W[n]))
    if f in (1430, 1437, 1442): sh = O['S20_shopman_ap1'].matrix_world.translation; print('REACH', f, round((h.lerp(T, w) - sh).length, 3))
for o, f, v in new:
    o.location = v; o.keyframe_insert('location', frame=f)
# S19 starts wide so the baker wheeling the oven in is whole on screen, then pushes in slowly
lc = cam.data.animation_data.action.fcurves.find('lens')
for f in range(1357, 1399): u = (f - 1357) / 41.0; lc.keyframe_points.insert(f, 15.0 + 1.2 * u * u * (3 - 2 * u)).interpolation = 'LINEAR'
lc.update()
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('POST_J5b OK')
