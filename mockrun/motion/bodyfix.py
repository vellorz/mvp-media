"""bodyfix.py (track M, fixes 9 + 11, mock run Dec 19 2026). Whole-body motion and never-idle, as authored pose beats (no noise).
FIX 11 (body cohesion): every upper-body gesture burst (head/shoulder/hand motion relative to the hips) gets the lower body with it:
  * hips DIP: _whole scale z anticipates down ~DIP (feet stay planted: _whole's origin is at the soles), overshoots 1 + DIP/3, settles
    (volume kept: x/y scale 1/sqrt(z)); _lean origin moves with it, so hips/shoulders/head all ride the dip;
  * weight shift: the torso (_lean) tilts TILT deg around the camera axis TOWARD the gesture side, with a small opposite anticipation
    ANT f before, an overshoot on arrival, and it HOLDS the new weight (Rick: snap/arc then hold) until the next beat or SETTLE f.
FIX 9 (never idle): inside any run of > IDLEMAX f where nothing on the character moves, add a breath/weight beat every BEAT f
  (alternating tilt +-IDLETILT deg and a .5 % rise, 4 f ease then hold). Beats are spaced >= 18 f (Rick listeners hold 9-16 f then
  react; background figures do not bounce): authored pose changes, not a loop.
Hands that are in contact with a prop/set piece (handprop episodes, --contacts JSON) are world-locked over the edited frames, so the
fix never makes a grip slide (BUILD_ORDER I.3: grips keyed last).
  blender -b X.blend -P bodyfix.py -- PROBE.json OUT.blend [CONTACTS.json]   env SHOTS, CHARS, DIP (.025), TILT (3.0), ANT (2),
  SETTLE (6), IDLEMAX (6, Q3 Rick p90), BEAT (24), IDLETILT (1.2), MOVE (.012 HW/f), BODYFIX=0 off, NOCOH=1 / NOIDLE=1 to skip a part
Run AFTER walkrig/walkarms/walkphase_fix and gesture passes, BEFORE snaphold / grips / headpass fit.
"""
import bpy, sys, os, json, math, statistics as st
from mathutils import Vector, Quaternion, Euler
a = sys.argv[sys.argv.index('--') + 1:]; PROBE, OUT = a[0], a[1]; CJ = a[2] if len(a) > 2 else None
E = os.environ.get; O = bpy.data.objects; sc = bpy.context.scene
DIP = float(E('DIP', .025)); TILT = math.radians(float(E('TILT', 3.0))); ANT = int(E('ANT', 2)); SETTLE = int(E('SETTLE', 6))
# IDLEMAX LOCKED Dec 20 from Q3: Rick idle p90 6 f incl. face, body 9 f
IDLEMAX = int(E('IDLEMAX', 6)); BEAT = int(E('BEAT', 24)); IDLETILT = math.radians(float(E('IDLETILT', 1.2))); MOVE = float(E('MOVE', .012)); FOLGAIN = float(E('FOLGAIN', .22)); FOLMAX = float(E('FOLMAX', .05))
ONLY = set(filter(None, E('SHOTS', '').split(','))); CHS = set(filter(None, E('CHARS', '').split(',')))
P = json.load(open(PROBE)); SH = P['shots']
# PER-CHARACTER MOTION PROFILE (owner Dec 19 22:35Z: "no pre-planned approach, every character has his own fluid motions").
# Each character draws its own tempo/amplitude/weight from a seeded distribution; every beat then jitters again, so no two
# characters and no two beats share a curve. Ranges INFERRED until track Q's per-character Rick spread lands; RANGES env
# (JSON {"tilt":[lo,hi],...}) replaces them with the measured p10..p90.
import zlib, random
RANGES = dict(tilt=[.55, 1.6], dip=[.5, 1.6], ant=[1, 3], settle=[4, 10], over=[1.0, 1.3], keep=[.35, .85], beat=[18, 40],
              jit_amp=[.12, .30], jit_t=[0, 2])
RANGES.update(json.loads(E('RANGES', '{}')))
def profile(ch):
    r = random.Random(zlib.crc32(ch.encode()) ^ int(E('SEED', 0)))
    u = lambda k: RANGES[k][0] + (RANGES[k][1] - RANGES[k][0]) * r.random()
    return dict(tilt=u('tilt'), dip=u('dip'), ant=int(round(u('ant'))), settle=int(round(u('settle'))), over=u('over'), keep=u('keep'),
                beat=int(round(u('beat'))), jit_amp=u('jit_amp'), jit_t=int(round(u('jit_t'))), side=r.choice((-1, 1)), rnd=r)
contacts = {}
if CJ and os.path.exists(CJ):
    import re
    C = json.load(open(CJ))
    for f, rec in C['frames'].items():
        for h, r in rec.items():
            m = re.search(r'^(.*?)_h3?(-?1)_hand', h)
            if m and r['near'] and r['near'][0][1] / C['hw'].get(m.group(1), .3) <= .05: contacts.setdefault((m.group(1), m.group(2)), set()).add(int(f))
def fc_get(o, path, i):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    return o.animation_data.action.fcurves.find(path, index=i) or o.animation_data.action.fcurves.new(path, index=i)
def key(fc, f, v):
    kp = fc.keyframe_points.insert(f, v, options={'REPLACE', 'FAST'})
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v)
    kp.interpolation = 'BEZIER'; kp.easing = 'AUTO'; return kp
def smooth(x, w=2): return [st.mean(x[max(0, i - w):i + w + 1]) for i in range(len(x))]
def campose(f):
    m = P['cam'].get(str(f)) or P['cam'].get(f)
    R = [r[:3] for r in m[:3]]
    return Vector((R[0][0], R[1][0], R[2][0])), -Vector((R[0][2], R[1][2], R[2][2]))   # right, forward
plans = []   # (ch, beats=[(frame, dip, tilt)], frames range)
for ch, c in sorted(P['chars'].items()):
    S = c['shot']
    if (ONLY and S not in ONLY) or (CHS and ch not in CHS) or E('BODYFIX', '1') == '0': continue
    F = {int(k): v for k, v in c['frames'].items()}; s0, s1 = SH[S]
    walk = {f for w0, w1, *_ in c['walkspans'] for f in range(w0 - 3, w1 + 4)}
    fr = [f for f in range(s0, s1 + 1) if f in F and F[f]['vis'] and f not in walk]
    if len(fr) < 10: continue
    sh = [math.dist(F[f]['sh-1'][:2], F[f]['sh1'][:2]) for f in fr if F[f].get('sh-1') and F[f].get('sh1')]
    HW = 2.0 * st.median(sh) if sh and st.median(sh) > 1e-3 else .4
    def rel(f, k):
        p = F[f].get(k); h = F[f]['lean'] or F[f]['root']
        return Vector(p) - Vector(h) if p else None
    U = [0.0]
    for f in fr[1:]:
        if f - 1 not in F: U.append(0); continue
        v = [(rel(f, k) - rel(f - 1, k)).length for k in ('head', 'sh-1', 'sh1', 'hand-1', 'hand1') if rel(f, k) is not None and rel(f - 1, k) is not None]
        U.append(sum(v) / len(v) / HW if v else 0)
    Us = smooth(U)
    beats = []
    if E('NOCOH', '0') != '1':   # gesture bursts
        i = 0
        while i < len(fr):
            if Us[i] > MOVE:
                j = i
                while j + 1 < len(fr) and (Us[j + 1] > MOVE or (j + 4 < len(fr) and max(Us[j + 1:j + 4]) > MOVE)): j += 1
                s, e = fr[i], fr[j]
                right, _ = campose(s)
                disp = Vector()
                for k in ('hand-1', 'hand1'):
                    if rel(e, k) is not None and rel(s, k) is not None: disp += rel(e, k) - rel(s, k)
                lat = disp.dot(right) / HW
                amt = max(.35, min(1.0, (abs(lat) + sum(Us[i:j + 1]) * .5) / .4))
                sgn = 1 if lat >= 0 else -1
                beats.append(('g', s, e, amt, sgn)); i = j + 1
            else: i += 1
    if E('NOIDLE', '0') != '1':   # idle runs: nothing moves and no planned gesture beat
        busy = {f for b in beats for f in range(b[1] - ANT, b[2] + SETTLE + 1)}
        run = []
        for idx, f in enumerate(fr):
            still = Us[idx] < .004 and f not in busy
            if still: run.append(f)
            if (not still or idx == len(fr) - 1) and len(run) > IDLEMAX:
                pr = profile(ch); rr = random.Random(zlib.crc32((ch + str(run[0])).encode())); g = run[0] + rr.randint(2, 5); k = 0
                while g < run[-1] - 3:          # Rick body idle p90 9 f (Q3): a small beat every 5-9 f, irregular (Q9a: no equal holds)
                    beats.append(('i', g, g + 4, rr.uniform(.6, 1.1), 1 if rr.random() < .55 else -1)); k += 1
                    g += rr.randint(5, 9)
                run = []
            elif not still: run = []
    # FOLLOW: hips (_lean pivot) carry part of the hands' travel, lagged LAG f, clamped; legs (cards under _whole) stay planted
    pr = profile(ch); fol = {}
    if E('NOFOLLOW', '0') != '1':
        right, fwd = campose(fr[0])
        hx = {}
        for f in fr:
            v = [rel(f, k) for k in ('hand-1', 'hand1') if rel(f, k) is not None]
            if v: hx[f] = sum(v, Vector()) / len(v)
        if hx:
            base = Vector([st.median([hx[f][i] for f in hx]) for i in range(3)])
            lag = 1 + int(pr['jit_t']); gain = FOLGAIN * pr['tilt']
            raw = {f: (hx[f] - base) for f in hx}
            for f in fr:
                g = f - lag
                if g not in raw: continue
                d = raw[g] * gain; d.z = 0
                d = right * d.dot(right) + fwd * (.3 * d.dot(fwd))
                if d.length > FOLMAX * HW: d = d.normalized() * FOLMAX * HW
                d.z = -.4 * d.length
                fol[f] = d
            # smooth 5 f so the hips ease, not jitter
            ks = sorted(fol); sm = {}
            for f in ks:
                w = [fol[g] for g in range(f - 2, f + 3) if g in fol]; sm[f] = sum(w, Vector()) / len(w)
            fol = sm
    if beats or fol: plans.append((ch, S, sorted(beats, key=lambda b: b[1]), (fr[0], fr[-1]), HW, fol))
# ---- apply: compute world-locked hand positions first, then key whole scale + lean tilt, then re-lock hands ----
log = []
need = sorted({f for ch, S, beats, (a0, a1), HW, fol in plans for b in beats for f in range(max(a0, b[1] - ANT - 12), min(a1, b[2] + SETTLE + 14) + 1)} | {f for p_ in plans for f in p_[5]})
lock = {}
for f in need:
    sc.frame_set(f)
    for ch, S, beats, rng, HW, fol in plans:
        for sd in ('-1', '1'):
            if f in contacts.get((ch, sd), ()):
                h = O.get(ch + '_h3' + sd)
                if h: lock[(h.name, f)] = h.matrix_world.translation.copy()
for ch, S, beats, (a0, a1), HW, fol in plans:
    wh = O.get(ch + '_whole'); ln = O.get(ch + '_lean')
    if not ln: continue
    fz = [fc_get(wh, 'scale', i) for i in range(3)] if wh else None
    fr_ = [fc_get(ln, 'rotation_euler', i) for i in range(3)]
    PRF = profile(ch); R_ = PRF['rnd']
    for kind, s, e, amt, sgn in beats:
        J = lambda: 1 + PRF['jit_amp'] * R_.uniform(-1, 1); JT = lambda: R_.randint(-PRF['jit_t'], PRF['jit_t'])
        ANT_ = max(1, PRF['ant'] + JT()); SET_ = max(3, PRF['settle'] + JT())
        right, fwd = campose(s)
        par = ln.parent.matrix_world.to_3x3().normalized() if ln.parent else None
        axis = (par.inverted() @ fwd).normalized() if par else fwd.normalized()
        if kind == 'g':
            tl = TILT * PRF['tilt'] * amt * sgn * J(); dp = DIP * PRF['dip'] * amt * J()
            pk = s + max(1, 1 + JT())
            prof_t = [(s - ANT_, -.3 * tl * J()), (pk, PRF['over'] * tl), (max(pk + 1, e), tl), (min(a1, e + SET_), PRF['keep'] * tl)]
            prof_z = [(s - ANT_, 1 - dp), (pk + 1, 1 + dp * (PRF['over'] - .9)), (min(a1, e + SET_), 1.0)]
        else:
            tl = IDLETILT * PRF['tilt'] * sgn * PRF['side'] * J(); w = 3 + R_.randint(0, 3)
            prof_t = [(s, 0.0), (s + w, tl)]; prof_z = [(s, 1.0), (s + w - 1, 1 + .005 * J()), (s + w + 2, 1.0)]
        for f, ang in prof_t:
            if not (a0 <= f <= a1): continue
            base = Euler([(c.evaluate(f) if len(c.keyframe_points) else ln.rotation_euler[i]) for i, c in enumerate(fr_)], ln.rotation_mode if ln.rotation_mode in ('XYZ', 'XZY', 'YXZ', 'YZX', 'ZXY', 'ZYX') else 'XYZ')
            q = Quaternion(axis, ang) @ base.to_quaternion()
            ne = q.to_euler(base.order, base)
            for i, c in enumerate(fr_): key(c, f, ne[i])
        if fz:
            for f, z in prof_z:
                if not (a0 <= f <= a1): continue
                b0 = [(c.evaluate(f) if len(c.keyframe_points) else wh.scale[i]) for i, c in enumerate(fz)]
                key(fz[2], f, b0[2] * z); key(fz[0], f, b0[0] / math.sqrt(z)); key(fz[1], f, b0[1] / math.sqrt(z))
    if fol:
        fl = [fc_get(ln, 'location', i) for i in range(3)]
        b0 = {f: Vector([(c.evaluate(f) if len(c.keyframe_points) else ln.location[i]) for i, c in enumerate(fl)]) for f in fol}
        PMI = {}
        for f in sorted(fol):
            sc.frame_set(f); PMI[f] = (ln.parent.matrix_world @ ln.matrix_parent_inverse).inverted().to_3x3() if ln.parent else None
        for f, d in fol.items():
            dl = PMI[f] @ d if PMI[f] is not None else d
            for i, c in enumerate(fl): kp = key(c, f, b0[f][i] + dl[i]); kp.interpolation = 'LINEAR'
        for c in fl: c.update()
    for c in fr_ + (fz or []): c.update()
    log.append('%s %s follow %d f, profile tilt x%.2f dip x%.2f ant %d settle %d keep %.2f beat %d | %d gesture beats, %d idle beats, HW %.2f' % (S, ch, len(fol), PRF['tilt'], PRF['dip'], PRF['ant'], PRF['settle'], PRF['keep'], PRF['beat'], sum(1 for b in beats if b[0] == 'g'), sum(1 for b in beats if b[0] == 'i'), HW))
# re-lock hands that touch something (world position before the fix)
if lock:
    byo = {}
    for (n, f), w in lock.items(): byo.setdefault(n, {})[f] = w
    for f in sorted({f for (_, f) in lock}):
        sc.frame_set(f)
        for n, W in byo.items():
            if f in W:
                o = O[n]; pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else None
                loc = pm.inverted() @ W[f] if pm else W[f]
                for i in range(3):
                    c = fc_get(o, 'location', i); kp = key(c, f, loc[i]); kp.interpolation = 'LINEAR'
    log.append('hands world-locked on %d hand-frames' % len(lock))
for l in log: print('BODYFIX', l)
sc['bodyfix'] = json.dumps(log); sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('BODYFIX_OK', OUT)
