"""wear.py: marks that stay on the monk: 'flour' (four fingers of flour wiped on the robe), 'soot' (smudge on the cheek), 'crumb' (crust flake at the mouth corner).
wear.card(KIT, 'body'|'face', name, marks, OUT) paints the mark into a copy of the card, at the right place for its view, and returns the path.
Any builder: python3 wear.py KITDIR OUTDIR face2cards/monk_h_happy@QL.png soot"""
import os, sys, math
import numpy as np, cv2
from PIL import Image
YAWX = {'F': 0, 'QL': -117, 'QR': 117, 'PL': -230, 'PR': 230}   # where the middle of the face sits on each view (px of 1024)
def soft(mask, k): return cv2.GaussianBlur(mask, (0, 0), k)
def blend(im, m, col, keep):
    """multiply-free paint: m 0..1, only on cloth or skin (keep mask), never over ink"""
    a = (m * keep)[..., None]; im[..., :3] = im[..., :3] * (1 - a) + np.array(col, float) * a
def flour(im, yaw):
    """floury fingers wiped down the cloth: three slanted strokes, thick at the top, thin at the end"""
    h, w = im.shape[:2]; k = h / 1050; t = math.radians(24 + yaw); cx = (400 + 104 * math.sin(t)) * k; cy = 318 * k; sq = max(.4, math.cos(t)); m = np.zeros((h, w), np.float32); rng = np.random.default_rng(4)
    for dx, y0, y1, wd in ((-24, -26, 24, 17), (-3, -36, 40, 20), (19, -28, 18, 17)):
        for u in np.linspace(0, 1, 40): cv2.circle(m, (int(cx + (dx + 16 * (.5 - u)) * sq * k), int(cy + (y0 + (y1 - y0) * u) * k)), max(1, int(wd * .5 * (1 - .55 * u) * k * (.6 + .4 * sq))), float(1 - .55 * u), -1, cv2.LINE_AA)
    n = cv2.resize(rng.random((h // 12, w // 12)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); return soft(m, 1.8 * k) * np.clip(.55 + .5 * n, 0, .9), (246, 238, 222)
def soot(im, view):
    """a thumb smear of oven soot on the cheek: dark at one end, streaky and fading at the other"""
    h, w = im.shape[:2]; k = w / 1024; oy = h - 1024 * k; cx = (512 + YAWX[view] + {'F': 212, 'QL': 205, 'PL': 190, 'QR': 105, 'PR': 60}[view]) * k; cy = 612 * k + oy; m = np.zeros((h, w), np.float32)
    for y0, r, a, b, v in ((-20, 12, -34, 30, .7), (-4, 17, -48, 42, 1.), (15, 12, -40, 19, .8), (26, 7, -24, 6, .5)):
        for u in np.linspace(0, 1, 50): x = a + (b - a) * u; cv2.circle(m, (int(cx + x * k), int(cy + (y0 - .42 * x) * k)), max(1, int(r * (1 - .6 * u) * k)), float(v * (1 - .7 * u)), -1, cv2.LINE_AA)
    return soft(m, 4 * k) * .8, (92, 82, 84)
def corner(im, view):
    """right end of the mouth"""
    h, w = im.shape[:2]; k = w / 1024; oy = h - 1024 * k; c = (512 + YAWX.get(view, 0)) * k; L = im[..., :3].mean(2); y0, y1 = int(636 * k + oy), int(740 * k + oy); x0, x1 = int(c - 60 * k), int(min(c + 190 * k, 850 * k)); d = L[y0:y1, x0:x1] < 90
    if not d.any(): return c + 80 * k, 680 * k + oy
    x = np.nonzero(d.any(0))[0].max(); y = np.nonzero(d[:, x])[0].mean(); return x0 + x + 20 * k, y0 + y + 6 * k
def card(kit, sub, name, marks, out, yaw=0):
    os.makedirs(out, exist_ok=True); p = '%s/%s__%s.png' % (out, name, '_'.join(marks))
    im = np.array(Image.open('%s/%s/%s.png' % (kit, sub, name)).convert('RGBA')).astype(np.float32); L = im[..., :3].mean(2); keep = ((im[..., 3] > 250) & (L > (70 if sub == 'face2cards' else 52))).astype(np.float32); keep = cv2.GaussianBlur(cv2.erode(keep, np.ones((3, 3))), (0, 0), .8)
    view = name.split('@')[-1] if '@' in name else 'F'
    for q in marks:
        if q == 'flour': m, c = flour(im, yaw); blend(im, m, c, keep)
        if q == 'soot': m, c = soot(im, view); blend(im, m, c, keep)
        if q == 'crumb':
            h, w = im.shape[:2]; k = w / 1024; cx, cy = corner(im, view); P = np.array([(-19, -5), (-6, -16), (11, -13), (19, 1), (9, 14), (-11, 11)]) * k + (cx, cy); P = P.round().astype(np.int32)
            q_ = np.zeros((h, w), np.float32); cv2.fillPoly(q_, [P], 1., cv2.LINE_AA); a = q_[..., None]; im[..., :3] = im[..., :3] * (1 - a) + np.array((214, 142, 62), float) * a; ln = np.zeros((h, w), np.float32); cv2.polylines(ln, [P], True, 1., max(1, int(5 * k)), cv2.LINE_AA); a = ln[..., None]; im[..., :3] = im[..., :3] * (1 - a) + np.array((44, 25, 36), float) * a
    Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(p); return p
if __name__ == '__main__':
    kit, out, f = sys.argv[1:4]; sub, n = os.path.split(f); n = n[:-4]; y = int(n.split('_y')[1]) if '_y' in n else 0; print(card(kit, sub, n, sys.argv[4:], out, y))
