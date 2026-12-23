"""ARMS: do the arms in one finished scene bend and pair up the way Rick's do?
  python3.11 -I armcheck.py SCENE.blend [--from F --to F] [--json OUT]        (python with bpy 4.2)
Reads videokit people: curves NAME_arm+1 / NAME_arm-1 (four points) and the empty NAME_lean. Every frame, only arms that are shown and inside the picture.
  IN     the elbow is on the wrong side: in over the body, or up, where Rick's goes out or down (armrule.py)
  CROSS  front body: both hands on the wrong side of the middle, forearms not stacked like folded arms
  FOLD   the arm is folded tighter than any of Rick's: the hand is too near the shoulder
  LONG   shoulder-elbow-hand is longer than Rick's longest arm (1.07 head widths, his middle .77)
  SAME   front body: both arms bow to the same side
  TWIN   turned body: two arms side by side although the hands hold different things (hide the far arm, or give it another job)
  SHARE  two people stand in the same arm pose at the same time
Last line: ARMS OK / ARMS FAIL n / ARMS NOT RUN why. Exit 0 only for OK."""
import sys, os, json, math, re, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); L = json.load(open(os.path.join(HERE, 'limits_arms.json')))
from armrule import wrong, LONGEST, HEAD


def out(msg, code):
    print(msg, flush=True); sys.stdout.flush(); os._exit(code)


def runs(fr, gap=2):
    r = []
    for f in sorted(fr):
        if r and f - r[-1][1] <= gap: r[-1][1] = f
        else: r.append([f, f])
    return [(a, b) for a, b in r if b - a + 1 >= L['min_frames']]


def shape(P):
    """P = four points (x to the right, z up) in body space -> shoulder, hand, which way the curve bows, elbow angle"""
    S, a, b, H = P; m = [(a[i] + b[i]) / 2 for i in (0, 1)]; D = (H[0] - S[0], H[1] - S[1]); n = math.hypot(*D)
    if n < 1e-5: return S, H, (0, 0), 0., 0., S
    E = tuple(m); t = ((m[0] - S[0]) * D[0] + (m[1] - S[1]) * D[1]) / n / n; o = (m[0] - S[0] - D[0] * t, m[1] - S[1] - D[1] * t); h = math.hypot(*o); el = 2 * math.degrees(math.atan2(n / 2, h)) if h > 1e-6 else 180.
    return S, H, ((o[0] / h, o[1] / h) if h > 1e-6 else (0, 0)), h / n, el, E


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('blend'); ap.add_argument('--from', dest='a', type=int); ap.add_argument('--to', dest='b', type=int); ap.add_argument('--json'); A = ap.parse_args()
    try:
        import bpy
        from bpy_extras.object_utils import world_to_camera_view as w2c
    except ImportError: out('ARMS NOT RUN needs python3.11 with bpy', 2)
    if not os.path.isfile(A.blend): out('ARMS NOT RUN no such file', 2)
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A.blend)); s = bpy.context.scene; ob = bpy.data.objects
    who = sorted({m.group(1) for o in ob for m in [re.match(r'(.+)_arm[+-]1$', o.name)] if m and o.type == 'CURVE'})
    who = [n for n in who if n + '_lean' in ob and all(f'{n}_arm{k}' in ob for k in ('+1', '-1'))]
    if not who: out('ARMS NOT RUN no videokit people in this file', 2)
    bad = {}; pose = {}; share = {}; seen = 0; rec = []
    for f in range(A.a if A.a is not None else s.frame_start, (A.b if A.b is not None else s.frame_end) + 1):
        s.frame_set(f); now = {}
        for n in who:
            I = ob[n + '_lean'].matrix_world.inverted(); arm, ys, sx = {}, {}, {}
            for k in (1, -1):
                o = ob[f'{n}_arm{k:+d}']; sp = o.data.splines[0]; pts = sp.bezier_points if sp.type == 'BEZIER' else sp.points
                W = [o.matrix_world @ p.co.to_3d() for p in pts]
                if len(W) != 4: continue
                P = [I @ w for w in W]; sx[k], ys[k] = P[0].x, P[0].y; c = [w2c(s, s.camera, w) for w in W]
                if o.hide_render or not any(0 < q.x < 1 and 0 < q.y < 1 and q.z > 0 for q in c): continue
                arm[k] = shape([(p.x, p.z) for p in P])
            if not arm or len(sx) < 2: continue
            seen += 1; turned = abs(sx[1] + sx[-1]) > .012; near = min(ys, key=ys.get); fwd = 0
            if turned: fwd = 1 if near == -1 else -1      # near arm is the left one when the body faces right
            sd = {k: -fwd if turned else (1 if sx[k] >= 0 else -1) for k in arm}; both = len(arm) == 2 and all(wrong(a[0], a[1], a[5], sd[k], turned, True) for k, a in arm.items())
            for k, (S, H, d, bow, el, E) in arm.items():
                side = sd[k]
                rec.append((f, n, k, turned, round(d[0] * side, 2), round(d[1], 2), round(bow, 2), round(el)))
                if wrong(S, H, E, side, turned, both): bad.setdefault((n, k, 'IN'), []).append(f)
                if 2 * math.hypot(math.dist(S, H) / 2, bow * math.dist(S, H)) > LONGEST * 1.02: bad.setdefault((n, k, 'LONG'), []).append(f)
                if el < L['elbow_min_deg']: bad.setdefault((n, k, 'FOLD'), []).append(f)
            if len(arm) == 2:
                (S1, H1, d1, b1, *_a), (S2, H2, d2, b2, *_b) = arm[1], arm[-1]; apart = math.dist(H1, H2) > L['hands_apart']; same = d1[0] * d2[0] > .1 and b1 > .08 and b2 > .08
                ang = abs((math.degrees(math.atan2(H1[1] - S1[1], H1[0] - S1[0]) - math.atan2(H2[1] - S2[1], H2[0] - S2[0])) + 180) % 360 - 180)
                if not turned and same and apart: bad.setdefault((n, 0, 'SAME'), []).append(f)
                mid = (S1[0] + S2[0]) / 2; w = abs(S1[0] - S2[0])
                if not turned and (H1[0] - mid) * (S1[0] - mid) < -.1 * w * w and (H2[0] - mid) * (S2[0] - mid) < -.1 * w * w and not (abs(H1[0] - H2[0]) > .55 * w and max(H1[1], H2[1]) > min(S1[1], S2[1]) - .16): bad.setdefault((n, 0, 'CROSS'), []).append(f)
                if turned and same and apart and ang < L['twin_deg']: bad.setdefault((n, 0, 'TWIN'), []).append(f)
            now[n] = {(k * (fwd or 1)): (H[0] - S[0], H[1] - S[1]) for k, (S, H, *_r) in arm.items()}, turned
        N = sorted(now)
        G = {}
        for i, a in enumerate(N):
            for b in N[i + 1:]:
                (x, tx), (y, ty) = now[a], now[b]
                if tx != ty or set(x) != set(y): continue
                m = max(math.hypot(x[k][0] - y[k][0], x[k][1] - y[k][1]) for k in x)
                if m < L['share_dist']: G.setdefault(a, set()).add(b); G.setdefault(b, set()).add(a)
        for a in G:
            for b in G[a]:
                if a < b and len(G[a]) < 3 and len(G[b]) < 3: share.setdefault((a, b), []).append(f)      # four or more alike = an army or an orchestra, as in Rick 22
    n = 0; say = {'IN': 'elbow on the wrong side', 'CROSS': 'hands cross in front of the belly', 'FOLD': 'hand too near the shoulder', 'LONG': "longer than Rick's longest arm", 'SAME': 'both arms bow to the same side', 'TWIN': 'two arms side by side, hands on different things'}
    for (p, k, w), fr in sorted(bad.items()):
        for a, b in runs(fr): n += 1; print(f'ARMS FAIL {w} {p}{" arm%+d" % k if k else ""} f{a}-{b}: {say[w]}')
    for (p, q), fr in sorted(share.items()):
        for a, b in runs(fr):
            if b - a + 1 >= L['share_frames']: n += 1; print(f'ARMS FAIL SHARE {p} and {q} f{a}-{b}: same arm pose')
    if A.json: json.dump(rec, open(A.json, 'w'))
    if not seen: out('ARMS NOT RUN no person with arms inside the picture', 2)
    out(f'ARMS FAIL {n}' if n else 'ARMS OK', 1 if n else 0)


main()
