# post_J5.py: run on the finished chain blend. Closes the vault in front of the camera (floor edge and wall end were in view) and pans the
# last beat of S20 to the doorway so the third baker and the stop hand are on screen.   bpyrun.py -- out.blend post_J5.py
import bpy, math
from mathutils import Euler, Vector
O = bpy.data.objects; sc = bpy.context.scene; cam = O['cam_S19']
def stretch(n, ylim, ynew):   # pull the front end of a slab toward the camera; object coords keep the plank / brick pattern running
    o = O[n]; iv = o.matrix_world.inverted(); c = 0
    for v in o.data.vertices:
        w = o.matrix_world @ v.co
        if w.y < ylim: w.y = ynew; v.co = iv @ w; c += 1
    print('STRETCH', n, c)
stretch('S2_VAULT_floor', 99.9, 97.0); stretch('S2_VAULT_leftwall', 100.05, 98.6)
# the (camera-invisible) front wall leaves a black strip across the floor and shades everything on the camera side: off for this shot
fw = O['S2_VAULT_frontwall']
fw.hide_render = True; fw.keyframe_insert('hide_render', frame=1399)
# walk legs drawn in the kit's ink colour (walkrig uses a bluer black: legs changed colour when the walk stopped)
for m in bpy.data.materials:
    if m.name.startswith('walkleg') and m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type == 'EMISSION': n.inputs[0].default_value = (0.028, 0.017, 0.022, 1)
fcs = cam.animation_data.action.fcurves; rx, rz = [next(fc for fc in fcs if fc.data_path == 'rotation_euler' and fc.array_index == i) for i in (0, 2)]; lz = cam.data.animation_data.action.fcurves.find('lens')
# doorway light only while the camera looks at the open door
dl = O['S2_vault_door_leak']; dl.hide_render = True; dl.keyframe_insert('hide_render', frame=1399); dl.hide_render = False; dl.keyframe_insert('hide_render', frame=1443)
for k in next(fc for fc in dl.animation_data.action.fcurves if fc.data_path == 'hide_render').keyframe_points: k.interpolation = 'CONSTANT'
for n in ('key_S20', 'keybow_S20'):   # key comes into the hand after the paper is gone, not across it
    for k in next(fc for fc in O[n].animation_data.action.fcurves if fc.data_path == 'hide_render').keyframe_points:
        if k.co.x == 1414: k.co.x = 1426
# S20 camera: whip in, close-up on the recipe going into the box, closer on the key, then one eased move to the doorway (no jump)
def sm_(a, b, f): u = max(0.0, min(1.0, (f - a) / float(b - a))); return u * u * (3 - 2 * u)
T = Vector((-0.03, 101.25, 1.07)); T2 = O['S2_ironbox_padlock'].matrix_world.translation + Vector((0.0, 0, 0.09)); new = {}
for f in range(1404, 1510):
    sc.frame_set(f); p = cam.matrix_world.translation.copy(); k2 = sm_(1429, 1434, f); e = (T.lerp(T2, k2) - p).to_track_quat('-Z', 'Y').to_euler('XYZ')
    w = sm_(1404, 1413, f); ex, ez, el = rx.evaluate(f) + w * (e.x - rx.evaluate(f)), rz.evaluate(f) + w * (e.z - rz.evaluate(f)), 31 * (1 + w * (0.60 + 1.35 * k2))
    v = sm_(1442, 1453, f); yaw = math.radians(16.5 + 2.0 * sm_(1455, 1482, f) + 6.5 * sm_(1482, 1496, f)); ll = 26 - 2 * sm_(1455, 1490, f)
    new[f] = (ex + v * (math.pi / 2 - 0.02 - ex), ez + v * (yaw - ez), el + v * (ll - el))
for f, v in new.items():
    for fc, x in zip((rx, rz, lz), v): fc.keyframe_points.insert(f, x).interpolation = 'LINEAR'
for fc in (rx, lz): fc.update()
rz.update()
def zc(o): return next(fc for fc in o.animation_data.action.fcurves if fc.data_path == 'location' and fc.array_index == 2)
# baker 2 stands still from f1495: the ground pass left a 6 cm dip at f1499-1506; walkers' planted feet sat 1 cm into the floor
w2 = zc(O['S20_baker2_whole']); base2 = w2.evaluate(1496)
for k in list(w2.keyframe_points):
    if k.co.x >= 1496: k.co.y = k.handle_left.y = k.handle_right.y = base2
w2.update()
for o in O:
    if '_wleg' in o.name and not o.name.endswith('_SHW'): o.delta_location.z += 0.006
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('POST_J5 OK', 'cam ok')
