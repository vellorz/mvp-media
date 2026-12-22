"""verifierfix_b.py IN.blend OUT.blend [mouth] (J4 part b; verifier 22:22Z). Run after taketart/palm/tiltin, before hipsocket.
S16 f1151-1155: from standing still he dips, turns and pushes off (he snapped into a full stride in one frame).
Cut: the coin (read as an egg), mother's raised ladle (could not be recognised), the monk's cut-off arm at the picture edge f1151-1159, dust scribbles at the children's feet f1200-1210.
'mouth': only for a blend built before taketart.py got the lower mouth point."""
import bpy, sys, re
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; C = 'S12_boy'; R_ = range(sc.frame_start, sc.frame_end + 1)
hideF = lambda o: o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render')
def vis(o): c = hideF(o); return {f for f in R_ if not (c.evaluate(f) > .5 if c else o.hide_render)}
def show(o, V):
    c = hideF(o)
    if c: o.animation_data.action.fcurves.remove(c)
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name)
    c = o.animation_data.action.fcurves.new('hide_render'); last = None
    for f in range(sc.frame_start - 1, sc.frame_end + 2):
        v = f not in V
        if v != last: k = c.keyframe_points.insert(f, float(v)); k.interpolation = 'CONSTANT'; last = v
def key(c, f, v): k = c.keyframe_points.insert(f, v); k.interpolation = 'LINEAR'
sm = lambda t: max(0, min(1, t)) ** 2 * (3 - 2 * max(0, min(1, t)))
if 'mouth' in A:
    cam = O['cam_S12']; new = {}
    for f in range(1111, 1122):
        sc.frame_set(f); M = cam.matrix_world.to_3x3(); d = (M @ Vector((1, 0, 0)) - M @ Vector((0, 1, 0))) * .034 * sm((f - 1110) / 5)
        for n, w in (('h31', 1), ('b3b1', .8), ('b31', .3)): o = O[f'{C}_{n}']; new[o.name, f] = (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ (o.matrix_world.translation + d * w)
    for (n, f), p in new.items():
        for i in range(3): key(O[n].animation_data.action.fcurves.find('location', index=i), f, p[i])
n = 0
for o in list(O):
    if o.name.startswith(('J4_coin', 'J4_ladle_mum')): show(o, set()); n += 1
    elif re.match(r'(S12_monk(_|$)|J4_tray_S12)', o.name) and o.type in ('MESH', 'CURVE'): show(o, vis(o) - set(range(1151, 1160)))
    elif re.match(r'(slv|SLV|sleeve).*S12_monk', o.name): show(o, vis(o) - set(range(1151, 1160)))
    elif o.name.startswith('fx_step_') and o.type == 'MESH' and re.search(r'_(1199|120\d)$', o.name): show(o, set())
print('CUT', n)
r = O[C]; rz = r.animation_data.action.fcurves.find('location', index=2); DIP = {1151: .025, 1152: .060, 1153: .048, 1154: .012}; W = {s: (O[f'{C}_wleg{s}.001'], O[f'{C}_wleg{s}F.001']) for s in ('+1', '-1')}
ST = {'+1': Vector((-1.505, 1.262, .011)), '-1': Vector((-1.412, 1.318, .011))}; GO = {'+1': {1151: (0, 0), 1152: (0, 0), 1153: (.40, .055), 1154: (.85, .030)}, '-1': {1151: (0, 0), 1152: (0, 0), 1153: (0, 0), 1154: (0, .012), 1155: (.15, .035)}}
fc = lambda o, i, a: o.data.animation_data.action.fcurves.find('splines[0].points[%d].co' % i, index=a); P = lambda o, i, f: Vector([fc(o, i, a).evaluate(f) for a in range(3)])
E = {s: P(W[s][0], 2, 1155 if s == '+1' else 1156) for s in W}; SH = {s: P(W[s][1], 1, 1156) - P(W[s][1], 0, 1156) for s in W}; dirn = Vector((-.98, -.18, 0)); old = {f: rz.evaluate(f) for f in range(1151, 1156)}; HP = {(s, f): P(W[s][0], 0, f) for s in W for f in range(1151, 1156)}
for f, d in DIP.items(): key(rz, f, -d)
for s, (leg, shoe) in W.items():
    for f, (t, up) in GO[s].items():
        hip = HP[s, f] + Vector((0, 0, (-DIP[f] if f in DIP else old[f]) - old[f])); e = E[s].copy(); e.z = .011; foot = ST[s].lerp(e, t); foot.z += up; v = foot - hip; L = .452; k = hip + v * .5 + dirn * (max(.0004, (L / 2) ** 2 - (v.length / 2) ** 2)) ** .5; toe = SH[s].copy(); toe.z = 0; toe = foot + toe + Vector((0, 0, up * .3))
        for o, i, p in ((leg, 0, hip), (leg, 1, k), (leg, 2, foot), (shoe, 0, foot), (shoe, 1, toe)):
            for a in range(3): key(fc(o, i, a), f, p[a])
card = {1151: '-030', 1152: '-045'}
for o in O:
    m = re.match(re.escape(C) + r'_btop(?:_y([+-]\d+))?(_SHW)?$', o.name)
    if m: show(o, (vis(o) - set(card)) | {f for f, y in card.items() if y == m[1]})
print('CARDS', [o.name for o in O if re.match(re.escape(C) + r'_btop(_y-0(30|45))?$', o.name)])
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('VERIFIERFIX_OK')
