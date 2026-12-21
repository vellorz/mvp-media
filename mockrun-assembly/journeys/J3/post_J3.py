# post_J3.py: S10 camera, keyed after the chain: medium -> egg over the bowl -> dough tins -> whisk in the cream (Rick prop beats ~30 % of frame).
# The camera stays on the monk-to-camera line, so the cards keep the yaw their hand contacts were solved for.
import bpy, math
from mathutils import Vector
O = bpy.data.objects; sc = bpy.context.scene; cam = O['cam_S10']; sc.frame_set(749); bpy.context.view_layer.update()
base = cam.matrix_world.translation.copy(); mk = O['S10_monk'].matrix_world.translation.copy(); d = (mk - base); d.z = 0; d.normalize()
bowl = O['S10_bowl'].matrix_world.translation.copy(); tray = O['S10_tray'].matrix_world.translation.copy()
def P(fwd, z, tgt, lens): return (Vector((base.x, base.y, z)) + d * fwd, Vector(tgt), lens)
def L(p, tgt, w): return (p, tgt, 20.25 * (tgt - p).length / w)   # lens that gives a picture w metres wide at the target
C1, C2 = P(0.80, 1.62, (0, 0, 0), 0)[0], P(0.95, 1.60, (0, 0, 0), 0)[0]
MED = P(0.0, 1.45, (mk.x + 0.02, mk.y, 1.19), 31)
# egg and dough: whole face and prop both inside; whisk: so close that only hand and bowl show
EGG, EGG2 = L(C1, Vector((bowl.x - 0.15, 2.75, 1.20)), 1.28), L(C2, Vector((bowl.x - 0.15, 2.75, 1.14)), 0.82)
T1 = P(1.0, 1.85, (0, 0, 0), 0)[0]; T2 = P(1.1, 1.85, (0, 0, 0), 0)[0]
TIN, TIN2 = L(T1, tray + Vector((0.0, 0, 0.035)), 0.50), L(T2, tray + Vector((0.0, 0, 0.035)), 0.45)
WHK, WHK2 = L(T1, bowl + Vector((-0.01, 0, 0.04)), 0.48), L(T2, bowl + Vector((0.0, 0, 0.04)), 0.42)
KEYS = [(749, MED), (760, MED), (768, EGG), (798, EGG2), (806, TIN), (838, TIN2), (847, WHK), (887, WHK2)]
for idb in (cam, cam.data):
    if not (idb.animation_data and idb.animation_data.action): idb.keyframe_insert('location' if idb is cam else 'lens', frame=749)
A = cam.animation_data.action; D = cam.data.animation_data.action if cam.data.animation_data else None
for act, ok in ((A, ('location', 'rotation_euler')), (D, ('lens', 'shift_x', 'shift_y'))):
    for fc in (list(act.fcurves) if act else []):
        if fc.data_path in ok:
            for k in reversed([k for k in fc.keyframe_points if 749 <= k.co.x <= 887]): fc.keyframe_points.remove(k)
cam.rotation_mode = 'XYZ'; cam.data.shift_x = cam.data.shift_y = 0
for f in range(749, 888):
    i = max(i for i, (kf, _) in enumerate(KEYS) if kf <= f); i = min(i, len(KEYS) - 2); (f0, a), (f1, b) = KEYS[i], KEYS[i + 1]
    u = (f - f0) / float(f1 - f0); u = u * u * (3 - 2 * u)
    p, t, l = a[0].lerp(b[0], u), a[1].lerp(b[1], u), a[2] + (b[2] - a[2]) * u
    cam.location = p; cam.rotation_euler = (t - p).to_track_quat('-Z', 'Y').to_euler('XYZ'); cam.data.lens = l
    for idb, path in ((cam, 'location'), (cam, 'rotation_euler'), (cam.data, 'lens'), (cam.data, 'shift_x'), (cam.data, 'shift_y')): idb.keyframe_insert(path, frame=f)
for act in (A, cam.data.animation_data.action):
    for fc in act.fcurves:
        for k in fc.keyframe_points:
            if 749 <= k.co.x <= 887: k.interpolation = 'LINEAR' if k.co.x < 887 else 'CONSTANT'
# ---------------- S11: the oven ----------------
import sys; sys.path.insert(0, '/home/user/j'); import setfix   # setfix.py lies beside this file
setfix.pans(); setfix.spots()
sc.render.use_motion_blur = False   # blur carried over the S10-S11 cut washed out f888
fi = O['S10_bowl_fill']; fi.scale = (0.85 * fi.scale[0], 0.85 * fi.scale[1], fi.scale[2])   # the batter disc was wider than the bowl at that height and came out through the wall as a yellow ring
for o in O:   # dough lining showed as a pale ring under the metal tin
    if o.name.startswith('S10_tin') and o.name.endswith('_dough'): o.scale = [0.90 * v for v in o.scale]; o.location.z += 0.0075
# cavity walls: near-black soot read as a hole at the top of the arch
emb = bpy.data.materials['S2_embers'].node_tree.nodes['Principled BSDF']; emb.inputs['Emission Strength'].default_value = 0.35; emb.inputs['Emission Color'].default_value = (1.0, 0.14, 0.005, 1)
eo = O['S2_oven_embers']; eo.scale = (0.32 * eo.scale[0], eo.scale[1], 0.45 * eo.scale[2]); bpy.context.view_layer.update()   # glowing bed stays behind the tray
bb = [eo.matrix_world @ Vector(v) for v in eo.bound_box]; eo.matrix_world.translation += Vector((-2.60 - sum(v.x for v in bb) / 8, 0, 0.945 - max(v.z for v in bb)))
tl = bpy.data.lights.new('oven_top_fill', 'POINT'); tl.energy = 1.2; tl.color = (1.0, 0.42, 0.16); tl.shadow_soft_size = 0.1; to = O.new('oven_top_fill', tl); bpy.data.collections['PROPS_S10'].objects.link(to); to.location = (-1.97, 3.0, 1.18)
for o in O:
    if o.name.startswith('S2_oven_flame'): o.hide_render = True
def em(name, rgb, s):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*rgb, 1); e.inputs[1].default_value = s
    nt.links.new(e.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs[0]); return m
O['S2_oven_cavity'].data.materials.clear(); O['S2_oven_cavity'].data.materials.append(em('oven_inside', (0.15, 0.052, 0.028), 1.0))
MO_, MY_ = em('fire_outer', (0.90, 0.13, 0.004), 0.9), em('fire_inner', (1.0, 0.50, 0.04), 0.95)
def tongue(name, r, h, lean, mat, loc, i):   # smooth drop-shaped flame with a curled tip, base sunk in the embers
    V, F, n, m = [], [], 28, 20
    for a in range(m + 1):
        t = a / m; rad = r * (math.sin(math.pi * min(1, (t * 0.92 + 0.08)) ** 0.62)) * (1 - 0.25 * t) if a < m else 0.0005
        for b in range(n):
            q = 2 * math.pi * b / n; V.append((0.55 * rad * math.cos(q), rad * math.sin(q) + lean * t * t, h * t))
    for a in range(m):
        for b in range(n): F.append((a * n + b, a * n + (b + 1) % n, (a + 1) * n + (b + 1) % n, (a + 1) * n + b))
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.materials.append(mat); [setattr(p, 'use_smooth', True) for p in me.polygons]
    o = O.new(name, me); bpy.data.collections['PROPS_S10'].objects.link(o); o.location = loc; o.visible_shadow = False
    for f in range(747, 935, 2):   # slow, small flicker: 2 to 3 s waves, height never above 1.12 x h
        w = 1 + 0.08 * math.sin(f * 0.16 + i * 1.7) + 0.04 * math.sin(f * 0.29 + i); o.scale = (1, 1.02 - 0.3 * (w - 1), w); o.keyframe_insert('scale', frame=f)
        o.rotation_euler.x = 0.06 * math.sin(f * 0.13 + i * 2.1); o.keyframe_insert('rotation_euler', index=0, frame=f)
for i, (y, r, h, l) in enumerate(((2.80, .055, .20, .03), (2.90, .070, .29, -.02), (3.00, .080, .34, .03), (3.11, .070, .27, .02), (3.21, .050, .19, -.03))):
    x = -2.56 + 0.02 * (i % 2)
    tongue('oven_fire%d' % i, r, h, l, MO_, (x, y, 0.93), i); tongue('oven_fire_core%d' % i, r * .58, h * .62, l * .6, MY_, (x + 0.055, y, 0.935), i)
# camera: look into the mouth, then push in on the tarts as they slide out
t0 = O['S2_oven_tray']
C = [(888, Vector((-0.30, 2.42, 1.50)), Vector((-1.95, 3.02, 1.14)), 43), (902, Vector((-0.42, 2.46, 1.50)), Vector((-1.92, 3.02, 1.10)), 43), (926, Vector((-0.80, 2.60, 1.44)), Vector((-1.62, 3.00, 1.03)), 38), (930, Vector((-0.86, 2.62, 1.42)), Vector((-1.61, 3.00, 1.02)), 39)]
acts = (cam.animation_data.action, cam.data.animation_data.action)
for act in acts:
    for fc in act.fcurves:
        for k in reversed([k for k in fc.keyframe_points if k.co.x >= 888]): fc.keyframe_points.remove(k)
for f in range(888, 932):
    g = min(f, 930); i = min(max(i for i, c in enumerate(C) if c[0] <= g), len(C) - 2); a, b = C[i], C[i + 1]
    u = (g - a[0]) / float(b[0] - a[0]); u = u * u * (3 - 2 * u) if i == 1 else u
    p, t, l = a[1].lerp(b[1], u), a[2].lerp(b[2], u), a[3] + (b[3] - a[3]) * u
    cam.location = p; cam.rotation_euler = (t - p).to_track_quat('-Z', 'Y').to_euler('XYZ'); cam.data.lens = l; cam.data.shift_x = cam.data.shift_y = 0
    for idb, path in ((cam, 'location'), (cam, 'rotation_euler'), (cam.data, 'lens'), (cam.data, 'shift_x'), (cam.data, 'shift_y')): idb.keyframe_insert(path, frame=f)
for o in O:   # from the steep camera the leg card came in front of the torso
    if o.name in ('S10_monk_body_blegs', 'S10_monk_body_blegs_SHW'): o.delta_location.y += 0.02
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('POST_J3 OK')
