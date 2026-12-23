# walkarms (motion thread, Dec 10): owner v4 "at the 17-second mark ... his arm is weirdly glitching when he's throwing the mail".
# Cause: on walks the hand targets are keyed CONSTANT on twos (the swing reverses with a 0.13 m snap every 2-3 f, clipgate JUMP .061)
# and the S11 mail throws were single-frame spikes laid over that swing (h3-1 z -.11 -> +.34 -> +.21 -> -.11 within 4 f: JUMP .27 m).
# Rule 470: limbs on ones, no step-held frames. For every character whose walk cards (blegswk*) show in a shot, over each walk span
# (+-3 f): sample each hand target (h3, b3, b3b, both sides) per frame, Gaussian-smooth it (SIGMA f), then put back each GESTURE PEAK
# (frames where that side's open-hand card shows = release, or where the raw track leaves the smoothed swing by > PEAK m) as a smooth
# bump of width BUMP f, so a throw reads as wind-up -> release -> follow-through on ones instead of a flicker. Writes LINEAR per-frame
# local keys. _SHW twins share actions (one pass per action). Run AFTER gestsnap, BEFORE handsmooth.
#   blender -b X.blend -P walkarms.py -- OUT.blend     env WALKARMS=0 off, SIGMA (1.6), BUMP (3.0), PEAK (.12), SHOTS
import bpy, sys, os, re, json, math
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
SIG = float(os.environ.get('SIGMA', 1.6)); BUMP = float(os.environ.get('BUMP', 3.0)); PEAK = float(os.environ.get('PEAK', .12))

def vis_frames(o, f1, f2):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    if not fc: return set() if o.hide_render else set(range(f1, f2 + 1))
    return {f for f in range(f1, f2 + 1) if fc.evaluate(f) < .5}

def spans(fr):
    out = []; s = sorted(fr)
    for f in s:
        if out and f <= out[-1][1] + 2: out[-1][1] = f
        else: out.append([f, f])
    return out

def gauss(P, a, b, sig):
    R = int(3 * sig + 1); Q = {}
    for f in range(a, b + 1):
        acc = Vector(); ws = 0
        for d in range(-R, R + 1):
            g = f + d
            if a <= g <= b: w = math.exp(-d * d / (2 * sig * sig)); acc += P[g] * w; ws += w
        Q[f] = acc / ws
    return Q

if os.environ.get('WALKARMS', '1') != '0':
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    want = os.environ.get('SHOTS'); done = set()
    for S, (f1, f2) in sorted(SH.items()):
        if want and S not in want.split(','): continue
        for r in [o for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp')]:
            ch = r.name; wk = set()
            for o in O:
                if o.name.startswith(ch + '_') and ('blegswk' in o.name or '_wleg' in o.name) and not o.name.endswith('_SHW'): wk |= vis_frames(o, f1, f2)
            if not wk: continue
            for a, b in spans(wk):
                a, b = max(f1, a - 3), min(f2, b + 3)
                if b - a < 6: continue
                for sd in ('-1', '1'):
                    rel = set()
                    for o in O:
                        if o.name.startswith(ch + '_h3' + sd + '_hand_open') and not o.name.endswith('_SHW'): rel |= vis_frames(o, a, b)
                    rel = {min(g) for g in [list(range(x, y + 1)) for x, y in spans(rel)]} if rel else set()
                    for nm in ('_h3', '_b3', '_b3b'):
                        o = O.get(ch + nm + sd); act = o.animation_data.action if o and o.animation_data else None
                        if not act or (act.name, S, a) in done: continue
                        fcs = [act.fcurves.find('location', index=i) for i in range(3)]
                        if not all(fcs): continue
                        done.add((act.name, S, a))
                        P = {f: Vector([fc.evaluate(f) for fc in fcs]) for f in range(a, b + 1)}
                        Q = gauss(P, a, b, SIG)
                        peaks = set(rel) | {f for f in range(a + 1, b) if (P[f] - Q[f]).length > PEAK and
                                            (P[f] - Q[f]).length >= max((P[f - 1] - Q[f - 1]).length, (P[f + 1] - Q[f + 1]).length)}
                        peaks = sorted(peaks); kept = []
                        for t in peaks:   # one bump per gesture: merge peaks closer than 5 f, keep the largest
                            if kept and t - kept[-1] < 5:
                                if (P[t] - Q[t]).length > (P[kept[-1]] - Q[kept[-1]]).length: kept[-1] = t
                            else: kept.append(t)
                        R = dict(Q)
                        for t in kept:
                            d = P[t] - Q[t]
                            for f in range(a, b + 1): R[f] = R[f] + d * math.exp(-(f - t) ** 2 / (2 * BUMP * BUMP))
                        for i, fc in enumerate(fcs):
                            for k in [k for k in fc.keyframe_points if a - .5 <= k.co[0] <= b + .5][::-1]: fc.keyframe_points.remove(k)
                            for f in range(a, b + 1):
                                kp = _kins(fc, f, R[f][i], options={'FAST'})
                                if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, R[f][i])
                                kp.interpolation = 'LINEAR'
                            fc.update()
                        print('WALKARMS', o.name, 'walk %d-%d' % (a, b), 'gesture peaks', kept)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('WALKARMS_OK', OUT)
