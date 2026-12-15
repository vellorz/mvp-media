"""OWNER APPROVED Dec 14 22:29Z: black eye centres on every face (colour only). Brows ON too (owner yes Dec 15 01:49Z, BROWT .040 HW = Rick #34/#35 median).

eyek16 (faces thread, Dec 14 2026, faces audit gap #7, gap AU.22): Rick's eyes have a BLACK core (p10 luma 0-16, n=5) and brows
~.033 HW thick (area/length; ours .018-.026 in expression cards); ours are flat plum (p10 31-38).
Card post-process on face2 head cards (1024 px, head disc ~810 px = 1 HW):
  eyes : dark components in the eye band (rows 400-700), compact (w/h < 2.2), not touching the head outline ring or the card edge ->
         interior (eroded 4 px) recoloured to K_CORE (12,8,12); the plum rim stays (Rick: black pupil, dark plum edge).
  brows: elongated dark components above the eyes (rows 300-560, w/h >= 2.2, area < 6000 px) -> dilated vertically until mean
         thickness ~= BROWT x head px (BROWT .033), capped +8 px.
    python3 eyek16.py in_dir out_dir [glob]   (pure PIL/numpy/scipy)"""
import sys, os, glob, numpy as np
from PIL import Image
from scipy import ndimage as nd
K_CORE = (12, 8, 12); BROWT = float(os.environ.get('BROWT', .040)); HEADPX = 810.0

def fix(im):
    a = np.asarray(im.convert('RGBA')).copy(); h, w = a.shape[:2]
    al = a[..., 3] > 128; dark = (a[..., :3].astype(int).sum(2) < 200) & al
    # head outline ring = dark pixels connected to the outermost dark ring: components touching the alpha edge band
    edge = al & ~nd.binary_erosion(al, iterations=18)
    lab, n = nd.label(dark)
    ring_ids = set(np.unique(lab[edge & dark])) - {0}
    out = a.copy(); stats = {'eyes': 0, 'brows': 0}
    for i, sl in enumerate(nd.find_objects(lab), 1):
        if i in ring_ids or sl is None: continue
        comp = lab[sl] == i; ar = comp.sum(); ys, xs = sl; ch = ys.stop - ys.start; cw = xs.stop - xs.start
        cy = (ys.start + ys.stop) / 2; asp = cw / max(1, ch)
        if ar < 150: continue
        if os.environ.get('EYEK_BROW', '1') == '1' and 300 <= cy <= 560 and asp >= 2.2 and ar < 6000:   # brow (OFF by default: owner approved eye colour only)
            thick = ar / max(1, cw); want = BROWT * HEADPX
            if thick < want:
                k = int(min(8, round((want - thick) / 2)))
                if k > 0:
                    big = np.zeros_like(dark); big[sl] = comp
                    grown = nd.binary_dilation(big, structure=np.ones((3, 1), bool), iterations=k) & al
                    col = a[sl][comp][:, :3].mean(0).astype(np.uint8)
                    out[grown, 0], out[grown, 1], out[grown, 2] = col; out[grown, 3] = 255; stats['brows'] += 1
    # eyes: open the dark mask with a 19 px disc (drops glasses frames ~12 px, lids/lines), keep compact blobs in the eye band
    yy, xx = np.mgrid[-9:10, -9:10]; disc = (xx * xx + yy * yy) <= 81
    ring = np.isin(lab, list(ring_ids)) if ring_ids else np.zeros_like(dark)
    op = nd.binary_opening(dark & ~ring, structure=disc)
    lb2, n2 = nd.label(op)
    for j, sl in enumerate(nd.find_objects(lb2), 1):
        ys, xs = sl; cy = (ys.start + ys.stop) / 2; asp = (xs.stop - xs.start) / max(1, ys.stop - ys.start)
        comp = lb2 == j
        if not (400 <= cy <= 700 and asp < 2.2 and 300 < comp.sum() < 20000): continue
        core = nd.binary_erosion(comp, iterations=4) & dark
        if core.sum(): out[core, 0], out[core, 1], out[core, 2] = K_CORE; stats['eyes'] += 1
    return Image.fromarray(out), stats

if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]; pat = sys.argv[3] if len(sys.argv) > 3 else '*.png'; os.makedirs(dst, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(src, pat))):
        im, st = fix(Image.open(f)); im.save(os.path.join(dst, os.path.basename(f))); print(os.path.basename(f), st)
