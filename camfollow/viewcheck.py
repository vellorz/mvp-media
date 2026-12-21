"""viewcheck.py - how long a video stays on one background (track K, Dec 21; owner: "the first 15 seconds is basically one scene").

usage: python -I viewcheck.py VIDEO [VIDEO ...] [--json OUT] [--upto SECONDS]

Every 0.25 s the frame becomes a colour histogram (Lab, 12 x 9 x 9 bins, all but the caption strip). A frame belongs to the
current view while its histogram overlaps the view's own by at least SAME; a zoom or an actor moving keeps most of the overlap,
another wall, sky, room or side of the same place does not. A new view counts once it lasts 0.75 s. Reported for the opening (first 16 s) and the
whole video: number of views, longest view in seconds. FAIL outside Rick's range (rick7/views7.json, all 7 pass). SAME was set so the
counts match views marked by eye in the 7 openings (6-8 views, longest 3.5-6 s). A clip under 16 s is not judged on its view count.
"""
import json, subprocess, sys
import numpy as np
try: import cv2
except ImportError: cv2 = None
FPS, SAME, OPEN = 4, 0.65, 16.0
OPEN_VIEWS, OPEN_LONG, LONG = 6, 7.25, 9.75   # Rick, 7 videos: 6-11 views (median 8) in the opening, longest 4.0-7.25 s; longest anywhere 5.25-9.75 s


def frames(p, upto=None):
    w, h = 108, 192
    cmd = ["ffmpeg", "-v", "error", "-i", p] + (["-t", str(upto)] if upto else []) + ["-vf", "fps=%d,scale=%d:%d" % (FPS, w, h), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    b = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, h, w, 3)


def hist(f):
    lab = cv2.cvtColor(f, cv2.COLOR_RGB2LAB); lab = np.concatenate([lab[:130], lab[145:]])
    h = cv2.calcHist([lab], [0, 1, 2], None, [12, 9, 9], [0, 256, 60, 200, 60, 200])
    h = cv2.GaussianBlur(h.reshape(12, 81), (1, 3), 0).ravel()
    return h / max(1, h.sum())


def views(F, same=SAME, hold=3):
    H = [hist(f) for f in F]; out = [[0, 1]]; ref = H[0].copy(); n = 1; pend = 0
    for i in range(1, len(H)):
        if np.minimum(ref, H[i]).sum() >= same:
            pend = 0; n += 1; ref += (H[i] - ref) / min(n, 8); out[-1][1] = i + 1; continue
        pend += 1
        if pend >= hold: s = i - hold + 1; out[-1][1] = s; out.append([s, i + 1]); ref = np.mean(H[s:i + 1], 0); n = hold; pend = 0
    out[-1][1] = len(H)
    return [(a / FPS, b / FPS) for a, b in out]


def report(p, upto=None, same=SAME):
    V = views(frames(p, upto), same); o = [(a, min(b, OPEN)) for a, b in V if a < OPEN]
    L = lambda v: max(b - a for a, b in v)
    return {"open_views": len(o), "open_longest": L(o), "views": len(V), "longest": L(V), "starts": [a for a, _ in V], "seconds": V[-1][1]}


if __name__ == "__main__":
    a = sys.argv[1:]; js = a[a.index("--json") + 1] if "--json" in a else None; upto = float(a[a.index("--upto") + 1]) if "--upto" in a else None
    vids = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] not in ("--json", "--upto"))]
    R = {}
    for v in vids: R[v] = report(v, upto); 
    for v in vids:
        r = R[v]; bad = [t for c, t in ((r["seconds"] >= OPEN and r["open_views"] < OPEN_VIEWS, "only %d views in the opening" % r["open_views"]),
               (r["open_longest"] > OPEN_LONG, "%.1f s on one background in the opening" % r["open_longest"]), (r["longest"] > LONG, "%.1f s on one background" % r["longest"])) if c]
        r["verdict"] = "FAIL: " + "; ".join(bad) if bad else "PASS"; print(v.split("/")[-1], json.dumps(r))
    if js: json.dump(R, open(js, "w"), indent=1)
