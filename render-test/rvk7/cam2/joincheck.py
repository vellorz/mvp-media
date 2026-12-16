# joincheck.py (camera thread, Dec 16 2026, AY.28): Rick-like hard cuts between consecutive shots (one join device = hard cut;
# nojoins hides scene-build wipes). Per cut (midpoint of the two shots' overlap) checks, from the Blender cameras:
#  DOUBLE_PUSH  both sides push in (lead head growing > PUSHR per 6 f) -> reads as one long double zoom (old rule: no push-in
#               on both sides of a join). Fix: drop the incoming shot's entry push (camrick crash) or start it 6 f later.
#  JUMPCUT      same lead character on both sides with head size ratio within 1/1.25..1.25 and x within .12 W -> jump cut.
#  POP          camera jumps inside a shot near the cut (step > POPK x the shot's median step in the last/first 8 f).
# usage: blender -b X.blend -P joincheck.py -- OUT.json [S02 S03 ...]   (default all shots in order). Exit code 0; prints JOINCHECK lines.
import bpy, json, re, sys, os, math
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]; ONLY = a[1:]
PUSHR, POPK = float(os.environ.get('PUSHR', '1.04')), float(os.environ.get('POPK', '6'))
sc = bpy.context.scene; O = bpy.data.objects
shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in sc['shots'].items()}
order = [s for s, _ in sorted(shots.items(), key=lambda x: x[1][0]) if ('cam_' + s) in O and (not ONLY or s in ONLY)]
def heads(S): return [(o.name, O[o.name + '_hp']) for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O]
def lead(S, f):
    cam = O['cam_' + S]; sc.frame_set(f); best = None
    R = (cam.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()
    for n, h in heads(S):
        if O[n].hide_render: continue
        p = h.matrix_world.translation; v = w2c(sc, cam, p)
        if v.z > 0 and 0 <= v.x <= 1 and 0 <= v.y <= 1:
            w = abs(w2c(sc, cam, p + R * .175).x - v.x) * 2
            if best is None or w > best[2]: best = (n.split('_', 1)[1], v.x, w)
    return best
def steps(S, f0, f1):
    cam = O['cam_' + S]; out = []; prev = None
    for f in range(f0, f1 + 1):
        sc.frame_set(f); m = cam.matrix_world; d = (m.translation.copy(), m.to_quaternion())
        if prev: out.append((d[0] - prev[0]).length + prev[1].rotation_difference(d[1]).angle * 2)
        prev = d
    return out
rep = []
for A, B in zip(order, order[1:]):
    (a0, a1), (b0, b1) = shots[A], shots[B]; cut = (b0 + a1) // 2 if a1 >= b0 else b0
    la0, la1 = lead(A, cut - 6), lead(A, cut); lb0, lb1 = lead(B, cut), lead(B, cut + 6)
    r = dict(cut=cut, out=A, inn=B, lead_out=la1, lead_in=lb0, faults=[])
    pa = la0 and la1 and la0[0] == la1[0] and la1[2] / max(la0[2], 1e-6) > PUSHR
    pb = lb0 and lb1 and lb0[0] == lb1[0] and lb1[2] / max(lb0[2], 1e-6) > PUSHR
    if pa and pb: r['faults'].append('DOUBLE_PUSH out x%.2f in x%.2f' % (la1[2] / la0[2], lb1[2] / lb0[2]))
    if la1 and lb0 and la1[0] == lb0[0] and 1 / 1.25 < lb0[2] / la1[2] < 1.25 and abs(lb0[1] - la1[1]) < .12: r['faults'].append('JUMPCUT %s size x%.2f dx %.2f' % (la1[0], lb0[2] / la1[2], lb0[1] - la1[1]))
    for S, f0, f1 in ((A, max(a0, cut - 12), min(a1, cut + 3)), (B, max(b0, cut - 3), min(b1, cut + 12))):
        st = steps(S, f0, f1); full = steps(S, shots[S][0], shots[S][1]); med = sorted(full)[len(full) // 2] if full else 0
        mx = max(st) if st else 0
        if med > 1e-5 and mx > POPK * med and mx > .02: r['faults'].append('POP %s step %.3f vs median %.4f near cut' % (S, mx, med))
    rep.append(r); print('JOINCHECK', A, '->', B, 'cut', cut, 'out', la1, 'in', lb0, r['faults'] or 'OK', flush=True)
json.dump(rep, open(OUT, 'w'), indent=0)
