"""rickcap.changes - did the DRAWING change between frames? (ones / twos / holds / snaps), independent of camera and card motion.
For each frame t: crop the character (mask bbox, padded), align frame t-1 onto t with ECC (affine = camera + card glide),
then measure the residual inside the character mask, split into zones: head (upper 38 % of the mask), body, and the thin
limb pixels (mask minus opened mask). A held drawing leaves only compression noise; a new drawing leaves ink edges.
python3 changes.py DIR F0 F1  (DIR holds f_%04d.jpg + mask_%05d.png)  -> DIR/changes.json"""
import cv2, numpy as np, json, sys

def load(d, f):
    im = cv2.imread(d + 'f_%04d.jpg' % f); m = cv2.imread(d + 'mask_%05d.png' % f, 0)
    if im is None:
        im = cv2.imread(d + 'r_%04d.png' % f)
    return im, m

def score(a, b, ma, mb, hw):
    m = cv2.bitwise_or(ma, mb)
    ys, xs = np.nonzero(m)
    if len(ys) < 200: return None
    pad = int(0.4 * hw); H, W = m.shape
    y0, y1, x0, x1 = max(0, ys.min() - pad), min(H, ys.max() + pad), max(0, xs.min() - pad), min(W, xs.max() + pad)
    s = 0.5 if hw > 160 else 1.0
    A = cv2.resize(cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY), None, fx=s, fy=s).astype(np.float32)
    Bq = cv2.resize(cv2.cvtColor(b[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY), None, fx=s, fy=s).astype(np.float32)
    M = cv2.resize(mb[y0:y1, x0:x1], (Bq.shape[1], Bq.shape[0]))
    inside = M > 0
    yy = np.nonzero(inside.any(1))[0]
    if len(yy) == 0: return None
    cut = yy.min() + 0.38 * (yy.max() - yy.min())
    rows = np.arange(M.shape[0])[:, None]
    r = max(2, int(0.11 * hw * s))
    body = cv2.morphologyEx(M, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) > 0
    thin = inside & ~body
    def align(zm):
        w = np.eye(2, 3, dtype=np.float32)
        zd = (cv2.dilate(zm.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0).astype(np.uint8)
        if zd.sum() < 50: return None, 0.0
        try:
            c, w = cv2.findTransformECC(Bq, A, w, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-5), zd, 3)
        except cv2.error:
            c = 0.0
        Aw = cv2.warpAffine(A, w, (A.shape[1], A.shape[0]), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
        return np.abs(Aw - Bq), c, w
    def z(zm):
        if zm.sum() < 30: return None
        res = align(zm)
        if res[0] is None: return None
        D, c, w = res
        e = cv2.erode(zm.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        return float((D[e] > 45).mean())
    hz = inside & (rows < cut); bz = body & (rows >= cut)
    Dall, cc, warp = align(inside)
    # glide = card translation/scale in HW units (camera + root together)
    gl = dict(tx=float(warp[0, 2] / s / hw), ty=float(warp[1, 2] / s / hw), sc=float(np.sqrt(abs(np.linalg.det(warp[:, :2])))))
    return dict(cc=float(cc), head=z(hz), body=z(bz), limbs=z(thin), all=float((Dall[inside] > 45).mean()), glide=gl)

def run(d, f0, f1, hw):
    out = {}; prev = None
    for f in range(f0, f1 + 1):
        im, m = load(d, f)
        if im is None or m is None: prev = None; continue
        if prev is not None:
            r = score(prev[0], im, prev[1], m, hw)
            if r: out[f] = r
        prev = (im, m)
    return out

if __name__ == '__main__':
    d, f0, f1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); hw = float(sys.argv[4]) if len(sys.argv) > 4 else 150
    R = run(d, f0, f1, hw); json.dump(R, open(d + 'changes.json', 'w'), indent=0)
    for f, r in R.items(): print(f, round(r['cc'], 3), *(None if r[k] is None else round(r[k], 1) for k in ('head', 'body', 'limbs', 'all')))
