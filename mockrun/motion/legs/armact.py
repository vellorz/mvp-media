"""armact.py: Rick's arm moves and whole mannerisms on a finished blend, the arm half of legact.py (owner Dec 22 20:47Z: "limb movement as a whole,
as well as mannerisms ... ready to implement for future renders"). Numbers and evidence: LEG_AND_LIMB_RULES.md sections 6 and 7 (17 moments, 7 videos).
What it does that a plain hand key does not: the hand travels on a path (close to the body first, then out), the arm keeps its length on every frame, the
elbow stays on one side, the hand stands dead still in the hold, and the parts of a mannerism (arm, body, head, legs, face) start and land on measured frames.
ARM MOVES (frames in / hold / out)
  show 5/13/4 a thing held up and out at shoulder height   fist 3/16/4   sweep 5/20/4 open hand to the side (oh really? / you do it)
  ears 5/15/4 hand to the side of the head   hands_up 3/17/5 both   wave 4/18/4, three swings (Rick waves once, 4/4/3, while he walks off: "hold": 4)   hip 5/13/4   mouth 4/5/5 sip, whisper, think
  stiff 3/21/4 both arms pressed down and out, furious   reach 5/6/3 to an object: "to": "OBJECT" (arrives on its centre), or "at_world": [x, y, z]
MANNERISMS (arm + body + head + legs + face): show_off, shake_fist, argue, cover_ears, startled, oh_really, furious, wave_off, take_cover
PLAN.json: [{"char": "S13_shopman", "move": "ears", "side": 1, "at": 1050}, {"char": "S13_shopman", "manner": "argue", "side": 1, "at": 1100}]
  "at" = the frame on which the pose is REACHED (put it on the word); side = +1 / -1 = the rig's arm (_h31 / _h3-1); options: hold, size
  python bpyrun.py -- X.blend armact.py PLAN.json OUT.blend [--legs LEGPLAN.json] [--faces CUES.json]
--legs writes the leg part for legact.py (run that next), --faces writes the face part for facekey.py (track M). Then gripfix, hem_clean, shadowfix, checks.
Reports: STRETCH (target out of reach: the hand stops short, the arm never gets longer), HOLDING (the hand carries a prop: skipped unless "force": true),
CLASH (two moves of one arm overlap), HIDDENARM (that arm is not on screen).  Do not run limbfix / armpose afterwards: they flatten the pose."""
import bpy, sys, os, re, json, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; PLAN = json.load(open(a[0])); OUT = a[1]; O = bpy.data.objects; sc = bpy.context.scene
arg = lambda k: a[a.index(k) + 1] if k in a else None
# hand goal and way point in head widths from the shoulder: x outward, z up; "head" = measured from the head pivot; pole = where the elbow points
ARM = dict(show=dict(t=(5, 13, 4), to=(.76, .14), via=(.38, -.50), pole=(.2, -1)), fist=dict(t=(3, 16, 4), to=(.52, .46), via=(.45, -.35), pole=(.8, -.6)),
           sweep=dict(t=(5, 20, 4), to=(.60, -.14), via=(.36, -.55), pole=(.1, -1)), ears=dict(t=(5, 15, 4), head=(.50, .36), via=(.42, -.38), pole=(1, -.4)),
           hands_up=dict(t=(3, 17, 5), to=(.54, .42), via=(.45, -.35), pole=(.8, -.6), both=1), wave=dict(t=(4, 18, 4), swing=(.15, 6), to=(.55, .47), via=(.55, -.25), pole=(.6, -.8)),
           hip=dict(t=(5, 13, 4), to=(.12, -.62), via=(.35, -.55), pole=(1, .1)), mouth=dict(t=(4, 5, 5), head=(.10, .13), via=(.30, -.45), pole=(.8, -.6)),
           stiff=dict(t=(3, 21, 4), to=(.28, -.70), via=(.25, -.70), pole=(1, .2), both=1), reach=dict(t=(5, 6, 3), via=None, pole=(.2, -1)))
# parts of a mannerism, frames counted from "at". body / head = [(frame, degrees away from the acting arm (+ = away), lift in HW), ...]; face = [(from, to, cards)]
MAN = dict(
    show_off=dict(arm=[('show', 0, 1, {})], body=[(-5, 0, 0), (0, 4, .02), (13, 4, .02), (17, 0, 0)], head=[(-4, 0, 0), (1, 5, 0), (13, 5, 0), (17, 0, 0)], face=[(-5, -2, 'blink'), (-1, 17, 'smug_laugh')]),
    shake_fist=dict(arm=[('fist', 0, 1, dict(beat=[8]))], body=[(-3, 0, 0), (0, -3, 0), (16, -3, 0), (20, 0, 0)], head=[(-3, 0, 0), (1, -4, 0), (16, -4, 0), (20, 0, 0)], face=[(-3, -1, 'blink'), (0, 20, 'angry')]),
    argue=dict(arm=[('fist', 0, 1, dict(hold=22, beat=[8]))], legs=[('knee_pop', -1, dict(hold=6))], body=[(-4, 0, 0), (-1, -5, 0), (6, -5, 0), (14, 3, .03), (22, 3, .03), (26, 0, 0)], head=[(8, 0, 0), (15, 9, 0), (22, 9, 0), (26, 0, 0)], face=[(-4, 11, 'angry'), (12, 24, 'shout')]),
    cover_ears=dict(arm=[('ears', 0, 1, {})], body=[(-5, 0, 0), (0, 7, -.05), (15, 7, -.05), (19, 0, 0)], head=[(-4, 0, 0), (0, 9, -.03), (15, 9, -.03), (19, 0, 0)], face=[(-3, 12, 'squeeze'), (13, 19, 'wink')]),
    take_cover=dict(arm=[('ears', 1, 1, dict(hold=12))], legs=[('duck', 0, {})], body=[(-4, 0, 0), (0, 6, 0), (12, 6, 0), (17, 0, 0)], head=[(-4, 0, 0), (0, 6, -.04), (12, 6, -.04), (17, 0, 0)], face=[(-5, -4, 'shock'), (-3, 9, 'squeeze'), (10, 18, 'panic')]),
    startled=dict(arm=[('hands_up', 0, 1, {})], legs=[('knee_pop', 1, dict(hold=4))], body=[(-3, 0, 0), (0, 5, .04), (4, 3, 0), (17, 3, 0), (22, 0, 0)], head=[(-2, 0, 0), (0, 5, .03), (5, 2, 0), (17, 2, 0), (22, 0, 0)], face=[(-2, -1, 'blink'), (0, 17, 'shock')]),
    oh_really=dict(arm=[('sweep', 0, 1, {})], legs=[('knee_pop', -5, dict(hold=2))], body=[(-9, 0, 0), (-6, -5, 0), (0, 3, 0), (20, 3, 0), (24, 0, 0)], head=[(-3, 0, 0), (2, 5, 0), (20, 5, 0), (24, 0, 0)], face=[(-3, -1, 'blink'), (0, 24, 'skeptical')]),
    furious=dict(arm=[('stiff', 0, 1, {})], legs=[('stance', 0, {})], body=[], head=[(0, 0, 0), (2, 3, 0), (4, -3, 0), (6, 2, 0), (8, 0, 0)], face=[(-3, 24, 'snarl')]),
    wave_off=dict(arm=[('wave', 0, 1, {})], body=[(-4, 0, 0), (0, -3, .02), (18, -3, .02), (22, 0, 0)], head=[(-3, 0, 0), (1, 6, 0), (6, 3, 0), (12, 7, 0), (18, 4, 0), (22, 0, 0)], face=[(-3, 22, 'laugh')]))
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
def track(K, f, i):
    if f <= K[0][0]: return K[0][i]
    for p, q in zip(K, K[1:]):
        if f < q[0]: return p[i] + (q[i] - p[i]) * sm((f - p[0]) / (q[0] - p[0]))
    return K[-1][i]
def fcv(o, path, n=3):
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name + '_armact')
    elif ad.action.users > 1: ad.action = ad.action.copy()
    return [ad.action.fcurves.find(path, index=i) or ad.action.fcurves.new(path, index=i) for i in range(n)]
def put(o, path, V):
    """key every frame of V {frame: 3 values}; the frame before and after keep what they had"""
    C = fcv(o, path); fs = sorted(V); base = list(getattr(o, path)); ev = lambda c, i, f: c.evaluate(f) if len(c.keyframe_points) else base[i]
    old = [{f: ev(c, i, f) for f in (fs[0] - 1, fs[-1] + 1)} for i, c in enumerate(C)]
    for i, c in enumerate(C):
        for k in [k for k in c.keyframe_points if fs[0] - .5 < k.co.x < fs[-1] + .5][::-1]: c.keyframe_points.remove(k, fast=True)
        for f, v in list(old[i].items()) + [(f, V[f][i]) for f in fs]: c.keyframe_points.insert(f, v, options={'FAST'}).interpolation = 'LINEAR'
        c.update()
def rides(h, fr):
    """names of the props that this hand really carries on the frames fr (visible, constraint switched on)"""
    kids = {h} | set(h.children_recursive); R = {m for m in kids if m.type == 'MESH' and '_hand' not in m.name and '_SHW' not in m.name}; C = []
    for o in O:
        if o in kids or '_SFH' in o.name or '_SHW' in o.name: continue
        C += [(o, k) for k in o.constraints if getattr(k, 'target', None) in kids]
    got = set()
    for f in fr:
        sc.frame_set(f); got |= {m.name for m in R if not m.hide_render} | {o.name for o, k in C if k.influence > .5 and not k.mute and not (o.hide_render or (o.type == 'EMPTY' and all(c.hide_render for c in o.children_recursive if c.type != 'EMPTY')))}
    return sorted(got)
def hw(ch): return next(o for o in O if o.name.startswith(ch + '_d_') and o.type == 'MESH').dimensions.x * 810 / 1024 / O[ch + '_lean'].matrix_world.to_scale().x
LEGS, FACES, JOBS = [], [], []
for p in PLAN:
    if 'manner' not in p: JOBS.append((p['char'], p['move'], p.get('side', 1), p['at'], p)); continue
    M = MAN[p['manner']]; ch, at, sd = p['char'], p['at'], p.get('side', 1); g = p.get('size', 1); ext = p.get('hold', 0)      # hold = extra frames in the hold
    late = lambda f: f + (ext if f >= 13 else 0)
    for m, d, s, o in M['arm']: JOBS.append((ch, m, sd * s, at + d, dict(o, size=g, hold=o.get('hold', ARM[m]['t'][1]) + ext, force=p.get('force'))))
    for m, d, o in M.get('legs', []): LEGS.append(dict(char=ch, move=m, at=at + d, side=-sd, **o))
    for f0, f1, c in M['face']: FACES.append(dict(who=ch.split('_', 1)[-1], f0=at + late(f0), f1=at + late(f1), cards=c, move=p['manner']))
    for part, ob in (('body', O[ch + '_lean']), ('head', O[ch + '_hp'])):
        K = [(at + late(f), -x * sd * g, z * g * hw(ch)) for f, x, z in M.get(part, [])]
        if not K: continue
        fr = range(K[0][0], K[-1][0] + 1); C, Z = fcv(ob, 'delta_rotation_euler'), fcv(ob, 'delta_location'); rd = lambda c, f: c.evaluate(f) if len(c.keyframe_points) else 0.
        R = {f: (rd(C[0], f), rd(C[1], f) + math.radians(track(K, f, 1)), rd(C[2], f)) for f in fr}; Q = {f: (rd(Z[0], f), rd(Z[1], f), rd(Z[2], f) + track(K, f, 2)) for f in fr}; put(ob, 'delta_rotation_euler', R); put(ob, 'delta_location', Q)
busy = {}
for ch, mv, side, at, p in sorted(JOBS, key=lambda j: j[3]):
    A = ARM[mv]; tin, hold, tout = A['t']; hold = p.get('hold', hold); size = p.get('size', 1); L = O[ch + '_lean']; HW = hw(ch); f0, f1 = at - tin, at + hold + tout; to = p.get('to')
    for s in ((1, -1) if A.get('both') else (side,)):
        n = {k: O['%s_%s%d' % (ch, k, s)] for k in ('ap', 'b3', 'b3b', 'h3')}
        got = rides(n['h3'], (f0, at, f1))
        if got and not p.get('force'): print('   HOLDING', ch, mv, 'arm', s, 'carries', got[:3], ': skipped'); continue
        if any(x <= f1 and f0 <= y for x, y in busy.get((ch, s), [])): print('   CLASH', ch, mv, 'arm', s, 'f%d-%d overlaps another move' % (f0, f1))
        busy.setdefault((ch, s), []).append((f0, f1)); old = {}
        for f in range(f0, f1 + 1):
            sc.frame_set(f); I = L.matrix_world.inverted(); old[f] = {k: I @ o.matrix_world.translation for k, o in n.items()}
            old[f]['hp'] = I @ O[ch + '_hp'].matrix_world.translation; old[f]['hr'] = (I @ O[ch + '_hp'].matrix_world).to_euler().y
            old[f]['loc'] = {k: o.location.copy() for k, o in n.items()}; tube = O.get('%s_n3%d' % (ch, s)); old[f]['vis'] = not (tube and tube.hide_render)
            if mv == 'reach': old[f]['W'] = I @ (Vector(p['at_world']) if 'at_world' in p else O[to].matrix_world.translation)
        q = old[f0]; LEN = (q['b3'] - q['ap']).length + (q['b3b'] - q['b3']).length + (q['h3'] - q['b3b']).length; LEN = min(max(LEN, .80 * HW), .95 * HW)
        front = min(q['ap'].y, q['h3'].y); near = q['ap'].y <= 0; V = {k: {} for k in ('b3', 'b3b', 'h3')}; bad = []; hid = [f for f in old if not old[f]['vis']]
        side_of = lambda S, H, B: (1 if (H.x - S.x) * (B.z - S.z) - (H.z - S.z) * (B.x - S.x) > 0 else -1)      # on which side of the shoulder-hand line the elbow lies
        def goal(f):
            S = old[f]['ap']
            if mv == 'reach': G = old[f]['W'].copy(); return G
            if 'head' in A:
                c, r = old[f]['hp'], old[f]['hr']; x, z = s * A['head'][0] * HW, A['head'][1] * HW; return Vector((c.x + x * math.cos(r) + z * math.sin(r), front - (.07 if near else 0), c.z + z * math.cos(r) - x * math.sin(r)))
            x, z = A['to']; return Vector((S.x + s * x * HW, S.y - .01, S.z + z * HW)) if size == 1 else Vector((S.x + s * x * HW * size, S.y - .01, S.z + z * HW * size))
        S1, G1 = old[at]['ap'], goal(at); d1 = side_of(S1, G1, S1.lerp(G1, .5) + Vector((s * A['pole'][0], 0, A['pole'][1])) * .1)
        for f in old:
            S, R = old[f]['ap'], old[f]['h3']; G = goal(f)
            if f <= at: u = sm(((f - f0) / tin) ** .9)
            elif f <= at + hold: u = 1.
            else: u = 1 - sm((f - at - hold) / tout)
            if A.get('via') and 0 < u < 1:
                w = Vector((S.x + s * A['via'][0] * HW, front - .03 if near else S.y, S.z + A['via'][1] * HW)); H = R * (1 - u) ** 2 + w * (2 * u * (1 - u)) + G * u ** 2      # first in to the body, then out: never a straight line
            else: H = R.lerp(G, u)
            for b in p.get('beat', []):      # a re-accent in the hold: the forearm drops and comes back, 3 frames up
                k = f - at - b
                if -3 < k < 4: H = H + Vector((s * .03, 0, -.16)) * HW * (sm((k + 3) / 3) if k <= 0 else 1 - sm(k / 3.)) * size
            if A.get('swing') and at < f < at + hold: amp, per = A['swing']; k = math.sin(2 * math.pi * (f - at) / per) * min(1., (at + hold - f) / 3); H = H + Vector((s * k * amp, 0, -abs(k) * amp * .25)) * HW
            elif at < f <= at + hold: k = (f - at) / 30.; H = H + Vector((s * .012, 0, -.022)) * HW * k      # the hold sinks a hair: alive, not a slide
            D = H - S; r = D.length
            if r > .985 * LEN:
                if f == at: bad.append((f, round(r / LEN, 2)))
                H = S + D * (.985 * LEN / r); D = H - S; r = D.length
            d0 = side_of(S, R, old[f]['b3'].lerp(old[f]['b3b'], .5)); sg = d0 + (d1 - d0) * sm(u * 1.15 - .15); sg2 = d0 + (d1 - d0) * sm(u * 2.2);      # when the elbow has to change sides the lower arm turns first: a soft S for a frame, never a stick
            pr = Vector((-D.z, 0, D.x)) / max(1e-5, math.hypot(D.x, D.z)); lo, hi = 0., LEN
            pts = lambda e: (S + D * .33 + pr * e, S + D * .70 + pr * e * .85); full = lambda e: (lambda x, y: (x - S).length + (y - x).length + (H - y).length)(*pts(e))
            for _ in range(24): m = (lo + hi) / 2; lo, hi = (m, hi) if full(m) < LEN else (lo, m)
            b1, b2 = pts(lo * sg)[0], pts(lo * sg2)[1]; w = min(1., u * 4)      # the first frame or two ease out of the old elbow
            V['b3'][f], V['b3b'][f], V['h3'][f] = old[f]['b3'].lerp(b1, w), old[f]['b3b'].lerp(b2, w), H
        for k, D in V.items():
            o = n[k]; B = o.matrix_parent_inverse.to_3x3().inverted(); put(o, 'location', {f: tuple(old[f]['loc'][k] + B @ (v - old[f][k])) for f, v in D.items()})
        print('ARMACT', ch, mv, 'arm', s, 'f%d-%d reached f%d held to f%d' % (f0, f1, at, at + hold), 'arm %.2f HW' % (LEN / HW), 'STRETCH %s' % bad if bad else 'no stretch', 'HIDDENARM f%s' % hid[:3] if hid else '')
for k, D in (('--legs', LEGS), ('--faces', dict(fps=sc.render.fps, cues=[], faces=FACES))):
    if arg(k): json.dump(D, open(arg(k), 'w'), indent=1)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ARMACT_OK', OUT); sys.stdout.flush()
