# mksit2 (motion thread, Dec 9): Rick's settled seated legs (Rick #02 49.80-50.27 bench sit: knees bow OUT, shins come back in to the feet).
# Input = a seated card from mksit.py (torso 1:1, straight compressed legs). Keeps everything above the crotch taper, erases the straight
# legs, redraws each leg as hip -> knee (out KO of the leg length) -> foot (out FO) in the card's own leg ink, and moves the original feet.
#   python3 mksit2.py IN.png OUT.png [KO FO]
import sys, numpy as np
from PIL import Image, ImageDraw
src, dst = sys.argv[1], sys.argv[2]; KO = float(sys.argv[3]) if len(sys.argv) > 3 else 0.22; FO = float(sys.argv[4]) if len(sys.argv) > 4 else 0.12
KY = float(sys.argv[5]) if len(sys.argv) > 5 else 0.16   # knee height below the hip (thigh toward the lens = short)
im = Image.open(src).convert('RGBA'); a = np.array(im); al = a[:, :, 3] > 40; H, W = al.shape
def runs(r):
    c = np.nonzero(al[r])[0]
    return [(int(x[0]), int(x[-1])) for x in np.split(c, np.nonzero(np.diff(c) > 1)[0] + 1)] if len(c) else []
bot = H - 1 - int(np.argmax(al[::-1].any(1)))
# leg start = first row (from the middle down) where exactly two thin runs exist
r0 = next(r for r in range(H // 3, bot) if len(runs(r)) == 2 and all(b - a_ < 20 for a_, b in runs(r)))
lw = int(np.median([b - a_ + 1 for r in range(r0 + 15, r0 + 200, 10) for a_, b in runs(r)]))
ft = next(r for r in range(r0 + 20, bot) if any(b - a_ > 1.6 * lw for a_, b in runs(r)))   # feet start (a run wider than the leg)
col = tuple(int(v) for v in a[r0 + 10, (runs(r0 + 10)[0][0] + runs(r0 + 10)[0][1]) // 2])
L = bot - r0
out = a.copy(); out[r0:] = 0
img = Image.fromarray(out); d = ImageDraw.Draw(img)
for i, (x0, x1) in enumerate(runs(r0)):
    s = -1 if i == 0 else 1; hx = (x0 + x1) / 2
    fx0 = runs(bot - 4)[i]   # this foot blob (rows ft..bot)
    kx, ky = hx + s * KO * L, r0 + KY * L
    fx, fy = hx + s * FO * L, ft
    d.line([(hx, r0 - 2), (kx, ky), (fx, fy)], fill=col, width=lw, joint='curve')
    for p in ((kx, ky), (fx, fy)): d.ellipse([p[0] - lw / 2, p[1] - lw / 2, p[0] + lw / 2, p[1] + lw / 2], fill=col)
    foot = im.crop((int(min(fx0[0], hx - 60)), ft, int(max(fx0[1], hx + 60)) + 1, bot + 1))
    img.alpha_composite(foot, (int(min(fx0[0], hx - 60) + (fx - hx)), ft))
img.save(dst); print('MKSIT2', src, '-> legs r0', r0, 'feet', ft, 'bot', bot, 'lw', lw, 'col', col)
