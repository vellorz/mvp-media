# PILOT PASS (hold-through only by default; BGREST=1 opt-in) with LEADS = the character the narration names per shot (nearest-camera picked wrong leads, AX.21).
# gesthold (motion thread, Dec 10): fewer, held gestures like Rick.
# Probe (/root/gest.py, gap AX.21): the pilot plays ~25 arm gestures (walk swings and drops excluded) in ~28 s across S04-S12 = ~2.5x
# Rick's rate (guide bj: 144 labelled arm actions in 7 videos ~ 1 per 3 s per VIDEO; usually ONE arm/character acts, the others
# rest; G75: the end pose is held while the face acts, arms drop on the NEXT phrase or the cut takes the pose; rule 608 hold still
# between actions). Background characters in our group shots fidget (S04 fishwife/harbourman/sailor 3 each in 4.5 s).
# This pass, per shot: the LEAD (nearest the camera at mid-shot) keeps its gestures, and a drop to rest that is followed by another
# raise within HOLDGAP frames is removed (the arm holds the pose through). Every other non-walking character's raise+drop pairs are
# flattened to its rest arm (h3/hr3/b3/b3b keys over the event window = the pre-event value). Walk cards (blegsW*/stride) skip.
#   blender -b X.blend -P gesthold.py -- OUT.blend    env GESTHOLD=0 off, SHOTS (default S04,S06,S07,S08,S11; S09/S10/S12 are
#   functional: lever, press, family), HOLDGAP 30, REST .10 (m from the rest hand = still "at rest")
import bpy, sys, os, json
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]
O = bpy.data.objects; sc = bpy.context.scene; SH = json.loads(sc['shots'])
E = lambda k, d: float(os.environ.get(k, d))
HOLDGAP, REST = int(E('HOLDGAP', 30)), E('REST', .10)
PARTS = ('_h3', '_hr3', '_b3', '_b3b')
log = []
if os.environ.get('GESTHOLD', '1') != '0':
    for s in os.environ.get('SHOTS', 'S04,S06,S07,S08,S11').split(','):
        f1, f2 = SH[s]; cam = O['cam_' + s]
        roots = [o for o in O if o.name.startswith(s + '_') and o.parent is None and o.type == 'EMPTY'
                 and not o.name.endswith('_SHW') and O.get(o.name + '_h3-1')]
        if not roots: continue
        sc.frame_set((f1 + f2) // 2)
        LM = dict(x.split(':') for x in os.environ.get('LEADS', 'S04:customs,S06:bookseller,S07:fisherman,S08:bookseller,S11:postman').split(',') if x)
        lead = O.get(s + '_' + LM[s]) if s in LM else None   # the character the NARRATION names (nearest-camera picked wrong ones)
        lead = lead or min(roots, key=lambda r: (r.matrix_world.translation - cam.matrix_world.translation).length)
        # sample hand-vs-shoulder per frame, plus walk state
        tr = {}
        for r in roots:
            for sd in ('-1', '1'):
                tr[(r.name, sd)] = []
        walk = {r.name: 0 for r in roots}
        for f in range(f1, f2 + 1):
            sc.frame_set(f)
            for r in roots:
                ri = r.matrix_world.inverted()
                for sd in ('-1', '1'):
                    h, ap = O[r.name + '_h3' + sd], O.get(r.name + '_ap' + sd)
                    tr[(r.name, sd)].append(ri @ h.matrix_world.translation - (ri @ ap.matrix_world.translation if ap else Vector()))
        for r in roots:   # walkers: the root (or _whole) travels > .2 m in the shot -> their arm swings are a walk cycle, skip
            pts = []
            for f in (f1, (f1 + f2) // 2, f2):
                sc.frame_set(f); pts.append((O.get(r.name + '_whole') or r).matrix_world.translation.copy())
            if max((p - pts[0]).length for p in pts) > .2: walk[r.name] = 99
        for (rn, sd), ps in tr.items():
            if walk[rn] > 3: continue
            rest = ps[0]
            away = [(p - rest).length > REST for p in ps]
            # windows where the hand is away from rest: [a, b) in shot-relative frames
            wins, i = [], 0
            while i < len(away):
                if away[i]:
                    j = i
                    while j < len(away) and away[j]: j += 1
                    wins.append([i, j]); i = j
                else: i += 1
            if not wins: continue
            acts = {}
            for nm in PARTS:
                o = O.get(rn + nm + sd)
                if o and o.animation_data and o.animation_data.action:
                    acts[nm] = o
            def flatten(a, b, val_frame):
                # set every location key of the arm parts in [a, b] to the value at val_frame (constant)
                for nm, o in acts.items():
                    for fc in o.animation_data.action.fcurves:
                        if fc.data_path != 'location': continue
                        v = fc.evaluate(val_frame)
                        for k in fc.keyframe_points:
                            if a - .5 <= k.co[0] <= b + .5: k.co[1] = v; k.handle_left[1] = v; k.handle_right[1] = v
                        for fr in (a, b):
                            if not any(abs(k.co[0] - fr) < .5 for k in fc.keyframe_points):
                                k = _kins(fc, fr, v)
                                if k is not None: k.interpolation = 'CONSTANT'   # insert can return None in 4.2 (listenpass lesson)
            if rn == lead.name:
                # hold through short drops between two raises
                for (a0, b0), (a1, b1) in zip(wins, wins[1:]):
                    if a1 - b0 <= HOLDGAP:
                        flatten(f1 + b0 - 1, f1 + a1, f1 + b0 - 1); log.append((rn, sd, 'hold', f1 + b0, f1 + a1))
            elif os.environ.get('BGREST', '0') == '1':   # OFF by default: guide l.1444 (Antigravity, required by rule 432): gesture
                # phrases run 0.6-1.3/s with no return to rest, and the idle floor never freezes; resting background gestures
                # contradicts that. Kept opt-in only.
                for a0, b0 in wins:
                    if b0 - a0 > E('MAXGEST', 45) or b0 >= len(ps) - 1 or a0 == 0: continue   # long holds / held props / start pose: keep
                    a_, b_ = f1 + max(a0 - 6, 0), f1 + min(b0 + 6, len(ps) - 1)   # include the rise and the drop
                    flatten(a_, b_, max(f1, a_ - 1)); log.append((rn, sd, 'rest', a_, b_))
print('GESTHOLD', len(log), log[:20])
bpy.ops.wm.save_as_mainfile(filepath=OUT)
