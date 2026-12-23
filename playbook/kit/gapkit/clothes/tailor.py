"""tailor.py - draws outfits the way Rick does: a calm colour, soft light down one side, and real sewing: pockets, buttons, belts, pouches,
collars, seams, straps. No dots all over. (Q, Dec 23)

    from tailor import Outfit
    o = Outfit((92, 104, 122))                       # main colour, 0-255
    o.collar('stand', (150, 30, 30)); o.seam(0); o.buttons(0, .16, .60, 5, (214, 170, 70)); o.pocket(-38, .26); o.pocket(38, .26)
    o.belt(.66, (52, 40, 40), buckle=(190, 190, 200), pouches=(-55, -30, 34, 60))
    o.save(BLANK_DIR, 'crowd1', OUT_DIR, 'siege')    # takes the body shape of crowd1's cards, writes siege_btop_y+000.png and the other 5 views
Everything sits on the body at an ANGLE (0 = front, + = the person's side that is on the right in the front view, 180 = back) and a HEIGHT
(0 = shoulders, 1 = bottom), so all six views agree. Needs numpy, cv2, PIL."""
import glob, math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter

INK, S = (44, 30, 38), 3
VIEWS = ('+000', '+045', '-045', '+075', '-075', '+180')
dark = lambda c, k=.62: tuple(int(x * k) for x in c)
lite = lambda c, k=.35: tuple(int(x + (255 - x) * k) for x in c)


class Outfit:
    def __init__(s, colour, light=-1): s.col, s.L, s.sk, s.items = colour, [], None, []; s.side = light

    # ---- basic marks, in (angle, height)
    def area(s, q, col, ink=.5, z=0): s.L.append(('area', q, col, ink)); return s
    def line(s, q, col=INK, w=.5, dash=0): s.L.append(('line', q, col, w, dash)); return s
    def spot(s, a, h, r, col, ink=.45, kind=''): s.L.append(('spot', a, h, r, col, ink, kind)); return s
    def _n(s, x): s.items.append(x); return s
    def box(s, a, h, w, t, col, ink=.5, skew=0): return s.area([(a - w / 2, h), (a + w / 2, h + skew), (a + w / 2, h + t + skew), (a - w / 2, h + t)], col, ink)

    # ---- sewing
    def seam(s, a=0, h0=.03, h1=.97, stitch=False): s.line([(a, h0), (a, h1)], dark(s.col, .55), .42); s.line([(a + 3.2, h0), (a + 3.2, h1)], lite(s.col, .30), .25, 7 if stitch else 0); return s._n('seam')
    def buttons(s, a, h0, h1, n, col, r=1.0, holes=False):
        for i in range(n): s.spot(a, h0 + (h1 - h0) * i / max(1, n - 1), r, col, .42, 'holes' if holes else 'shine')
        return s._n('buttons')
    def pocket(s, a, h, w=26, t=.17, col=None, button=(214, 206, 190), pens=0):
        c = col or s.col
        for i in range(pens): s.box(a - w * .28 + i * w * .22, h - .055, w * .13, .06, ((200, 60, 50), (60, 90, 170), (230, 220, 200))[i % 3], .35)
        s.area([(a - w / 2, h), (a + w / 2, h), (a + w / 2, h + t * .82), (a + w * .30, h + t), (a - w * .30, h + t), (a - w / 2, h + t * .82)], lite(c, .06), .42); s.area([(a - w * .56, h - .008), (a + w * .56, h - .008), (a + w * .56, h + t * .26), (a, h + t * .42), (a - w * .56, h + t * .26)], c, .42)
        if button: s.spot(a, h + t * .29, .55, button, .35)
        return s._n('pocket')
    def slit(s, a, h, w=22, tilt=.025): s.line([(a - w / 2, h + tilt), (a + w / 2, h - tilt)], INK, .55); s.line([(a - w / 2, h + tilt + .012), (a + w / 2, h - tilt + .012)], lite(s.col, .25), .3); return s._n('slit pocket')
    def belt(s, h, col, t=.075, buckle=(206, 170, 76), pouches=(), pouch=None, loops=()):
        s.area([(a, h) for a in range(-180, 181, 6)] + [(a, h + t) for a in range(180, -181, -6)], col, .5); s.line([(a, h + t * .22) for a in range(-180, 181, 6)], lite(col, .30), .25)
        for a in loops: s.box(a, h - .012, 6, t + .024, s.col, .4)
        for a in pouches: c = pouch or lite(col, .12); s.box(a, h - .006, 19, .125, c, .45); s.area([(a - 10.5, h - .010), (a + 10.5, h - .010), (a + 9, h + .045), (a, h + .062), (a - 9, h + .045)], lite(c, .10), .42); s.spot(a, h + .044, .42, (206, 190, 150), .3)
        if buckle: s.box(0, h - .012, 17, t + .024, buckle, .5); s.box(0, h + .014, 8, t - .028, dark(buckle, .5), .35)
        s._n('belt'); return s._n('pouches') if pouches else s
    def strap(s, a0=-48, a1=52, col=(120, 74, 38), h0=.0, h1=.70, w=.085, back=True, buckle=None):
        for f, sg in ((0, 1),) + (((180, -1),) if back else ()):
            n = 14; T = [(f + sg * (a0 + (a1 - a0) * i / n), h0 + (h1 - h0) * i / n) for i in range(n + 1)]; s.area(T + [(a, h + w) for a, h in T[::-1]], col, .5); s.line([(a, h + w * .25) for a, h in T], lite(col, .30), .25)
        if buckle: s.box(a0 + (a1 - a0) * .42, h0 + (h1 - h0) * .42, 12, .075, buckle, .45, .03)
        return s._n('strap')
    def collar(s, kind='shirt', col=(238, 234, 222), tie=None, h=.17):
        if kind == 'stand': s.area([(a, -.03) for a in range(-180, 181, 6)] + [(a, .055 + .02 * math.cos(math.radians(a))) for a in range(180, -181, -6)], col, .5); s.line([(a, .036 + .02 * math.cos(math.radians(a))) for a in range(-180, 181, 6)], lite(col, .45), .28)
        elif kind == 'shirt': [s.area([(0, .02), (q * 36, -.03), (q * 47, .05), (q * 24, h)], col, .5) for q in (-1, 1)]
        elif kind == 'lapel':
            s.area([(-22, -.03), (22, -.03), (0, .36)], (240, 236, 226), .4)
            for q in (-1, 1): s.area([(q * 20, -.03), (q * 44, -.03), (q * 50, .12), (q * 38, .15), (q * 44, .20), (0, .42)], lite(s.col, .10) if col is None else col, .5)
        elif kind == 'scarf': s.area([(a, -.03) for a in range(-180, 181, 6)] + [(a, .075 + .03 * math.cos(math.radians(a))) for a in range(180, -181, -6)], col, .5); s.area([(-9, .08), (7, .08), (13, .30), (2, .27), (-6, .31)], col, .5); s.line([(-2, .10), (1, .26)], dark(col, .7), .35)
        if tie: s.area([(-6, .03), (6, .03), (4, .09), (-4, .09)], tie, .42); s.area([(-4, .09), (4, .09), (8, .40), (0, .47), (-8, .40)], tie, .42); s.line([(-5, .22), (5, .17)], lite(tie, .5), .35); s.line([(-6, .31), (6, .26)], lite(tie, .5), .35)
        return s._n('collar')
    def apron(s, col=(236, 230, 214), h=.30, half=62): s.area([(-half * .62, h), (half * .62, h), (half, h + .16), (half, .99), (-half, .99), (-half, h + .16)], col, .5); s.line([(-half * .92, h + .20), (-half * .92, .95)], dark(col, .82), .3, 6); s.line([(half * .92, h + .20), (half * .92, .95)], dark(col, .82), .3, 6); s.line([(a, h + .16) for a in range(half, 181, 6)], dark(col, .85), 1.0); s.line([(-a, h + .16) for a in range(half, 181, 6)], dark(col, .85), 1.0); [s.line([(q * half * .55, h), (q * half * .42, -.02)], dark(col, .85), 1.0) for q in (-1, 1)]; s.pocket(0, h + .30, 40, .16, col, None); return s._n('apron')
    def lower(s, h, col, ink=.5): s.area([(a, h) for a in range(-180, 181, 6)] + [(a, 1.05) for a in range(180, -181, -6)], col, ink); return s._n('trousers')
    def edging(s, h, col, t=.030):
        """stripe round the body; with a skirt use skirt(hem=colour) instead"""
        s.area([(a, h) for a in range(-180, 181, 6)] + [(a, h + t) for a in range(180, -181, -6)], col, .4); return s._n('edging')
    def braid(s, h0, h1, n, col, half=34):
        for i in range(n): h = h0 + (h1 - h0) * i / max(1, n - 1); s.line([(-half, h), (half, h)], INK, 1.25); s.line([(-half, h), (half, h)], col, .75); [s.spot(q * half, h, .8, col, .4) for q in (-1, 1)]
        return s._n('braid')
    def medal(s, a, h, ribbon=(170, 40, 40), col=(222, 178, 70)): s.box(a, h, 9, .055, ribbon, .4); s.spot(a, h + .085, 1.05, col, .42, 'shine'); return s._n('medal')
    def quilt(s, step=30, col=None):
        for k in range(-6, 13): a = k * step - 180; [s.line([(a + q * 90 * t / 8, t / 8) for t in range(9)], col or dark(s.col, .72), .35) for q in (-1, 1)]
        return s._n('quilt')
    def folds(s, at=(-62, 58, 24), h=(.62, .9)):
        for i, a in enumerate(at): s.line([(a + 7 * math.sin(3.14 * k / 10), h[0] + .05 * i + (h[1] - h[0] - .08 * i) * k / 10) for k in range(11)], dark(s.col, .66), .42)
        return s
    def patch(s, a, h, col, w=20, t=.12): s.box(a, h, w, t, col, .4, .012); s.line([(a - w * .62, h + .01), (a + w * .62, h + .02)], INK, .3, 5); s.line([(a - w * .62, h + t), (a + w * .62, h + t + .012)], INK, .3, 5); return s._n('patch')
    def skirt(s, length=.26, flare=1.16, pleats=7, col=None, hem=None): s.sk = (length, flare, pleats, col or s.col, hem); return s._n('skirt')

    # ---- drawing
    def draw(s, shape, yaw):
        """shape = BGRA card whose outline is used; returns RGBA picture of the same size"""
        H, W = shape.shape[:2]; al = shape[..., 3]; big = cv2.GaussianBlur(cv2.resize(al, (W * S, H * S), interpolation=cv2.INTER_CUBIC), (0, 0), W * S / 420) > 127; n, lab, st, _ = cv2.connectedComponentsWithStats(big.astype(np.uint8)); big = lab == 1 + np.argmax(st[1:, 4]); ys = np.where(big.any(1))[0]; y0, y1 = ys[0], ys[-1]; bh = y1 - y0; u = bh / 45.; rows = [np.where(big[y])[0] for y in range(y0, y1 + 1)]; mid = np.array([(r[0] + r[-1]) / 2 for r in rows]); hw = np.array([(r[-1] - r[0]) / 2 for r in rows]); hw = np.convolve(np.pad(hw, 9, 'edge'), np.ones(19) / 19, 'valid')
        def P(a, h): i = int(np.clip(h * bh, 0, bh)); d = math.radians(a - yaw); return (mid[i] + (hw[i]) * math.sin(d), y0 + h * bh - math.cos(d) * bh * .012), math.cos(d)
        def dense(q, close):
            q = list(q) + ([q[0]] if close else []); out = []
            for (a, h), (b, k) in zip(q, q[1:]): m = max(1, int(max(abs(b - a) / 4, abs(k - h) / .03))); out += [(a + (b - a) * i / m, h + (k - h) * i / m) for i in range(m)]
            return out + ([] if close else [q[-1]])
        im = Image.new('RGB', (W * S, H * S), s.col); sk = None
        if s.sk:
            ln, fl, pl, sc, hem = s.sk; i = int(bh * .72); q = lambda t: hw[i] * (1 + (fl - 1) * t); top, bot = y0 + i, y1 + ln * bh; sk = Image.new('L', im.size, 0); poly = [(mid[i] - q(0), top), (mid[i] + q(0), top), (mid[i] + q(1), bot)] + [(mid[i] + q(1) * (1 - 2 * k / 24), bot + u * (.9 if k % 2 else 0)) for k in range(25)] + [(mid[i] - q(1), bot)]; ImageDraw.Draw(sk).polygon(poly, fill=255)
        d = ImageDraw.Draw(im); wd = lambda w: max(1, int(w * u))
        if s.sk:
            d.polygon(poly, fill=sc)
            for k in range(pl): a = -80 + 160 * (k + .5) / pl; x = math.sin(math.radians(a)); d.line([(mid[i] + q(0) * x, top + bh * .10), (mid[i] + q(1) * x, bot)], fill=dark(sc, .60), width=wd(.42))
            if hem: d.line([(mid[i] - q(1), bot - 2.6 * u), (mid[i] + q(1), bot - 2.6 * u)], fill=INK, width=wd(2.4)); d.line([(mid[i] - q(1), bot - 2.6 * u), (mid[i] + q(1), bot - 2.6 * u)], fill=hem, width=wd(1.5))
        for it in s.L:
            if it[0] == 'area':
                pts = [P(a, h) for a, h in dense(it[1], True)]
                if max(c for _, c in pts) <= .02: continue
                full = min(c for _, c in pts) < -.2 and max(a for a, _ in it[1]) - min(a for a, _ in it[1]) > 300
                if full: n = len(it[1]) // 2; k = lambda i: [P(a, h) for a, h in dense(i, False)]; A = [p for p, c in k(it[1][:n]) if c >= -.02]; B = [p for p, c in k(it[1][n:]) if c >= -.02]; A.sort(); B.sort(reverse=True); xy = [(A[0][0] - 9, A[0][1])] + A + [(A[-1][0] + 9, A[-1][1])] + [(B[0][0] + 9, B[0][1])] + B + [(B[-1][0] - 9, B[-1][1])]
                else: xy = [p for p, c in pts if c > -.02]
                if len(xy) < 3: continue
                d.polygon(xy, fill=it[2]); d.line(xy + xy[:2], fill=INK, width=wd(it[3]), joint='curve') if it[3] else None
            elif it[0] == 'line':
                run, acc = [], 0
                for (p, c) in [P(a, h) for a, h in dense(it[1], False)] + [((0, 0), -1)]:
                    if c > 0: run.append(p); continue
                    if len(run) > 1:
                        if not it[4]: d.line(run, fill=it[2], width=wd(it[3]), joint='curve')
                        else:
                            L = [0.]
                            for a, b in zip(run, run[1:]): L.append(L[-1] + math.dist(a, b))
                            g = u * .9; f = lambda t: tuple(np.interp(t, L, [r[j] for r in run]) for j in (0, 1)); [d.line([f(t), f(t + g * .55)], fill=it[2], width=wd(it[3])) for t in np.arange(0, L[-1], g)]
                    run = []
            else:
                (x, y), c = P(it[1], it[2])
                if c < .12: continue
                r = it[3] * u; w = r * max(.35, c); k = wd(it[5]) * .8; d.ellipse((x - w - k, y - r - k, x + w + k, y + r + k), fill=INK); d.ellipse((x - w, y - r, x + w, y + r), fill=it[4])
                if it[6] == 'shine': d.ellipse((x - w * .55, y - r * .62, x - w * .02, y - r * .1), fill=lite(it[4], .7))
                if it[6] == 'holes': [d.ellipse((x + q * w * .36 - r * .16, y - r * .16, x + q * w * .36 + r * .16, y + r * .16), fill=INK) for q in (-1, 1)]
        a = np.asarray(im).astype(np.float32); Y, X = np.mgrid[0:H * S, 0:W * S]; m0 = float(np.median(mid)); w0 = float(hw.max()); xn = np.clip((X - m0) / w0, -1.2, 1.2) * -s.side; yn = np.clip((Y - y0) / bh, 0, 1.3)      # soft form: light down one side, darker opposite and below
        g = 1.05 - .20 * np.clip(-xn - .15, 0, 1) ** 1.2 - .13 * np.clip(yn - .55, 0, 1) - .10 * np.clip(.10 - yn, 0, .1) * 5; band = np.exp(-((xn - .70) / .075) ** 2) * np.clip((yn - .06) / .1, 0, 1) * np.clip((.80 - yn) / .15, 0, 1)
        inkpix = (a.sum(2) < 175)[..., None]; a = a * np.where(inkpix, 1, g[..., None]); a = np.where(inkpix, a, a + (255 - a) * (band * .22)[..., None]); body = big.copy()
        if sk is not None: body |= np.asarray(sk) > 127
        ow = int(1.75 * u); inner = cv2.erode(body.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ow, ow))) > 0; a[body & ~inner] = INK; o = np.dstack([np.clip(a, 0, 255).astype(np.uint8), (body * 255).astype(np.uint8)]); o[~body, :3] = INK
        return Image.fromarray(o, 'RGBA').resize((W, H), Image.LANCZOS)

    def save(s, blank_dir, blank, out_dir, name):
        os.makedirs(out_dir, exist_ok=True); F = []
        for v in VIEWS:
            p = f'{blank_dir}/{blank}_btop_y{v}.png'; a = cv2.imread(p, cv2.IMREAD_UNCHANGED)
            if a is None: raise FileNotFoundError(p)
            f = f'{out_dir}/{name}_btop_y{v}.png'; s.draw(a, float(v)).save(f); F.append(f)
        for h in ('hand', 'hand_L'):
            q = f'{blank_dir}/{blank}_{h}.png'
            if os.path.exists(q): Image.open(q).save(f'{out_dir}/{name}_{h}.png')
        return F
