#!/usr/bin/env python3
"""Measurer C for parallax: DIS dense flow (no big smoothing window), median flow of the top third vs bottom third
(caption band + centre column masked), after removing a robust global zoom/roll about the centre. -> [N,4]"""
import sys, cv2, numpy as np
W, H = 270, 480
cap = cv2.VideoCapture(sys.argv[1]); dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gy, gx = np.mgrid[4:H:8, 4:W:8]; m = ~(((gy > .62 * H) & (gy < .80 * H)) | ((gy > .22 * H) & (gy < .62 * H) & (gx > .3 * W) & (gx < .7 * W)))
gx, gy = gx[m].astype(np.float32), gy[m].astype(np.float32); top = gy < H / 3; bot = gy > 2 * H / 3
X = np.stack([gx - W / 2, gy - H / 2], 1)
prev = None; out = []
while True:
    ok, fr = cap.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    if prev is not None:
        fl = dis.calc(prev, g, None); u = fl[gy.astype(int), gx.astype(int)]
        # robust zoom (s) + roll (r) about the centre from the whole masked field: u ~ s*X + r*perp(X) + t
        A = np.concatenate([np.stack([X[:, 0], -X[:, 1], np.ones(len(X)), np.zeros(len(X))], 1), np.stack([X[:, 1], X[:, 0], np.zeros(len(X)), np.ones(len(X))], 1)])
        b = np.concatenate([u[:, 0], u[:, 1]]); w = np.ones(len(b))
        for _ in range(3):
            p = np.linalg.lstsq(A * w[:, None], b * w, rcond=None)[0]; r = np.abs(A @ p - b); w = (r < max(np.median(r) * 3, 0.5)).astype(float)
        d = u - np.stack([X[:, 0] * p[0] - X[:, 1] * p[1], X[:, 1] * p[0] + X[:, 0] * p[1]], 1)
        out.append([*np.median(d[top], 0), *np.median(d[bot], 0)])
    prev = g
np.save(sys.argv[2], np.array(out, float)); print(sys.argv[2], len(out))
