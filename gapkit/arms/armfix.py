"""armfix.py: put the elbows of a finished videokit scene on Rick's side and give the arms his length (ours were 1.13 head widths, his .77). Hands, props, bodies and timing stay as they are.
  python3.11 -I armfix.py IN.blend OUT.blend [--only NAME[,NAME]] [--skip NAME[,NAME]] [--rest NAME+1,NAME-1]
  --rest: arms that only hang, empty hand: the hand moves up so the arm is Rick's length (never on a hand that holds something)
Then run armcheck.py on OUT. It cannot repair TWIN, CROSS and SHARE: those poses need another job for one hand (poses.py)."""
import sys, os, math, re, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from armrule import want, wrong, bend, LEN
EASE = 3


def steady(sg, F, short=6):
    """drop side changes shorter than `short` frames, then let every real change pass through a straight arm"""
    v = [sg[f] for f in F]; R = []
    for x in v:
        if R and R[-1][0] == x: R[-1][1] += 1
        else: R.append([x, 1])
    while len(R) > 1:
        j = min(range(len(R)), key=lambda q: R[q][1])
        if R[j][1] >= short: break
        R[j][0] = R[j - 1][0] if j else R[1][0]; Q = []
        for r in R:
            if Q and Q[-1][0] == r[0]: Q[-1][1] += r[1]
            else: Q.append(r)
        R = Q
    v = [x for x, n in R for _ in range(n)]
    return {f: sum(v[max(0, i - EASE):i + EASE + 1]) / len(v[max(0, i - EASE):i + EASE + 1]) for i, f in enumerate(F)}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst'); ap.add_argument('--only', default=''); ap.add_argument('--skip', default=''); ap.add_argument('--rest', default=''); A = ap.parse_args()
    import bpy
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A.src)); s = bpy.context.scene; ob = bpy.data.objects; F = list(range(s.frame_start, s.frame_end + 1))
    who = sorted({m.group(1) for o in ob for m in [re.match(r'(.+)_arm[+-]1$', o.name)] if m and m.group(1) + '_lean' in ob}); who = [n for n in who if (not A.only or n in A.only.split(',')) and n not in A.skip.split(',')]
    M, P = {}, {}
    for f in F:
        s.frame_set(f)
        for n in who:
            M[n, f] = ob[n + '_lean'].matrix_world.copy(); I = M[n, f].inverted()
            for k in (1, -1): P[n, k, f] = [I @ (ob[f'{n}_arm{k:+d}'].matrix_world @ p.co.to_3d()) for p in ob[f'{n}_arm{k:+d}'].data.splines[0].points]
    rest = {(t[:-2], int(t[-2:])) for t in A.rest.split(',') if t}
    for n, k in sorted(rest):
        hv = ob.get(f'{n}_h{k:+d}'); ac = hv.animation_data.action if hv and hv.animation_data else None
        if (n, k, F[0]) not in P or not ac: print('ARMFIX --rest: no such arm', n, k); rest.discard((n, k)); continue
        new = {}
        for f in F:
            S, a, b, H = P[n, k, f]; d = math.hypot(H.x - S.x, H.z - S.z); H = S + (H - S) * (min(1., LEN * .97 / d) if d > 1e-6 else 1.); P[n, k, f][3] = H; new[f] = H
        for c in (0, 2):
            fc = ac.fcurves.find('location', index=c); fc.keyframe_points.clear(); fc.keyframe_points.add(len(F)); fc.keyframe_points.foreach_set('co', [x for f in F for x in (f, new[f][c])])
            for q in fc.keyframe_points: q.interpolation = 'LINEAR'
            fc.update()
    for n in who:
        if any(len(P[n, k, F[0]]) != 4 for k in (1, -1)): continue
        sg, h0 = {1: {}, -1: {}}, {1: {}, -1: {}}; turned = {}
        for f in F:
            X = {k: P[n, k, f][0] for k in (1, -1)}; turned[f] = t = abs(X[1].x + X[-1].x) > .012; near = min(X, key=lambda k: X[k].y); w = {}
            for k in (1, -1):
                S, a, b, H = [(p.x, p.z) for p in P[n, k, f]]; side = (near if t else (1 if X[k].x >= 0 else -1)); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)      # near arm left = faces right = the back is on the left
                d = math.dist(S, H) or 1e-6; px, pz = -(H[1] - S[1]) / d, (H[0] - S[0]) / d; h = ((m[0] - S[0]) * -(H[1] - S[1]) + (m[1] - S[1]) * (H[0] - S[0])) / d; g = math.copysign(bend(d, max(abs(h), .12 * d)), h); c = ((S[0] + H[0]) / 2 + px * g, (S[1] + H[1]) / 2 + pz * g); w[k] = (S, H, c, side, h)      # judged at the new length
            both = all(wrong(S, H, m, sd, t, True) for S, H, m, sd, h in w.values()) and all(not ob[f'{n}_arm{k:+d}'].hide_render for k in (1, -1))
            for k, (S, H, m, sd, h) in w.items(): h0[k][f] = h; sg[k][f] = want(S, H, sd) if wrong(S, H, m, sd, t, both) else (1 if h >= 0 else -1)
        for k in (1, -1):
            v = {}; start = 0
            for i in range(1, len(F) + 1):      # a turn of the body changes the drawing at once, so sides are smoothed only between turns
                if i == len(F) or turned[F[i]] != turned[F[i - 1]] or abs(P[n, k, F[i]][0].x - P[n, k, F[i - 1]][0].x) > .02: v.update(steady(sg[k], F[start:i])); start = i
            o = ob[f'{n}_arm{k:+d}']; act = o.data.animation_data.action; I0 = o.matrix_world.inverted(); new = {1: {}, 2: {}}; rot = {}; ch = 0
            for f in F:
                S, a, b, H = P[n, k, f]; D = H - S; d = math.hypot(D.x, D.z)
                if d < 1e-5: h = 0.; px = pz = 0.
                else: px, pz = -D.z / d, D.x / d; h = bend(d, max(abs(h0[k][f]), .12 * d)) * v[f]
                ch += abs(h - h0[k][f]) > .004
                for j, q, t, g in ((1, a, .33, 1.08), (2, b, .70, .92)):
                    c = S + D * t; c.x += px * h * g; c.z += pz * h * g; c.y = q.y; new[j][f] = c
                e = H - new[2][f]; rot[f] = math.atan2(-e.x, -e.z)
            if not ch and (n, k) not in rest: continue
            if (n, k) in rest: new[3] = {f: P[n, k, f][3] for f in F}
            for j in sorted(new):
                for c in range(3):
                    fc = act.fcurves.find(f'splines[0].points[{j}].co', index=c)
                    if fc is None: fc = act.fcurves.new(f'splines[0].points[{j}].co', index=c)
                    fc.keyframe_points.clear(); fc.keyframe_points.add(len(F)); fc.keyframe_points.foreach_set('co', [x for f in F for x in (f, (I0 @ (M[n, f] @ new[j][f]))[c])])
                    for q in fc.keyframe_points: q.interpolation = 'LINEAR'
                    fc.update()
            r = ob.get(f'{n}_hr{k:+d}')
            if r and r.animation_data and r.animation_data.action:
                fc = r.animation_data.action.fcurves.find('rotation_euler', index=1)
                if fc:
                    p = 0.; V = []
                    for f in F: a = rot[f]; a += 2 * math.pi * round((p - a) / (2 * math.pi)); p = a; V += [f, a]
                    fc.keyframe_points.clear(); fc.keyframe_points.add(len(F)); fc.keyframe_points.foreach_set('co', V); [setattr(q, 'interpolation', 'LINEAR') for q in fc.keyframe_points]; fc.update()
            print(f'ARMFIX {n} arm{k:+d}: {ch} of {len(F)} frames changed')
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A.dst), compress=True); print('ARMFIX saved'); sys.stdout.flush(); os._exit(0)


main()
