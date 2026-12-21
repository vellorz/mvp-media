# post_J5.py: run on the finished chain blend. Closes the vault in front of the camera (floor edge and wall end were in view) and pans the
# last beat of S20 to the doorway so the third baker and the stop hand are on screen.   bpyrun.py -- out.blend post_J5.py
import bpy, math
from mathutils import Euler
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
F0, F1, YAW = 1484, 1496, math.radians(25)
fcs = cam.animation_data.action.fcurves; rz = next(fc for fc in fcs if fc.data_path == 'rotation_euler' and fc.array_index == 2)
base = {f: rz.evaluate(f) for f in range(F0, 1510)}
for f in range(F0, 1510):
    u = min(1.0, (f - F0) / float(F1 - F0)); u = u * u * (3 - 2 * u)
    k = rz.keyframe_points.insert(f, base[f] + u * (YAW - base[f])); k.interpolation = 'LINEAR'
rz.update()
def zc(o): return next(fc for fc in o.animation_data.action.fcurves if fc.data_path == 'location' and fc.array_index == 2)
# baker 2 stands still from f1495: the ground pass left a 6 cm dip at f1499-1506; walkers' planted feet sat 1 cm into the floor
w2 = zc(O['S20_baker2_whole']); base2 = w2.evaluate(1496) + 0.016
for k in list(w2.keyframe_points):
    if k.co.x >= 1496: k.co.y = k.handle_left.y = k.handle_right.y = base2
w2.update()
for o in O:
    if '_wleg' in o.name and not o.name.endswith('_SHW'): o.delta_location.z += 0.006
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('POST_J5 OK', round(math.degrees(base[1504]), 1))
