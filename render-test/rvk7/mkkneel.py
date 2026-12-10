# mkkneel (motion thread, Dec 10): front-view KNEEL card like Rick #10 24.1 ("Bodies": kneeling in the snow, sitting back on the heels):
# torso 1:1, each thigh runs from the hip down and OUT to a knee on the ground, the shin folds back IN under the body (short stub,
# feet hidden behind). Input = the kind's standing body card; output keeps the card size with the knees on row KROW of the old
# feet row, so the builder drops the root by (1 - KH) of the hip->feet span (printed).
#   python3 mkkneel.py BODY.png OUT.png [KH 0.42] [KO 0.30]
import sys, numpy as np
from PIL import Image, ImageDraw
src, dst = sys.argv[1], sys.argv[2]
KH = float(sys.argv[3]) if len(sys.argv) > 3 else 0.26; KO = float(sys.argv[4]) if len(sys.argv) > 4 else 0.04
im = Image.open(src).convert('RGBA'); a = np.array(im); al = a[:, :, 3] > 40; H, W = al.shape
def runs(r):
    c = np.nonzero(al[r])[0]
    return [(int(x[0]), int(x[-1])) for x in np.split(c, np.nonzero(np.diff(c) > 1)[0] + 1)] if len(c) else []
bot = H - 1 - int(np.argmax(al[::-1].any(1)))
r0 = next(r for r in range(H // 3, bot) if len(runs(r)) == 2 and all(b - a_ < 40 for a_, b in runs(r)))
lw = int(np.median([b - a_ + 1 for r in range(r0 + 15, r0 + 200, 10) for a_, b in runs(r)]))
col = tuple(int(v) for v in a[r0 + 10, (runs(r0 + 10)[0][0] + runs(r0 + 10)[0][1]) // 2])
L = bot - r0; ky = r0 + KH * L
out = a.copy(); out[r0:] = 0
img = Image.fromarray(out); d = ImageDraw.Draw(img)
for i, (x0, x1) in enumerate(runs(r0)):
    s = -1 if i == 0 else 1; hx = (x0 + x1) / 2
    kx = hx + s * KO * L; fx, fy = kx + s * 0.13 * L, ky - 0.02 * L    # Rick #10: thighs toward the lens (near-vertical), shins splay OUT along the ground
    d.line([(hx, r0 - 2), (kx, ky), (fx, fy)], fill=col, width=lw, joint='curve')
    for p in ((kx, ky),): d.ellipse([p[0] - lw * 0.75, p[1] - lw * 0.75, p[0] + lw * 0.75, p[1] + lw * 0.75], fill=col)   # knee on the ground
img.save(dst)
print('MKKNEEL', src, '->', dst, 'hip row', r0, 'feet row', bot, 'knee row %.0f' % ky, 'drop_frac_of_card %.4f' % ((bot - ky) / H))
