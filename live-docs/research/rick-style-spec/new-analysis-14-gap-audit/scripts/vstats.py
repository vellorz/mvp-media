#!/usr/bin/env python3
"""Per-frame look/motion stats for one video, normalised to 540x960.
usage: vstats.py VIDEO OUTDIR"""
import sys, os, subprocess, csv
import numpy as np, cv2

W, H = 540, 960
vid, outdir = sys.argv[1], sys.argv[2]
name = os.path.splitext(os.path.basename(vid))[0]
os.makedirs(f"{outdir}/stills/{name}", exist_ok=True)
fps = eval(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=r_frame_rate", "-of", "csv=p=0", vid]).decode().strip())
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", vid, "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo",
                      "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
rows = []
prev_small = prev_hist = None
i = 0
while True:
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    f = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(g, 50, 150)
    edge = (edges > 0).mean()
    ink = (hsv[..., 2] < 35).mean()
    emask = cv2.dilate(edges, np.ones((5, 5), np.uint8)) == 0
    lap = np.abs(cv2.Laplacian(g.astype(np.float32), cv2.CV_32F, ksize=3))
    tex = float(lap[emask].mean()) if emask.any() else 0.0
    b, gg, r = [f[..., k].astype(np.float32) for k in range(3)]
    rg = r - gg; yb = 0.5 * (r + gg) - b
    colorful = float(np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2))
    hist = cv2.calcHist([hsv], [0, 1, 2], None, [16, 8, 8], [0, 180, 0, 256, 0, 256])
    cv2.normalize(hist, hist)
    hd = float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA)) if prev_hist is not None else 0.0
    small = cv2.resize(g, (240, 426), interpolation=cv2.INTER_AREA)
    if prev_small is not None:
        flow = cv2.calcOpticalFlowFarneback(prev_small, small, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        mag = np.linalg.norm(flow, axis=2)
        gm = float(np.linalg.norm(np.median(flow.reshape(-1, 2), axis=0)))  # global (camera) motion px@240w
        lm = float(np.percentile(mag, 90))
    else:
        gm = lm = 0.0
    v = hsv[..., 2].astype(np.float32) / 255
    rows.append(dict(f=i, t=round(i / fps, 3), luma=round(float(v.mean()), 4), sat=round(float(hsv[..., 1].mean() / 255), 4),
                     p2=round(float(np.percentile(v, 2)), 3), p98=round(float(np.percentile(v, 98)), 3),
                     edge=round(float(edge), 4), ink=round(float(ink), 4), tex=round(tex, 3), colorful=round(colorful, 2),
                     hd=round(hd, 4), gmot=round(gm, 3), p90mot=round(lm, 3)))
    if i % int(round(fps)) == 0:
        cv2.imwrite(f"{outdir}/stills/{name}/{i // int(round(fps)):03d}.jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 85])
    prev_small, prev_hist = small, hist
    i += 1
with open(f"{outdir}/{name}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
print(name, i)
