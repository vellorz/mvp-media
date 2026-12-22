"""j2_v6.py (faults page of the first full draft): run on the finished J2 blend, before shouldergap / armpose / kneefix.
  bpyrun.py -- X.blend j2_v6.py CONTACTS_IN CONTACTS_OUT J1_out.blend
DOOR  shop man's hand holds the free edge of the leaf while it swings in (Q77).  KNOCK the fist pulls back sideways where the camera sees it (Q135).
SPOON the monk's wooden spoon from J1, tucked in his rope belt (L27).  DUST knock dust stays at the fist."""
import bpy, json, sys
from mathutils import Vector
CI, CO, J1 = sys.argv[-3:]; O = bpy.data.objects; sc = bpy.context.scene; C = json.load(open(CI)); ev = C['events'] if isinstance(C, dict) else C
G0, G1, IN, OUT = 547, 556, 4, 5
for e in ev:
    if e.get('kind') == 'knock':
        P = Vector(e['world']); e['world_back'] = list(P + Vector((-.17, -.07, -.03)))
    if e.get('kind') == 'push': e['grab'], e['release'] = G0, G1
json.dump(C, open(CO, 'w'))
# ---- hand on the door
h, leaf = O['S06_shopman_h31'], O['shop_doorR']; fcs = [next(c for c in h.animation_data.action.fcurves if c.data_path == 'location' and c.array_index == i) for i in range(3)]
hinge = O['shop_doorR_hinge'].matrix_world.translation; sc.frame_set(540)
xs = [c[0] for c in leaf.bound_box]; free = max(set(xs), key=lambda x: abs((leaf.matrix_world @ Vector((x, 0, 0))).x - hinge.x)); base = {}; new = {}
for f in range(G0 - IN, G1 + OUT + 1):
    sc.frame_set(f); cam = sc.camera.matrix_world.translation; E = leaf.matrix_world @ Vector((free, 0, 0)); E.z = O['S06_shopman_ap1'].matrix_world.translation.z - .04
    out = (E - hinge); out.z = 0; r = E - cam   # the mitten wraps the free edge: centre just past it, nearer the camera than the leaf, or the leaf hides it
    T = E + out.normalized() * .02 - r.normalized() * .09; L = (h.parent.matrix_world @ h.matrix_parent_inverse).inverted() @ T
    w = 1.0 if G0 <= f <= G1 else 1 - (G0 - f) / IN if f < G0 else 1 - (f - G1) / OUT; w = w * w * (3 - 2 * w)
    old = Vector([c.evaluate(f) for c in fcs]); new[f] = old.lerp(L, w)
    if f in (548, 552, 556): print('V6 door f', f, 'reach m', round((T - O['S06_shopman_ap1'].matrix_world.translation).length, 2))
for f, v in new.items():
    for i, c in enumerate(fcs): c.keyframe_points.insert(f, v[i], options={'FAST'}).interpolation = 'LINEAR'
for c in fcs: c.update()
# ---- pointing arm comes down before the cut to the monk (f711-726 showed a lone hand at the frame edge)
q = O['S06_shopman_h3-1']; fq = [next(c for c in q.animation_data.action.fcurves if c.data_path == 'location' and c.array_index == i) for i in range(3)]
rest = [c.evaluate(742) for c in fq]; hold = [c.evaluate(697) for c in fq]
for f in range(698, 742):
    u = min(1, (f - 697) / 9); u = u * u * (3 - 2 * u)
    for i, c in enumerate(fq): c.keyframe_points.insert(f, hold[i] + (rest[i] - hold[i]) * u, options={'FAST'}).interpolation = 'LINEAR'
for c in fq: c.update()
print('V6 point arm down', [round(x, 2) for x in hold], [round(x, 2) for x in rest])
# ---- spoon
with bpy.data.libraries.load(J1) as (a, b): b.objects = ['spoon_S01']
s = b.objects[0]; s.name = 'S06_monk_spoon'; s.animation_data_clear()
for c in list(s.constraints): s.constraints.remove(c)
top = O['S06_monk_btop']
for c in top.users_collection: c.objects.link(s)
s.parent = O['S06_monk_lean']; s.matrix_parent_inverse.identity(); sc.frame_set(600)
MI = s.parent.matrix_world.inverted(); M = sc.camera.matrix_world.to_3x3(); BC = sum((top.matrix_world @ Vector(v) for v in top.bound_box), Vector()) / 8
toward = (sc.camera.matrix_world.translation - BC).normalized(); loc = MI @ (BC + toward * .02 + M.col[0] * .055 + Vector((0, 0, .0)))
s.location = loc; s.rotation_euler = (0, .32, 0); s.hide_render = s.hide_viewport = False
print('V6 spoon', [round(x, 3) for x in s.location], [c.name for c in s.users_collection])
# ---- dust
for k in (538, 542, 546):   # short, tight puffs that are gone before the door swings (they hid the hand on the leaf)
    nd = O['fx_knock_%d' % k].modifiers[0].node_group.nodes
    nd['Math.001'].inputs[1].default_value = .27; nd['Math.007'].inputs[1].default_value = .15; nd['Math.012'].inputs[1].default_value = .045
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
