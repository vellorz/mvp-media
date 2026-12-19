#!/usr/bin/env python3
"""Measurer A for parallax: ORB matches (whole frame minus caption band and the centre column where characters stand),
per pair: median horizontal/vertical displacement of matches in the TOP third (far) and BOTTOM third (near), after removing
the RANSAC similarity's zoom/roll about the centre. usage: paraA.py in.mp4 out.npy -> array [N,4] (txTop, tyTop, txBot, tyBot), nan if < 8 pts."""
import sys, cv2, numpy as np
W, H = 270, 480
cap = cv2.VideoCapture(sys.argv[1])
mask = np.full((H, W), 255, np.uint8); mask[int(.62 * H):int(.80 * H)] = 0; mask[int(.22 * H):int(.62 * H), int(.3 * W):int(.7 * W)] = 0
orb = cv2.ORB_create(1200, fastThreshold=10); bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
prev = None; out = []
while True:
    ok, fr = cap.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    if prev is not None:
        r = [np.nan] * 4
        k1, d1 = orb.detectAndCompute(prev, mask); k2, d2 = orb.detectAndCompute(g, mask)
        if d1 is not None and d2 is not None and len(k1) > 20 and len(k2) > 20:
            mt = bf.match(d1, d2)
            if len(mt) >= 20:
                p1 = np.float32([k1[m.queryIdx].pt for m in mt]); p2 = np.float32([k2[m.trainIdx].pt for m in mt])
                M, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=3.0)
                if M is not None:
                    c = np.array([W / 2, H / 2]); L = M[:, :2]
                    lin = (p1 - c) @ L.T + c   # zoom/roll part about the centre, no translation
                    d = p2 - lin; ok2 = np.linalg.norm(d - np.median(d, 0), axis=1) < 6
                    top = (p1[:, 1] < H / 3) & ok2; bot = (p1[:, 1] > 2 * H / 3) & ok2
                    if top.sum() >= 8 and bot.sum() >= 8:
                        r = [*np.median(d[top], 0), *np.median(d[bot], 0)]
        out.append(r)
    prev = g
np.save(sys.argv[2], np.array(out, float)); print(sys.argv[2], len(out))
