"""Rule 605 (owner approved Dec 7 00:53Z; Antigravity T022): Rick's 3/4 torso card, replacing cast.turn_top's cylinder warp for 3/4.
Rick never warps: the torso keeps its width and silhouette, the whole front design SLIDES toward the facing side (centre line
u 0.50 -> ~0.72 facing screen-right, ~0.28 facing left), details keep their size and straight lines, whatever slides past the
far edge vanishes (far pockets), the revealed near flank is plain coat, and a soft dark band (~25 % of the width) sits on the
back (away) side.  CLI: python3 angleq.py TEXDIR kind [kind ...]  -> rewrites {kind}_btopqR.png / _btopqL.png from {kind}_btop.png
(back views 'qb'/'back' are left to cast.turn_top)."""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
def q_top(top, side=1, shift=0.22, band=0.25, ring_px=9, shade=0.78, margin=0.09):
    A = np.asarray(top.convert('RGBA')).astype(np.float32); H, W = A.shape[:2]; a = A[..., 3] > 8
    er = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(2 * ring_px + 1))) > 0
    ring = a & ~er; out = A.copy()
    inner = A[er]; coat = np.median(inner[:, :3], 0)   # plain coat = the card's dominant interior colour
    for y in range(H):
        xs = np.nonzero(er[y])[0]
        if len(xs) < 4: continue
        xl, xr = xs[0], xs[-1]; w = xr - xl; d = int(round(shift * w)) * side
        for x in range(xl, xr + 1):
            sx = x - d   # source pixel: the design slides by d toward the facing side
            m_ = int(margin * w)   # the front card's own edge shading/inner rim must not slide inward as a seam
            if xl + m_ <= sx <= xr - m_ and er[y, sx]: out[y, x, :3] = A[y, sx, :3]
            else: out[y, x, :3] = coat   # revealed flank
        # back-side shade band (away side = opposite the facing side), soft 1/3 ramp
        bw = max(1, int(band * w)); xs_ = range(xl, xl + bw) if side > 0 else range(xr - bw + 1, xr + 1)
        for i, x in enumerate(xs_):
            t = (i / bw) if side > 0 else (1 - i / bw)   # 0 at the outer edge
            f = shade + (1 - shade) * min(1.0, t * 1.4)
            out[y, x, :3] *= f
    out[ring] = A[ring]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), 'RGBA')
if __name__ == '__main__':
    T = sys.argv[1].rstrip('/') + '/'
    for k in sys.argv[2:]:
        top = Image.open(f'{T}{k}_btop.png')
        q_top(top, 1).save(f'{T}{k}_btopqR.png'); q_top(top, -1).save(f'{T}{k}_btopqL.png'); print('ANGLEQ', k)
