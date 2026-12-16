# armclear (motion thread, Dec 14; v7 audit gap #7 'limb or body interpenetration': S11 grandma's arm swings through/behind the red
# mailbox post f728-732). Rick keeps limbs clear of props or puts the hand ON them (#04 f210-268 cook + pot). Each drawn arm (n3 = cubic
# Bezier ap, b3, b3b, h3) is sampled at 9 points per frame; a camera ray to each sample that first hits a SET mesh (not a character,
# hand card, face or shadow twin) in front of the sample means the arm is behind/inside it. The arm is then brought in front: mids (and
# the hand, unless it touches the surface = contact, < TOUCH .05 m) move toward the lens by the worst depth + GAP .03 m, eased over
# EASE 3 f on each side. Probe only with FIX=0.
#   blender -b X.blend -P armclear.py -- OUT.blend    env ARMCLEAR=0 off, FIX (1), SHOTS, GAP (.03), TOUCH (.05), MAXD (.6)
import bpy, sys, os, re, json
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
FIX = os.environ.get('FIX', '1') != '0'; GAP = float(os.environ.get('GAP', .03)); TOUCH = float(os.environ.get('TOUCH', .05))
MAXD = float(os.environ.get('MAXD', .6)); EASE = int(os.environ.get('EASE', 3)); ONLY = set(filter(None, os.environ.get('SHOTS', '').split(',')))
def bez(p0, p1, p2, p3, t):
    u = 1 - t; return p0 * u ** 3 + p1 * 3 * u * u * t + p2 * 3 * u * t * t + p3 * t ** 3
CHARS = {o.name for o in O if re.match(r'S\d\d_[^_]+$', o.name) and O.get(o.name + '_hp')}
def is_char(ob):   # characters (root S##_<ch> with an _hp) and everything they own; set props like S11_mbpost1 / S11_mbox1_ink are NOT characters
    m = re.match(r'(S\d\d_[^_]+)', ob.name)
    return bool(m and m.group(1) in CHARS) or ob.name.endswith('_SHW') or '_d_' in ob.name or bool(re.match(r'(fl|J\d|CS_)', ob.name)) or bool(re.search(r'(?i)(fog|haze|mist|glow|volume|sky|light)', ob.name))   # volumes/cards nobody can touch
def key_world(o, f, wp):
    sc.frame_set(f); pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else None
    loc = pm.inverted() @ wp if pm else wp
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
    for i in range(3):
        fc = ad.action.fcurves.find('location', index=i) or ad.action.fcurves.new('location', index=i)
        kp = _kins(fc, f, loc[i], options={'REPLACE'})
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, loc[i])
        kp.interpolation = 'LINEAR'
if os.environ.get('ARMCLEAR', '1') != '0':
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    tot = 0
    for S, (a, b) in sorted(SH.items()):
        if ONLY and S not in ONLY: continue
        cam = O.get('cam_' + S)
        if not cam: continue
        arms = []
        for ch in [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp')]:
            for sd in ('-1', '1'):
                ob = [O.get(ch + n + sd) for n in ('_ap', '_b3', '_b3b', '_h3')]; n3 = O.get(ch + '_n3' + sd)
                if all(ob) and n3: arms.append((ch, sd, ob, n3))
        hits = {}; print('ARMCLEAR_SHOT', S, a, b, len(arms), 'arms', flush=True)
        for f in range(a, b + 1):
            sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); co = cam.matrix_world.translation
            for ch, sd, ob, n3 in arms:
                if n3.hide_render: continue
                P = [o.matrix_world.translation.copy() for o in ob]; worst = 0.0; hob = None; hand_touch = False
                for i in range(1, 10):
                    t = i / 9; q = bez(*P, t); d = q - co; L = d.length
                    ok, loc, nrm, idx, hit, mx = sc.ray_cast(dg, co, d.normalized(), distance=L - .005)
                    k = 0
                    while ok and is_char(hit) and k < 6:   # look past characters / cards
                        st = loc + d.normalized() * .002; ok, loc, nrm, idx, hit, mx = sc.ray_cast(dg, st, d.normalized(), distance=max(1e-4, L - .005 - (st - co).length)); k += 1
                    if ok and not is_char(hit) and not ((re.match(r'S\d\d_', hit.name) and not hit.name.startswith(S + '_')) or (hit.location - P[3]).length < .2 and max(hit.dimensions) < .5):   # other shots' objects / a small prop in this hand
                        dep = L - (loc - co).length
                        if i == 9 and dep < TOUCH: hand_touch = True; continue
                        if dep < MAXD and dep > worst: worst, hob = dep, hit.name
                if worst > .01: hits.setdefault((ch, sd), {})[f] = (worst, hob, hand_touch)
        for (ch, sd), fr in hits.items():
            fs = sorted(fr); tot += 1
            print('ARMCLEAR', S, ch, sd, 'behind', fr[fs[0]][1], 'f%d-%d' % (fs[0], fs[-1]), '%d frames, worst %.3f m' % (len(fs), max(v[0] for v in fr.values())))
            if not FIX: continue
            arm = next(x for x in arms if x[0] == ch and x[1] == sd); ob = arm[2]
            want = {}
            for f in fs:   # depth per frame, eased in/out over EASE f
                for g in range(f - EASE, f + EASE + 1):
                    if a <= g <= b: want[g] = max(want.get(g, 0.0), (fr[f][0] + GAP) * (1 - abs(g - f) / (EASE + 1)))
            for g in sorted(want):
                sc.frame_set(g); co = cam.matrix_world.translation
                tch = fr.get(g, (0, 0, True))[2] if g in fr else True
                pos = {o.name: o.matrix_world.translation.copy() for o in ob}
                for o in ob[1:]:
                    if o is ob[3] and tch: continue
                    v = (co - pos[o.name]).normalized(); key_world(o, g, pos[o.name] + v * want[g])
    print('ARMCLEAR arms', tot)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ARMCLEAR_OK', OUT)
