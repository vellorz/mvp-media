# propkeep (motion thread, Dec 14 2026): a hand that HOLDS a prop keeps it on its own side of the body.
# v7 audit (sev 4): S08 the bookseller's songbook hand (h3-1_hand_songbook) crossed the midline into a cross-arms pose
# (f493-501), so the book read as jumping to the other hand. Rick (prop swarm Dec 14, #12 f450-482, #03 f930-988): a held prop stays
# put in its hand, a prop held during a pose change goes to the chest on its own side (two-handed hug for heavy props); he never crosses an
# arm with a prop over the other arm. For every <ch>_h3<sd> whose prop hand card <ch>_h3<sd>_hand_<prop> (prop not open/point) shows:
# where the hand target's x in its parent (lean) space (rest >= XMIN off the midline) really crosses to the other side of the rest side, x is held at side*XMIN (hugged to
# the chest on its own side, z kept); the bezier mids b3/b3b of that arm are clamped the same way at side*XMIN/2.
#   blender -b X.blend -P propkeep.py -- OUT.blend   env PROPKEEP=0 off, SHOTS, XMIN .05 (m); ACTS (same as actpass) spans +-6 f are left alone. Run after gestsnap/gesthold/actpass, before walkarms/handsmooth.
import bpy, sys, os, re
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
XMIN = float(os.environ.get('XMIN', .05)); SHOTS = [s for s in os.environ.get('SHOTS', '').split(',') if s]

def shown(o):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    if not fc: return set() if o.hide_render else set(range(sc.frame_start, sc.frame_end + 1))
    ks = sorted((int(k.co[0]), k.co[1]) for k in fc.keyframe_points); out = set()
    for (f, v), nx in zip(ks, ks[1:] + [(sc.frame_end + 1, 1)]):
        if v < .5: out |= set(range(max(f, sc.frame_start), min(nx[0], sc.frame_end + 1)))
    return out

def run():
    if os.environ.get('PROPKEEP', '1') == '0': print('PROPKEEP off'); return
    done = set(); n = 0
    for o in O:
        m = re.match(r'(S\d\d_[^_]+)_h3(-?1)_hand_([a-z0-9]+)$', o.name)
        if not m or m.group(3) in ('open', 'point'): continue
        ch, sd = m.group(1), m.group(2)
        if SHOTS and ch[:3] not in SHOTS: continue
        F = sorted(shown(o))
        for a in [x for x in os.environ.get('ACTS', '').split(',') if x.count(':') >= 2]:   # actpass spans set these hands on purpose
            q = a.split(':')
            if q[0] == ch and '-' in q[2]:
                a0, a1 = (int(v) for v in q[2].split('-')[:2]); F = [f for f in F if not (a0 - 6 <= f <= a1 + 6)]
        if not F: continue
        hand_done = False
        for nm, xm in (('_h3', XMIN), ('_b3', XMIN / 2), ('_b3b', XMIN / 2)):
            t = O.get(ch + nm + sd); act = t.animation_data.action if t and t.animation_data else None
            fc = act.fcurves.find('location', index=0) if act else None
            if not fc or (act.name, nm) in done: continue
            if nm != '_h3' and not hand_done: continue   # mids only follow a clamped hand
            done.add((act.name, nm))
            rest = fc.evaluate(F[0]); side = 1 if rest >= 0 else -1
            if abs(rest) < 1e-4: side = 1 if sd == '1' else -1
            if abs(rest) < xm or not any(fc.evaluate(f) * side < -.01 for f in F): continue   # only a REAL crossing of the midline
            bad = [f for f in F if fc.evaluate(f) * side < xm]
            vals = {f: fc.evaluate(f) for f in range(F[0], F[-1] + 1)}
            for f in range(F[0], F[-1] + 1):
                if f in F and vals[f] * side < xm: fc.keyframe_points.insert(f, side * xm).interpolation = 'LINEAR'
                elif f in F: fc.keyframe_points.insert(f, vals[f]).interpolation = 'LINEAR'
            hand_done = hand_done or nm == '_h3'; n += 1; print('PROPKEEP %s%s%s prop %s: %d frames held on its own side (x >= %.2f), f%d-%d' % (ch, nm, sd, m.group(3), len(bad), xm, bad[0], bad[-1]))
    print('PROPKEEP targets clamped', n)

run()
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PROPKEEP_OK', OUT)
