"""narract.py (track M, owner Dec 20 22:23Z): body acting driven by the narrator's words.
"when the narrator says the man laughed with his belly, the belly actually moves ... mannerisms and bodily movements in accordance
to the narrator and what he says."

A cue file maps narration words (from the VO words json, timeline frame = word.start * fps) to an ACT on a character of the shot that
is on screen at that frame. Every act is ADDED on top of the existing animation (walk, idle, grips stay) as per-frame delta keys,
with Rick timing: snap into the pose in 1-2 f (M-A2/M-A3b: Rick snaps, never eases in), live hold, snap or short settle out.
Amplitudes, rates and timing are drawn per character and per cue (seeded by name + word), so no two beats are copies (REPEATCHECK).

ACTS (rig-local, in head widths HW):
  belly_laugh  Q15: whole torso rocks and bounces on 'ha' peaks 4-6 f apart (snap up, 3 f down), head thrown back and held, hands
               to the belly; no belly scale/jiggle (Rick never does it)
  point        hand on the target's side snaps out to shoulder height toward the target, holds, snaps back
  shrug        shoulders up, both hands out and up, head sinks; hold
  slump        body sinks and tilts forward, head drops (stacks: repeated "no ... no ... no" slumps deeper each time)
  perk         small hop up, chest up (an idea / "But")
  sneak        hunch down, lean to one side, head low (secrets, hiding)
  knock        front hand raps N times toward 'dir' (+1 right / -1 left of the character; default toward the target or +1)
  puff         chest out (torso card wider), stand tall, slight lean back (pride, "I can bake", "built big ovens")
  lean_in      lean toward the target, head forward (peering, "took one look")
  nod          head dips once or twice (deadpan "Burnt.", determination)
  headshake    head turns side to side in the card plane ("Nobody will buy that")
  startle      jump: 2 f hop up and back, arms fling up (slam, shock, "stopped laughing")
  tiptoe       rise on toes and hold (reaching up)
  heave        lean hard into a push (soldiers slamming the gate)
  arm_fling    both hands shoot overhead (1.25 HW), asymmetric fold down        (catalog 02/790)
  palm_out     hand reaches across toward the target, then folds to the belly  (03/594)
  dismiss      tucked hand swings out to its side (1.05 HW), brow flat          (03/622)
  wrist_flick  arm folds up past the ear, snaps, other arm low                  (11/154)
  recoil       head tips back in 1 f, then straightens                          (10/623)
  head_tilt    head tilts 19.5 deg in the card plane, shoulders follow a little  (Q15 1.46/min, the most common)
  hand_lift    one free hand lifts .85 HW to chest height, out to its side        (Q15 .84/min)
  hand_on_hip  free hand to the hip, elbow out                                     (Q15 .39/min)
  palm_up      hand opens out at waist height .64 HW                              (Q15 .34/min)
  laugh_bob    one chuckle: torso dips and rocks once, head bobs .19 HW           (Q15 .34/min)
  arms_up      = arm_fling (Q15 .50/min, 1.17 HW)
  Background mannerisms between cued acts are planned by mannerisms.py (Rick ~14/min per video) and run through this file.
  move         ANY new mannerism, written as body parts + timing (mannerisms/METHOD.md; mannerplan.py checks and compiles it):
               cue["recipe"] = {"parts": {"head": {"tilt": deg, "dz": HW}, "torso": {"tilt": deg, "dz": HW, "dx": HW}, "shoulders": {"dz": HW},
               "hand_a" / "hand_b": {"to": anchor, "dx": HW, "dz": HW}}, "phases": [...]}; every part may carry "delay" f and "gain_beat"
               (repeats); phases = [{"at": f, "parts": {...}}] chains poses inside one act. Anchors: belly hip chest chin mouth cheek
               brow temple top side up out ear. hand_a = the hand on the dir / target side, hand_b = the other one.
  look_back, resolve, squint, grin_snap: face or turn-card acts (track C cards / turnsync); narract logs and skips them.

RICK TIMING (B's Astra mannerism catalogue, Dec 21: assembly/rick-mannerisms/catalog.json, 23 annotations / 12 videos):
  PRE[kind] = (duration f, hold f, amplitude HW, anticipation f). A cue without "to"/"f1" holds the measured hold, not the word; anticipation is acted only where measured (point dip).

  python bpyrun.py -- X.blend narract.py CUES.json WORDS.json OUT.blend [--log OUT.json]
  CUES.json: {"fps":30, "offset_f":0, "cues":[{"at":"laughed", "to":"shook.", "act":"belly_laugh", "who":"shopman", "target":"monk"}, ...]}
     at/to: a word (case/punctuation-insensitive), optional "n" picks the n-th occurrence (1-based); "f0"/"f1" may give frames instead.
     who:   substring of the character root name (S08_shopman -> "shopman"); the character must be in the shot on screen.
     gain:  optional amplitude multiplier.  clip_f: last frame the act may touch (a cut); the release ends before it.
  Source cue list for Lisbon: the lead's mockrun-2026-12-19/lead/plan/lisbon_cues_lead.json (branch rnzi6r); acting/lisbon_cues.json is the first draft.
"""
import bpy, sys, os, re, json, math, random, zlib
import numpy as np
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beancard
a = sys.argv[sys.argv.index('--') + 1:]; CUES, WORDS, OUTB = a[0], a[1], a[2]
LOG = a[a.index('--log') + 1] if '--log' in a else None
O = bpy.data.objects; sc = bpy.context.scene
C = json.load(open(CUES)); W = json.load(open(WORDS)); FPS = C.get('fps', 30); OFF = C.get('offset_f', 0)
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

def word_frame(w, n=1, end=False):
    k = 0
    for x in W:
        if norm(x['word']) == norm(w):
            k += 1
            if k == n: return int(round((x['end'] if end else x['start']) * FPS)) + OFF
    return None

def shot_at(f):
    for S, (f0, f1) in shots.items():
        if f0 <= f < f1: return S, f0, f1
    return None

roots = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
def find(S, who):
    return [o for o in roots if o.name.split('_')[0] == S and who.lower() in o.name.lower()]

def hw_of(c):
    face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
    return face.dimensions.x * 810 / 1024 if face else .43

# ---------- additive delta store ----------
D = {}
def add(o, path, idx, f, v):
    if o is None or abs(v) < 1e-7: return
    d = D.setdefault((o.name, path, idx), {}); d[f] = d.get(f, 0.0) + v

def wenv(f, a_, b_, att, rel, ease_out=1.0):
    """pose weight: 0 before a_-att, snap to 1 at a_ (ease-out), hold to b_, out over rel f"""
    if f < a_ - att or f > b_ + rel: return 0.0
    if f < a_: t = (f - (a_ - att)) / max(1, att); return 1 - (1 - t) ** 2
    if f <= b_: return 1.0
    t = (f - b_) / max(1, rel); return (1 - t) ** ease_out

def local_scale(o):
    return o.parent.matrix_world.to_scale().x if o.parent else 1.0

_PC = {}
def painted_centre(o):
    k = o.name
    if k not in _PC:
        im = beancard.image_of(o); vs = [v.co for v in o.data.vertices]
        lo = Vector([min(v[i] for v in vs) for i in range(3)]); hi = Vector([max(v[i] for v in vs) for i in range(3)]); c = (lo + hi) / 2
        if im is not None:
            ys, xs = np.nonzero(beancard.raw(im)[:, :, 3] > .5)
            if len(xs):
                ax = sorted(range(3), key=lambda i: lo[i] - hi[i])[:2]; iv = 2 if 2 in ax else max(ax); iu = [i for i in ax if i != iv][0]
                c[iu] = lo[iu] + (hi[iu] - lo[iu]) * float(xs.mean()) / im.size[0]; c[iv] = lo[iv] + (hi[iv] - lo[iv]) * float(ys.mean()) / im.size[1]
        _PC[k] = c
    return o.matrix_world @ _PC[k]
def to_parent_space(o, P):
    """world point -> o.location space (respects matrix_parent_inverse)"""
    pm = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None
    return (pm.inverted() @ P) if pm else P

PROF = {}
def prof(c):
    """per-character acting profile: how big and how fast this one moves"""
    if c.name not in PROF:
        r = random.Random(zlib.crc32(('narract' + re.sub(r'^S\d+_', '', c.name)).encode()))
        PROF[c.name] = dict(amp=r.uniform(.8, 1.25), rate=r.uniform(.85, 1.2), side=r.choice([-1, 1]), att=r.choice([1, 1, 2]))
    return PROF[c.name]

SLUMP = {}; MHOLD = json.loads(sc.get('move_hold', '[]'))
# (dur, hold, amp HW, anticipation f) from the mannerism catalogue (medians where 2-3 annotations); None = not measured yet
PRE = dict(belly_laugh=(26, 13, .29, 2), point=(20, 14, .84, 4), shrug=(24, 16, .6, 3), perk=(20, 16, .22, 4), puff=(46, 38, .08, 3),
           lean_in=(50, 37, .34, 2), nod=(22, 8, .18, 2), startle=(28, 24, .22, 1), arm_fling=(22, 14, 1.25, 2), palm_out=(12, 6, .72, 2),
           dismiss=(16, 10, 1.05, 2), wrist_flick=(12, 5, .72, 2), recoil=(11, 2, .23, 1), look_back=(24, 16, .43, 2),
           resolve=(14, 12, .12, 1), squint=(16, 6, .09, 2), grin_snap=(22, 18, .18, 1),
           # Q15 medians (18 videos, 263 beats): (duration, hold, amp, attack)
           head_tilt=(25, 7, .34, 12), hand_lift=(31, 13, .85, 12), hand_on_hip=(25, 7, .32, 12), palm_up=(25, 7, .64, 12),
           laugh_bob=(31, 13, .19, 12), arms_up=(37, 13, 1.17, 15))
FACEONLY = ('look_back', 'resolve', 'squint', 'grin_snap')
log = []

def act(c, kind, f0, f1, cue, rr):
    P = prof(c); HW = hw_of(c); g = cue.get('gain', 1.0) * P['amp'] * rr.uniform(.85, 1.15)
    lean = O[c.name + '_lean']; whole = O[c.name + '_whole']; hp = O.get(c.name + '_hp')
    s_l = local_scale(lean); hwl = HW / s_l                  # HW in lean-location units
    att = cue.get('att', P['att']); rel = cue.get('rel', rr.choice([2, 3, 4]))
    tops = [o for o in O if o.name.startswith(c.name + '_btop') and o.type == 'MESH']
    hands = {sd: O.get('%s_h3%s' % (c.name, sd)) for sd in ('-1', '1')}
    aps = {sd: O.get('%s_ap%s' % (c.name, sd)) for sd in ('-1', '1')}
    tgt = None
    if cue.get('target'):
        S = c.name.split('_')[0]; tt = find(S, cue['target'])
        tgt = tt[0] if tt else None
    def side_to(tg):
        if not tg: return cue.get('dir', P['side'])
        sc.frame_set(f0); d = lean.matrix_world.inverted() @ tg.matrix_world.translation
        return 1 if d.x > 0 else -1
    walking = any(not o.hide_render for o in O if o.name.startswith(c.name + '_wleg'))
    span = range(f0 - att - 1, f1 + rel + 2)
    def holding(h):
        # a hand that carries a prop (child-of constraint or a non-hand child) keeps its grip: acting never pulls it off the prop
        for o in O:
            if any(getattr(k, 'target', None) in (h, h.children[0] if h.children else None) for k in o.constraints): return True
        return any(m.type == 'MESH' and '_hand' not in m.name for m in h.children_recursive)
    def hand_to(sd, pose_world_fn, w_fn):
        h = hands.get(sd)
        if not h or holding(h): return
        for f in span:
            w = w_fn(f)
            if w <= 0: continue
            sc.frame_set(f); Pw = pose_world_fn(f)
            # the visible hand mesh sits off the _h3 origin (rig gotcha): aim the MESH centre at the pose, move _h3 by the same delta
            hm = [m for m in h.children_recursive if m.type == 'MESH' and '_hand' in m.name and not m.hide_render and '_SHW' not in m.name]
            if hm:
                mc = painted_centre(hm[0])      # the drawn mitten, not the card: its canvas is mostly empty, .3 HW above the mitten
                Pw = Pw - (mc - h.matrix_world.translation)
            tgt_l = to_parent_space(h, Pw); cur = h.location.copy()
            for i in range(3): add(h, 'location', i, f, w * (tgt_l[i] - cur[i]))
    def ap_world(sd, f):
        sc.frame_set(f); return aps[sd].matrix_world.translation.copy() if aps.get(sd) else lean.matrix_world.translation.copy()
    def card_axes(f):
        sc.frame_set(f); m = lean.matrix_world.to_3x3().normalized(); return m.col[0].normalized(), m.col[2].normalized()
    if kind == 'belly_laugh':
        # Q15 (Rick 01-18, 263 mannerism examples, Dec 21): the belly laugh is a WHOLE-TORSO rock and bounce under a held grin,
        # one 'ha' peak every 4-6 f (irregular), head thrown back and held; the belly never scales or jiggles on its own.
        peaks = []; t_ = f0 + att
        while t_ < f1 - 2: peaks.append(t_); t_ += rr.randint(4, 6)
        def ha(f):      # each 'ha': up in 1-2 f (snap), down over 3 f
            v = 0.0
            for k, pk in enumerate(peaks):
                d = f - pk
                if -2 <= d < 0: v = max(v, (d + 2) / 2)
                elif 0 <= d <= 3: v = max(v, 1 - d / 3)
            return v
        side_of = {pk: (1 if k % 2 else -1) for k, pk in enumerate(peaks)}
        for f in span:
            w = wenv(f, f0, f1, att, rel + 4, 1.5)
            if w <= 0: continue
            pk = max([p_ for p_ in peaks if p_ <= f + 2] or [peaks[0] if peaks else f0])
            dec = .6 + .4 * math.exp(-max(0, (f - f0) / FPS) * .8)
            add(lean, 'rotation_euler', 1, f, w * g * (.05 * side_of.get(pk, 1) * ha(f) * dec - .06 * P['side']))   # rock + lean back
            add(lean, 'location', 2, f, w * g * .06 * hwl * ha(f) * dec)                                         # torso bounces
            if hp:
                # catalog 01/638 + 05/130: head and chest roll back .24-.34 HW, held ~13 f
                add(hp, 'location', 2, f, w * g * .08 * hwl / max(local_scale(hp) / s_l, 1e-6))                 # head thrown up/back, held
                add(hp, 'rotation_euler', 1, f, w * g * (-.2 * P['side'] - .03 * ha(f)))
        def belly(sd):
            def fn(f):      # belly = below the shoulder root, a little toward the middle (card bbox includes empty canvas: don't use it)
                x, z = card_axes(f); return ap_world(sd, f) - z * (.62 * HW) - x * (float(sd) * .08 * HW)
            return fn
        # catalog: one hand folds ACROSS the belly; the other also holds the belly or sweeps out (05/130)
        near = rr.choice(['-1', '1']); far = '1' if near == '-1' else '-1'
        hand_to(near, belly(near), lambda f: wenv(f, f0 + rr.randint(0, 2), f1, rr.choice([3, 4, 5]), rel + 2))
        if rr.random() < .5: hand_to(far, belly(far), lambda f: wenv(f, f0 + rr.randint(1, 3), f1, rr.choice([3, 4, 5]), rel + 2))
        else:
            def sweep(f):
                x, z = card_axes(f); return ap_world(far, f) + x * (float(far) * .6 * HW) - z * (.15 * HW)
            hand_to(far, sweep, lambda f: wenv(f, f0 + rr.randint(1, 3), f1, 2, rel + 2))
    elif kind in ('point', 'knock'):
        sgn = side_to(tgt); sd = '1' if sgn > 0 else '-1'
        if not hands.get(sd): sd = '-1' if sd == '1' else '1'
        reach = rr.uniform(.78, .95) * HW; up = rr.uniform(.05, .2) * HW
        n = cue.get('n_knocks', 3); kf = sorted(cue.get('knock_frames', [f0 + int(i * max(4, (f1 - f0) / max(1, n))) for i in range(n)]))
        def pose(f):
            x, z = card_axes(f); base = ap_world(sd, f)
            p = base + x * (sgn * reach) + z * up
            if kind == 'knock':
                k = min((abs(f - q), q) for q in kf)[1]; dt = f - k
                rap = {-2: .25, -1: .7, 0: 1.0, 1: .45, 2: .15}.get(dt, 0)
                p = base + x * (sgn * reach * (.7 + .3 * rap)) + z * (.05 * HW)
            return p
        hand_to(sd, pose, lambda f: wenv(f, f0, f1, rr.choice([4, 5, 6]) if kind == 'knock' else att + 2, rr.choice([1, 2])))
        for f in span:   # body follows the arm a little (whole-body cohesion)
            w = wenv(f, f0, f1, att + 2, 3)
            if w > 0: add(lean, 'rotation_euler', 1, f, w * g * .05 * sgn)
        if kind == 'point':   # anticipation: a 4 f compression dip before the thrust (catalog 10/617), snaps back up on the stress
            for k_, v_ in {-4: .4, -3: .8, -2: 1.0, -1: .6, 0: .2}.items():
                add(lean, 'location', 2, f0 + k_, -g * .04 * hwl * v_)
    elif kind == 'shrug':
        for f in span:
            w = wenv(f, f0, f1, att, rel)
            if w <= 0: continue
            for sd in ('-1', '1'):
                if aps.get(sd): add(aps[sd], 'location', 2, f, w * g * .07 * hwl)
            if hp: add(hp, 'location', 2, f, -w * g * .04 * hwl)
        for sd in ('-1', '1'):
            def fn(f, sd=sd):
                x, z = card_axes(f); return ap_world(sd, f) + x * (float(sd) * .55 * HW) + z * (-.05 * HW)
            hand_to(sd, fn, lambda f: wenv(f, f0 + rr.randint(0, 1), f1, att + 1, rel))
    elif kind in ('slump', 'sneak', 'perk', 'puff', 'lean_in', 'heave', 'tiptoe'):
        k = SLUMP.get(c.name, 0) + 1 if kind == 'slump' else 1
        if kind == 'slump': SLUMP[c.name] = k
        sgn = side_to(tgt) if kind in ('lean_in', 'heave') else (P['side'] if kind == 'sneak' else 0)
        SPEC = dict(slump=(-.05 * k, .05 * k, -.05, 0, 0), sneak=(-.07, .1, -.04, 0, 0), perk=(.06, 0, .03, .1, 0),
                    puff=(.03, -.04, .02, 0, .08), lean_in=(-.02, .16, .03, 0, 0), heave=(-.05, .28, 0, 0, 0), tiptoe=(0, 0, .02, .08, 0))
        dz, rot, hz_, hop, wide = SPEC[kind]
        for f in span:
            w = wenv(f, f0, f1, att, rel)
            if w <= 0: continue
            wob = 1 + .04 * math.sin((f - f0) * .9 * P['rate'])      # a live hold, never a frozen pose
            add(lean, 'location', 2, f, w * g * dz * hwl * wob)
            add(lean, 'rotation_euler', 1, f, w * g * rot * (sgn or 1) * (1 if kind != 'slump' else P['side']) * wob)
            if hp: add(hp, 'location', 2, f, w * g * hz_ * hwl)
            if hop and not walking:
                hw_w = HW / local_scale(whole)
                bump = hop if kind == 'tiptoe' else hop * max(0, 1 - abs(f - f0) / 4)
                add(whole, 'location', 2, f, w * g * bump * hw_w)
            if wide:
                for o in tops: add(o, 'scale', 0, f, w * g * wide)
    elif kind in ('nod', 'headshake'):
        if not hp: return
        n = cue.get('times', 1 if kind == 'nod' else rr.choice([2, 3])); per = rr.choice([5, 6, 7])
        for f in span:
            if f < f0 or f > f0 + n * per + 2: continue
            t = (f - f0) / per; v = math.sin(math.pi * t) if kind == 'nod' else math.sin(2 * math.pi * t)
            dec = max(0, 1 - t / (n + .5))
            if kind == 'nod': add(hp, 'location', 2, f, -g * .18 * hwl * abs(v) * dec)   # catalog 07/348: .18 HW
            else: add(hp, 'rotation_euler', 1, f, g * .12 * v * dec)
    elif kind == 'startle':
        hw_w = HW / local_scale(whole)
        for f in span:
            if walking: break
            dt = f - f0
            hop = {0: .1, 1: .22, 2: .18, 3: .1, 4: .04}.get(dt, 0) * g
            add(whole, 'location', 2, f, hop * hw_w)
            w = wenv(f, f0, f1, 1, rel + 2)
            add(lean, 'rotation_euler', 1, f, -w * g * .1 * P['side'])
            if hp: add(hp, 'location', 2, f, w * g * .05 * hwl)
        for sd in ('-1', '1'):
            def fn(f, sd=sd):
                x, z = card_axes(f); return ap_world(sd, f) + x * (float(sd) * .45 * HW) + z * (.35 * HW)
            hand_to(sd, fn, lambda f: wenv(f, f0, min(f1, f0 + 8), 1, rr.choice([3, 4])))
    elif kind == 'head_tilt':        # Q15: head 19.5 deg in the card plane, shoulders/torso follow ~1/4, hold, ease back
        d_ = cue.get('dir', rr.choice([-1, 1]))
        for f in span:
            w = wenv(f, f0, f1, att, rel)
            if w <= 0: continue
            if hp: add(hp, 'rotation_euler', 1, f, w * g * .34 * d_)
            add(lean, 'rotation_euler', 1, f, w * g * .05 * d_)
    elif kind == 'laugh_bob':        # Q15: one chuckle, torso dips and rocks once, head bobs .19 HW, damped return
        d_ = rr.choice([-1, 1])
        for f in span:
            w = wenv(f, f0, f1, att, rel, 1.5)
            if w <= 0: continue
            bob = math.sin(math.pi * min(1, max(0, (f - f0 + att) / max(1, f1 - f0 + att))))
            add(lean, 'location', 2, f, -w * g * .05 * hwl * bob)
            add(lean, 'rotation_euler', 1, f, w * g * .08 * d_ * bob)
            if hp: add(hp, 'location', 2, f, w * g * .06 * hwl * bob)
    elif kind in ('hand_lift', 'hand_on_hip', 'palm_up'):
        free = [sd for sd in ('-1', '1') if hands.get(sd) and not holding(hands[sd])]
        if not free: print('NARRACT %s skipped on %s: both hands hold props' % (kind, c.name)); return
        sd = cue.get('side') if cue.get('side') in free else rr.choice(free)
        U = dict(hand_lift=(.25, .45), hand_on_hip=(-.7, .3), palm_up=(-.35, .6))[kind]
        def mp(f):
            x, z = card_axes(f); return ap_world(sd, f) + z * (U[0] * HW) + x * (float(sd) * U[1] * HW)
        hand_to(sd, mp, lambda f: wenv(f, f0, f1, att, rel))
        for f in span:
            w = wenv(f, f0, f1, att, rel)
            if w > 0: add(lean, 'rotation_euler', 1, f, -w * g * .02 * float(sd))
    elif kind in ('arm_fling', 'arms_up', 'palm_out', 'dismiss', 'wrist_flick'):
        if kind == 'arms_up': kind = 'arm_fling'
        sgn = side_to(tgt)
        if kind == 'arm_fling':      # both hands overhead, eyes squeezed (face), asymmetric fold on the way down (02/790)
            for k_, sd in enumerate(('-1', '1')):
                def up(f, sd=sd):
                    x, z = card_axes(f); return ap_world(sd, f) + z * (1.0 * HW) + x * (float(sd) * .25 * HW)
                hand_to(sd, up, lambda f, k_=k_: wenv(f, f0, f1 + 3 * k_, 2, rel + 2 * k_))
        else:
            sd = '1' if sgn > 0 else '-1'
            if not hands.get(sd) or holding(hands[sd]): sd = '-1' if sd == '1' else '1'
            if kind == 'palm_out':   # reach across to the target, then the elbow folds and the hand tucks to the belly (03/594)
                mid = f0 + max(2, (f1 - f0) // 2)
                def pp(f):
                    x, z = card_axes(f); b = ap_world(sd, f)
                    return b + x * (sgn * .72 * HW) if f < mid else b - z * (.6 * HW) - x * (float(sd) * .1 * HW)
                hand_to(sd, pp, lambda f: wenv(f, f0, f1, 2, rel))
            elif kind == 'dismiss':  # tucked hand swings out to its own side, 1.05 HW travel (03/622)
                def dp(f):
                    x, z = card_axes(f); return ap_world(sd, f) + x * (float(sd) * .8 * HW) - z * (.2 * HW)
                hand_to(sd, dp, lambda f: wenv(f, f0, f1, 2, rel))
            else:                    # wrist_flick: arm folds up past the ear, other arm stays low (11/154)
                def wp(f):
                    x, z = card_axes(f); return ap_world(sd, f) + z * (.55 * HW) + x * (float(sd) * .15 * HW)
                hand_to(sd, wp, lambda f: wenv(f, f0, f1, 2, 2))
        for f in span:
            w = wenv(f, f0, f1, 2, 3)
            if w > 0: add(lean, 'rotation_euler', 1, f, w * g * .04 * (sgn if kind != 'arm_fling' else -P['side']))
    elif kind == 'recoil':           # head tips back in 1 f, then straightens (10/623: 11 f, 2 f hold)
        for f in span:
            w = wenv(f, f0, f1, 1, rel)
            if w <= 0: continue
            if hp: add(hp, 'rotation_euler', 1, f, -w * g * .18 * P['side'])
            if hp: add(hp, 'location', 2, f, w * g * .05 * hwl)
            add(lean, 'rotation_euler', 1, f, -w * g * .06 * P['side'])
    elif kind == 'move':
        R = cue['recipe']; sg = side_to(tgt) if tgt else cue.get('dir', P['side']); hpw = hp
        # anchors: offset from the head pivot or from the hand's own shoulder, (dx outward, dz up) in HW
        HEAD = dict(chin=(.12, .02), mouth=(.16, .14), cheek=(.42, .22), temple=(.46, .45), brow=(.2, .52), top=(.1, .95), ear=(.5, .35))
        SHO = dict(belly=(-.12, -.62), hip=(.12, -.72), chest=(-.16, -.25), side=(.1, -.95), up=(.2, .95), out=(.95, .05))
        ph = R.get('phases') or [dict(at=0, parts=R['parts'])]; att_ = R.get('attack', att); rel_ = R.get('release', rel); ant = R.get('antic', 0)
        n_ = len(ph); st = [f0 + int(x['at']) for x in ph] + [f1 + 1]
        def weights(f, dl):          # weight of every phase pose at frame f: snap from pose to pose, hold, one release at the end
            f = f - dl; w = [0.0] * n_
            if f <= f0 - att_:
                if ant and f0 - att_ - ant < f < f0 - att_: w[0] = -.22 * math.sin(math.pi * (f - (f0 - att_ - ant)) / ant)
                return w
            if f > f1 + rel_: return w
            if f > f1: w[-1] = (1 - (f - f1) / max(1, rel_)) ** 2; return w
            k = max([i for i in range(n_) if f >= st[i] - (att_ if i else 0)] or [0])
            t = min(1.0, (f - (st[k] - att_)) / max(1, att_)); t = 1 - (1 - max(0.0, t)) ** 2
            w[k] = t
            if k: w[k - 1] = 1 - t
            return w
        def beat(f, v):              # repeats: {n, period, depth}: re-accents the held pose, each one a little smaller
            b = v.get('beat')
            if not b or f < f0: return 1.0
            i = (f - f0) / b['period']
            return 1.0 if i >= b.get('n', 2) else 1 - b.get('depth', .4) * (.75 ** int(i)) * math.sin(math.pi * (i % 1.0))
        names = sorted({q for x in ph for q in x['parts']}); span = range(f0 - att_ - ant - 6, f1 + rel_ + 12)
        for part in names:
            pv = [x['parts'].get(part) for x in ph]; dl = next((v.get('delay', 0) for v in pv if v), 0)
            def total(f, key): return sum(w * v.get(key, 0) * beat(f, v) for w, v in zip(weights(f, dl), pv) if v)
            if part in ('head', 'torso'):
                o = hpw if part == 'head' else lean
                if not o: continue
                u = hwl / max(local_scale(o) / s_l, 1e-6) if part == 'head' else hwl
                for f in span:
                    add(o, 'rotation_euler', 1, f, g * math.radians(total(f, 'tilt')) * sg)
                    add(o, 'location', 2, f, g * total(f, 'dz') * u); add(o, 'location', 0, f, g * total(f, 'dx') * u * sg)
            elif part == 'shoulders':
                for sd in ('-1', '1'):
                    if aps.get(sd):
                        for f in span: add(aps[sd], 'location', 2, f, g * total(f, 'dz') * hwl)
            elif part in ('hand_a', 'hand_b'):
                # a hand that lands ON the body or face must be the camera-side one, else the body hides it; hand_b is the other
                sc.frame_set(f0); cp = sc.camera.matrix_world.translation; dist = {q: (ap_world(q, f0) - cp).length for q in ('-1', '1') if aps.get(q)}
                on_body = any(v and (v['to'] in HEAD or v['to'] in ('belly', 'hip', 'chest')) for x in ph for q, v in x['parts'].items() if q.startswith('hand_a'))
                a_sd = min(dist, key=dist.get) if on_body and len(dist) == 2 and abs(dist['1'] - dist['-1']) > .05 * HW else ('1' if sg > 0 else '-1')
                want = a_sd if part == 'hand_a' else ('-1' if a_sd == '1' else '1'); h = hands.get(want)
                if not h or holding(h): print('NARRACT move', cue.get('move'), part, 'keeps its prop'); continue
                def pose(f, sd=want):
                    x, z = card_axes(f); W_ = [max(0.0, w) if v else 0.0 for w, v in zip(weights(f, dl), pv)]; tw = sum(W_) or 1.0; P_ = Vector()
                    for w, v in zip(W_, pv):
                        if not w: continue
                        a_ = v['to']; on_head = a_ in HEAD and hpw
                        ox, oz = HEAD[a_] if a_ in HEAD else SHO[a_]
                        c_ = hpw.matrix_world.translation if on_head else ap_world(sd, f)
                        ddx, ddz = float(sd) * (ox + v.get('dx', 0)), oz + v.get('dz', 0) * beat(f, v)
                        if on_head:              # the head tilts and drops in the same act: the hand stays on the face
                            hd = lambda key: g * sum(q_ * (y_['parts'].get('head') or {}).get(key, 0) for q_, y_ in zip(weights(f, 0), ph))
                            th = math.radians(hd('tilt')) * sg; ddx, ddz = ddx * math.cos(th) + ddz * math.sin(th), ddz * math.cos(th) - ddx * math.sin(th) + hd('dz')
                        p_ = c_ + x * (ddx * HW) + z * (ddz * HW)
                        if on_head or a_ in ('belly', 'hip', 'chest'):          # in front of the body and face cards, same place on screen
                            cm_ = sc.camera.matrix_world; ax_ = -cm_.to_3x3().col[2].normalized(); cp_ = cm_.translation
                            near_ = min((o.matrix_world.translation - cp_).dot(ax_) for o in tops + [hpw] + [q_ for q_ in c.children_recursive if q_.type == 'MESH' and ('_d_' in q_.name or q_.name.endswith('_head')) and not q_.hide_render] if o) - .1 * HW
                            dep = (p_ - cp_).dot(ax_)
                            if dep > near_: p_ = cp_ + (p_ - cp_) * (near_ / dep)
                        P_ += (w / tw) * p_
                    return P_
                if on_body or any(v and v['to'] in HEAD for v in pv): MHOLD.append([c.name, want, f0, f1])   # limbroot must not move a hand that touches the body
                hand_to(want, pose, lambda f: min(1.0, sum(max(0.0, w) for w, v in zip(weights(f, dl), pv) if v)))
        log.append(dict(ch=c.name, act='move:' + cue.get('move', '?'), f0=f0, f1=f1, word=cue.get('at'), gain=round(g, 2))); return
    elif kind in FACEONLY:
        print('NARRACT %s is a face/turn act: track C expression cards (or turnsync for look_back) carry it; skipped' % kind); return
    else:
        if kind != 'talk': print('NARRACT unknown act', kind)   # talk is done by talk.py (face cards)
        return
    log.append(dict(ch=c.name, act=kind, f0=f0, f1=f1, word=cue.get('at'), gain=round(g, 2)))

for i, cue in enumerate(C['cues']):
    f0 = cue.get('f0') if 'f0' in cue else word_frame(cue['at'], cue.get('n', 1))
    if f0 is None: print('NARRACT skip (word not found)', cue); continue
    f1 = cue.get('f1') if 'f1' in cue else (word_frame(cue['to'], cue.get('n_to', 1), end=True) if cue.get('to') else word_frame(cue['at'], cue.get('n', 1), end=True))
    if 'to' not in cue and 'f1' not in cue and cue['act'] in PRE:     # Rick's measured duration, not the word length
        f1 = f0 + PRE[cue['act']][1]     # the held pose; snap-in (1-2 f) and release come on top (Rick never eases in)
    f1 = max(f1 or f0 + 6, f0 + cue.get('min_hold', min(6, PRE.get(cue['act'], (0, 6))[1])))
    sh = shot_at(f0)
    if not sh: print('NARRACT skip (no shot on screen at f%d)' % f0, cue.get('at')); continue
    S, s0, s1 = sh; f1 = min(f1, s1 - 1)
    if cue.get('clip_f'): f1 = min(f1, cue['clip_f'] - cue.get('rel', 4) - 1)   # every key (incl. the release) ends before the cut
    cs = find(S, cue['who'])
    if not cs: print('NARRACT skip (%s not in %s)' % (cue['who'], S), cue.get('at')); continue
    for c in cs[:cue.get('max', 1)]:
        rr = random.Random(zlib.crc32(('%s|%s|%d|%d' % (c.name, cue['act'], i, f0)).encode()))
        act(c, cue['act'], f0 + rr.randint(-1, 1), f1, cue, rr)

# ---------- apply all deltas once (bases read before any insert) ----------
n_keys = 0
for (on, path, idx), d in D.items():
    o = O[on]
    if not o.animation_data: o.animation_data_create()
    A = o.animation_data.action or bpy.data.actions.new(on + 'Action'); o.animation_data.action = A
    fc = A.fcurves.find(path, index=idx)
    static = getattr(o, path)[idx]
    fr = sorted(d); lo, hi = fr[0] - 1, fr[-1] + 1
    base = {f: (fc.evaluate(f) if fc and len(fc.keyframe_points) else static) for f in range(lo, hi + 1)}
    fc = fc or A.fcurves.new(path, index=idx)
    for f in range(lo, hi + 1):
        kp = fc.keyframe_points.insert(f, base[f] + d.get(f, 0.0), options={'FAST'}); kp.interpolation = 'LINEAR'; n_keys += 1
    fc.update()
print('NARRACT %d acts on %d characters, %d curves, %d keys' % (len(log), len({x['ch'] for x in log}), len(D), n_keys))
for x in log: print('  ', x)
if LOG: json.dump(dict(acts=log, profiles=PROF), open(LOG, 'w'), indent=1)
sc['move_hold'] = json.dumps(MHOLD)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUTB); print('NARRACT_OK', OUTB)
