"""headpass (faces thread, Dec 10 2026; owner v4 note: only the postman bobbed, hasty): ONE head-motion pass for every standing or
seated character on a BUILT blend, so all heads live the same way (Rick FM1: the head drifts/bobs on most face-frames).
Split with the motion thread: this pass owns <inst>_hp (head pivot: hair, hats, face cards ride it); idlefloor.py owns _lean/hands
and skips _hp when the action carries act['headbob'] = 1; walkers keep walkbob (frames where the root travels are skipped here).

Motion: a slow quadrature ellipse (x and z 90 deg apart, so speed never hits zero -> rule 461 floor) at 0.45-0.55 Hz,
x +-AX m, z +-AZ m, roll +-AR deg, phase/freq seeded per character so heads never move in sync. Defaults AX .010 AZ .007 m
(.023/.016 HW at the 0.43 m head: inside Rick's 0.02-0.04 HW talk bob, above his 0.005-0.02 drift), AR 1.2 deg.
Implemented as additive SIN F-modifiers restricted to each still segment (>= 12 f, 4 f blend in/out) on hp location x/z +
rotation y; existing keys (react, eyeline, sit) stay underneath.
   blender -b X.blend -P headpass.py -- OUT.blend      env HP_MODE=all|drift|fit (fit = gate-metric cap, run it LAST, right before clipgate); SHOTS=S12,S13 (default: scene['shots']); HEADPASS=0 off; HP_AX/HP_AZ/HP_AR/HP_HZ override; HP_WALK=.05 m/16 f
Talk bob on spoken lines (rule 635) is not in the pilot (narration only); add facemotion R8 keys via headbob.key() when a
character speaks."""
import bpy, sys, os, math, re, zlib
from mathutils import Vector

E = lambda k, d: float(os.environ.get(k, d))
AX, AZ, AR, HZ = E('HP_AX', .010), E('HP_AZ', .007), E('HP_AR', 1.2), E('HP_HZ', .50)
WALK = E('HP_WALK', .05)
SEATX, SEATZ = E('HP_SEATX', .025), E('HP_SEATZ', .025)   # seated heads carry rule 461 alone (no _lean): 2.5 cm circle (motion thread S12: >= 1.5 px/f at 525-610 px/m)


def _fc(ob, path, i):
    if not ob.animation_data: ob.animation_data_create()
    if not ob.animation_data.action: ob.animation_data.action = bpy.data.actions.new(ob.name + '_hpA')
    act = ob.animation_data.action
    fc = act.fcurves.find(path, index=i)
    if fc is None:
        ob.keyframe_insert(path, index=i, frame=bpy.context.scene.frame_start)
        fc = act.fcurves.find(path, index=i)
    return act, fc


def _locf(root):
    """root location as a function of frame from its own fcurves (no frame_set: ~1000x faster than depsgraph stepping)"""
    ad = root.animation_data; base = list(root.location)
    fcs = {c.array_index: c for c in (ad.action.fcurves if ad and ad.action else []) if c.data_path == 'location'}
    if not fcs: return None
    return lambda f: [fcs[i].evaluate(f) if i in fcs else base[i] for i in range(3)]


def still_segments(root, f0, f1):
    L = _locf(root)
    if L is None: return [(f0, f1)] if f1 - f0 >= 11 else []
    P = {f: L(f) for f in range(f0, f1 + 1)}
    d = lambda p, q: math.sqrt(sum((x - y) ** 2 for x, y in zip(p, q)))
    mov = {f: d(P[min(f1, f + 8)], P[max(f0, f - 8)]) > WALK for f in P}
    segs = []; s = None
    for f in range(f0, f1 + 2):
        still = f <= f1 and not mov[f]
        if still and s is None: s = f
        if not still and s is not None:
            if f - s >= 12: segs.append((s, f - 1))
            s = None
    return segs


def _seatf(inst):
    """frame -> True while <inst>_bodysit renders (its hide_render fcurve, else its static flag); None if no sit card"""
    o = bpy.data.objects.get(inst + '_bodysit')
    if o is None: return None
    ad = o.animation_data
    fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    if fc is None: return (lambda f: not o.hide_render)
    return lambda f: fc.evaluate(f) < 0.5


def _split_seated(segs, st):
    out = []
    for a, b in segs:
        s0 = a; cur = st(a) if st else False
        for f in range(a + 1, b + 2):
            v = st(f) if (st and f <= b) else None
            if f > b or v != cur:
                if f - 1 - s0 >= 11: out.append((s0, f - 1, bool(cur)))
                s0 = f; cur = v
    return out


def _shots(sc):
    """{shot: (f0, f1)} from scene['shots'] (pilot layout), else one range = the scene; env SHOTS=S12,S13 restricts"""
    import json
    raw = sc.get('shots')
    if raw is None: sh = {'ALL': (sc.frame_start, sc.frame_end)}
    else:
        sh = json.loads(raw) if isinstance(raw, str) else {k: list(v) for k, v in raw.items()}
        sh = {k: (int(v[0]), int(v[1])) for k, v in sh.items()}
    only = [x for x in os.environ.get('SHOTS', '').split(',') if x]
    return {k: v for k, v in sh.items() if not only or k in only}


def _chars(S):
    O = bpy.data.objects
    if S == 'ALL': return sorted(o.name[:-3] for o in O if re.search(r'_hp$', o.name) and o.name[:-3] in O)
    c = bpy.data.collections.get('CHR_' + S)
    names = {o.name for o in c.all_objects} if c else {o.name for o in O if o.name.startswith(S + '_')}
    return sorted(n for n in names if re.match(re.escape(S) + r'_[^_]+$', n) and (n + '_hp') in O)


def run():
    if os.environ.get('HEADPASS', '1') == '0': print('HEADPASS off'); return
    sc = bpy.context.scene; O = bpy.data.objects
    SEGS = {}
    for S, (a, b) in sorted(_shots(sc).items()):
        for inst in _chars(S): SEGS.setdefault(inst, []).extend(still_segments(O[inst], a, b))
    # headcap: keyed CYCLIC head bobs (jog/run bob on hp z, >= 6 alternating extrema in a shot) scaled down to CAP head widths
    # peak-to-peak (detrended), so no character bobs far more than the rest (owner v4: "only the postman bobs ... extreme").
    # One-off gestures (nod, startle) are left alone and only reported.
    CAP = E('HP_CAP', .08); GCAP = E('HP_GCAP', .10); HWm = E('HW', .35)   # CAP Dec 14: Rick walk bob .04-.37 HW p-p (Codex T092, 9 walkers); .05 clipped walkbob brisk .07
    for S, (fa, fb) in sorted(_shots(sc).items()):
        for inst in _chars(S):
            hp = O[inst + '_hp']; ad = hp.animation_data
            fz = ad.action.fcurves.find('location', index=2) if ad and ad.action else None
            tag = 'headcap_' + S
            if fz is None or ad.action.get(tag): continue
            ks = [k for k in fz.keyframe_points if fa <= k.co[0] <= fb]
            if len(ks) < 4: continue
            v = [k.co[1] for k in ks]
            base = [sum(v[max(0, i - 2):i + 3]) / len(v[max(0, i - 2):i + 3]) for i in range(len(v))]
            dev = [x - y for x, y in zip(v, base)]
            ext = sum(1 for i in range(1, len(dev) - 1) if (dev[i] - dev[i - 1]) * (dev[i + 1] - dev[i]) < 0)
            pp = (max(dev) - min(dev)) / HWm
            if ext >= 6 and pp > CAP:
                k_ = CAP / pp
                for kp, b, dv in zip(ks, base, dev):
                    nv = b + dv * k_; d_ = nv - kp.co[1]
                    kp.co[1] = nv; kp.handle_left[1] += d_; kp.handle_right[1] += d_
                ad.action[tag] = 1
                print('HEADCAP', S, inst, 'pp %.3f -> %.3f HW' % (pp, CAP), len(ks), 'keys')
            elif pp > GCAP:   # one-off head gesture (nod/pop on a face swap, S08 bookseller f514-516 0.244 HW): Rick nods ~10 deg,
                k_ = GCAP / pp    # feature slides 0.05-0.10 HW (FM1) -> cap at 0.10 HW
                for kp, b, dv in zip(ks, base, dev):
                    nv = b + dv * k_; d_ = nv - kp.co[1]
                    kp.co[1] = nv; kp.handle_left[1] += d_; kp.handle_right[1] += d_
                ad.action[tag] = 1
                print('HEADCAP gesture', S, inst, 'pp %.3f -> %.3f HW' % (pp, GCAP), len(ks), 'keys', 'f%d-%d' % (ks[0].co[0], ks[-1].co[0]))
    done = []; seen = set()
    for inst, segs in SEGS.items():
        hp = O[inst + '_hp']
        twins = [hp] + ([O[inst + '_hp_SHW']] if O.get(inst + '_hp_SHW') else [])
        rnd = zlib.crc32(inst.encode()) / 2**32
        hz = HZ * (0.9 + 0.2 * rnd); ph = rnd * 2 * math.pi
        segs = _split_seated(segs, _seatf(inst))
        for ob in twins:
            for path, i, amp, off in (('location', 0, AX, 0.0), ('location', 2, AZ, math.pi / 2), ('rotation_euler', 1, math.radians(AR), math.pi / 3)):
                act, fc = _fc(ob, path, i)
                if (act.name, path, i) in seen: continue
                seen.add((act.name, path, i))
                for m in [m for m in fc.modifiers if m.type == 'FNGENERATOR' and getattr(m, 'name', '').startswith('headpass')]:
                    fc.modifiers.remove(m)
                for a, b, seated in segs:
                    m = fc.modifiers.new('FNGENERATOR')
                    try: m.name = 'headpass'
                    except Exception: pass
                    m.function_type = 'SIN'; m.use_additive = True
                    m.amplitude = (SEATX if i == 0 else SEATZ) if (seated and path == 'location') else amp
                    m.phase_multiplier = 2 * math.pi * hz / sc.render.fps; m.phase_offset = ph + off; m.value_offset = 0.0
                    m.use_restricted_range = True; m.frame_start = a; m.frame_end = b; m.blend_in = 4; m.blend_out = 4
                act['headbob'] = 1
        done.append((inst, len(segs), sum(1 for x in segs if x[2])))
    print('HEADPASS_OK', len(done), done[:8])


def headroll():
    """beat head roll (motion thread ask Dec 15, Codex T113 sec.2 poses 48 %): Rick's head tilts per beat and HOLDS (T104 hold 27 f),
    total head roll 4-8 deg (HR_LO/HR_HI), 8-15 deg on ACTS read spans (HR_RLO/HR_RHI). hp rides <ch>_lean, so the torso roll that
    posebeat keyed (3-6 deg) is already on the head: this pass reads the lean y at each beat hold and keys only the REST on hp
    rotation_euler y (same side as the lean = follow; seated/no-lean characters alternate side), |extra| <= HR_MAX 10 deg.
    The head eases HR_EASE 5 f, starting HR_LAG 2 f after the torso (overlap). Only inside still segments (walkers keep walkbob);
    eases to 0 at segment ends. Beats = narration clause ends (HR_WORDS / WORDS json) or every HR_BEAT 60 f, like posebeat.
    Additive over existing hp keys; the drift SIN modifiers stay on top. Env HEADROLL=0 off, ACTS as posebeat."""
    if os.environ.get('HEADROLL', '1') == '0': print('HEADROLL off'); return
    import json
    sc = bpy.context.scene; O = bpy.data.objects; FPS = sc.render.fps
    LO, HI, RLO, RHI, MX = (math.radians(E(k, d)) for k, d in (('HR_LO', 4), ('HR_HI', 8), ('HR_RLO', 8), ('HR_RHI', 15), ('HR_MAX', 10)))
    BEAT = int(E('HR_BEAT', 60)); EASE = int(E('HR_EASE', 5)); LAG = int(E('HR_LAG', 2))
    W = os.environ.get('HR_WORDS') or os.environ.get('WORDS', '')
    ends = []
    if W and os.path.exists(W):
        for w, t0, t1 in json.load(open(W)):
            if re.search(r'[.,;:!?]$', w): ends.append(int(round(t1 * FPS)))
    reads = {}
    for q in [x.split(':') for x in os.environ.get('ACTS', '').split(',') if x.count(':') >= 2]:
        if q[1] == 'read' and '-' in q[2]:
            a0, a1 = (int(v) for v in q[2].split('-')[:2]); reads.setdefault(q[0], set()).update(range(a0, a1 + 1))
    done = []; seen = set()
    for S, (a, b) in sorted(_shots(sc).items()):
        cuts = [a] + [e for e in ends if a + 20 <= e <= b - 20]
        bnd = []
        for i, c in enumerate(cuts):
            nxt = cuts[i + 1] if i + 1 < len(cuts) else b + 1
            bnd += list(range(c, nxt, BEAT))
        bnd = sorted(set(bnd))
        for inst in _chars(S):
            ln = O.get(inst + '_lean')
            lfc = ln.animation_data.action.fcurves.find('rotation_euler', index=1) if ln and ln.animation_data and ln.animation_data.action else None
            lean = (lambda f: lfc.evaluate(f)) if lfc else (lambda f: 0.0)
            rd = reads.get(inst, set())
            snap = []   # motion snaphold (7vfm7p 1f430191): body poses snap on these frames; Rick lands head + body on the same frame 57-87 %
            if sc.get('snaphold'):
                try: SH_ = json.loads(sc['snaphold']) if isinstance(sc['snaphold'], str) else dict(sc['snaphold'])
                except Exception: SH_ = {}
                snap = sorted(int(x) for x in SH_.get(inst, []) if a <= int(x) <= b)
            lag = 0 if snap else LAG
            h = zlib.crc32((inst + 'roll').encode()); sgn = 1 if h & 1 else -1
            seg = []   # (f0, f1, extra) per beat inside still segments
            for s0, s1 in still_segments(O[inst], a, b):
                bs = [s0] + [x for x in (snap or bnd) if s0 + 12 <= x <= s1 - 12]
                for i, f0 in enumerate(bs):
                    f1 = (bs[i + 1] - 1) if i + 1 < len(bs) else s1
                    mid = (f0 + f1) // 2; L = lean(min(f1, f0 + 8))
                    u = ((h >> (3 * (len(seg) % 9))) % 997) / 996.0
                    big = len(rd & set(range(f0, f1 + 1))) > (f1 - f0) / 2
                    T = (RLO + (RHI - RLO) * u) if big else (LO + (HI - LO) * u)
                    side = (1 if L > 0 else -1) if abs(L) > math.radians(1) else sgn
                    if abs(L) <= math.radians(1): sgn = -sgn
                    ex = max(-MX, min(MX, side * T - L))
                    seg.append((f0, f1, ex, s0, s1))
            if not seg: continue
            tv = {}
            sm = lambda t: t * t * (3 - 2 * t)
            for k_, (f0, f1, ex, s0, s1) in enumerate(seg):
                st = seg[k_ - 1][2] if (k_ and seg[k_ - 1][3] == s0) else 0.0
                for x in range(f0, f1 + 1):
                    tv[x] = st + (ex - st) * sm(min(1.0, max(0.0, (x - f0 - lag) / EASE)))
                if f1 == s1:
                    for x in range(s1 + 1, s1 + EASE + 1): tv.setdefault(x, ex * (1 - sm((x - s1) / EASE)))
            off = lambda x: tv.get(int(round(x)), 0.0)
            marks = sorted({x for f0, f1, ex, s0, s1 in seg for x in (f0 + lag, f0 + lag + EASE, f1, s1 + EASE) if a <= x <= b + EASE})
            for ob in [O[inst + '_hp']] + ([O[inst + '_hp_SHW']] if O.get(inst + '_hp_SHW') else []):
                act, fc = _fc(ob, 'rotation_euler', 1)
                if (act.name, S) in seen or act.get('headroll_' + S): continue
                seen.add((act.name, S))
                mods = [m for m in fc.modifiers if not m.mute]
                for m in mods: m.mute = True   # drift SIN modifiers must not be baked into the keys
                base = {x: fc.evaluate(x) for x in marks}
                for m in mods: m.mute = False
                for k in fc.keyframe_points:
                    x = k.co[0]
                    if a <= x <= b + EASE and x not in base:
                        d = off(x); k.co[1] += d; k.handle_left[1] += d; k.handle_right[1] += d
                for x in marks:
                    kp = fc.keyframe_points.insert(x, base[x] + off(x), options={'REPLACE'})
                    if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (x, base[x] + off(x))
                    kp.interpolation = 'BEZIER'
                fc.update(); act['headroll_' + S] = 1
            done.append((inst, len(seg), ' '.join('%d:%+.0f' % (f0, math.degrees(ex + lean(min(f1, f0 + 8)))) for f0, f1, ex, s0, s1 in seg[:6])))
    for d in done: print('HEADROLL', *d)
    print('HEADROLL_OK', len(done))


POSEDEF = {'hunch': 20.0, 'crouch': 35.0}   # = motion posepass DEF (7vfm7p a533af6: crouch 35)


def posetilt():
    """deep-pose head counter-tilt (motion thread posepass 7vfm7p 476d4f7, gap AX.26): for every POSES / scene['poses'] item
    CH:KIND:FA-FB[:LEAN], hold <CH>_hp delta_rotation_euler y = -HP_POSEK (0.5) x LEAN on FA..FB (CONSTANT, pre-posed from the cut like
    the lean), 0 outside, so the face stays near upright while the torso leans. Own channel: keys, react and drift stay."""
    sc = bpy.context.scene; O = bpy.data.objects
    req = os.environ.get('POSES') or sc.get('poses', '')
    K = E('HP_POSEK', .5); done = []
    for item in [x for x in req.split(',') if x.strip()]:
        p = item.strip().split(':'); ch = p[0]; fa, fb = map(int, p[2].split('-'))
        lean = float(p[3]) if len(p) > 3 else POSEDEF.get(p[1], 20.0)
        if (ch + '_hp') not in O: print('POSETILT skip (no hp)', ch); continue
        # motion posepass measures the lean SIGN per character (roots track the camera), so counter the lean actually keyed on
        # <ch>_lean (rot y at FA minus FA-1); the POSES number is only a fallback when no _lean / no change is found
        ln = O.get(ch + '_lean'); rad = None
        if ln is not None:
            sc.frame_set(fa - 1); r0 = ln.rotation_euler[1]; sc.frame_set(fa); r1 = ln.rotation_euler[1]
            if abs(r1 - r0) > math.radians(1.0): rad = r1 - r0
        tilt = -K * rad if rad is not None else math.radians(-K * lean)
        seen = set()
        for ob in [O[ch + '_hp']] + ([O[ch + '_hp_SHW']] if O.get(ch + '_hp_SHW') else []):
            act, fc = _fc(ob, 'delta_rotation_euler', 1)
            if act.name in seen: continue
            seen.add(act.name)
            for k in [k for k in fc.keyframe_points if fa - 1.5 <= k.co[0] <= fb + 1.5][::-1]: fc.keyframe_points.remove(k)
            for f, v in ((fa - 1, 0.0), (fa, tilt), (fb + 1, 0.0)):
                kp = fc.keyframe_points.insert(f, v)
                if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, v)
                kp.interpolation = 'CONSTANT'
            fc.update()
        done.append((ch, fa, fb, round(math.degrees(tilt), 1), 'measured' if rad is not None else 'POSES'))
    if done: print('POSETILT_OK', done)


def _inview(cam, p):
    from bpy_extras.object_utils import world_to_camera_view
    v = world_to_camera_view(bpy.context.scene, cam, p)
    return 0 <= v.x <= 1 and 0 <= v.y <= 1 and v.z > 0


def _measure(S, lo, hi, ch, cam):
    """the clipgate BOB metric itself: hp world z - root world z on in-view frames, 9-frame detrend; + hp parent-space 3x3 inverse"""
    sc = bpy.context.scene; O = bpy.data.objects; T = {c: [] for c in ch}
    for f in range(lo, hi + 1):
        sc.frame_set(f)
        for c in ch:
            hp = O[c + '_hp']; w = hp.matrix_world.translation
            if cam and not _inview(cam, w): continue
            pm = (hp.parent.matrix_world @ hp.matrix_parent_inverse) if hp.parent else None
            T[c].append((f, w.z - O[c].matrix_world.translation.z, pm.to_3x3().inverted() if pm else None))
    R = {}
    for c, t in T.items():
        if len(t) < 12: continue
        z = [x[1] for x in t]
        r = [z[i] - sum(z[max(0, i - 4):i + 5]) / len(z[max(0, i - 4):i + 5]) for i in range(len(z))]
        R[c] = (t, r, (max(r) - min(r)) / HWG)
    return R


HWG = E('HW', .35)


def fit():
    """HEADFIT (run LAST, after idlefloor and every pass that moves _lean/_whole/roots, right before clipgate): measures the gate's own
    BOB metric (hp world z minus root z, 9-frame detrend, HW .35) and scales the residual down where it is over the cap, with keyed
    delta_location on <inst>_hp (its own channel: keys, react, drift modifiers stay). Targets: absolute HP_FITMAX .08 HW (gate .10),
    relative: never above max(.03, 2.5 x shot median) (gate: 3x). Why: headcap edited only hp's OWN z keys, but the v6 day pops
    (S08 bookseller .238 f511, S11 boy .104 f730) ride the parent chain, so the gate still failed."""
    if os.environ.get('HEADFIT', '1') == '0': print('HEADFIT off'); return
    sc = bpy.context.scene; O = bpy.data.objects
    FMAX = E('HP_FITMAX', .08); REL = E('HP_FITREL', 2.5)
    fixed = []
    for S, (a, b) in sorted(_shots(sc).items()):
        ch = _chars(S); cam = O.get('cam_' + S)
        if not ch: continue
        lo, hi = a + 3, b - 3
        for it in range(3):
            R = _measure(S, lo, hi, ch, cam)
            if not R: break
            amps = sorted(v[2] for v in R.values()); med = amps[len(amps) // 2]
            lim = lambda v: min(FMAX, max(.03, REL * max(med, .005))) if len(R) > 1 else FMAX
            bad = {c: v for c, v in R.items() if v[2] > lim(v[2]) + 1e-4}
            if not bad: break
            for c, (t, r, amp) in bad.items():
                k = lim(amp) / amp
                hp = O[c + '_hp']; obs = [hp] + ([O[c + '_hp_SHW']] if O.get(c + '_hp_SHW') else []); seen = set()
                for ob in obs:
                    act, fc = _fc(ob, 'delta_location', 2)
                    acts = [(_fc(ob, 'delta_location', i)) for i in (0, 1)]
                    if act.name in seen: continue
                    seen.add(act.name)
                    fcs = [acts[0][1], acts[1][1], fc]
                    for (f, _, M), dv in zip(t, r):
                        dz = (k - 1.0) * dv
                        loc = (M @ Vector((0, 0, dz))) if M is not None else Vector((0, 0, dz))
                        for i in range(3):
                            v0 = fcs[i].evaluate(f) + loc[i]
                            kp = fcs[i].keyframe_points.insert(f, v0, options={'FAST'})
                            if kp is not None: kp.interpolation = 'LINEAR'
                    for x in fcs: x.update()
                if it == 0: fixed.append((S, c, round(amp, 3), round(lim(amp), 3)))
        R = _measure(S, lo, hi, ch, cam) if any(x[0] == S for x in fixed) else None
        if R: print('HEADFIT', S, {c: round(v[2], 3) for c, v in R.items()})
    print('HEADFIT_OK', fixed)


if __name__ == '__main__':
    if os.environ.get('HP_MODE', 'all') in ('all', 'drift'): run(); headroll(); posetilt()
    if os.environ.get('HP_MODE', 'all') in ('all', 'fit'): fit()
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    if a and a[0].endswith('.blend'): bpy.ops.wm.save_as_mainfile(filepath=a[0])
