"""headedge.py - one head outline, never two (lead's draft render Dec 21, row Q8: the monk's head edge looked doubled).

Fault: hair cut to a smooth ellipse inside a lumpy outline leaves a thin sliver of skin between the hair's ink edge and
the head outline. Test: walk inwards from the head's silhouette on 360 rays; outline ink, then a light run of 2-22 px,
then ink again = a doubled edge at that angle. Only the hair side is judged (upper 60 % of the head): features near the
edge of a profile sit lower or are single short marks. FAIL when >= MIN_RUN neighbouring degrees show it.

Usage: python3 checks/headedge.py FACEDIR [--kind monk] [--out LIST]     (old monk v3: FAIL, v4: PASS)
"""
import os, sys, glob
import numpy as np
from PIL import Image
from multiprocessing import Pool
MIN_RUN, CX, CY = 18, 512, 544      # a hairline that MEETS the outline tapers over 6-11 deg; a doubled edge ran 22-67


def doubled(a):
    """longest run of neighbouring degrees with a doubled edge"""
    lum = a[..., :3].astype(int).mean(2); al = a[..., 3] > 128
    H, W = al.shape; hit = np.zeros(360, bool); r = np.arange(500, 180, -1)
    for d in range(360):
        t = np.radians(d); x = np.round(CX + r * np.cos(t)).astype(int); y = np.round(CY + r * np.sin(t)).astype(int)
        if np.sin(t) > 0.2: continue
        ok = (x >= 0) & (x < W) & (y >= 0) & (y < H); x, y = x[ok], y[ok]
        i = np.argmax(al[y, x])
        ink = lum[y[i:i + 120], x[i:i + 120]] < 75
        if len(ink) < 90 or not ink[:12].any(): continue
        j = np.argmax(ink); k = j + np.argmin(ink[j:])                    # end of the outline
        rest = ink[k:]
        if not rest.any(): continue
        gap = int(np.argmax(rest)); light = lum[y[i:], x[i:]][k:k + gap]
        if 2 <= gap <= 22 and np.median(light) > 170: hit[d] = True
    best = run = 0
    for h in np.concatenate([hit, hit]):
        run = run + 1 if h else 0; best = max(best, run)
    return min(best, 360)


def _one(p): return os.path.basename(p), doubled(np.array(Image.open(p).convert('RGBA')))


def main():
    d = sys.argv[1]; kind = sys.argv[sys.argv.index('--kind') + 1] if '--kind' in sys.argv else ''
    fs = [p for p in sorted(glob.glob(os.path.join(d, f'{kind}*_h_*.png')))]
    with Pool(int(os.environ.get('JOBS', 4))) as pool: res = pool.map(_one, fs, chunksize=16)
    bad = [(f, n) for f, n in res if n >= MIN_RUN]
    if '--out' in sys.argv: open(sys.argv[sys.argv.index('--out') + 1], 'w').writelines('%s %d\n' % b for b in bad)
    print('headedge: %d cards, %d with a doubled edge' % (len(res), len(bad)))
    for b in bad[:12]: print('  FAIL %s %d deg' % b)
    print('FAIL %d' % len(bad) if bad else 'PASS')


if __name__ == '__main__': main()
