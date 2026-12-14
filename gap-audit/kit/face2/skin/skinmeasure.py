"""skinmeasure: python3 skinmeasure.py still.png [x0,y0,x1,y1 ...]  -> per head box: clip % (all channels >= 253), luma thirds L/M/R,
R-B tint. Without boxes: finds skin-like blobs (bright, low saturation, warm-neutral). Rick targets: clip <= 4 %, shadow third
5-12 % darker than lit third, R-B +0..+80 by scene."""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
boxes = [tuple(map(int, b.split(','))) for b in sys.argv[2:]]
def rep(a):
    lum = a.mean(2); sk = (lum > 170) & (np.abs(a[..., 0] - a[..., 2]) < 90) & (a.max(2) - a.min(2) < 90)
    if sk.sum() < 50: return 'no skin'
    clip = ((a >= 253).all(2) & sk).sum() / sk.sum() * 100
    cols = np.where(sk.any(0))[0]; c0, c1 = cols[0], cols[-1]; w = (c1 - c0 + 1) / 3
    th = [lum[:, int(c0 + i * w):int(c0 + (i + 1) * w)][sk[:, int(c0 + i * w):int(c0 + (i + 1) * w)]].mean() for i in range(3)]
    rb = (a[..., 0] - a[..., 2])[sk].mean()
    return f'clip {clip:.0f} %  thirds {th[0]:.0f}/{th[1]:.0f}/{th[2]:.0f}  R-B {rb:+.0f}  px {sk.sum()}'
if boxes:
    for b in boxes: print(b, rep(im[b[1]:b[3], b[0]:b[2]]))
else: print(rep(im))
