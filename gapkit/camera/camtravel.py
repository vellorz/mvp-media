"""camtravel.py - finds every place where the camera physically travels to a new view, and every join, in a finished film (Q, Dec 23).

usage: python -I camtravel.py FILM [--json OUT]     (reads the film, about 1 s per second of film)
A travel = the picture keeps its content moving frame by frame (feature tracks agree) and, over the move, shifts by at least MOVE picture
widths (pan, zoom and turn together). A join = tracks break: blend (over 2 or more frames) or plain cut (one frame)."""
import json, sys
import numpy as np, cv2
W, H = 270, 480
FAST, MOVE, GAP = .016, .55, 3          # share of picture width per frame; total shift; frames of calm allowed inside one move
G = np.array([[x * W, y * H] for y in (.15, .4, .65) for x in (.1, .5, .9)], np.float64)


def motion(path):
    cap = cv2.VideoCapture(path); fps = cap.get(5) or 30; prev = None; M = []; T = []
    while True:
        ok, f = cap.read()
        if not ok: break
        g = cv2.cvtColor(cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        t = cv2.resize(f, (54, 96), interpolation=cv2.INTER_AREA)[:62].astype(np.int16)
        if prev is not None:
            mask = np.full((H, W), 255, np.uint8); mask[int(.66 * H):int(.75 * H)] = 0      # captions
            p = cv2.goodFeaturesToTrack(prev, 260, .008, 7, mask=mask); m = z = None; share = 0.; dx = dy = 0.
            if p is not None and len(p) >= 12:
                q, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p, None, winSize=(21, 21), maxLevel=4)
                b, st2, _ = cv2.calcOpticalFlowPyrLK(g, prev, q, None, winSize=(21, 21), maxLevel=4)
                k = (st.ravel() == 1) & (st2.ravel() == 1) & (np.linalg.norm((b - p).reshape(-1, 2), axis=1) < 1.5)
                if k.sum() >= 10:
                    A, inl = cv2.estimateAffinePartial2D(p[k], q[k], method=cv2.RANSAC, ransacReprojThreshold=2.5)
                    if A is not None:
                        share = float(inl.sum()) / len(p); d = (G @ A[:, :2].T + A[:, 2]) - G
                        m = float(np.sqrt((d ** 2).sum(1).mean())) / W; z = float(np.log(max(1e-3, np.hypot(A[0, 0], A[1, 0])))); dx, dy = d.mean(0) / W
            M.append((m, z, share, float(np.abs(t - T).mean()), dx, dy))
        prev, T = g, t
    return M, fps


def events(M):
    n = len(M); s = np.array([x[0] if x[0] is not None and x[2] > .12 and x[0] < .6 else np.nan for x in M]); D = np.array([x[3] for x in M])
    sh = np.array([x[2] for x in M]); joins = []; i = 3
    while i < n - 3:
        around = max(np.median(D[i - 3:i]), np.median(D[i + 1:i + 4]), 1.)
        if D[i] >= 30 and D[i] >= 4 * around: joins.append((i + 1, i + 1, "cut")); i += 5; continue
        i += 1
    travels = []; a = None; calm = 0; cuts = {j[0] for j in joins}
    for i in range(n + 1):
        on = i < n and s[i] == s[i] and s[i] >= FAST and (i + 1) not in cuts
        if on:
            if a is None: a = i
            last = i; calm = 0
        elif a is not None:
            calm += 1
            if calm > GAP or i == n or (i + 1) in cuts:
                seg = s[a:last + 1]; tot = float(np.nansum(seg)); z = float(sum(x[1] for x in M[a:last + 1] if x[1] is not None))
                dx = float(sum(x[4] for x in M[a:last + 1])); dy = float(sum(x[5] for x in M[a:last + 1]))
                if tot >= MOVE and last - a >= 4:
                    pk = int(np.nanargmax(seg)); travels.append(dict(f0=a, f1=last + 1, n=last - a + 1, shift=round(tot, 2), zoom=round(float(np.exp(z)), 2), dx=round(dx, 2), dy=round(dy, 2), peak=round(float(np.nanmax(seg)), 3), peak_at=round(pk / max(1, len(seg) - 1), 2)))
                a = None; calm = 0
    return joins, travels


if __name__ == "__main__":
    for p in [x for x in sys.argv[1:] if not x.startswith("--")][:1]:
        M, fps = motion(p); j, t = events(M); sec = (len(M) + 1) / fps
        print("%s %.1f s: %d plain cuts, %d travels, %.1f a minute, travelling %.0f %% of the time" % (p.split("/")[-1], sec, len(j), len(t), len(t) / sec * 60, 100 * sum(x["n"] for x in t) / len(M)))
        for x in t: print("  ", x)
        if "--json" in sys.argv: json.dump(dict(film=p.split("/")[-1], seconds=sec, joins=j, travels=t, motion=[[None if v is None else round(v, 4) for v in m] for m in M]), open(sys.argv[sys.argv.index("--json") + 1], "w"))
