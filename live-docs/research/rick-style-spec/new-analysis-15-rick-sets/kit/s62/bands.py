import sys, glob, numpy as np
from PIL import Image, ImageFilter
def load(p):
    im = Image.open(p).convert('RGB').resize((405, 720), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255
def blur(a, r): return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
def gblur(g, r):
    im = Image.fromarray(np.clip(g * 255, 0, 255).astype(np.uint8)); return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
def stats(p):
    a = load(p); g = a @ np.array([.299, .587, .114], np.float32)
    lv = [g] + [gblur(g, r) for r in (1, 2, 4, 8)]
    bands = [np.abs(lv[i] - lv[i + 1]).mean() * 100 for i in range(4)]   # fine(1px) .. coarse(8px)
    # flat-area micro detail: blocks of 24 px whose coarse gradient is lowest quartile; fine energy inside them
    B = 24; H, W = g.shape; fine = np.abs(lv[0] - lv[2]); co = np.abs(lv[2] - lv[4])
    blk = [(fine[y:y+B, x:x+B].mean(), co[y:y+B, x:x+B].mean()) for y in range(0, H - B, B) for x in range(0, W - B, B)]
    blk = np.array(blk); q = np.quantile(blk[:, 1], 0.5); flat = blk[blk[:, 1] <= q, 0].mean() * 100
    # colour micro variation: fine-scale chroma energy
    ab = np.stack([a[..., 0] - g, a[..., 2] - g], -1)
    cf = np.mean([np.abs(ab[..., k] - gblur(ab[..., k] + .5, 2) + .5).mean() for k in range(2)]) * 100
    # value structure: share of pixels in dark (<.15), mid, bright (>.75)
    return bands + [flat, cf, (g < .15).mean() * 100, (g > .75).mean() * 100, g.mean()]
hdr = "file fine1 b2 b4 coarse8 flatMicro chromaFine dark% bright% luma"
print(hdr)
rows = {}
for grp, pats in (("RICK", sys.argv[1]), ("OURS", sys.argv[2])):
    R = []
    for p in sorted(glob.glob(pats)):
        s = stats(p); R.append(s); print(grp, p.split('/')[-1][:22].ljust(22), " ".join(f"{v:6.2f}" for v in s))
    rows[grp] = np.array(R)
for grp in rows: print("MEDIAN", grp.ljust(22), " ".join(f"{v:6.2f}" for v in np.median(rows[grp], 0)))
