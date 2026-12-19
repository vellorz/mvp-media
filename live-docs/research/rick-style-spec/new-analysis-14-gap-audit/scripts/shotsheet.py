#!/usr/bin/env python3
"""Shot sheet: per shot 2 frames (25%,75%) + the narration words spoken in it. usage: shotsheet.py LABEL OUT.jpg"""
import json, glob, sys, subprocess, textwrap
import numpy as np, cv2
R = "/mnt/project-files/modern-vista-social/research/rick-style-spec"
lab, out = sys.argv[1], sys.argv[2]
p = [q for q in glob.glob(R + "/new-analysis*/**/pacing.json", recursive=True) if json.load(open(q))["label"] == lab][0]
shots = json.load(open(p))["shots"]
words = [(float(l.split("\t")[0]), l.split("\t")[1].strip()) for l in open(R + f"/transcripts/txt/{lab}.words.tsv")]
vid = f"/root/gap/rick/{lab}.mp4"
CW, CH, TH = 180, 320, 120
cells = []
def grab(t):
    b = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", vid, "-frames:v", "1", "-vf", f"scale={CW}:{CH}",
                                 "-f", "rawvideo", "-pix_fmt", "bgr24", "-"])
    return np.frombuffer(b, np.uint8).reshape(CH, CW, 3).copy()
for s in shots:
    a, b = s["start_s"], s["end_s"]
    imgs = [grab(a + (b - a) * q) for q in (0.2, 0.8)]
    txt = " ".join(w for t, w in words if a <= t < b) or "[no words]"
    pane = np.full((TH, CW * 2, 3), 255, np.uint8)
    lines = [f"#{s['n']} {a:.1f}-{b:.1f}s ({b - a:.1f})"] + textwrap.wrap(txt, 40)[:8]
    for i, L in enumerate(lines):
        cv2.putText(pane, L, (3, 13 + i * 13), cv2.FONT_HERSHEY_SIMPLEX, 0.36, (0, 0, 0) if i else (0, 0, 200), 1, cv2.LINE_AA)
    cell = np.vstack([np.hstack(imgs), pane])
    cv2.rectangle(cell, (0, 0), (cell.shape[1] - 1, cell.shape[0] - 1), (0, 0, 0), 2)
    cells.append(cell)
cols = 5
while len(cells) % cols:
    cells.append(np.full_like(cells[0], 255))
rows = [np.hstack(cells[i:i + cols]) for i in range(0, len(cells), cols)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
print(out, len(shots))
