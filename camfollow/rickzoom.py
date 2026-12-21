"""rickzoom.py - WHAT Rick's zoom-ins land on (track K, owner Dec 21: "zoom in on particular props being interacted with,
particular actions ... backed by measurements"). Video measurement, no labels needed for the numbers below.

usage: python -I rickzoom.py <video.mp4> OUT_DIR [--sheet]

Zoom-in events (same LK + RANSAC similarity fit as rickfollow.py):
  crash  : |zoom| >= 2.5 %/f runs (rickfollow's crash events), zoom IN only
  push   : zoom >= 0.4 %/f for >= 10 f with >= 12 % total (slow push-ins)
Per event: composed similarity over the event -> its FIXED POINT = the point the zoom closes in on (zoom centre, in the
end frame's 0..1 coords), total scale, duration, and on the end frame the Rick face discs (white, low-saturation,
ink-ringed blobs: Rick's faces are flat white discs) -> face_at_centre (zoom centre inside a face disc box grown 25 %),
face_h (largest face disc height / frame height). --sheet writes one numbered end-frame strip per video (cross = zoom
centre) for by-eye target labels (face / hand / prop / body / place).
"""
import sys, os, json
import numpy as np, cv2

a = sys.argv[1:]
path, out = a[0], a[1]; os.makedirs(out, exist_ok=True)
SW = 270
cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS) or 30
frames = []
ok, fr = cap.read()
while ok:
    frames.append(cv2.resize(fr, (SW, int(round(fr.shape[0] * SW / fr.shape[1]))), interpolation=cv2.INTER_AREA)); ok, fr = cap.read()
n = len(frames); H = frames[0].shape[0]
G = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
M = [None] * n; Z = np.zeros(n); CUT = np.zeros(n, bool)
for i in range(1, n):
    p, c = G[i - 1], G[i]
    if float(np.abs(c.astype(np.float32) - p).mean()) > 30: CUT[i] = True; continue
    pts = cv2.goodFeaturesToTrack(p, 600, 0.01, 4)
    if pts is None or len(pts) <= 20: continue
    nx, st, _ = cv2.calcOpticalFlowPyrLK(p, c, pts, None, winSize=(15, 15), maxLevel=3)
    m = st.ravel() == 1
    if m.sum() <= 20: continue
    A, _ = cv2.estimateAffinePartial2D(pts[m].reshape(-1, 2), nx[m].reshape(-1, 2), method=cv2.RANSAC, ransacReprojThreshold=0.5)
    if A is None: continue
    z = (float(np.hypot(A[0, 0], A[1, 0])) - 1) * 100
    if abs(z) > 25 or np.hypot(*(A @ np.array([SW / 2, H / 2, 1]) - [SW / 2, H / 2])) * 4 > 220: CUT[i] = True; continue
    M[i] = A; Z[i] = z


def runs(mask, minlen):
    r, i = [], 1
    while i < n:
        if mask[i]:
            j = i
            while j + 1 < n and mask[j + 1] and not CUT[j + 1]: j += 1
            if j - i + 1 >= minlen: r.append((i, j))
            i = j + 1
        else: i += 1
    return r


ev = [("crash", s, e) for s, e in runs(Z >= 2.5, 1)]
ev += [("push", s, e) for s, e in runs((Z >= 0.4) & (Z < 2.5), 10) if Z[s:e + 1].sum() >= 12
       and not any(s <= ce and e >= cs for k, cs, ce in ev)]
ev.sort(key=lambda x: x[1])


def faces(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] > 225) & (hsv[..., 1] < 28)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    k, lab, st, cen = cv2.connectedComponentsWithStats(m)
    out_ = []
    for i in range(1, k):
        x, y, w, h, ar = st[i]
        if ar < 0.004 * SW * H or w > 0.95 * SW: continue
        fill = ar / float(w * h)
        if 0.55 <= fill <= 0.92 and 0.6 <= w / float(h) <= 1.7: out_.append((x, y, w, h))   # disc-like
    return out_


rows = []
for kind, s, e in ev:
    C = np.eye(3)
    for i in range(s, e + 1):
        if M[i] is not None: C = np.vstack([M[i], [0, 0, 1]]) @ C
    S = C[:2, :2]; t = C[:2, 2]; scale = float(np.sqrt(abs(np.linalg.det(S))))
    try: fp = np.linalg.solve(np.eye(2) - S, t)
    except np.linalg.LinAlgError: continue
    fe = min(n - 1, e + 2); img = frames[fe]
    fx, fy = float(fp[0] / SW), float(fp[1] / H)
    F = faces(img); hit = False; fh = 0.0
    for x, y, w, h in F:
        fh = max(fh, h / H)
        if x - 0.25 * w <= fp[0] <= x + 1.25 * w and y - 0.25 * h <= fp[1] <= y + 1.25 * h: hit = True
    rows.append({"kind": kind, "f0": s, "f1": e, "frames": e - s + 1, "scale": round(scale, 2),
                 "centre": [round(fx, 2), round(fy, 2)], "centre_in_frame": bool(0 <= fx <= 1 and 0 <= fy <= 1),
                 "faces": len(F), "face_at_centre": hit, "face_h": round(fh, 3), "end_frame": fe})
name = os.path.splitext(os.path.basename(path))[0]
json.dump({"video": path, "fps": fps, "frames": n, "events": rows}, open(os.path.join(out, name + "_zoom.json"), "w"), indent=1)
if "--sheet" in a and rows:
    tiles = []
    for k_, r in enumerate(rows):
        im = frames[r["end_frame"]].copy(); cx, cy = int(r["centre"][0] * SW), int(r["centre"][1] * H)
        if r["centre_in_frame"]: cv2.drawMarker(im, (cx, cy), (0, 0, 255), cv2.MARKER_CROSS, 18, 2)
        cv2.putText(im, "%d %s x%.1f" % (k_, r["kind"][0], r["scale"]), (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
        tiles.append(im)
    per = 10
    for p_ in range(0, len(tiles), per):
        row = tiles[p_:p_ + per] + [np.zeros_like(tiles[0])] * (per - len(tiles[p_:p_ + per]))
        cv2.imwrite(os.path.join(out, "%s_sheet%d.jpg" % (name, p_ // per)), np.hstack(row))
cz = [r for r in rows if r["kind"] == "crash"]; pu = [r for r in rows if r["kind"] == "push"]
print(json.dumps({"video": name, "zoom_in_events": len(rows), "crash": len(cz), "push": len(pu),
                  "face_at_centre_share": round(np.mean([r["face_at_centre"] for r in rows]), 2) if rows else None,
                  "end_face_h_med": round(float(np.median([r["face_h"] for r in rows if r["face_h"] > 0] or [0])), 3)}))
