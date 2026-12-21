"""wrapcostume.py - one costume drawn right round the bean, so it never disappears on a turn (draft check Q28, Dec 21).

The old turns (bodyturn.py) stretched the FRONT drawing: what the front did not show (the side and back) stayed blank, so the
bakers were white shapes from the side, the sailor lost his stripes and the shop man's jacket changed colour. Here a costume is a
label map over (angle round the body, height); every view reads the same map through its own silhouette, and the ink is drawn on
the label borders afterwards, so line width stays constant. Pattern stays screen-fixed like the other cards.

usage: python3 wrapcostume.py BODYDIR kind[=costume],...     rewrites <kind>_btop.png, _btopback.png, every _btop_y+NNN,
       _btopqL/qR (if present) and the torso part of _body.png, keeping each card's own silhouette and outline.
"""
import os, sys, glob, re
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from costumepop import pattern_mask

INK = (49, 27, 41)
RING, LINE, SS = 15, 5, 2


class Wrap:
    """angle th (deg, 0 = front centre, + = viewer's right on the front card) and height v for each pixel of one view"""
    def __init__(s, sil, yaw):
        H, W = sil.shape; s.sil = sil
        ys = np.nonzero(sil.any(1))[0]; s.y0, s.y1 = ys.min(), ys.max(); hh = s.y1 - s.y0
        u = np.zeros((H, W), np.float32); hw = np.ones((H, 1), np.float32)
        for y in ys:
            xs = np.nonzero(sil[y])[0]; a, b = xs[0], xs[-1]
            hw[y] = max(1, (b - a) / 2 - RING * SS * 0.5); u[y] = (np.arange(W) - (a + b) / 2) / hw[y]
        s.th = (np.degrees(np.arcsin(np.clip(u, -1, 1))) - yaw + 180) % 360 - 180
        s.v = ((np.arange(H) - s.y0) / hh)[:, None] * np.ones((1, W), np.float32)
        s.hh = hh; s.hw = hw; s.H, s.W = H, W
        s.lab = np.zeros((H, W), np.int32); s.pal = []; s.noink = set()

    def d(s, th0): return (s.th - th0 + 180) % 360 - 180

    def px(s, th0): return np.radians(s.d(th0)) * s.hw                      # arc distance in card pixels

    def fill(s, m, rgb, pattern=None, ink=True):
        s.pal.append((rgb, pattern)); n = len(s.pal); s.lab[m] = n
        if not ink: s.noink.add(n)

    def dot(s, th0, v0, r, rgb, ink=True):                                 # r in card px at 1x
        s.fill(s.px(th0) ** 2 + ((s.v - v0) * s.hh) ** 2 < (r * SS) ** 2, rgb, ink=ink)

    def bar(s, th0, w, v0, v1, rgb, slope=0, ink=True, pattern=None):      # vertical strip, w card px, slope deg over its height
        c = th0 + slope * (s.v - v0) / max(v1 - v0, 1e-3)
        s.fill((np.abs(np.radians((s.th - c + 180) % 360 - 180) * s.hw) < w * SS / 2) & (s.v > v0) & (s.v < v1), rgb, pattern, ink)

    def bow(s, v0, rgb):
        for sg in (-1, 1):
            s.bar(180 + sg * 2, 9, v0, v0 + 0.20, rgb, slope=sg * 13)
        for sg in (-1, 1):
            s.fill((s.px(180) / SS - sg * 34) ** 2 / 32 ** 2 + ((s.v - v0) * s.hh / SS) ** 2 / 17 ** 2 < 1, rgb)

    def draw(s, outline):
        img = np.zeros((s.H, s.W, 3), np.float32); X = np.arange(s.W)[None, :]
        for i, (rgb, pat) in enumerate(s.pal, 1):
            m = s.lab == i
            if not m.any(): continue
            col = np.array(rgb, np.float32)
            if pat:
                p, _ = pattern_mask(pat, s.H // SS, s.W // SS, (0, s.y0 // SS)); p = cv2.resize(p, (s.W, s.H), interpolation=cv2.INTER_LINEAR)
                img[m] = (col * (1 - 0.28 * p[..., None]))[m]
            else: img[m] = col
        xs = np.nonzero(s.sil.any(0))[0]                                    # soft light-to-dark across the bean
        t = np.clip((X - xs.min()) / max(1, xs.max() - xs.min()), 0, 1)
        img *= (1.03 - 0.17 * np.clip((t - 0.35) / 0.65, 0, 1) ** 1.6)[..., None]
        e = np.zeros((s.H, s.W), bool); L = s.lab.copy()
        for n in s.noink: L[L == n] = -1
        for ax in (0, 1):
            a, b = (L[1:], L[:-1]) if ax == 0 else (L[:, 1:], L[:, :-1])
            d = (a != b) & (a >= 0) & (b >= 0)
            if ax == 0: e[1:] |= d
            else: e[:, 1:] |= d
        e = cv2.dilate(e.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (LINE * SS + 1,) * 2)) > 0
        img[e] = INK
        inner = cv2.erode(s.sil.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * RING * SS + 1,) * 2)) > 0
        img[~inner] = INK
        img = cv2.resize(np.clip(img, 0, 255), (s.W // SS, s.H // SS), interpolation=cv2.INTER_AREA)
        return np.dstack([img, outline]).astype(np.uint8)


def baker(w):
    """crew uniform: white double-breasted jacket, red neckerchief, blue wrap apron tied behind"""
    th, v = w.th, w.v; J, A, R, C = (243, 240, 233), (66, 112, 172), (206, 52, 46), (232, 226, 210)
    w.fill(v > -1, J)
    for t in (-88, 88): w.bar(t, 4, 0.07, 0.56, INK, ink=False)             # side seams
    w.bar(11, 5, 0.10, 0.56, INK, ink=False)
    for k in range(3):
        for t in (-7, 27): w.dot(t, 0.20 + 0.115 * k, 10, INK, ink=False)
    w.fill(v < 0.065, R); w.fill((v < 0.17 - np.abs(th) / 24 * 0.11) & (np.abs(th) < 24), R)
    w.fill(v > 0.575, A, 'postman')
    w.fill((np.abs(th - 0) < 24) & (v > 0.70) & (v < 0.82), (86, 134, 196))  # apron pocket
    w.fill((v > 0.545) & (v < 0.585), C); w.bow(0.565, C)


def sailor(w):
    v = w.v; w.fill(v > -1, (244, 244, 248))
    for k in range(6): w.fill((v > 0.16 + 0.135 * k) & (v < 0.235 + 0.135 * k), (52, 118, 206))


def organbuilder(w):
    th, v = w.th, w.v; T, B, G, R = (44, 172, 158), (92, 58, 48), (204, 160, 66), (214, 22, 22)
    w.fill(v > -1, T, 'organbuilder')
    w.bar(3, 3, 0.30, 0.87, INK, ink=False)
    for vv in (0.44, 0.79): w.dot(0, vv, 13, (246, 246, 246))
    w.fill((np.abs(w.d(-47)) < 11) & (v > 0.49) & (v < 0.66), (62, 206, 192)); w.fill((np.abs(w.d(41)) < 7) & (v > 0.21) & (v < 0.36), T, 'organbuilder')
    for sg in (-1, 1):
        w.bar(sg * 26, 24, 0.17, 0.87, B)                                     # braces: straight in front, crossed behind
        w.bar(180 - sg * 34, 24, 0.0, 0.87, B, slope=sg * 60)
    w.fill((v > 0.075) & (v < 0.335 - np.abs(th) / 40 * 0.25) & (np.abs(th) < 40), R)
    for t, vv in ((-22, .12), (-8, .11), (7, .13), (22, .11), (-10, .19), (6, .20), (-1, .27)): w.dot(t, vv, 4, (250, 245, 240), ink=False)
    w.fill(v > 0.87, B)
    for t in (-26, 26, 154, 206): w.dot(t, 0.845, 15, G)


def shopman(w):
    th, v = w.th, w.v; J, S, P, A = (52, 88, 66), (222, 214, 204), (226, 218, 206), (211, 199, 172)
    w.fill(v > -1, J, 'shopman'); w.fill(v > 0.665, P)
    w.fill((np.abs(th) < 15) & (v < 0.45), S, 'shopman')
    w.dot(16, 0.30, 11, INK, ink=False)
    for sg in (-1, 1): w.fill((np.abs(th - sg * 11) < 8 * (1 - v / 0.14)) & (v < 0.14), (240, 236, 228))
    w.bar(180, 5, 0.665, 1.0, INK, ink=False)
    w.fill((np.abs(th) < 40) & (v > 0.42), A, 'shopman'); w.fill((np.abs(th) < 19) & (v > 0.68) & (v < 0.82), (188, 176, 148), 'shopman')
    w.fill((v > 0.465) & (v < 0.497), (232, 226, 210)); w.bow(0.482, (232, 226, 210))


def monk(w):
    th, v = w.th, w.v; R, D, C = (150, 84, 36), (112, 66, 30), (204, 160, 88)
    w.fill(v > -1, R, 'monk')
    w.bar(1, 6, 0.19, 1.0, INK, ink=False)                                  # front opening
    edge = np.interp(np.abs(th), [0, 45, 90, 130, 180], [0.215, 0.185, 0.15, 0.27, 0.455])   # cowl: collar in front, hood point behind
    w.fill(v < edge, D, 'monk')
    w.fill((np.abs(th) < 42) & (v < 0.075 * np.sqrt(np.clip(1 - (th / 42) ** 2, 0, 1))), (84, 48, 24))
    w.fill((v > 0.592) & (v < 0.632), C)
    for t, e in ((-24, 0.86), (-15, 0.81)): w.bar(t, 13, 0.60, e, C)
    w.dot(-20, 0.612, 17, C)


COSTUMES = dict(baker=baker, sailor=sailor, organbuilder=organbuilder, shopman=shopman, monk=monk)


def yaw_of(b):
    m = re.search(r'_btop_y([+-]\d+)\.png$', b)
    if m: return int(m[1])
    return {'_btop.png': 0, '_btopback.png': 180, '_btopqL.png': -40, '_btopqR.png': 40}.get(b[b.index('_btop'):])


def card(rgba, costume, yaw):
    a = rgba[..., 3]; sil = cv2.resize(a, None, fx=SS, fy=SS, interpolation=cv2.INTER_LINEAR) > 127
    w = Wrap(sil, yaw); COSTUMES[costume](w); return w.draw(a)


def main():
    d = sys.argv[1]
    for it in sys.argv[2].split(','):
        k, _, c = it.partition('='); c = c or k; n = 0
        for p in sorted(glob.glob(os.path.join(d, f'{k}_btop*.png'))):
            y = yaw_of(os.path.basename(p))
            if y is None: print('SKIP', p); continue
            Image.fromarray(card(np.array(Image.open(p).convert('RGBA')), c, y)).save(p); n += 1
        f = np.array(Image.open(os.path.join(d, f'{k}_btop.png'))).astype(float); lp = os.path.join(d, f'{k}_blegs.png')
        if os.path.exists(lp):
            g = np.array(Image.open(lp).convert('RGBA')).astype(float)
            if g.shape == f.shape:
                a = f[..., 3:] / 255; b = f * a + g * (1 - a); b[..., 3] = np.maximum(f[..., 3], g[..., 3])
                Image.fromarray(b.astype(np.uint8)).save(os.path.join(d, f'{k}_body.png'))
        print('WRAP', k, c, n, flush=True)


if __name__ == '__main__': main()
