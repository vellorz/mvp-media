# snaphold (motion thread, Dec 15 2026): Rick's body timing = SNAP and HOLD (BODY_SPEC.md, swarm of 16 Rick passages, MEASURED):
#   pose changes ~1.53/s (median hold 11 f, 3-44), transitions 2-6 f (median 4) FRONT-LOADED (~60 % of the travel in frame 1, ~90 % by
#   frame 2), then an EXACT hold (the drawing does not change, only face/mouth/blinks); head, torso and arm change on the SAME frame.
# Our arms come from many passes (build combos, gesthold, gestphrase, reactpass, elbowpass, ...) that ease slowly (9-41 f moves) and never
# stop (probe: S04 customs 0 % held frames, sailor 11 %). This pass runs LAST in the motion tail and re-times every standing, non-walking
# character's arm targets (h3/b3/b3b, both sides) and torso roll (_lean rotation) into snap-and-hold, keeping the poses the plan reaches:
#   * motion starts when the hand plan leaves the held pose by > THR (.05 HW) -> the snap starts at the frame the plan started moving
#   * the new pose = the plan where it settles (hand speed < VSET .006 HW/f for 2 f), or MAXSEG 12 f after the start for long drifts
#   * every target of the character snaps on the same frames over T = min(SNAPF 4, move length) frames, cubic-out, then holds exactly
# Skipped: walk spans (blegswk/wleg shown), seated characters, ACTS spans (+-3 f), and any hand within 10 cm of an animated prop (grips).
#   blender -b X.blend -P snaphold.py -- OUT.blend   env SNAPHOLD=0 off, SHOTS, ACTS, THR .05, VSET .006, MAXSEG 12, SNAPF 4
# Order: after idlefloor/handsmooth (last motion pass), before headpass/clipgate. Writes sc['snaphold'] = {char: [snap frames]} so the
# faces thread can land head moves on the same frames.
import bpy, sys, os, re, json, math, random, zlib
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
E = os.environ.get
THR = float(E('THR', .05)); VSET = float(E('VSET', .006)); MAXSEG = int(E('MAXSEG', 12)); SNAPF = int(E('SNAPF', 4))
SHOTS = [s for s in E('SHOTS', '').split(',') if s]

def shown(o, a, b):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    if not fc: return set() if o.hide_render else set(range(a, b + 1))
    return {f for f in range(a, b + 1) if fc.evaluate(f) < .5}

def curves(o, path):
    ad = o.animation_data
    if not ad or not ad.action: return None
    cs = [ad.action.fcurves.find(path, index=i) for i in range(3)]
    return cs if any(cs) else None

PROPS = [o for o in O if o.type == 'MESH' and not re.match(r'S\d\d_[^_]+_', o.name) and o.animation_data and o.animation_data.action and
         any(fc.data_path == 'location' for fc in o.animation_data.action.fcurves)]
def grips(h, a, b):
    for f in range(a, b + 1, 6):
        sc.frame_set(f); p = h.matrix_world.translation
        for o in PROPS:
            if o.name.startswith(h.name): continue
            lo = o.matrix_world.inverted() @ p; bb = o.bound_box
            q = Vector([min(max(lo[i], min(v[i] for v in bb)), max(v[i] for v in bb)) for i in range(3)])
            if (o.matrix_world @ q - p).length < .10: return True
    return False

def run():
    if E('SNAPHOLD', '1') == '0': print('SNAPHOLD off'); return
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    acts = [x.split(':') for x in E('ACTS', '').split(',') if x.count(':') >= 2]
    log = json.loads(sc.get('snaphold', '{}')); tot_held = tot = 0
    for S, (a, b) in sorted(shots.items()):
        if SHOTS and S not in SHOTS: continue
        for r in [o for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp') and O.get(o.name + '_lean')]:
            ch = r.name
            objs = [o for o in O if o.name.startswith(ch + '_') and not o.name.endswith('_SHW')]
            if any(re.search(r'(sit|blegsS)', o.name) and shown(o, a, b) for o in objs): continue
            busy = set()
            for o in objs:
                if 'blegswk' in o.name or '_wleg' in o.name: busy |= shown(o, a, b)
            for q in acts:
                if q[0] == ch and '-' in q[2]:
                    a0, a1 = (int(v) for v in q[2].split('-')[:2]); busy |= set(range(a0 - 3, a1 + 4))
            d = next((c for c in objs if '_d_' in c.name and c.type == 'MESH'), None)
            HW = (d.dimensions.x * 754 / 1024) if d else .3
            # targets: (object, data_path, curves) whose values we re-time; hands that grip animated props are left alone
            T = []
            for sd in ('-1', '1'):
                h3 = O.get(ch + '_h3' + sd)
                if not h3 or grips(h3, a, b): continue
                for n in ('_h3', '_b3', '_b3b'):
                    o = O.get(ch + n + sd); cs = curves(o, 'location') if o else None
                    if cs: T.append((o, 'location', cs, n == '_h3'))
            ln = O[ch + '_lean']; cs = curves(ln, 'rotation_euler')
            if cs: T.append((ln, 'rotation_euler', cs, False))
            hands = [t for t in T if t[3]]
            if not hands: continue
            fr = [f for f in range(a, b + 1)]
            val = {id(t): {f: [c.evaluate(f) if c else None for c in t[2]] for f in fr} for t in T}
            def hv(f): return [Vector(val[id(t)][f]) for t in hands]
            def dist(p, q): return max((x - y).length for x, y in zip(p, q)) / HW
            # walk the plan
            out = {f: None for f in fr}; snaps = []; f = a; held = f
            RN = random.Random(zlib.crc32(ch.encode()))   # varied, not one fixed timing: Rick transitions 2-6 f, median 4, bigger moves longer
            while f <= b:
                if f in busy: held = f; f += 1; continue
                if dist(hv(f), hv(held)) <= THR: out[f] = held; f += 1; continue
                s0 = f - 1
                while s0 > held and dist(hv(s0), hv(held)) > .01: s0 -= 1   # the plan started leaving the pose here
                e = f
                while e < b and e - s0 < MAXSEG and not (dist(hv(e + 1), hv(e)) < VSET and (e + 2 > b or dist(hv(e + 2), hv(e + 1)) < VSET)) and e + 1 not in busy:
                    e += 1
                big = dist(hv(e), hv(held)) > .35
                Tn = max(1, min(e - s0, RN.choice((3, 4, 4, 5, 6) if big else (2, 3, 3, 4, 4, 5)) if SNAPF == 4 else SNAPF))
                for g in range(s0 + 1, e + 1): out[g] = ('snap', held, e, (g - s0) / Tn)
                snaps.append(s0 + 1); held = e; f = e + 1
            for t in T:   # the plan above was sampled WITH any F-modifiers; they are baked into the keys now, so drop them (no double motion)
                for c in t[2]:
                    if c:
                        for m in list(c.modifiers): c.modifiers.remove(m)
            # write: every frame of the shot (outside busy) = held pose, or a cubic-out blend into the next pose
            nkeys = 0
            for t in T:
                o, path, cs, _ = t; V = val[id(t)]
                for g in fr:
                    if g in busy or out[g] is None: continue
                    x = out[g]
                    if isinstance(x, int): v = V[x]
                    else:
                        _, p0, p1, u = x; u = min(1.0, u); w = 1 - (1 - u) ** 3
                        v = [None if V[p0][i] is None else V[p0][i] + (V[p1][i] - V[p0][i]) * w for i in range(3)]
                    for i, c in enumerate(cs):
                        if c is None or v[i] is None: continue
                        kp = _kins(c, g, v[i], options={'REPLACE', 'FAST'})
                        if kp is None: c.keyframe_points.add(1); kp = c.keyframe_points[-1]; kp.co = (g, v[i])
                        kp.interpolation = 'LINEAR'; nkeys += 1
                for c in cs:
                    if c: c.update()
            # stats: held frames of the hands after re-timing
            held_n = sum(1 for g in fr[1:] if g not in busy and isinstance(out[g], int) and isinstance(out[g - 1], int) and out[g] == out[g - 1])
            n_ = sum(1 for g in fr[1:] if g not in busy); tot_held += held_n; tot += n_
            log[ch] = snaps
            print('SNAPHOLD %s %d-%d: %d snaps (%.2f/s), held %d/%d f = %.0f %%, targets %d, keys %d' %
                  (ch, a, b, len(snaps), len(snaps) * 30.0 / max(1, b - a + 1), held_n, n_, 100.0 * held_n / max(1, n_), len(T), nkeys))
    sc['snaphold'] = json.dumps(log)
    print('SNAPHOLD total held %.0f %% (Rick static shots 48-80 %%)' % (100.0 * tot_held / max(1, tot)))

run()
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SNAPHOLD_OK', OUT)
