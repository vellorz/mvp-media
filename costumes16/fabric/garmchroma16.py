"""C16 garment chroma gain (CHROMA16=1), from audit/C16_CHROMA.md (second measurer, Dec 7 2026): Rick garment lit-middle C* 43.3,
ours 36 on the card and ~32.5 on screen (the render/grade keeps ~0.90). Fix, after the shade (and fabric16 finish):
  * Lab a,b x1.10 on garment pixels of a COLOURED garment (garment median C >= 14), x1.15 on yellow/orange pixels (hue 45-100, L>=62),
    capped at C 90; ink (L<20) untouched. White/grey garments (median C < 14) are left alone; heads and hats are not on this card.
Chains with SHADE16 + SIL16CAP + FABRIC16 + VIEW16: call chroma16.apply(cast) after the other kits (it applies fabric16/shade16 first
when their switches are set)."""
import os, sys, numpy as np, cv2
from PIL import Image

GAIN, GAIN_YO, CMAX, CMIN_GARMENT = 1.10, 1.15, 90.0, 14.0

def boost(im, gm):
    a = np.asarray(im).copy(); m = np.asarray(gm) > 127
    rgb = a[..., :3].astype(np.float32) / 255.0
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB); L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(A, B); sel = m & (L >= 20)
    if sel.sum() < 50 or np.median(C[sel]) < CMIN_GARMENT: return im
    h = (np.degrees(np.arctan2(B, A)) + 360) % 360
    g = np.where((h >= 45) & (h < 100) & (L >= 62), GAIN_YO, GAIN).astype(np.float32)
    Cn = np.minimum(C * g, np.maximum(C, CMAX)); k = np.where(C > 1e-3, Cn / np.maximum(C, 1e-3), 1.0)
    k = np.where(sel, k, 1.0)
    lab2 = np.stack([L, A * k, B * k], -1)
    out = np.clip(cv2.cvtColor(lab2.astype(np.float32), cv2.COLOR_LAB2RGB) * 255.0 + 0.5, 0, 255).astype(np.uint8)
    a[..., :3] = np.where(sel[..., None], out, a[..., :3])
    return Image.fromarray(a, im.mode)

def apply(cast, force=False):
    if not (force or os.environ.get('CHROMA16') == '1'): return False
    if getattr(cast, '_chroma16', False): return True
    here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
    if os.environ.get('FABRIC16') == '1':
        import fabric16; fabric16.apply(cast)
    elif os.environ.get('SHADE16') == '1' and not hasattr(cast, '_shade411_orig'):
        sys.path.insert(0, os.path.join(os.path.dirname(here), 'shade')); import shade16; shade16.apply(cast)
    inner = cast._shade411
    def _shade411(im, gm, c, y0, w0, w1, y1):
        return boost(inner(im, gm, c, y0, w0, w1, y1), gm)
    cast._shade411 = _shade411; cast._chroma16_inner = inner; cast._chroma16 = True
    return True
