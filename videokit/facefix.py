"""facefix.py: takes the pale streak out of the drawn faces. The kit cards carry a slanted hair-shine streak that also crosses open mouths and brows
(invisible in small previews, clear at 1080x1920). clean(path) -> path of a repaired copy in cards/clean (made once); a streak = thin straight dark patch closed in by ink"""
import os, numpy as np; from PIL import Image; from scipy import ndimage as nd
H = os.path.dirname(os.path.abspath(__file__)) + '/cards/clean'; os.makedirs(H, exist_ok=True)


def clean(p):
    q = f'{H}/{os.path.basename(os.path.dirname(os.path.dirname(p)))}__{os.path.basename(p)}'
    if os.path.exists(q) and os.path.getmtime(q) > os.path.getmtime(p): return q
    a = np.asarray(Image.open(p).convert('RGBA')).copy(); x = a[..., :3].astype(int); op = a[..., 3] > 200; ink = op & (np.abs(x - (46, 27, 37)).max(2) < 22); mid = op & ~ink & (x.max(2) < 160); L, n = nd.label(mid); hit = 0; blk = op & (x.max(2) < 30) & ~ink; a[blk, :3] = (46, 27, 37); ink |= blk
    for i, s in enumerate(nd.find_objects(L), 1):
        m = L[s] == i; k = m.sum()
        if k < 40 or k > 9000: continue
        yy, xx = np.nonzero(m); e = np.sqrt(np.maximum(np.linalg.eigvalsh(np.cov(np.stack([xx, yy]).astype(float))), 0))
        if e[0] * 3.46 > 24 or e[1] < 1.6 * e[0]: continue                      # not thin: moustache, pupil, tongue
        t = tuple(slice(max(0, c.start - 3), c.stop + 3) for c in s); M = L[t] == i; ring = nd.binary_dilation(M, iterations=3) & ~nd.binary_dilation(M, iterations=1) & op[t]
        if ink[t][ring].mean() < .62: continue
        r = nd.binary_dilation(M, iterations=2) & (x[t].max(2) < 160); col = np.median(x[t][ring & ink[t]], axis=0); a[t][r, :3] = col; hit += 1
    Image.fromarray(a).save(q); return q


if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]: print(clean(p))
