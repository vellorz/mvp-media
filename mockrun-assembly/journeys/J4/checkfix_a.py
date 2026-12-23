"""checkfix_a.py IN.blend OUT.blend (J4 part a, on the finished blend; checks thread 23:55Z)
1. basket woman f969-972: hmm_curly has a moustache in the drawing > keep the skeptical face.  2. her knee bent in one frame at the start of the second walk f968>969 > eases over 4 f.
3. man in green f1034-1077: elbow always on the upper side, the arm reaches over the tray edge from above; crumbs only f1055-1061 (they looked like holes in the apron) (it flipped sides f1037, length .98 > .49 > 1.03)."""
import bpy, sys
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; C = 'S13_shopman'
def show(o, V):
    c = o.animation_data.action.fcurves.find('hide_render'); o.animation_data.action.fcurves.remove(c); c = o.animation_data.action.fcurves.new('hide_render'); last = None
    for f in range(sc.frame_start - 1, sc.frame_end + 2):
        v = f not in V
        if v != last: k = c.keyframe_points.insert(f, float(v)); k.interpolation = 'CONSTANT'; last = v
vis = lambda o: {f for f in range(sc.frame_start, sc.frame_end + 1) if o.animation_data.action.fcurves.find('hide_render').evaluate(f) < .5}
BAD = set(range(969, 973))
for s in ('~PL', '~PL_SHW'):
    for n, add in (('hmm_curly', 0), ('skeptical', 1)):
        o = O.get(f'S12_extra1_d_{n}{s}')
        if o and o.animation_data: v = vis(o); show(o, v | BAD if add and ('SHW' not in s or 968 in v) else v - BAD)
w = O['S12_extra1_wleg+1.001']; ac = w.data.animation_data.action
for a in range(3):
    c = ac.fcurves.find('splines[0].points[1].co', index=a); v0 = c.evaluate(968); v = {f: c.evaluate(f) for f in BAD}
    for f, t in ((969, .28), (970, .55), (971, .8), (972, .95)): k = c.keyframe_points.insert(f, v0 + (v[f] - v0) * t); k.interpolation = 'LINEAR'
cam = O['cam_S13']; far = {k: O[f'{C}_{k}-1'] for k in ('ap', 'b3', 'b3b', 'h3')}; near = O[f'{C}_ap1']; F0, TOUCH = 1034, 1043; sm = lambda t: max(0, min(1, t)) ** 2 * (3 - 2 * max(0, min(1, t))); keys = {}; loc = lambda o, p: (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ p
sc.frame_set(TOUCH); off = {k: far[k].matrix_world.translation - far['ap'].matrix_world.translation for k in ('h3',)}
OFF, MOUTH, DOWN0, CHEST, CH1, PUT = 1046, 1053, 1058, 1062, 1064, 1071
for f in range(F0, 1079):
    sc.frame_set(f); S = far['ap'].matrix_world.translation.copy(); N = near.matrix_world.translation.copy(); M = cam.matrix_world.to_3x3(); R, U, B = (M @ Vector(v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))); t = sm((f - F0) / (TOUCH - F0))
    H = (S.lerp(N, .45) - U * .24 - B * .06).lerp(S + off['h3'], t) + U * .08 * 4 * t * (1 - t) if f < TOUCH else far['h3'].matrix_world.translation.copy()
    v = H - S; d = v.length; sag = max(.04, max(0, .25 ** 2 - (d / 2) ** 2) ** .5) * 1.15; n = (R * v.dot(U) - U * v.dot(R)).normalized() * min(sag, .13) + B * .05; b, c = S + v * .3 + n, S + v * .7 + n
    w = sm((f - OFF) / (MOUTH - OFF)) if f <= DOWN0 else 1 - .6 * sm((f - DOWN0) / (CHEST - DOWN0)) if f <= CH1 else .4 * (1 - sm((f - CH1) / (PUT - CH1)))
    if w > 0: e, p_ = (-R * .85 - U * .53), (U * .85 - R * .53); b = b.lerp(S + e * .21 - p_ * .07, w); c = c.lerp(H + e * .25 + p_ * .045 - B * .02, w)
    for k, P in (('h3', H), ('b3', b), ('b3b', c)): keys[k, f] = loc(far[k], P)
for o in O:
    if any(x in o.name for x in ('J4_crumb', 'J4_speck', 'J4_wiped')) and o.type == 'MESH' and o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render'):
        v = vis(o); print('CRUMB', o.name, min(v, default=0), max(v, default=0)); v and max(v) > 1061 and show(o, {f for f in v if f < 1062})
for (k, f), P in keys.items():
    for i in range(3): q = far[k].animation_data.action.fcurves.find('location', index=i).keyframe_points.insert(f, P[i]); q.interpolation = 'LINEAR'
print('MODS', [(m.type, getattr(m, 'object', None) and m.object.name) for m in O[f'{C}_noodle-1'].modifiers][:5]); sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('CHECKFIX_OK')
