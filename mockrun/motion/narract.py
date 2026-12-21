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

  python bpyrun.py -- X.blend narract.py CUES.json WORDS.json OUT.blend [--log OUT.json]
  CUES.json: {"fps":30, "offset_f":0, "cues":[{"at":"laughed", "to":"shook.", "act":"belly_laugh", "who":"shopman", "target":"monk"}, ...]}
     at/to: a word (case/punctuation-insensitive), optional "n" picks the n-th occurrence (1-based); "f0"/"f1" may give frames instead.
     who:   substring of the character root name (S08_shopman -> "shopman"); the character must be in the shot on screen.
     gain:  optional amplitude multiplier.  clip_f: last frame the act may touch (a cut); the release ends before it.
  Source cue list for Lisbon: the lead's mockrun-2026-12-19/lead/plan/lisbon_cues_lead.json (branch rnzi6r); acting/lisbon_cues.json is the first draft.
"""
import bpy, sys, os, re, json, math, random, zlib
from mathutils import Vector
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

SLUMP = {}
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
                mc = sum((hm[0].matrix_world @ Vector(v) for v in hm[0].bound_box), Vector()) / 8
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
                add(hp, 'location', 2, f, w * g * .06 * hwl / max(local_scale(hp) / s_l, 1e-6))                 # head thrown up/back, held
                add(hp, 'rotation_euler', 1, f, w * g * (-.12 * P['side'] - .03 * ha(f)))
        def belly(sd):
            def fn(f):      # belly = below the shoulder root, a little toward the middle (card bbox includes empty canvas: don't use it)
                x, z = card_axes(f); return ap_world(sd, f) - z * (.62 * HW) - x * (float(sd) * .08 * HW)
            return fn
        for sd in ('-1', '1'):
            if rr.random() < .85: hand_to(sd, belly(sd), lambda f: wenv(f, f0 + rr.randint(0, 2), f1, rr.choice([3, 4, 5]), rel + 2))
    elif kind in ('point', 'knock'):
        sgn = side_to(tgt); sd = '1' if sgn > 0 else '-1'
        if not hands.get(sd): sd = '-1' if sd == '1' else '1'
        reach = rr.uniform(.85, 1.05) * HW; up = rr.uniform(.05, .2) * HW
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
        n = cue.get('times', rr.choice([1, 2]) if kind == 'nod' else rr.choice([2, 3])); per = rr.choice([5, 6, 7])
        for f in span:
            if f < f0 or f > f0 + n * per + 2: continue
            t = (f - f0) / per; v = math.sin(math.pi * t) if kind == 'nod' else math.sin(2 * math.pi * t)
            dec = max(0, 1 - t / (n + .5))
            if kind == 'nod': add(hp, 'location', 2, f, -g * .06 * hwl * abs(v) * dec)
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
    else:
        if kind != 'talk': print('NARRACT unknown act', kind)   # talk is done by talk.py (face cards)
        return
    log.append(dict(ch=c.name, act=kind, f0=f0, f1=f1, word=cue.get('at'), gain=round(g, 2)))

for i, cue in enumerate(C['cues']):
    f0 = cue.get('f0') if 'f0' in cue else word_frame(cue['at'], cue.get('n', 1))
    if f0 is None: print('NARRACT skip (word not found)', cue); continue
    f1 = cue.get('f1') if 'f1' in cue else (word_frame(cue['to'], cue.get('n_to', 1), end=True) if cue.get('to') else word_frame(cue['at'], cue.get('n', 1), end=True))
    f1 = max(f1 or f0 + 6, f0 + cue.get('min_hold', 6))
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
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUTB); print('NARRACT_OK', OUTB)
