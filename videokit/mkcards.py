"""mkcards.py (videokit): draws the hats and face wear, and makes recoloured bodies, as cards in our own ink style. Run once."""
import colorsys, glob, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import cv2
H = os.path.dirname(os.path.abspath(__file__)); K = os.environ.get('CHARFIX', '/home/user/w/cf/charfix'); INK = (44, 30, 38, 255); S = 3


class Pad:
    """drawing pad in centimetres, origin at the bottom middle, 1 cm = 12 px (x3 while drawing)"""
    def __init__(s, w, h): s.w, s.h, s.k = w, h, 12 * S; s.im = Image.new('RGBA', (int(w * s.k), int(h * s.k))); s.d = ImageDraw.Draw(s.im)
    def p(s, q): return [((x + s.w / 2) * s.k, (s.h - y) * s.k) for x, y in q]
    def shape(s, q, fill, ink=.95): P = s.p(q); s.d.polygon(P, fill=fill); s.line(q + [q[0], q[1]], ink)
    def line(s, q, w=.95, fill=INK): P = s.p(q); s.d.line(P, fill=fill, width=int(w * s.k), joint='curve'); r = w * s.k / 2; [s.d.ellipse((x - r, y - r, x + r, y + r), fill=fill) for x, y in (P[0], P[-1])]
    def oval(s, x, y, a, b, fill, ink=.95): t = np.linspace(0, 6.28318, 60); s.shape([(x + a * np.cos(u), y + b * np.sin(u)) for u in t], fill, ink)
    def save(s, n): s.im.resize((s.im.width // S, s.im.height // S), Image.LANCZOS).save(f'{H}/cards/hats/{n}.png')


def arc(x, y, a, b, t0, t1, n=24): return [(x + a * np.cos(np.radians(t)), y + b * np.sin(np.radians(t))) for t in np.linspace(t0, t1, n)]


for hole in (0, 1):     # tall silk hat, 52 cm brim; the shot-through one shows the sky in two places
    p = Pad(62, 44); p.shape(arc(0, 6, 27, 4.2, 180, 360) + arc(0, 6, 27, 3.0, 0, 180), (38, 34, 52, 255)); p.shape([(-16, 6.5), (-17.5, 33), *arc(0, 33, 17.5, 2.6, 180, 0), (16, 6.5), *arc(0, 6.5, 16, 2.0, 0, -180)], (52, 47, 70, 255)); p.shape([(-16.2, 7), (-16.5, 13.5), *arc(0, 13.5, 16.5, 2.0, 180, 360), (16.2, 7), *arc(0, 7, 16.2, 2.0, 0, -180)], (164, 34, 40, 255), .6); p.line([(-11.5, 17), (-12.3, 31)], 1.5, (104, 98, 128, 255)); p.line([(-8.2, 16), (-8.5, 22)], 1.0, (104, 98, 128, 255))
    if hole:
        t = np.linspace(0, 6.283, 19); q = [(4 + (3.1 + .7 * (i % 2)) * np.cos(u), 23.5 + (3.1 + .7 * (i % 2)) * np.sin(u)) for i, u in enumerate(t)]; p.d.polygon(p.p(q), fill=(0, 0, 0, 0)); p.line(q + [q[1]], .7)
    p.save('tophat_hole' if hole else 'tophat')
p = Pad(56, 48); p.shape([(-22, 5), *arc(0, 9, 21.5, 19, 180, 0), (22, 5), *arc(0, 5, 22, 3.4, 0, -180)], (70, 74, 84, 255)); p.shape([(-22.5, 4), (-22.5, 7.5), *arc(0, 7.5, 22.5, 3.2, 180, 360), (22.5, 4), *arc(0, 4, 22.5, 3.2, 0, -180)], (214, 166, 60, 255), .7); p.shape([(-3.4, 27), (-1.0, 32), (0, 45), (1.0, 32), (3.4, 27)], (228, 180, 70, 255)); p.shape([(0, 21), (-3, 17.8), (-8, 19.5), (-6, 14.5), (-2.2, 11), (0, 8.4), (2.2, 11), (6, 14.5), (8, 19.5), (3, 17.8)], (228, 180, 70, 255), .6); p.line(arc(0, 9, 17, 15, 160, 118), 1.3, (120, 126, 140, 255)); p.save('spike')
p = Pad(48, 26); p.shape([(-19, 4), *arc(0, 9, 20.5, 9, 180, 0), (19, 4), *arc(0, 4, 19, 2.6, 0, -180)], (246, 244, 238, 255)); p.shape([(-19, 3.4), (-19.3, 8), *arc(0, 8, 19.3, 2.4, 180, 360), (19, 3.4), *arc(0, 3.4, 19, 2.6, 0, -180)], (36, 52, 116, 255), .7); p.oval(0, 19.6, 3.7, 3.4, (206, 36, 40, 255)); p.save('matelot')
p = Pad(56, 30); p.shape([(-21, 5), *arc(0, 8, 21, 17, 180, 0), (21, 5), *arc(0, 5, 21, 3, 0, -180)], (222, 62, 48, 255)); p.shape([(4, 3), (26.5, 1.8), (26, 5.2), (12, 8.4)], (180, 40, 36, 255)); p.oval(0, 25.3, 1.7, 1.2, (180, 40, 36, 255), .6); p.save('cap')
for n, c in (('eclipse', (226, 60, 52, 255)), ('eclipse2', (40, 118, 196, 255)), ('eclipse3', (246, 190, 40, 255))):      # paper eclipse glasses
    p = Pad(44, 20); p.shape([(-20.5, 17.4), (20.5, 17.4), (19.8, 2.6), (4.2, 2.4), (0, 8.2), (-4.2, 2.4), (-19.8, 2.6)], c, .9)
    for x in (-10, 10): p.shape([(x - 7.9, 15.2), (x + 7.9, 15.2), (x + 7.4, 4.6), (x - 7.4, 4.6)], (14, 12, 20, 255), .6); p.line([(x - 5.2, 13.4), (x - 2.4, 9.0)], 1.1, (120, 118, 140, 255))
    p.save(n)


def recolour(src, new, fn):
    f = [x for x in glob.glob(f'{K}/kit_*/bodycards/{src}_*.png') if any(t in x for t in ('_btop_y+000', '_btop_y+045', '_btop_y-045', '_btop_y+075', '_btop_y-075', '_btop_y+180', f'{src}_hand.png', f'{src}_hand_L.png'))]
    for x in f:
        a = cv2.imread(x, cv2.IMREAD_UNCHANGED); h = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2HSV).astype(np.int32); h = fn(h); h[..., 0] %= 180; a[..., :3] = cv2.cvtColor(np.clip(h, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR); cv2.imwrite(f'{H}/cards/bodycards/' + os.path.basename(x).replace(src, new, 1), a)


def shift(d, sat=1.0, val=1.0, only=None):
    def f(h):
        m = h[..., 1] > 60
        if only: m &= (h[..., 0] >= only[0]) & (h[..., 0] <= only[1])
        h[..., 0][m] += d; h[..., 1][m] = (h[..., 1][m] * sat).astype(int); h[..., 2][m] = (h[..., 2][m] * val).astype(int); return h
    return f


recolour('soldier', 'enemy', shift(-8, .42, .78, (100, 130))); recolour('crowd1', 'red', shift(88)); recolour('crowd1', 'plum', shift(58, .8, .85)); recolour('crowd1', 'orange', shift(105, 1.1, 1.25)); recolour('crowd1', 'olive', shift(-45, .8, .8)); recolour('crowd1', 'navy', shift(22, 1.0, .8)); recolour('mum', 'brick', shift(45, .8, .8)); recolour('extra1', 'rose', shift(80, .6, 1.2))
