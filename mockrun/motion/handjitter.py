"""handjitter.py (track M; owner Dec 21 07:13Z: "the left hand or arm ... move back and forth for no reason. I don't want these
unnecessary movements"). Rick's hands are KEYED, not noise: a pose snaps in 1-2 f, holds, and changes on a beat (Q7/Q8 keyed-not-mocap,
M-A2 releases 13/13 snaps, track M Dec 19). A hand that drifts out and back again without a contact or a cue is the fault.
Per free arm (no grip +-4 f), the hand relative to its shoulder, in the shot camera's screen plane, in HW:
  JITTER   a SLOW back-and-forth (no frame faster than SNAP HW/f, i.e. not a Rick snap), outside walks: the hand leaves a held spot by > AMP HW and comes back within RET of it inside WIN frames, with no
           contact or narract cue in between. Reported per arm as count and per-minute rate; gate: at most MAXPM per minute.
  python bpyrun.py -- X.blend handjitter.py OUT.json [--shots S05,S06] [--contacts C.json] [--cues F1-F2,...]
  env AMP .04, RET .5 (share of the excursion), WIN 40, MAXPM 2, SNAP .03 HW/f
  --fix OUT.blend: each jitter window is held at its start pose (hand and elbows keyed by deltas, 2 f ease)
"""
import bpy, sys, os, re, json
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
FIX = arg('--fix')
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); CJ = arg('--contacts')
CUES = [tuple(int(x) for x in c.split('-')) for c in filter(None, (arg('--cues', '') or '').split(','))]
MOVE = json.loads(bpy.context.scene.get('move_hold', '[]'))      # planned mannerisms (narract): a cause of their own
E = os.environ.get; AMP, RET, WIN, MAXPM = float(E('AMP', .04)), float(E('RET', .5)), int(E('WIN', 40)), float(E('MAXPM', 2)); SNAP = float(E('SNAP', .03))
O = bpy.data.objects; sc = bpy.context.scene; FPS = sc.render.fps or 30
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
grip = {}
if CJ and os.path.exists(CJ):
    ev = json.load(open(CJ)); ev = ev.get('events', ev) if isinstance(ev, dict) else ev
    for e in ev:
        if 'grab' in e and 'release' in e: grip.setdefault((e['char'], re.sub(r'^h3', '', e.get('hand', '')) or '*'), []).append((e['grab'], e['release']))
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
def hw_of(c):
    face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
    return face.dimensions.x * 810 / 1024 if face else .43
res = {'faults': [], 'arms': {}}; work = []
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cam = O.get('cam_' + S) or sc.camera
    for c in [c for c in chars if c.name.split('_')[0] == S]:
        HW = hw_of(c)
        for sd in ('1', '-1'):
            ap, h3, n3 = O.get('%s_ap%s' % (c.name, sd)), O.get('%s_h3%s' % (c.name, sd)), O.get('%s_n3%s' % (c.name, sd))
            if not (ap and h3 and n3): continue
            P = {}; WL = [o for o in O if o.name.startswith(c.name + '_wleg') and re.search(r'_wleg[+-]1(\.\d+)?$', o.name)]      # every walk, not only the first
            for f in range(f0, f1):
                sc.frame_set(f)
                if c.hide_render or n3.hide_render: continue
                walking = any(not w.hide_render for w in WL)
                if walking: continue                                   # walk swing is Rick's (opposite the legs), not jitter
                held = any(g - 4 <= f <= r + 4 for g, r in grip.get((c.name, sd), []) + grip.get((c.name, '*'), [])) or any(x <= f <= y for x, y in CUES) or any(c_ == c.name and s_ == sd and x - 7 <= f <= y + 7 for c_, s_, x, y in MOVE)
                if held: continue
                m = cam.matrix_world.to_3x3(); d = h3.matrix_world.translation - ap.matrix_world.translation
                P[f] = Vector((d.dot(m.col[0]), d.dot(m.col[1]))) / HW
            fr = sorted(P); ev = []; i = 0
            while i < len(fr):
                f = fr[i]; base = P[f]; j = i + 1; peak, pf = 0.0, None
                while j < len(fr) and fr[j] - f <= WIN and fr[j] - fr[j - 1] == 1:
                    dd = (P[fr[j]] - base).length
                    if dd > peak: peak, pf = dd, fr[j]
                    if peak > AMP and dd < RET * peak and fr[j] > pf:      # went out and came back: a back-and-forth
                        vmax = max((P[fr[k]] - P[fr[k - 1]]).length for k in range(i + 1, j + 1))
                        if vmax < SNAP: ev.append((f, pf, fr[j], round(peak, 3)))   # a slow drift out and back (no snap = no beat)
                        break
                    j += 1
                i = j if ev and ev[-1][0] == f else i + 1
            mins = max(len(fr) / FPS / 60, 1e-6); rate = len(ev) / mins
            if ev: work.append((c, sd, cam, HW, P, ev))
            res['arms']['%s %s' % (c.name, sd)] = dict(free_frames=len(fr), jitters=len(ev), per_min=round(rate, 1), events=ev[:12])
            if fr and rate > MAXPM:
                res['faults'].append(dict(kind='JITTER', ch=c.name, sd=sd, what='arm %s: %d back-and-forth moves with no cause in %d free frames (%.1f/min > %g), first f%d-f%d %.3f HW' % (sd, len(ev), len(fr), rate, MAXPM, ev[0][0], ev[0][2], ev[0][3])))
print('HANDJITTER %s %d arms | faults %d' % ('OK' if not res['faults'] else 'FAIL', len(res['arms']), len(res['faults'])))
for x in res['faults']: print('  ', x['kind'], x['ch'], x['what'])
json.dump(res, open(OUTJ, 'w'), indent=1, default=str)
if FIX and work:
    D = {}
    def to_ps(o, Pw):
        pm = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None
        return (pm.inverted() @ Pw) if pm else Pw
    for c, sd, cam, HW, P, ev in work:
        ap, b3, b3b, h3 = [O['%s_%s%s' % (c.name, k, sd)] for k in ('ap', 'b3', 'b3b', 'h3')]
        for f0_, pf, f1_, pk in ev:
            for f in range(f0_ + 1, f1_ + 1):
                w = min(1.0, (f - f0_) / 2, (f1_ + 2 - f) / 2) if f > f1_ - 2 else min(1.0, (f - f0_) / 2 + .5)
                sc.frame_set(f); m = cam.matrix_world.to_3x3()
                dv = (P[f0_] - P[f]) * HW * w
                dW = m.col[0] * dv.x + m.col[1] * dv.y
                for o, t in ((h3, 1.0), (b3b, 2 / 3), (b3, 1 / 3)):
                    X = o.matrix_world.translation
                    dl = to_ps(o, X + dW * t) - to_ps(o, X)
                    for i in range(3): D.setdefault((o.name, i), {}); D[(o.name, i)][f] = D[(o.name, i)].get(f, 0) + dl[i]
        print('HANDJITTER_FIX', c.name, 'arm', sd, 'held still over %d drift windows' % len(ev))
    for (n, i), d in D.items():
        o = O[n]; A_ = o.animation_data.action if o.animation_data and o.animation_data.action else None
        if not A_: o.animation_data_create(); A_ = bpy.data.actions.new(n + 'Action'); o.animation_data.action = A_
        fc = A_.fcurves.find('location', index=i); st = o.location[i]; fr = sorted(d)
        base = {f: fc.evaluate(f) if fc and len(fc.keyframe_points) else st for f in range(fr[0] - 1, fr[-1] + 2)}
        fc = fc or A_.fcurves.new('location', index=i)
        for f, b in base.items():
            kp = fc.keyframe_points.insert(f, b + d.get(f, 0.0), options={'FAST'}); kp.interpolation = 'LINEAR'
        fc.update()
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('HANDJITTER_FIX_OK', FIX)
