"""costume.py (videokit): one flat drawing of a garment becomes all six views of a body, so seams, buttons, pockets and patterns stay in place when somebody turns.
Units: cm on the cloth, x = 0 at the middle of the chest (+ = screen right in the front view), y = 0 at the collar, y = 31 at the hem; +-47 is the middle of the back.
Rick's clothes (#24 #34 #35): one base colour with a small even weave or pattern, dark inner lines, collar, buttons, belt with buckle, pockets with flaps, one bright accent. Always 5 or more parts.
usage: python costume.py [name ...]   writes cards/bodycards/<name>_btop_y*.png, _hand.png, _hand_L.png"""
import os, sys, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); K = os.environ.get('CHARFIX', '/home/user/w/cf/charfix'); SRC = K + '/kit_cast2/bodycards/soldier'
INK = (44, 24, 34); R_ = 15.0; PX = 26; WCM = 2 * math.pi * R_; HCM = 33.0


class Cloth:
    def __init__(s, rgb, seed=1): s.rgb = rgb; s.im = Image.new('RGB', (int(WCM * PX), int(HCM * PX)), rgb); s.d = ImageDraw.Draw(s.im); s.R = random.Random(seed)
    def P(s, q): return [((x + WCM / 2) * PX, y * PX) for x, y in q]
    def line(s, q, w=.45, c=INK): p = s.P(q); s.d.line(p, fill=c, width=int(w * PX), joint='curve'); r = w * PX / 2; [s.d.ellipse((x - r, y - r, x + r, y + r), fill=c) for x, y in (p[0], p[-1])]; return s
    def poly(s, q, c, ink=.45): s.d.polygon(s.P(q), fill=c); ink and s.line(list(q) + [q[0], q[1]], ink); return s
    def oval(s, x, y, a, b, c, ink=.35): return s.poly([(x + a * math.cos(t / 20 * 6.2832), y + b * math.sin(t / 20 * 6.2832)) for t in range(20)], c, ink)
    def sh(s, c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
    # weaves and patterns over the whole cloth
    def dots(s, c, step=1.5, r=.16):
        for j in range(int(HCM / step) + 1):
            for i in range(int(WCM / step) + 2): x = -WCM / 2 + (i + .5 * (j % 2)) * step; s.oval(x, j * step, r, r, c, 0)
        return s
    def hatch(s, c=None, step=.8, w=.10, two=False):
        c = c or s.sh(s.rgb, .86)
        for i in range(-60, int(WCM / step) + 60): x = -WCM / 2 + i * step; s.line([(x, 0), (x + HCM * .7, HCM)], w, c); two and s.line([(x + HCM * .7, 0), (x, HCM)], w, c)
        return s
    def vstripes(s, c, step=3.0, w=1.0, x0=-50, x1=50):
        n = round(WCM / step); st = WCM / n
        for i in range(n): x = -WCM / 2 + (i + .5) * st; (x0 < x < x1) and s.line([(x, 0), (x, HCM)], w, c)
        return s
    def hstripes(s, c, step=3.0, w=1.4, y0=0, y1=HCM):
        y = y0 + step / 2
        while y < y1: s.line([(-WCM / 2, y), (WCM / 2, y)], w, c); y += step
        return s
    def plaid(s, c1, c2, step=4.4):
        a = np.array(s.im).astype(float); h, w = a.shape[:2]; x = np.arange(w) / PX; y = np.arange(h) / PX; st = WCM / round(WCM / step); bx = ((x % st) < st * .42).astype(float)[None, :, None]; by = ((y % st) < st * .42).astype(float)[:, None, None]; a = a * (1 - .33 * bx) + np.array(c1) * .33 * bx; a = a * (1 - .33 * by) + np.array(c1) * .33 * by; tx = (abs(x % st - st * .71) < .16).astype(float)[None, :, None]; ty = (abs(y % st - st * .71) < .16).astype(float)[:, None, None]; m = np.maximum(tx, ty) * .75; a = a * (1 - m) + np.array(c2) * m; s.im.paste(Image.fromarray(a.astype('uint8'))); s.d = ImageDraw.Draw(s.im); return s
    def quilt(s, step=4.0): return s.hatch(s.sh(s.rgb, .62), step, .22, True).dots(s.sh(s.rgb, 1.3), step / 1.41, .12)
    def flowers(s, c, mid=(250, 200, 60), step=4.4, r=.55):
        for j in range(int(HCM / step * 1.2) + 1):
            for i in range(int(WCM / step) + 1): x = -WCM / 2 + (i + .5 * (j % 2)) * step + s.R.uniform(-.4, .4); y = j * step * .85 + s.R.uniform(-.4, .4); [s.oval(x + r * 1.1 * math.cos(t), y + r * 1.1 * math.sin(t), r * .75, r * .75, c, 0) for t in [6.283 * k / 5 for k in range(5)]]; s.oval(x, y, r * .5, r * .5, mid, 0)
        return s
    # parts
    def buttons(s, x, y0, y1, n, c=(222, 170, 60), r=.72): [s.oval(x, y0 + (y1 - y0) * i / max(1, n - 1), r, r, c, .32) or None for i in range(n)]; [s.oval(x - r * .25, y0 + (y1 - y0) * i / max(1, n - 1) - r * .3, r * .25, r * .22, (255, 240, 200), 0) for i in range(n)]; return s
    def placket(s, x=0, y0=2, y1=HCM, w=.4): return s.line([(x, y0), (x + .3, (y0 + y1) / 2), (x, y1)], w)
    def belt(s, y, c, h=2.4, buckle=(222, 170, 60), holes=False):
        s.poly([(-WCM / 2 - 1, y - h / 2), (WCM / 2 + 1, y - h / 2), (WCM / 2 + 1, y + h / 2), (-WCM / 2 - 1, y + h / 2)], c, .42); s.line([(-WCM / 2, y - h * .28), (WCM / 2, y - h * .28)], .10, s.sh(c, 1.35))
        if buckle: s.poly([(-1.9, y - h * .72), (1.9, y - h * .72), (1.9, y + h * .72), (-1.9, y + h * .72)], buckle, .42); s.poly([(-.9, y - h * .30), (.9, y - h * .30), (.9, y + h * .30), (-.9, y + h * .30)], s.sh(c, .8), .25)
        return s
    def pocket(s, x, y, w=5.0, h=5.0, c=None, flap=True, btn=(222, 170, 60)):
        c = c or s.sh(s.rgb, .93); s.poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h * .8), (x + w * .34, y + h), (x - w * .34, y + h), (x - w / 2, y + h * .8)], c, .38)
        if flap: s.poly([(x - w / 2 - .25, y - .1), (x + w / 2 + .25, y - .1), (x + w / 2, y + h * .30), (x, y + h * .48), (x - w / 2, y + h * .30)], s.sh(c, 1.08), .38); btn and s.oval(x, y + h * .30, .45, .45, btn, .25)
        return s
    def collar(s, c, h=2.6, open_=0.0, back=True):
        s.poly([(-WCM / 2 - 1, -1), (WCM / 2 + 1, -1), (WCM / 2 + 1, h), (open_ + .01, h), (0, h * .55 if not open_ else -1), (-open_ - .01, h), (-WCM / 2 - 1, h)], c, .42); return s
    def lapels(s, c, shirt=(244, 240, 228), depth=12, w=6.5, tie=None, y0=-1):
        s.poly([(-w * .75, y0), (w * .75, y0), (0, depth)], shirt, .40)
        if tie: tie(s)
        for q in (-1, 1): s.poly([(q * w * .78, y0), (q * w * 1.5, 2.0), (q * w * 1.25, depth * .42), (q * w * 1.55, depth * .46), (q * w * .9, depth * .80), (0, depth + .4), (q * w * .42, depth * .45)], c, .42)
        return s
    def bow(s, x, y, c, k=1.0): [s.poly([(x, y), (x + q * 3.4 * k, y - 1.9 * k), (x + q * 3.0 * k, y), (x + q * 3.4 * k, y + 1.9 * k)], c, .38) for q in (-1, 1)]; return s.oval(x, y, .95 * k, 1.05 * k, s.sh(c, 1.15), .32)
    def cravat(s, c, y=1.0): s.poly([(-3.6, y - 2), (3.6, y - 2), (2.6, y + 1.2), (0, y + 2.0), (-2.6, y + 1.2)], c, .38); [s.poly([(q * .4, y + 1.2), (q * 2.6, y + 5.0), (q * .6, y + 6.2), (0, y + 2.4)], s.sh(c, .95), .35) for q in (-1, 1)]; return s.oval(0, y + 1.5, 1.2, .95, c, .32)
    def strap(s, side, c, w=2.0):      # over one shoulder, round the back to the hip
        q = [(side * 8, -1), (-side * 8, 13), (-side * 23.5, 21.5), (-side * 39, 13), (-side * (WCM - 39), -1)]
        for k in (-WCM, 0, WCM): p = [(x + k, y) for x, y in q]; s.line(p, w + .8); s.line(p, w, c)
        return s
    def boards(s, c, trim=None):
        for q in (-1, 1): x = q * R_ * 1.571; s.poly([(x - 2.6, -1), (x + 2.6, -1), (x + 2.2, 4.6), (x, 5.6), (x - 2.2, 4.6)], c, .42); trim and [s.line([(x + d, 5.3 if abs(d) < 1 else 4.9), (x + d * 1.15, 7.4)], .42, trim) for d in (-1.9, -1.0, 0, 1.0, 1.9)]
        return s
    def patch(s, x, y, c, w=4, h=3.6, rot=8):
        t = math.radians(rot); q = [(x + a * w / 2 * math.cos(t) - b * h / 2 * math.sin(t), y + a * w / 2 * math.sin(t) + b * h / 2 * math.cos(t)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.poly(q, c, .32)
        for (x0, y0), (x1, y1) in zip(q, q[1:] + q[:1]): [s.line([(x0 + (x1 - x0) * u - (y1 - y0) / w * .5, y0 + (y1 - y0) * u + (x1 - x0) / w * .5), (x0 + (x1 - x0) * u + (y1 - y0) / w * .5, y0 + (y1 - y0) * u - (x1 - x0) / w * .5)], .2) for u in (.2, .5, .8)]
        return s
    def hem(s, c, h=2.0, y=29.0, inner=True): s.poly([(-WCM / 2 - 1, y), (WCM / 2 + 1, y), (WCM / 2 + 1, y + h + 4), (-WCM / 2 - 1, y + h + 4)], c, .40); return s
    def medal(s, x, y, rib=(196, 40, 44), c=(232, 180, 64)): s.poly([(x - .9, y), (x + .9, y), (x + .7, y + 1.9), (x - .7, y + 1.9)], rib, .28); return s.poly([(x + (1.15 if i % 2 == 0 else .55) * math.sin(6.2832 * i / 10), y + 2.9 - (1.15 if i % 2 == 0 else .55) * math.cos(6.2832 * i / 10)) for i in range(10)], c, .26)
    def folds(s, k=.80, n=9):
        for i in range(n): x = -WCM / 2 + WCM * (i + s.R.uniform(.2, .8)) / n; l = s.R.uniform(3, 6.5); s.line([(x, HCM), (x + s.R.uniform(-.7, .7), 31 - l)], .28, s.sh(s.rgb, k * .75))
        return s


def views(name, cl, hand=None, sat=1.0):
    """wraps the flat cloth round the body silhouette of the kit for each yaw and keeps its ink outline"""
    F = np.array(cl.im).astype(float)
    for y in ('+000', '+045', '-045', '+075', '-075', '+180'):
        a = np.array(Image.open(f'{SRC}_btop_y{y}.png').convert('RGBA')).astype(float); A = a[..., 3] > 128; rows = np.where(A.any(1))[0]; r0, r1 = rows[0], rows[-1]; dist = np.array(Image.fromarray((A * 255).astype('uint8')).filter(ImageFilter.MinFilter(21))) > 128; yaw = math.radians(int(y)); o = a.copy(); hw0 = max(np.where(A[r])[0].ptp() if hasattr(np.ndarray, 'ptp') else np.ptp(np.where(A[r])[0]) for r in rows) / 2.
        for r in rows:
            q = np.where(A[r])[0]; cx, hw = (q[0] + q[-1]) / 2., max(4., (q[-1] - q[0]) / 2.); x = np.arange(q[0], q[-1] + 1); u = np.clip((x - cx) / hw, -.999, .999); th = np.arcsin(u); fx = ((th - yaw + math.pi) % (2 * math.pi)) / (2 * math.pi) * (F.shape[1] - 1); v = (r - r0) / (r1 - r0) * 31.0 - .9 * np.cos(th) * (1 if r > r0 + 20 else 0) + .5; fy = np.clip(v * PX, 0, F.shape[0] - 1)
            c = F[fy.astype(int), fx.astype(int)]; lum = 1.0 - .20 * np.clip(u, 0, 1) ** 2 - .10 * np.clip(-u, 0, 1) ** 3 + .06 * np.exp(-((u + .42) / .22) ** 2); lum = lum * (1.03 - .16 * ((r - r0) / (r1 - r0)) ** 2); c = c * lum[:, None]; m = dist[r, x]; o[r, x[m], :3] = c[m]; o[r, x[~m], :3] = INK
        im = Image.fromarray(np.clip(o, 0, 255).astype('uint8')); b = im.filter(ImageFilter.GaussianBlur(.7)); b.putalpha(im.getchannel('A')); b.save(f'{H}/cards/bodycards/{name}_btop_y{y}.png')
    for q in ('hand', 'hand_L'):
        im = Image.open(f'{SRC}_{q}.png').convert('RGBA')
        if hand: a = np.array(im); m = (a[..., 3] > 60) & (a[..., :3].sum(-1) > 260); a[m, :3] = hand; im = Image.fromarray(a)
        im.save(f'{H}/cards/bodycards/{name}_{q}.png')


BR, GD, LEA, WH = (222, 170, 60), (232, 180, 64), (96, 52, 26), (244, 240, 228)
C = {}
def costume(f): C[f.__name__] = f; return f


@costume
def pruss():      # soldier of the ring: grey-blue coat, red collar, cartridge pouches, rolled blanket over the shoulder
    c = Cloth((74, 92, 122)); c.hatch(step=.9, w=.12); c.placket(); c.strap(1, (176, 132, 84), 3.2); c.belt(20.5, (52, 36, 32), 2.6); [c.pocket(q * 7.6, 18.2, 4.6, 5.0, (70, 46, 34)) for q in (-1, 1)]; [c.pocket(q * 7.2, 7.0, 4.8, 4.6) for q in (-1,)]; c.buttons(0, 4.8, 16.6, 4); c.boards((196, 40, 44)); c.collar((196, 40, 44), 2.3); c.buttons(-3.2, 1.3, 1.3, 1, r=.5); c.buttons(3.2, 1.3, 1.3, 1, r=.5); return c.folds()


@costume
def prussg():      # their general: dark blue, gold shoulder fringes, orange sash, too many medals
    c = Cloth((44, 54, 100)); c.hatch(step=.9, w=.10); c.placket(); c.strap(1, (226, 120, 40), 4.0); c.belt(21, (226, 120, 40), 3.0); c.buttons(-2.3, 5, 17, 5); c.buttons(2.3, 5, 17, 5); [c.medal(-9.5 + 2.6 * i, 6.5 + 4.2 * j) for j in range(2) for i in range(3 - j)]; c.boards(GD, GD); c.collar((176, 30, 40), 2.4); [c.line([(q * 1.6, 1.6), (q * 4.4, 1.6)], .5, GD) for q in (-1, 1)]; c.hem((176, 30, 40), 1.5, 29.4); return c


# ---- film A -------------------------------------------------------------------------------------------------------------------------------------
@costume
def janssen():      # the scientist: brown travelling coat in checks, mustard waistcoat, watch chain, pencil pocket
    c = Cloth((140, 92, 56)); c.plaid((92, 56, 34), (222, 170, 96)); c.poly([(-5.4, -1), (5.4, -1), (6.6, 32), (-6.6, 32)], (206, 150, 48), .42); c.buttons(0, 9, 24, 5, (92, 52, 28)); c.line([(-4.8, 17), (-2.5, 19), (0, 18.4)], .32, GD); c.pocket(-3.9, 17.5, 2.6, 2.6, (188, 134, 40), False); c.lapels((112, 70, 42), WH, 8.5, 7, lambda s: s.bow(0, 2.4, (40, 104, 110))); [c.pocket(q * 11, 18, 6, 6, (124, 80, 48)) for q in (-1, 1)]; [c.line([(11 + i * .9, 9), (11 + i * .9, 5.6)], .5, k) for i, k in enumerate(((220, 60, 44), (240, 190, 60), (60, 130, 170)))]; c.pocket(12, 8.2, 4.6, 4.4, (124, 80, 48), False); return c


@costume
def sailor():      # striped jersey, blue wide collar, red neckerchief, rope belt
    c = Cloth((240, 238, 228)); c.hstripes((40, 62, 118), 3.0, 1.35, 4); c.poly([(-47.5, -1), (47.5, -1), (47.5, 8), (30, 8.5), (9, 4.5), (0, 9.5), (-9, 4.5), (-30, 8.5), (-47.5, 8)], (40, 62, 128), .42); c.line([(-47.5, 6.7), (-30, 7.1), (-9, 3.2), (0, 8.1), (9, 3.2), (30, 7.1), (47.5, 6.7)], .3, WH); c.bow(0, 9.6, (206, 44, 40), 1.0); c.belt(23, (190, 150, 92), 2.2, None); [c.line([(x, 22), (x + 1.1, 24)], .22) for x in np.arange(-47, 47, 1.5)]; c.poly([(-3.0, 22.4), (-1.6, 22.4), (-2.2, 28.5), (-3.8, 28.2)], (190, 150, 92), .32); c.poly([(-47.5, 24.2), (47.5, 24.2), (47.5, 34), (-47.5, 34)], (52, 72, 124), .42); return c


@costume
def oldsuit():      # worried friend: bottle-green frock coat, velvet collar, grey waistcoat
    c = Cloth((54, 92, 76)); c.hatch(step=.8, w=.11, two=True); c.poly([(-4.6, -1), (4.6, -1), (5.8, 32), (-5.8, 32)], (150, 150, 150), .42); c.dots((110, 110, 116), 1.3, .16) if 0 else None; c.buttons(0, 10, 24, 5); c.lapels((32, 54, 48), WH, 9, 6.6, lambda s: s.cravat((150, 40, 60), 1.4)); [c.pocket(q * 11, 18.5, 5.8, 5.4) for q in (-1, 1)]; c.pocket(10, 9, 4, 3, None, False); c.poly([(9, 9.2), (10.2, 6.4), (11.4, 9.2)], WH, .3); return c.folds()


@costume
def shawl():      # friend or townswoman: flowered dress, fringed shawl, brooch, apron
    c = Cloth((150, 58, 74)); c.hatch(step=.8, w=.10); c.poly([(-9, 14), (9, 14), (10.5, 34), (-10.5, 34)], (238, 230, 212), .42); c.hem((222, 208, 180), 1, 29.6) if 0 else None; c.pocket(5, 20, 4.4, 4.4, (226, 214, 190), False); c.belt(14.4, (238, 230, 212), 1.8, None); q = [(-47.5, -1), (47.5, -1), (47.5, 15), (24, 11), (0, 6.4), (-24, 11), (-47.5, 15)]; [c.line([(x, 6.4 + abs(x) * .19), (x + .1, 9.0 + abs(x) * .19)], .3, (236, 196, 110)) for x in np.arange(-47, 47, 1.0)]; c.poly(q, (78, 104, 128), .42); [c.line([(x, 1), (x + 4, 5 + abs(x) * .1)], .18, (120, 150, 170)) for x in np.arange(-46, 46, 2.2)]; c.oval(0, 5.4, 1.3, 1.5, (214, 60, 60), .35); return c


@costume
def beggar():      # hungry townsman: sack-brown vest over patched shirt, rope belt far too loose
    c = Cloth((198, 186, 160)); c.vstripes((150, 160, 170), 2.4, .35); c.poly([(-47.5, -1), (-5, -1), (-3.4, 24), (-47.5, 24)], (112, 82, 58), .42); c.poly([(47.5, -1), (5, -1), (3.4, 24), (47.5, 24)], (112, 82, 58), .42); c.buttons(-4.6, 8, 20, 3, (70, 48, 36)); c.patch(10, 9, (170, 90, 60)); c.patch(-14, 16, (86, 110, 90), 5, 4.4, -10); c.belt(25.5, (176, 140, 84), 1.6, None); c.bow(1, 25.6, (176, 140, 84), .8); c.collar((178, 60, 54), 2.6); c.poly([(-2, 1), (2, 1), (1.4, 6.5), (-.6, 5.8)], (178, 60, 54), .35); return c.folds()


@costume
def farmer():      # plaid shirt, denim bib with brass clips, straw in the pocket
    c = Cloth((206, 66, 48)); c.plaid((240, 214, 180), (70, 24, 26), 5.2); B = (74, 104, 142); c.poly([(-47.5, 17), (-9, 17), (-7.6, 7), (7.6, 7), (9, 17), (47.5, 17), (47.5, 34), (-47.5, 34)], B, .42); [c.line([(q * 6.2, 8), (q * 8.4, -1)], 2.7) and c.line([(q * 6.2, 8), (q * 8.4, -1)], 1.9, B) and c.oval(q * 6.2, 8.8, .95, .95, BR, .32) for q in (-1, 1)]; [c.line([(q * 38, 17), (q * 41, -1)], 2.7) and c.line([(q * 38, 17), (q * 41, -1)], 1.9, B) for q in (-1, 1)]; c.pocket(0, 10, 7.2, 5.4, (66, 94, 130), False); [c.line([(1.5 + i * .5, 10), (2.0 + i * 1.1, 6.6 - i * .5)], .28, (232, 196, 90)) for i in range(3)]; c.line([(-47, 18.0), (-9.5, 18.0)], .14, (222, 176, 90)); c.line([(47, 18.0), (9.5, 18.0)], .14, (222, 176, 90)); [c.pocket(q * 13, 20.5, 6.4, 6, (66, 94, 130), False) for q in (-1, 1)]; c.patch(-7, 25, (232, 190, 90), 4, 3.6, 12); return c


@costume
def farmwife():      # yellow dress in small checks, blue bodice laced in front, white apron with a chicken stain
    c = Cloth((236, 192, 88)); c.hatch(step=.8, w=.10); c.poly([(-47.5, 5), (-7, 5), (0, 8), (7, 5), (47.5, 5), (47.5, 17), (-47.5, 17)], (58, 88, 128), .42); [c.line([(-2.2, 8.4 + 2 * i), (2.2, 10 + 2 * i)], .32, WH) and c.line([(2.2, 8.4 + 2 * i), (-2.2, 10 + 2 * i)], .32, WH) for i in range(4)]; c.poly([(-11, 17), (11, 17), (12.5, 34), (-12.5, 34)], WH, .42); c.belt(17, WH, 1.8, None); c.oval(4.6, 23, 1.6, 1.1, (214, 160, 110), .2); c.collar(WH, 2.0); c.oval(0, 2.2, .9, .9, (206, 50, 50), .3); return c


@costume
def porter():      # railway man: dark red uniform, two rows of brass, white strap, badge number
    c = Cloth((150, 38, 42)); c.hatch(step=.9, w=.10); c.placket(); c.buttons(-4, 5, 20, 5); c.buttons(4, 5, 20, 5); c.belt(23, (52, 36, 32), 2.4); c.collar((40, 44, 66), 2.4); c.boards((40, 44, 66), GD); c.oval(-10.5, 9, 2.1, 1.6, GD, .35); [c.line([(-11.3 + i * .8, 8.3), (-11.3 + i * .8, 9.7)], .3) for i in range(3)]; [c.pocket(q * 11.5, 15, 5, 5) for q in (-1, 1)]; return c


@costume
def robeA():      # man of the African town: indigo robe with a gold embroidered neck and hem
    c = Cloth((52, 84, 156)); c.vstripes((74, 112, 184), 3.2, .8); c.poly([(-6, -1), (6, -1), (5, 13), (0, 16), (-5, 13)], (240, 226, 190), .42); [c.line([(-4.6 + .1 * i, 1 + i * 2), (0, 3.6 + i * 2), (4.6 - .1 * i, 1 + i * 2)], .42, GD if i % 2 else (190, 70, 44)) for i in range(6)]; c.hem((190, 70, 44), 1.6, 27.4); [c.poly([(x, 27.9), (x + 1.3, 29.6), (x, 31), (x - 1.3, 29.6)], GD, .2) for x in np.arange(-46, 47, 3.14)]; return c


@costume
def robeB():      # woman of the town: orange print wrap, green sash, bead rows
    c = Cloth((232, 126, 46)); [c.oval(x + (j % 2) * 3.1, 4 + j * 5.4, 1.9, 1.9, (250, 214, 110), .3) and c.oval(x + (j % 2) * 3.1, 4 + j * 5.4, .9, .9, (150, 40, 50), 0) for j in range(6) for x in np.arange(-47, 47, 6.28)]; c.belt(17, (44, 128, 92), 3.4, None); c.poly([(5, 15.6), (8, 15.6), (9.4, 25), (6.2, 25.4)], (44, 128, 92), .38); [c.line([(-8, .6 + i * 1.3), (0, 2.6 + i * 1.6), (8, .6 + i * 1.3)], .7, k) for i, k in enumerate(((250, 240, 220), (206, 46, 50), (60, 150, 170)))]; return c


@costume
def writer():      # the writer: plum velvet house jacket with quilted collar, cord loops, ink stains
    c = Cloth((112, 48, 92)); c.hatch(step=.7, w=.12); c.lapels((60, 32, 70), WH, 12, 7.6, lambda s: s.cravat((232, 178, 70), 1.4)); c.placket(0, 12, 33); [c.line([(-3.4, y), (0, y - .7), (3.4, y)], .62, GD) and c.oval(0, y - .4, .8, .8, GD, .32) for y in (15.5, 21)]; c.belt(25.5, (60, 32, 70), 2.2, None); c.bow(4, 25.8, (60, 32, 70), .9); c.pocket(-11, 17, 6, 5.6, (98, 40, 80), False); c.poly([(-13, 17.2), (-12, 14.4), (-10.6, 16.4), (-9.4, 14.2), (-9, 17.2)], WH, .3); c.oval(10, 12, .9, .6, (30, 34, 70), 0); c.oval(11.4, 13.4, .4, .5, (30, 34, 70), 0); return c


@costume
def hawaii():      # today: holiday shirt, camera strap
    c = Cloth((38, 148, 150)); c.flowers((250, 236, 214), (250, 150, 60), 5.6, .85); [c.poly([(x, y), (x + 1.5, y - 1.9), (x + 2.2, y + .3)], (24, 100, 90), 0) for x, y in [(c.R.uniform(-46, 46), c.R.uniform(3, 30)) for _ in range(44)]]; c.placket(0, 5); c.buttons(0, 9, 27, 4, WH, .55); c.lapels((38, 148, 150), (236, 200, 180), 6, 5.4); c.strap(-1, (44, 40, 48), 1.3); return c


@costume
def cardigan():      # today: mustard cable cardigan over a white tee with a sun print
    c = Cloth((222, 164, 58)); [c.line([(x + .8 * math.sin(y * 1.2 + p), y) for y in np.arange(0, 33, .5)], .26, (176, 118, 34)) for x in np.arange(-46, 47, 3.14) for p in (0, 3.14)]; c.poly([(-6, -1), (6, -1), (4.6, 33), (-4.6, 33)], WH, .42); c.oval(0, 11, 2.3, 2.3, (240, 150, 40), .35); [c.line([(3.0 * math.cos(t), 11 + 3.0 * math.sin(t)), (3.9 * math.cos(t), 11 + 3.9 * math.sin(t))], .4, (240, 150, 40)) for t in [.785 * i for i in range(8)]]; [c.line([(q * 5.6, 0), (q * 4.8, 32)], .9, (196, 136, 40)) for q in (-1, 1)]; c.buttons(6.6, 12, 27, 4, (120, 70, 40), .6); [c.pocket(q * 12, 20, 6, 6, None, False) for q in (-1, 1)]; return c


@costume
def hoodie():      # today: red hoodie, drawstrings, kangaroo pocket, badge of a balloon
    c = Cloth((202, 60, 58)); c.hatch(step=1.1, w=.09); c.collar((176, 44, 46), 3.4, 3.0); [c.line([(q * 1.7, 3), (q * 2.0, 10)], .5, WH) for q in (-1, 1)]; c.poly([(-7, 19), (7, 19), (10, 25), (10, 30), (-10, 30), (-10, 25)], (184, 50, 50), .4); c.hem((160, 40, 42), 2, 30); c.oval(-7.6, 11, 1.9, 2.1, (250, 214, 90), .35); c.poly([(-8.4, 13.8), (-6.8, 13.8), (-7.0, 15), (-8.2, 15)], (150, 90, 40), .28); return c


@costume
def sundress():      # today: white dress with blue stripes, red belt
    c = Cloth((246, 242, 232)); c.hstripes((62, 116, 176), 2.4, .8); c.belt(18, (214, 60, 56), 2.0, GD); c.collar((62, 116, 176), 1.8); c.hem((62, 116, 176), 1.4, 29.4); c.pocket(9, 21, 5, 5, WH, False); return c


# ---- film B -------------------------------------------------------------------------------------------------------------------------------------
@costume
def beeth():      # Beethoven's oldest coat: green gone brown, patches, torn hem, one odd button, crooked white neckcloth, music paper in the pocket
    c = Cloth((104, 88, 62)); c.hatch(step=.8, w=.14, two=True); c.placket(1.0, 9); c.buttons(-2.6, 11, 25, 4, (150, 120, 70)); c.buttons(2.9, 11, 20, 3, (150, 120, 70)); c.buttons(2.9, 25, 25, 1, (200, 60, 50), .8); c.lapels((76, 62, 46), WH, 9.5, 7, lambda s: s.cravat((236, 230, 214), 1.4)); c.patch(-11.5, 13, (150, 74, 50), 5, 4.6, 10); c.patch(13, 22, (72, 98, 104), 5.4, 5, -12); c.patch(-34, 15, (170, 130, 60), 6, 5, 6); c.poly([(9.4, 13.2), (10, 8.6), (14, 9.2), (13.8, 13.4)], (244, 238, 220), .32); [c.line([(9.9, y), (13.8, y + .3)], .12) for y in (9.8, 10.6, 11.4)]; c.pocket(11.6, 12.8, 6, 5); c.poly([(-47.5, 31)] + [(x, 29.6 + 1.2 * (i % 2)) for i, x in enumerate(np.arange(-47, 48, 1.6))] + [(47.5, 34), (-47.5, 34)], (58, 46, 36), .3); return c


@costume
def beethfine():      # years later at the concert: green tailcoat, white waistcoat, gold buttons
    c = Cloth((36, 92, 76)); c.hatch(step=.8, w=.10); c.poly([(-5, -1), (5, -1), (5.6, 25), (-5.6, 25)], WH, .42); c.dots((214, 206, 180), 1.5, .16) if 0 else None; c.buttons(0, 10, 22, 4); c.lapels((26, 68, 58), WH, 9.5, 7, lambda s: s.cravat((246, 244, 238), 1.4)); c.buttons(-9, 13, 22, 3, GD); c.buttons(9, 13, 22, 3, GD); c.poly([(-5.6, 25), (5.6, 25), (8, 34), (-8, 34)], (206, 190, 160), .4); return c


@costume
def guard():      # town guard: police blue, white cross straps, big buttons, star badge, keys at the belt
    c = Cloth((46, 74, 140)); c.hatch(step=.9, w=.11); c.placket(); c.buttons(0, 5, 17, 4, GD, .85); c.belt(21, WH, 2.6, GD); c.strap(-1, WH, 2.2); c.boards((196, 40, 44), GD); c.collar((196, 40, 44), 2.4); c.poly([(-9.5 + (2.3 if i % 2 == 0 else 1.1) * math.sin(.628 * i), 9 - (2.3 if i % 2 == 0 else 1.1) * math.cos(.628 * i)) for i in range(10)], GD, .32); c.line([(7, 22), (7, 24)], .4, GD); c.oval(7, 25.4, 1.5, 1.5, (46, 74, 140), .7); c.hem((196, 40, 44), 1.4, 29.6); return c


@costume
def police2():      # the second policeman, Vienna: bottle green, red piping, fat moustache man
    c = Cloth((40, 86, 72)); c.hatch(step=.9, w=.11); c.line([(-2.6, 2), (-3, 21)], .5, (214, 60, 50)); c.line([(2.6, 2), (3, 21)], .5, (214, 60, 50)); c.buttons(-4.4, 5, 18, 5, GD); c.buttons(4.4, 5, 18, 5, GD); c.belt(21.5, (52, 36, 32), 2.6, GD); c.collar((214, 60, 50), 2.4); c.boards(GD, GD); [c.pocket(q * 11.5, 11, 5, 4.6) for q in (-1, 1)]; return c


@costume
def dadB():      # father at dinner: mustard waistcoat over a striped shirt, napkin in the collar
    c = Cloth((236, 230, 216)); c.vstripes((120, 150, 180), 2.0, .4); [c.poly([(q * 47.5, -1), (q * 6.4, -1), (q * 1.2, 11), (q * .2, 13), (q * .2, 28), (q * 47.5, 29)], (196, 138, 44), .42) for q in (-1, 1)]; [c.line([(q * x, 2), (q * x, 28)], .16, (150, 98, 30)) for q in (-1, 1) for x in np.arange(9, 47, 2.0)]; c.buttons(0, 15, 26, 4, (96, 52, 26)); c.poly([(-5.6, -1), (5.6, -1), (6.6, 8.6), (0, 11.6), (-6.6, 8.6)], WH, .42); c.oval(2, 6, 1.0, .7, (206, 96, 50), .15); c.poly([(-47.5, 28), (47.5, 28), (47.5, 34), (-47.5, 34)], (82, 66, 60), .4); return c


@costume
def mumB():      # mother at dinner: teal dress, lace collar, coral necklace
    c = Cloth((40, 112, 116)); c.hatch(step=.8, w=.10); [c.line([(x, 17), (x * 1.12, 34)], .28, (28, 84, 92)) for x in np.arange(-44, 45, 5.5)]; c.poly([(-6.5, 17), (6.5, 17), (8.5, 34), (-8.5, 34)], (232, 224, 204), .42); c.pocket(3, 22, 4, 4, (220, 210, 188), False); c.placket(0, 6); c.buttons(0, 8, 15, 3, (232, 90, 70), .6); c.belt(17.5, (28, 84, 92), 2.0, None); c.collar(WH, 4.4, 0); [c.oval(x, 4.6, 1.1, 1.1, WH, .28) for x in np.arange(-47, 48, 2.2)]; [c.oval(q * .95, 1.2 + (4 - abs(q)) * .5, .55, .55, (232, 90, 70), .2) for q in range(-4, 5)]; return c


@costume
def kidB():      # child: red pinafore over a spotted blouse
    c = Cloth((244, 236, 214)); c.hatch(step=.8, w=.10); c.collar((206, 58, 56), 2.2, .5); c.poly([(-47.5, 14), (-6, 14), (-5.4, 6), (5.4, 6), (6, 14), (47.5, 14), (47.5, 34), (-47.5, 34)], (206, 58, 56), .42); [c.line([(q * 4.6, 7), (q * 7, -1)], 2.3) and c.line([(q * 4.6, 7), (q * 7, -1)], 1.6, (206, 58, 56)) and c.oval(q * 4.6, 7.4, .7, .7, WH, .28) for q in (-1, 1)]; c.pocket(0, 9, 5, 4, (186, 46, 46), False); c.oval(0, 11, .9, .9, (250, 210, 80), .25); return c


@costume
def grandB():      # grandfather: plaid house jacket and a big napkin
    c = Cloth((120, 60, 66)); c.plaid((70, 40, 60), (226, 180, 110), 3.8); c.lapels((74, 42, 60), WH, 11, 7, lambda s: s.bow(0, 2.6, (70, 110, 90), .9)); c.placket(0, 11); c.buttons(1.2, 15, 25, 3, (232, 180, 64)); [c.pocket(q * 11, 18, 6, 5.6, (110, 54, 60)) for q in (-1, 1)]; return c


@costume
def musicman():      # head of music pulled out of bed: long striped nightshirt under a coat thrown over, medal of the town
    c = Cloth((236, 232, 220)); c.vstripes((110, 140, 190), 2.6, .7); [c.poly([(q * 47.5, -1), (q * 5.5, -1), (q * 8.4, 34), (q * 47.5, 34)], (122, 54, 60), .42) for q in (-1, 1)]; [c.poly([(q * 5.4, -1), (q * 10, -1), (q * 11.4, 12), (q * 7.0, 17)], (84, 36, 48), .4) for q in (-1, 1)]; c.placket(0, 1, 12); c.buttons(0, 4, 11, 3, WH, .55); c.line([(-6, 1), (0, 14), (6, 1)], .6, (40, 90, 150)); c.oval(0, 15.4, 1.7, 1.7, GD, .35); return c


@costume
def mayorB():      # mayor: crimson robe, ermine, heavy gold chain
    c = Cloth((158, 32, 44)); c.hatch(step=.9, w=.11); c.poly([(-47.5, -1), (47.5, -1), (47.5, 6), (12, 7), (4.6, 5), (4.8, 33), (-4.8, 33), (-4.6, 5), (-12, 7), (-47.5, 6)], (244, 240, 230), .42); [c.poly([(x, y), (x + .35, y + 1.5), (x - .35, y + 1.5)], INK, 0) for x, y in [(-3 + 3 * (i % 3), 9 + i * 2.6) for i in range(9)] + [(x, 3) for x in np.arange(-46, 47, 3.2) if abs(x) > 9]]; [c.oval(11 * math.sin(t), 2 + 10.5 * math.cos(t), .95, .95, GD, .28) for t in np.linspace(-1.25, 1.25, 13)]; c.oval(0, 14.6, 2.3, 2.3, GD, .4); c.oval(0, 14.6, 1.1, 1.1, (60, 110, 170), .25); return c


@costume
def coachman():      # caped driving coat, whip loops
    c = Cloth((70, 82, 60)); c.hatch(step=.9, w=.11); [c.poly([(-47.5, -1), (47.5, -1), (47.5, y), (24, y + 1.2), (0, y - .4), (-24, y + 1.2), (-47.5, y)], (84 - 6 * i, 98 - 6 * i, 72 - 5 * i), .42) for i, y in enumerate((14, 10, 6))]; c.placket(0, 13); c.buttons(-2.4, 16, 27, 4, GD); c.buttons(2.4, 16, 27, 4, GD); c.collar((150, 50, 44), 2.4); return c


@costume
def singer():      # the singer: rose silk gown, pearls, bows
    c = Cloth((222, 104, 128)); c.vstripes((240, 160, 176), 3.0, .9); c.poly([(-9, -1), (9, -1), (6.6, 5), (0, 7), (-6.6, 5)], (246, 226, 214), .4); [c.oval(x, 5.6 + (1 - abs(x) / 9) * 1.5 - .6, .55, .55, WH, .2) for x in np.arange(-8, 8.1, 1.1)]; [c.bow(0, y, (150, 40, 80), k) for y, k in ((11, 1.0), (15.4, .8), (19.2, .65))]; c.belt(22, (150, 40, 80), 1.7, None); [c.poly([(x, 25), (x + 3.14, 25), (x + 1.57, 29.4)], (246, 190, 200), .3) for x in np.arange(-47, 47, 3.14)]; return c


@costume
def emperorB():      # emperor: white uniform, red sash, orders
    c = Cloth((240, 238, 230)); c.hatch((222, 218, 206), .9, .12); c.placket(); c.buttons(-2.2, 5, 18, 5, GD); c.buttons(2.2, 5, 18, 5, GD); c.strap(1, (206, 40, 44), 4.2); c.belt(21.5, GD, 2.4, (206, 40, 44)); [c.medal(-9 + 2.8 * i, 9) for i in range(2)]; c.boards(GD, GD); c.collar((206, 40, 44), 2.4); [c.line([(q * 1.6, 1.4), (q * 4.4, 1.4)], .5, GD) for q in (-1, 1)]; return c


@costume
def tailsB():      # musician: black tailcoat with sheen, ivory waistcoat, white bow
    c = Cloth((52, 50, 66)); c.hatch((74, 72, 94), .8, .12); c.poly([(-5, -1), (5, -1), (6, 23), (0, 25.5), (-6, 23)], WH, .42); c.buttons(0, 12, 21, 4, (200, 170, 110), .55); c.lapels((34, 32, 46), WH, 11, 7.2, lambda s: s.bow(0, 2.4, (250, 248, 242), 1.0)); c.poly([(9.4, 10), (10.4, 7.2), (11.6, 10)], (206, 50, 60), .3); return c


@costume
def ladyB():      # concert guest: violet dress, lace, green ribbon
    c = Cloth((112, 80, 150)); c.hatch(step=.8, w=.10); [c.line([(x, 17), (x * 1.12, 34)], .28, (80, 54, 112)) for x in np.arange(-44, 45, 5)]; [c.line([(q * 2.4, 6), (q * 1.6, 15)], .3, (80, 54, 112)) for q in (-1, 1)]; c.buttons(0, 7.5, 13.5, 3, (250, 226, 150), .6); c.poly([(-8, -1), (8, -1), (5, 5), (-5, 5)], (246, 226, 214), .38); [c.oval(x, 5, .9, .9, WH, .25) for x in np.arange(-47, 48, 1.8)]; c.belt(16, (60, 140, 96), 2.2, None); c.bow(0, 16, (60, 140, 96), .9); return c


@costume
def gentB():      # concert guest: russet coat, checked waistcoat
    c = Cloth((170, 84, 46)); c.hatch(step=.8, w=.11); c.poly([(-5, -1), (5, -1), (5.8, 33), (-5.8, 33)], (232, 214, 150), .42); [c.line([(-5, y), (5.2, y)], .16, (150, 110, 60)) for y in np.arange(9, 32, 1.7)]; [c.line([(x, 8), (x * 1.1, 32)], .16, (150, 110, 60)) for x in np.arange(-4, 5, 1.7)]; c.buttons(0, 11, 26, 5, (120, 60, 40)); c.lapels((130, 58, 34), WH, 9, 7, lambda s: s.cravat((50, 90, 130), 1.4)); [c.pocket(q * 11, 18.5, 5.6, 5) for q in (-1, 1)]; return c


def _night(rgb, a, kind):
    c = Cloth(rgb)
    if kind == 's': c.vstripes(a, 2.8, .9)
    if kind == 'd': c.dots(a, 2.2, .42)
    if kind == 'p': c.plaid(a, WH, 4.2)
    if kind == 'q': c.quilt(4.2)
    c.placket(0, 1, 14); c.buttons(0, 5, 12, 3, WH, .6); c.collar(c.sh(rgb, 1.12) if kind != 's' else a, 2.6, .5); c.pocket(8.4, 9, 5, 5, c.sh(rgb, .92), False); return c.folds()
for _n, _a in dict(night0=((150, 190, 220), (244, 244, 240), 's'), night1=((238, 206, 120), (200, 100, 60), 's'), night2=((206, 110, 110), (150, 60, 80), 'p'), night3=((150, 176, 130), None, 'q'), night4=((226, 220, 236), (140, 120, 190), 'p')).items(): C[_n] = (lambda a: lambda: _night(*a))(_a)


def run1(n): views(n, C[n]())


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    N = sys.argv[1:] or list(C)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run1, N))
