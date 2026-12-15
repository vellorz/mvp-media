# handsmooth (motion thread, Dec 10): owner v4 "his arm is weirdly glitching when he's throwing the mail" + clipgate JUMP: hand targets
# (h3/b3/b3b) with ONE-FRAME outliers (S11 postman throw up to .27 m, walk swing snaps .061 every ~3 f, S09 printer .045, S10 free hand
# drop onset .085). Rick's limbs move on ones with no single-frame pops (rule 470: no frozen/identical frames, no pops outside flagged gags).
# For every hand target of every character, per shot: sample its WORLD point per frame (location-fcurve modifiers muted, so idlefloor's
# additive layer is not baked in), find frames whose point leaves its neighbours' midpoint by > TOL, pull them toward the midpoint (1-2-1), repeat
# up to ITER times, and write per-frame keys only where something changed. Frames next to a shot cut or a body/leg/sit card swap (a pose
# snap) are left alone. _SHW twins share actions: one pass per action. Run AFTER gestsnap, BEFORE idlefloor.
#   blender -b X.blend -P handsmooth.py -- OUT.blend    env HANDSMOOTH=0 off, TOL (.025), ITER (6), SHOTS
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
TOL = float(os.environ.get('TOL', .025)); ITER = int(os.environ.get('ITER', 6))

def swaps(ch):   # frames where any body / legs / sit card of the character toggles visibility = pose snaps
    out = set()
    for o in O:
        if not o.name.startswith(ch + '_') or o.type != 'MESH' or not re.search(r'_body|blegs|bodysit', o.name) or 'blegswk' in o.name: continue   # walk-cycle cards flip every 2 f: not a pose snap
        ad = o.animation_data
        fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
        if fc: out |= {int(round(k.co[0])) for k in fc.keyframe_points}
    return out

if os.environ.get('HANDSMOOTH', '1') != '0':
    # WORLD space (Dec 10): the S09 lever hand popped from its parent's lean ramp, not its own keys, so smoothing local keys missed it.
    # One frame loop per shot samples every hand target's world point + parent matrix; fixes are written back as local keys.
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    want = os.environ.get('SHOTS'); done = set(); tot = 0
    for S, (f1, f2) in sorted(SH.items()):
        if want and S not in want.split(','): continue
        objs = []
        for r in [o for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp')]:
            sw = swaps(r.name); lock = {f + d for f in sw for d in (-1, 0, 1)} | {f1, f1 + 1, f2 - 1, f2}
            for nm in ('_h3', '_b3', '_b3b'):
                for sd in ('-1', '1'):
                    o = O.get(r.name + nm + sd); act = o.animation_data.action if o and o.animation_data else None
                    if not act or (act.name, S) in done: continue
                    fcs = [act.fcurves.find('location', index=i) for i in range(3)]
                    if not all(fcs): continue
                    done.add((act.name, S)); objs.append((o, fcs, lock))
        if not objs: continue
        mods = [(m, m.mute) for _, fcs, _ in objs for fc in fcs for m in fc.modifiers]
        for m, _ in mods: m.mute = True
        Wp = {o.name: {} for o, _, _ in objs}; PM = {o.name: {} for o, _, _ in objs}
        for f in range(f1, f2 + 1):
            sc.frame_set(f)
            for o, _, _ in objs:
                Wp[o.name][f] = o.matrix_world.translation.copy(); PM[o.name][f] = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None
        for m, mu in mods: m.mute = mu
        for o, fcs, lock in objs:
            P = Wp[o.name]; Q = dict(P); fixed = set()
            for _ in range(ITER):
                bad = [f for f in range(f1 + 1, f2) if f not in lock and (Q[f] - (Q[f - 1] + Q[f + 1]) / 2).length > TOL]
                if not bad: break
                Q.update({f: Q[f] * .5 + (Q[f - 1] + Q[f + 1]) * .25 for f in bad}); fixed |= set(bad)
            if not fixed or PM[o.name][f1] is None: continue
            lo, hi = min(fixed) - 1, max(fixed) + 1
            L = {f: PM[o.name][f].inverted() @ Q[f] for f in range(lo, hi + 1)}
            for i, fc in enumerate(fcs):
                for k in [k for k in fc.keyframe_points if lo - .5 <= k.co[0] <= hi + .5][::-1]: fc.keyframe_points.remove(k)
                for f in range(lo, hi + 1):
                    kp = _kins(fc, f, L[f][i], options={'FAST'})
                    if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, L[f][i])
                    kp.interpolation = 'LINEAR'
                fc.update()
            worst = max((P[f] - (P[f - 1] + P[f + 1]) / 2).length for f in fixed); tot += len(fixed)
            print('HANDSMOOTH', o.name, 'frames %d-%d' % (min(fixed), max(fixed)), 'n', len(fixed), 'worst was %.3f' % worst)
    print('HANDSMOOTH total frames smoothed', tot)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('HANDSMOOTH_OK', OUT)
