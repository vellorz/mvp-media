"""Caption geometry from 1 fps stills (540x960): white text with a dark stroke in the lower-middle band.
Reports caption centre y (% H), cap/text height (% H), width (% W), stroke px (@540), presence rate, box behind text."""
import cv2, glob, sys, numpy as np, os
def cap(im):
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    white = ((hsv[..., 2] > 232) & (hsv[..., 1] < 40)).astype(np.uint8)
    dark = (hsv[..., 2] < 50).astype(np.uint8)
    band = np.zeros_like(white); band[int(0.45 * 960):int(0.92 * 960), 40:500] = 1
    white &= band
    # white pixels that have dark pixels within 4 px (stroked text)
    near = cv2.dilate(dark, np.ones((9, 9), np.uint8))
    tw = white & near
    n, lab, stats, cent = cv2.connectedComponentsWithStats(tw, 8)
    comps = [s for s in stats[1:] if 6 <= s[3] <= 60 and s[2] <= 120 and s[4] >= 12]
    if len(comps) < 2: return None
    ys = np.array([c[1] + c[3] / 2 for c in comps]); med = np.median(ys)
    row = [c for c, y in zip(comps, ys) if abs(y - med) < 14]
    if len(row) < 2: return None
    x0 = min(c[0] for c in row); x1 = max(c[0] + c[2] for c in row); y0 = min(c[1] for c in row); y1 = max(c[1] + c[3] for c in row)
    # stroke width: dark run thickness just below glyph bottoms (median)
    sub = dark[y0 - 6:y1 + 6, x0 - 6:x1 + 6]
    dist = cv2.distanceTransform(sub, cv2.DIST_L2, 3); sw = float(np.percentile(dist[dist > 0], 90) * 2) if (dist > 0).any() else 0
    # box behind text: is the area just outside the stroke uniform grey?
    pad = im[max(0, y0 - 14):y0 - 8, x0:x1].reshape(-1, 3).astype(float)
    boxy = float(pad.std(0).mean()) if len(pad) else 99
    return dict(cy=(y0 + y1) / 2 / 960, h=(y1 - y0) / 960, w=(x1 - x0) / 540, stroke=sw, boxstd=boxy, glyphs=len(row))
if __name__ == '__main__':
  for d in sys.argv[1:]:
      res = [r for r in (cap(cv2.imread(f)) for f in sorted(glob.glob(d + "/*.jpg"))) if r]
      nf = len(glob.glob(d + "/*.jpg"))
      if not res: print(os.path.basename(d), "no captions"); continue
      a = {k: np.median([r[k] for r in res]) for k in res[0]}
      print(f"{os.path.basename(d):16s} present {len(res)/nf:4.0%}  centre_y {a['cy']:.3f}  text_h {a['h']:.3f}  width {a['w']:.3f}  stroke {a['stroke']:.1f}px@540  glyph_comps {a['glyphs']:.0f}  bg_std_above {a['boxstd']:.1f}")
