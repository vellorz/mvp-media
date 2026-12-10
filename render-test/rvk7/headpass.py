# vendored from ygfz4h 21aacca1 gap-audit/kit/face2/headpass.py (faces thread owns it; re-vendor on update)
"""headpass (faces thread, Dec 10 2026; owner v4 note: only the postman bobbed, hasty): ONE head-motion pass for every standing or
seated character on a BUILT blend, so all heads live the same way (Rick FM1: the head drifts/bobs on most face-frames).
Split with the motion thread: this pass owns <inst>_hp (head pivot: hair, hats, face cards ride it); idlefloor.py owns _lean/hands
and skips _hp when the action carries act['headbob'] = 1; walkers keep walkbob (frames where the root travels are skipped here).

Motion: a slow quadrature ellipse (x and z 90 deg apart, so speed never hits zero -> rule 461 floor) at 0.45-0.55 Hz,
x +-AX m, z +-AZ m, roll +-AR deg, phase/freq seeded per character so heads never move in sync. Defaults AX .010 AZ .007 m
(.023/.016 HW at the 0.43 m head: inside Rick's 0.02-0.04 HW talk bob, above his 0.005-0.02 drift), AR 1.2 deg.
Implemented as additive SIN F-modifiers restricted to each still segment (>= 12 f, 4 f blend in/out) on hp location x/z +
rotation y; existing keys (react, eyeline, sit) stay underneath.
   blender -b X.blend -P headpass.py -- OUT.blend      env SHOTS=S12,S13 (default: scene['shots']); HEADPASS=0 off; HP_AX/HP_AZ/HP_AR/HP_HZ override; HP_WALK=.05 m/16 f
Talk bob on spoken lines (rule 635) is not in the pilot (narration only); add facemotion R8 keys via headbob.key() when a
character speaks."""
import bpy, sys, os, math, re, zlib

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
    CAP = E('HP_CAP', .05); GCAP = E('HP_GCAP', .10); HWm = E('HW', .35)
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


if __name__ == '__main__':
    run()
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    if a and a[0].endswith('.blend'): bpy.ops.wm.save_as_mainfile(filepath=a[0])
