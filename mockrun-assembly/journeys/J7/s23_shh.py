"""s23_shh.py: 'shh' that reads: the fist drops under the mouth and one upright finger crosses the lips, the smile shows on both sides.
  bpyrun.py -- X.blend s23_shh.py OUT.blend"""
import bpy, sys, os
a = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; h = O['S23_baker_h31']; F0, F1 = 1784, 1798
DX, DZ, LEN, R = (float(os.environ.get(k, d)) for k, d in (('DX', 0), ('DZ', -.05), ('LEN', .056), ('RAD', .0078)))
for f, k in ((1780, 0), (F0, .6), (1787, 1), (F1, 1)): h.delta_location = (DX * k, 0, DZ * k); h.keyframe_insert('delta_location', frame=f)
cu = bpy.data.curves.new('S23_finger', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = R; cu.bevel_resolution = 4; cu.use_fill_caps = True
s = cu.splines.new('POLY'); s.points.add(6)
for i, p in enumerate(s.points): u = i / 6; p.co = (.004 * u * u, -.004, .008 + LEN * u, 1); p.radius = 1 - .25 * max(0, u - .7) / .3
arm = O['S23_baker_n31']; o = bpy.data.objects.new('S23_baker_finger31', cu); [c.objects.link(o) for c in arm.users_collection]; cu.materials.append(arm.data.materials[0]); o.parent = h
for c in arm.users_collection:      # a new object joins a light-link collection as INCLUDE, and then that lamp lights nothing else: copy the arm's own state
    L = {x.name: c.collection_objects[i].light_linking for i, x in enumerate(c.objects)}; L[o.name].link_state = L[arm.name].link_state
for k in list(arm.keys()):
    if k.startswith('lc_') or k.startswith('loc_'): o[k] = arm[k]
for f, v in ((1697, True), (F0, False), (F1, False)): o.hide_render = v; o.keyframe_insert('hide_render', frame=f)
for p in o.animation_data.action.fcurves[0].keyframe_points: p.interpolation = 'CONSTANT'
o.visible_shadow = False
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('SHH_OK')
