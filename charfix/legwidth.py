"""Leg stroke weight (owner Dec 21 02:13Z "arms skinnier than legs"; track M measured Rick #24: arms = legs = 0.062 head
widths, the same as his outline). Thickens every leg card (<kind>_blegs*.png incl. _blegsface*) to TARGET_HW of the head
width by a uniform alpha dilation, so the stub feet thicken with the legs and keep their shape. Cards already at or above
the target (foreshortened crouch/sit legs) are left alone. Provisional until C-H3 / M-A4 A5 measure more Rick videos.
usage: python3 legwidth.py BODYDIR kind[,kind|all] [--target 0.062]"""
import os, sys, glob
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seat, feet
from turnaround import HEAD_RATIO

TARGET_HW = float(sys.argv[sys.argv.index('--target') + 1]) if '--target' in sys.argv else 0.062
HW_PX = seat.DISC_W_PX * HEAD_RATIO          # head width in body-card px (~436)


def thicken(rgba):
    a = rgba[..., 3] > 128
    if not a.any(): return rgba, 0.0, 0
    lw = feet.run_widths(a)
    tgt = TARGET_HW * HW_PX
    r = int(round((tgt - lw) / 2))
    if r <= 0: return rgba, lw, 0
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    out = rgba.copy()
    ink = np.median(rgba[a][:, :3], axis=0).astype(np.uint8)
    out[..., 3] = cv2.dilate(rgba[..., 3], k)
    out[out[..., 3] > 0, :3] = ink
    return out, lw, r


if __name__ == '__main__':
    d, ks = sys.argv[1], sys.argv[2]
    if ks == 'all': ks = sorted({os.path.basename(p).split('_blegs')[0] for p in glob.glob(os.path.join(d, '*_blegs.png'))})
    else: ks = ks.split(',')
    for k in ks:
        for p in sorted(glob.glob(os.path.join(d, f'{k}_blegs*.png'))):
            rgba = np.array(Image.open(p).convert('RGBA'))
            out, lw, r = thicken(rgba)
            if r: Image.fromarray(out).save(p)
            print('LEGW', os.path.basename(p), round(lw, 1), '-> +%d px' % (2 * r), flush=True)
