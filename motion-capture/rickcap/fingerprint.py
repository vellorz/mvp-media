"""Per-frame camera motion + residual 'boil' + cut score for a Rick video.  python3 fingerprint.py VIDEO OUT.json
For each consecutive pair (0.5x gray): ORB matches -> RANSAC homography; warp prev onto cur; residual = median |diff| over
inlier-supported area (excluding text-caption band rows 45-60 %?) ; cut = histogram distance; inlier ratio; motion = translation/scale/rotation."""
import cv2, numpy as np, json, sys
V, OUT = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(V); orb = cv2.ORB_create(2500); bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
prev = None; R = []; f = -1
while True:
    ok, im = cap.read(); f += 1
    if not ok: break
    g = cv2.cvtColor(cv2.resize(im, (540, 960)), cv2.COLOR_BGR2GRAY)
    h = cv2.calcHist([g], [0], None, [32], [0, 256]); h = cv2.normalize(h, None).flatten()
    kp, de = orb.detectAndCompute(g, None)
    r = dict(f=f)
    if prev is not None:
        pg, ph, pkp, pde = prev
        r['hist'] = float(cv2.compareHist(ph, h, cv2.HISTCMP_BHATTACHARYYA))
        r['absdiff'] = float(np.mean(cv2.absdiff(g, pg)))
        if de is not None and pde is not None and len(kp) > 20 and len(pkp) > 20:
            m = bf.match(pde, de)
            if len(m) > 20:
                p0 = np.float32([pkp[x.queryIdx].pt for x in m]); p1 = np.float32([kp[x.trainIdx].pt for x in m])
                H, inl = cv2.findHomography(p0, p1, cv2.RANSAC, 2.0)
                if H is not None:
                    r['inl'] = float(inl.mean()); r['n'] = int(inl.sum())
                    w = cv2.warpPerspective(pg, H, (540, 960)); valid = cv2.warpPerspective(np.ones_like(pg), H, (540, 960)) > 0
                    d = cv2.absdiff(w, g)[valid]
                    r['resid_med'] = float(np.median(d)); r['resid_p90'] = float(np.percentile(d, 90))
                    A = H / H[2, 2]; r['tx'] = float(A[0, 2]); r['ty'] = float(A[1, 2]); r['sc'] = float(np.sqrt(abs(np.linalg.det(A[:2, :2]))))
    R.append(r); prev = (g, h, kp, de)
json.dump(R, open(OUT, 'w'))
print(len(R))
