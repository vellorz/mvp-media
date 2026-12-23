"""rickfollow.py - camera-follow + per-shot camera metrics from a finished video (track K, fix 7, mock run 2026-12-19).

usage: python -I rickfollow.py <video.mp4> [--json out.json] [--events]

Per frame (measured at 270 px width, reported in px at 1080 width, like rickcam/smooth_camera):
  camera  = RANSAC similarity fit to LK-tracked corners (as smooth_camera.py; flat card characters give few corners, the painted set many);
  subject = median residual of the RANSAC outliers (> 0.6 px/f@270) after the camera fit.
Cuts: mean grey difference > 30 (same as smooth_camera.py), or a one-frame fit of > 25 % zoom or > 220 px@1080 shift.

Metrics:
  moving_pct            % of frames with camera speed > 1.5 px/f (speed = translation + zoom as px at the frame edge; = 100 - rickcam still_pct)
  shot_motion_med       median over shots (>= 12 f) of the shot's mean camera speed, px/f
  shot_moving_share     share of shots (>= 12 f) whose camera moves on >= 30 % of their frames
  crash_zooms/min       crash-zoom EVENTS per minute: runs of frames with |zoom rate| >= 2.5 %/f (a snap push or pull),
                        events closer than 6 f merged (rickcam's 'sudden zooms/min' counts jump frames, not events)
  crash_zooms           crash-zoom events in the whole video
  travel_events         windows where a subject travels >= 0.12 W against the background in one direction
                        (residual speed > 1.5 px/f for >= 10 f, direction stable)
  follow_share          (really a COUPLED-move share, K2 check vs Gemini labels: out/K2/SCORE.md) share of travel events where the camera FOLLOWS: it pans/trucks >= 25 % of the subject's
                        travel in the same direction, or zooms >= 10 % across the event (G162 'coupled' move)
  follow_ratio_med      median over travel events of (camera travel along the subject's direction) / (subject travel)
Exit 0 always (gating is done by camgate.py against Rick's band).
"""
import json, sys
import numpy as np, cv2

a = sys.argv[1:]
if not a: print(__doc__); sys.exit(2)
path = a[0]
SW = 270; K = 1080 / SW
cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS) or 30
ok, fr = cap.read()
if not ok: print("cannot read", path); sys.exit(2)

fr0_w = fr.shape[1]


def grey(f):
    h, w = f.shape[:2]
    if w > 1080: f = cv2.resize(f, (1080, int(round(h * 1080 / w))), interpolation=cv2.INTER_AREA)   # the zoom count moves with the picture size
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); h, w = g.shape
    return cv2.resize(g, (SW, int(round(h * SW / w))), interpolation=cv2.INTER_AREA)


prev = grey(fr); H = prev.shape[0]
gy, gx = np.mgrid[6:H - 6:complex(0, 42), 6:SW - 6:complex(0, 24)]
P = np.stack([gx.ravel(), gy.ravel()], 1).astype(np.float32)
c0 = np.array([SW / 2, H / 2, 1.0])
T, Z, CUT, R = [], [], [], []      # camera translation (px@1080), zoom %/f, cut flag, subject residual vector (px@1080)
while True:
    ok, fr = cap.read()
    if not ok: break
    cur = grey(fr)
    cut = float(np.abs(cur.astype(np.float32) - prev).mean()) > 30
    t = (0.0, 0.0); z = 0.0; r = (0.0, 0.0)
    if not cut:
        pts = cv2.goodFeaturesToTrack(prev, 600, 0.01, 4)
        if pts is not None and len(pts) > 20:
            nx, st, _ = cv2.calcOpticalFlowPyrLK(prev, cur, pts, None, winSize=(15, 15), maxLevel=3)
            m = st.ravel() == 1
            if m.sum() > 20:
                p0 = pts[m].reshape(-1, 2); p1 = nx[m].reshape(-1, 2)
                M, inl = cv2.estimateAffinePartial2D(p0, p1, method=cv2.RANSAC, ransacReprojThreshold=0.5)
                if M is not None:
                    dc = M @ c0 - c0[:2]
                    t = (float(dc[0]) * K, float(dc[1]) * K); z = (float(np.hypot(M[0, 0], M[1, 0])) - 1) * 100
                    if abs(z) > 25 or np.hypot(*t) > 220: cut = True; t = (0.0, 0.0); z = 0.0   # a hard cut between similar shots
                    res = p1 - (p0 @ M[:, :2].T + M[:, 2]); mag = np.hypot(res[:, 0], res[:, 1])
                    fg = mag > 0.6
                    if fg.sum() >= 6:
                        r = (float(np.median(res[fg, 0])) * K, float(np.median(res[fg, 1])) * K)
    T.append(t); Z.append(z); CUT.append(cut); R.append(r); prev = cur

T = np.array(T); Z = np.array(Z); CUT = np.array(CUT, bool); R = np.array(R); n = len(T); R[CUT] = 0
speed = np.hypot(T[:, 0], T[:, 1]) + np.abs(Z) / 100 * 540
speed[CUT] = 0
moving = speed > 1.5

# shots
bounds = [0] + [i for i in range(n) if CUT[i]] + [n]
shots = [(s, e) for s, e in zip(bounds[:-1], bounds[1:]) if e - s >= 12]
shot_mean = [float(speed[s + 1:e].mean()) for s, e in shots]
shot_mov = [float(moving[s + 1:e].mean()) for s, e in shots]

# crash zoom events
cz = (np.abs(Z) >= 2.5) & ~CUT
ev, i, last = [], 0, -99
while i < n:
    if cz[i]:
        j = i
        while j + 1 < n and cz[j + 1]: j += 1
        if i - last > 6 or CUT[last+1:i].any(): ev.append([i + 1, j + 1, float(Z[i:j + 1].sum())])
        else: ev[-1][1] = j + 1; ev[-1][2] += float(Z[i:j + 1].sum())
        last = j; i = j + 1
    else: i += 1

# travel events and follow
rs = np.stack([np.convolve(R[:, k], np.ones(5) / 5, mode="same") for k in (0, 1)], 1)
rsp = np.hypot(rs[:, 0], rs[:, 1])
trav = []
for s, e in shots:
    i = s + 1
    while i < e:
        if rsp[i] > 1.5:
            j = i; u0 = rs[i] / (rsp[i] + 1e-9)
            while j + 1 < e and rsp[j + 1] > 1.5 and np.dot(rs[j + 1], u0) > 0.5 * rsp[j + 1]: j += 1
            if j - i + 1 >= 10:
                sub = R[i:j + 1].sum(0); L = float(np.hypot(*sub))
                if L >= 0.12 * 1080:
                    u = sub / L
                    cam = float(-(T[i:j + 1] @ u).sum())           # camera moves WITH the subject -> picture shifts against it
                    zoom = float(Z[i:j + 1].sum())
                    ratio = cam / L
                    trav.append({"f0": i + 1, "f1": j + 1, "subject_travel_px": round(L, 1), "dir": [round(float(u[0]), 2), round(float(u[1]), 2)],
                                 "cam_along_px": round(cam, 1), "zoom_pct": round(zoom, 1), "ratio": round(ratio, 2),
                                 "follow": bool(ratio >= 0.25 or abs(zoom) >= 10)})
            i = j + 1
        else: i += 1

mins = n / fps / 60
out = {"width": fr0_w, "video": path, "frames": n + 1, "fps": fps, "shots": len(shots),
       "moving_pct": round(100 * float(moving[~CUT].mean()), 1),
       "shot_motion_med": round(float(np.median(shot_mean)), 2) if shots else 0.0,
       "shot_moving_share": round(float(np.mean([m >= 0.3 for m in shot_mov])), 3) if shots else 0.0,
       "crash_zooms": len(ev), "crash_zooms/min": round(len(ev) / mins, 1),
       "travel_events": len(trav), "travel_events/min": round(len(trav) / mins, 1),
       "follow_share": round(float(np.mean([t_["follow"] for t_ in trav])), 3) if trav else None,
       "follow_ratio_med": round(float(np.median([t_["ratio"] for t_ in trav])), 2) if trav else None}
print(json.dumps(out))
if "--events" in a:
    for t_ in trav: print("  travel", t_)
    for e_ in ev: print("  crash", e_)
if "--json" in a:
    full = dict(out, crash_events=ev, travel=trav, shot_list=[{"f0": s + 1, "f1": e, "mean_speed": round(m, 2), "moving": round(v, 2)} for (s, e), m, v in zip(shots, shot_mean, shot_mov)])
    json.dump(full, open(a[a.index("--json") + 1], "w"), indent=1)
