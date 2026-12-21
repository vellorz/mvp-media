"""beatpush.py - what Rick's camera does WHILE a beat holds (track K, Dec 21), so beat_mode can move like him.

usage: python -I beatpush.py beats_byeye.csv OUT.json video1.mp4 [video2.mp4 ...]      (video names start with the csv vid)

Per-frame similarity fit (LK + RANSAC, as rickzoom.py). In each labelled beat (Q17 csv: vid,t0,t1,named) the frames are
split at cuts, crash zooms (|zoom| >= 2.5 %/f) and whips (centre shift >= 6 % of frame width per frame); the LONGEST
remaining settled run is the hold. Per hold (>= 8 f): zoom_pct = net scale change over the hold, zoom_pct_s = per second,
pan = net centre shift in % of frame width/height. The fit follows the dominant surface, so characters add some noise.
"""
import csv, json, os, sys
import numpy as np, cv2

CRASH, WHIP, SW, MINF = 2.5, 6.0, 270, 8


def fit(path):
    cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS) or 30; prev = None; Z, X, Y, bad = [], [], [], []
    while True:
        ok, fr = cap.read()
        if not ok: break
        H = int(round(fr.shape[0] * SW / fr.shape[1])); g = cv2.cvtColor(cv2.resize(fr, (SW, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        z = x = y = 0.0; b = True
        if prev is not None and float(np.abs(g.astype(np.float32) - prev).mean()) <= 30:
            pts = cv2.goodFeaturesToTrack(prev, 600, 0.01, 4)
            if pts is not None and len(pts) > 20:
                nx, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None, winSize=(15, 15), maxLevel=3); m = st.ravel() == 1
                A = cv2.estimateAffinePartial2D(pts[m].reshape(-1, 2), nx[m].reshape(-1, 2), method=cv2.RANSAC,
                                                ransacReprojThreshold=0.5)[0] if m.sum() > 20 else None
                if A is not None:
                    z = (float(np.hypot(A[0, 0], A[1, 0])) - 1) * 100
                    d = A @ np.array([SW / 2, H / 2, 1]) - [SW / 2, H / 2]; x, y = 100 * d[0] / SW, 100 * d[1] / H
                    b = abs(z) >= CRASH or np.hypot(d[0], d[1]) * 100 / SW >= WHIP
        Z.append(z); X.append(x); Y.append(y); bad.append(b); prev = g
    return fps, np.array(Z), np.array(X), np.array(Y), np.array(bad)


def stats(v):
    return {k: round(float(np.percentile(v, q)), 2) for k, q in (("p10", 10), ("p25", 25), ("p50", 50), ("p75", 75), ("p90", 90))} if len(v) else None


def main():
    beats = list(csv.DictReader(open(sys.argv[1]))); rows = []
    for path in sys.argv[3:]:
        vid = os.path.basename(path)[:2]; mine = [b for b in beats if b["vid"].zfill(2) == vid]
        if not mine: continue
        fps, Z, X, Y, bad = fit(path)
        for b in mine:
            i, e = max(1, int(round(float(b["t0"]) * fps))), min(len(Z), int(round(float(b["t1"]) * fps))); best = (0, 0)
            while i < e:
                if bad[i]: i += 1; continue
                j = i
                while j < e and not bad[j]: j += 1
                if j - i > best[1] - best[0]: best = (i, j)
                i = j
            s, t = best
            if t - s < MINF: rows.append({"vid": vid, "t0": b["t0"], "named": b["named"], "hold": t - s}); continue
            tot = float(np.exp(np.log1p(Z[s:t] / 100).sum()) - 1) * 100
            rows.append({"vid": vid, "t0": b["t0"], "named": b["named"], "hold": t - s, "zoom_pct": round(tot, 2),
                         "zoom_pct_s": round(tot * fps / (t - s), 2), "pan_x": round(float(X[s:t].sum()), 2), "pan_y": round(float(Y[s:t].sum()), 2)})
    def summ(R):
        H = [r for r in R if "zoom_pct" in r]; z = [r["zoom_pct"] for r in H]
        n = max(1, len(H))
        return {"beats": len(R), "holds": len(H), "hold_f": stats([r["hold"] for r in H]), "zoom_pct": stats(z), "abs_zoom_pct": stats(np.abs(z)),
                "zoom_pct_s": stats([r["zoom_pct_s"] for r in H]), "abs_pan_x": stats([abs(r["pan_x"]) for r in H]), "abs_pan_y": stats([abs(r["pan_y"]) for r in H]),
                "share_in>2%": round(sum(v > 2 for v in z) / n, 2), "share_out<-2%": round(sum(v < -2 for v in z) / n, 2),
                "in_only": stats([v for v in z if v > 2]),
                "share_still": round(sum(abs(r["zoom_pct"]) <= 2 and abs(r["pan_x"]) <= 2 and abs(r["pan_y"]) <= 2 for r in H) / n, 2)}
    res = {"all": summ(rows)}
    for c in sorted({r["named"] for r in rows}): res[c] = summ([r for r in rows if r["named"] == c])
    for v in sorted({r["vid"] for r in rows}): res["vid" + v] = summ([r for r in rows if r["vid"] == v])
    json.dump({"summary": res, "rows": rows}, open(sys.argv[2], "w"), indent=1)
    for k, v in res.items(): print(k, json.dumps(v))


if __name__ == "__main__": main()
