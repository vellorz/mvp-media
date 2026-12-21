"""charpop.py - why characters pop: measure the 2D character pixels (inside the ink-enclosed mask) vs the set around them.
usage: charpop.py OUT.json IMG...
metrics: face_white (L p95 inside char), ink_L (L p3 of ink px), ink_w (median ink stroke width px @540),
         fill_chroma (chroma p75 of non-white, non-ink char px), fill_L (median L of those),
         sep_L (|char fill L - ring background L|), sep_C (chroma difference char vs ring), char_share."""
import sys, json, glob, cv2, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import setmatch as s
def measure(p):
    bgr = s.load(p); lab = cv2.cvtColor(bgr.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]; C = np.sqrt(A * A + B * B)
    cm, ink = s.char_mask(L)
    share = cm.mean()
    if share < 0.03: return None
    # caption area (centre band 66-74 % height) excluded
    cap = np.zeros_like(cm); cap[int(.64 * s.H):int(.76 * s.H)] = True
    inside = cm & ~cap
    inkc = inside & (L < 25)
    white = inside & (L > 80) & (C < 12)
    fill = inside & ~inkc & ~white & (L >= 25)
    if fill.sum() < 300: return None
    ring = cv2.dilate(cm.astype(np.uint8), np.ones((31, 31), np.uint8)).astype(bool) & ~cm
    dist = cv2.distanceTransform(inkc.astype(np.uint8), cv2.DIST_L2, 3)
    sk = dist[inkc]; ink_w = float(2 * np.percentile(sk, 90)) if len(sk) else 0
    return dict(file=p.split('/')[-1], char_share=round(float(share), 3),
                face_white=round(float(np.percentile(L[inside], 97)), 1),
                ink_L=round(float(np.percentile(L[inkc], 30)), 1) if inkc.sum() > 50 else None,
                ink_w=round(ink_w, 2),
                fill_chroma=round(float(np.percentile(C[fill], 75)), 1), fill_L=round(float(np.median(L[fill])), 1),
                ring_L=round(float(np.median(L[ring])), 1), ring_C=round(float(np.median(C[ring])), 1),
                sep_L=round(abs(float(np.median(L[fill]) - np.median(L[ring]))), 1),
                sep_C=round(float(np.percentile(C[fill], 75) - np.median(C[ring])), 1))
if __name__ == '__main__':
    fs = []
    for a in sys.argv[2:]: fs += sorted(glob.glob(a)) or [a]
    r = [m for m in (measure(f) for f in fs) if m]
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    ks = ['face_white', 'ink_L', 'ink_w', 'fill_chroma', 'fill_L', 'ring_L', 'ring_C', 'sep_L', 'sep_C']
    print(len(r), 'frames  ' + '  '.join(f"{k} {np.median([x[k] for x in r if x[k] is not None]):.1f}" for k in ks))
