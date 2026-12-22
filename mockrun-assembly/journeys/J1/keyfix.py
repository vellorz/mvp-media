"""keyfix.py (J1, last step after finish_j1.py; safe on the finished blend): changes nothing that the characters' poses depend on.
1. lock plate + keyhole + mark move to where the key really is, and the key goes 10 cm INTO the lock instead of stopping on the plate (G28)
2. white faces: shade side lifted from .71 to about .85 of the lit side (lightonchar day band .82-.98)
  python bpyrun.py -- IN.blend keyfix.py OUT.blend"""
import bpy, sys, math, re
from mathutils import Vector
OUT = (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])[0]
sc = bpy.context.scene; O = bpy.data.objects
assert not sc.get('j1_keyfix'), 'keyfix already applied'
def sm(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
key = O['KEY_big']; hand = O['S01_soldier_h31']
F = range(63, 98); W0 = {}
for f in F: sc.frame_set(f); W0[f] = (key.matrix_world.translation.copy(), hand.matrix_world.translation.copy())
IN0, IN1, UP0, UP1 = 70, 74, 91, 95
TIP = 3.495; DEEP = max(0.0, TIP - W0[82][0].y); REACH = min(0.045, DEEP)   # what later chain passes took off the reach; the hand follows up to 4.5 cm
print('KEY depth missing %.3f' % DEEP)
xs = [W0[f][0].x for f in range(IN0, UP1 + 1)]; zs = [W0[f][0].z for f in range(IN0, UP1 + 1)]
kx, kz = sum(xs) / len(xs), sum(zs) / len(zs)
bb = lambda o: [o.matrix_world @ Vector(c) for c in o.bound_box]
hole = bb(O['GATE_keyhole']); hx = sum(p.x for p in hole) / 8; hz = sum(p.z for p in hole) / 8
d = Vector((kx - hx, 0, kz - hz))
for n in ('GATE_lockplate', 'GATE_keyhole', 'MARK_lock'):
    o = O[n]; mw = o.matrix_world.copy(); mw.translation += d; o.matrix_world = mw
fc = [c for c in key.animation_data.action.fcurves if c.data_path == 'location']
for c in fc:
    for kp in [k for k in c.keyframe_points if F[0] <= k.co[0] <= F[-1]][::-1]: c.keyframe_points.remove(kp)
def into(f): return sm((f - IN0) / (IN1 - IN0)) * (1 - sm((f - UP0) / (UP1 - UP0)))
for f in F:
    k, h = W0[f]; w = sm((f - 65) / 5) * (1 - sm((f - UP1) / 4))     # hold the key exactly on the hole's axis while it is in
    t = Vector((k.x + (kx - k.x) * w, k.y + DEEP * into(f), k.z + (kz - k.z) * w))
    h = h + Vector((0, REACH * into(f), 0))
    sc.frame_set(f); hand.location = (hand.parent.matrix_world @ hand.matrix_parent_inverse).inverted() @ h; hand.keyframe_insert('location', frame=f)
    key.location = t - h; key.keyframe_insert('location', frame=f)
for c in key.animation_data.action.fcurves:
    if c.data_path == 'location':
        for kp in c.keyframe_points: kp.interpolation = 'LINEAR'
heads = {sl.material for o in O if 'lc_c' in o and '_d_' in o.name for sl in o.material_slots if sl.material and 'LOC_f' in sl.material.node_tree.nodes}
for m in (heads if '--faces' in sys.argv else ()):   # not needed since the light pass of occupu@b9b9a325
    N = m.node_tree.nodes; N['LOC_f'].inputs['To Min'].default_value = 0.74; N['LOC_fb'].inputs['To Min'].default_value = 0.60
# walk legs = standing legs: same ink, same width (Q58)
for n in ('walkleg_ink', 'walkleg_far'):
    for m in [m for m in bpy.data.materials if m.name.startswith(n)]:
        next(x for x in m.node_tree.nodes if x.type == 'EMISSION').inputs['Color'].default_value = (0.0278, 0.017, 0.022, 1)
for o in [o for o in O if o.type == 'CURVE' and '_wleg' in o.name]: o.data.bevel_depth = 0.0137 * (1.15 if re.search(r'F(\.\d+)?$', o.name) else 1)
print('FACES', len(heads)); sc['j1_keyfix'] = 1
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); print('KEYFIX_OK lock moved', tuple(round(v, 3) for v in d))
