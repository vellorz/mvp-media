# synthfit.py DIR -> DIR/S.npz in measure.py format (A=B similarity of visible points, far/near split, D=0)
import sys, glob, os, cv2, numpy as np
for p in glob.glob(sys.argv[1] + '/S*.npy'):
    P = np.load(p); n = len(P); A = np.full((n, 6), np.nan); B = np.full((n, 10), np.nan)
    for i in range(1, n):
        v = (P[i - 1, :, 2] > 0) & (P[i, :, 2] > 0); p1 = P[i - 1, v, :2]; p2 = P[i, v, :2]
        if len(p1) < 12: continue
        M, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.LMEDS)
        if M is None: continue
        s = np.hypot(M[0, 0], M[1, 0]); rot = np.degrees(np.arctan2(M[1, 0], M[0, 0]))
        c = np.array([135, 240]); t = M[:, 2] + M[:, :2] @ c - c
        A[i] = [s - 1, rot, t[0], t[1], 1.0, len(p1)]
        B[i, :5] = A[i, :5]; B[i, 9] = 0
        lin = (p1 - c) @ M[:, :2].T + c + t; d = p2 - lin; top = p1[:, 1] < 160; bot = p1[:, 1] > 320
        B[i, 5:7] = np.median(d[top], 0) if top.sum() > 3 else 0; B[i, 7:9] = np.median(d[bot], 0) if bot.sum() > 3 else 0
    A[0] = A[1]; B[0] = B[1]
    np.savez(p[:-4] + '.npz', A=A, B=B, D=np.zeros(n)); print(os.path.basename(p), n)
