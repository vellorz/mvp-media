"""hatter.py - hats the way Rick draws them: round soft shape, light from one side, sewing lines, a trim in a second colour, ONE badge. (Q, Dec 23)

    from hatter import Hat
    Hat('nightcap', (188, 52, 48), stripe=(236, 228, 210)).save('hats/cap_miller.png')        # then actor.hat('cap_miller', w=.30)
    python3 hatter.py OUT_DIR                                                                   # one sample of every kind

Looked at 17 hats in 5 Rick films (by eye): about 12 have a trim or band in a second colour, about 12 a badge, tassel, plume, goggles or rivets,
all are shaded, none is one flat colour. A hat covers the top quarter to third of the head down to the brows, is as wide as the head or wider, and sits a little askew.
Kinds: nightcap, flatcap, peaked, helmet, tin, tricorn, widebrim, chef, bandana, bonnet, straw. Change colours, trim and badge for every person."""
import math, os, sys
import numpy as np, cv2

INK = (44, 30, 38); W, H = 1200, 900; K = 2
dk = lambda c, k=.62: tuple(c_ * k for c_ in c)
lt = lambda c, k=.3: tuple(c_ + (255 - c_) * k for c_ in c)


def curve(P, n=16, close=True):
    """soft line through the points (Catmull-Rom); a point written (x, y, 1) stays a corner"""
    P = [(*p, 0) if len(p) == 2 else p for p in P]; N = len(P); Q = []
    for i in range(N if close else N - 1):
        p0, p1, p2, p3 = P[(i - 1) % N] if close or i else P[0], P[i], P[(i + 1) % N], P[(i + 2) % N] if close or i < N - 2 else P[-1]
        m1 = (0, 0) if p1[2] else ((p2[0] - p0[0]) / 2, (p2[1] - p0[1]) / 2); m2 = (0, 0) if p2[2] else ((p3[0] - p1[0]) / 2, (p3[1] - p1[1]) / 2)
        for j in range(n):
            t = j / n; a, b, c, d = 2 * t ** 3 - 3 * t * t + 1, t ** 3 - 2 * t * t + t, -2 * t ** 3 + 3 * t * t, t ** 3 - t * t; Q.append((a * p1[0] + b * m1[0] + c * p2[0] + d * m2[0], a * p1[1] + b * m1[1] + c * p2[1] + d * m2[1]))
    return Q if close else Q + [P[-1][:2]]


class Hat:
    def __init__(s, kind, col, trim=(214, 170, 70), badge=(214, 170, 70), stripe=None, light=-1):
        s.im = np.zeros((H * K, W * K, 4), np.float32); s.im[..., :3] = INK; s.L = light; s.col, s.trim, s.badge, s.stripe = col, trim, badge, stripe; getattr(s, kind)()

    # ---- drawing
    def mask(s, Q): m = np.zeros((H * K, W * K), np.uint8); cv2.fillPoly(m, [np.int32(np.round(np.array(Q) * K))], 255); return m
    def part(s, P, col, soft=True, ink=15, shade=.34, inside=None):
        """filled soft shape, lighter to the lamp, darker away from it and at the bottom"""
        Q = curve(P) if soft else [p[:2] for p in P]; m = s.mask(Q)
        if inside is not None: m = cv2.bitwise_and(m, inside)
        ys, xs = np.where(m > 0)
        if not len(xs): return m
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); gx = (np.arange(W * K) - x0) / max(1, x1 - x0); gy = (np.arange(H * K) - y0) / max(1, y1 - y0); gx = gx if s.L < 0 else 1 - gx
        side = np.clip((gx - .42) / .5, 0, 1); side = side * side * (3 - 2 * side); low = np.clip((gy - .72) / .28, 0, 1); hi = np.exp(-((gx - .26) / .13) ** 2)[None] * np.exp(-((gy - .34) / .26) ** 2)[:, None] * .26
        k = (1 - shade * side)[None] * (1 - .20 * low)[:, None]; c = np.array(col, np.float32)[None, None] * k[..., None]; c = c + (255 - c) * hi[..., None]; a = m > 0; s.im[..., :3][a] = c[a]; s.im[..., 3][a] = 255
        if ink and inside is None: s.line(Q + [Q[0]], ink)
        return m
    def line(s, Q, w=9, col=INK, inside=None):
        t = np.zeros((H * K, W * K), np.uint8); cv2.polylines(t, [np.int32(np.round(np.array(Q) * K))], False, 255, int(w * K), cv2.LINE_8); t = cv2.bitwise_and(t, inside) if inside is not None else t; a = t > 0; s.im[..., :3][a] = col; s.im[..., 3][a] = 255
    def fold(s, P, w=8, inside=None): Q = curve(P, close=False); s.line(Q, w, dk(s.col, .42), inside); s.line([(x + 7, y) for x, y in Q], w * .5, lt(s.col, .25), inside)
    def dot(s, x, y, r, col): s.part([(x + r * math.cos(i * .785), y + r * math.sin(i * .785)) for i in range(8)], col, ink=max(5, r * .22))
    def save(s, path):
        a = cv2.GaussianBlur(s.im, (0, 0), 1.0); a[..., :3] = np.where(s.im[..., 3:] > 0, a[..., :3], s.im[..., :3]); ys, xs = np.where(s.im[..., 3] > 0); q = 8; a = a[max(0, ys.min() - q):ys.max() + q, max(0, xs.min() - q):xs.max() + q]
        cv2.imwrite(path, cv2.resize(a[..., [2, 1, 0, 3]], None, fx=1 / K, fy=1 / K, interpolation=cv2.INTER_AREA).clip(0, 255).astype(np.uint8)); return path

    # ---- kinds; the bottom edge is where the brows are
    def nightcap(s):
        m = s.part([(250, 700), (262, 470), (420, 290), (640, 220), (830, 285), (960, 420), (1010, 580), (940, 560), (890, 610), (905, 700), (580, 742)], s.col)
        if s.stripe:
            for i in range(8): x = 230 + i * 118; s.part([(x, 760, 1), (x + 58, 760, 1), (x + 58 + 95 * (1 - i / 8), 210, 1), (x + 20 + 95 * (1 - i / 8), 210, 1)], s.stripe, False, 0, inside=m)
        s.fold([(560, 640), (690, 480), (840, 420)], inside=m); s.fold([(860, 340), (900, 440), (890, 560)], inside=m); s.line(curve([(250, 700), (262, 470), (420, 290), (640, 220), (830, 285), (960, 420), (1010, 580), (940, 560), (890, 610), (905, 700), (580, 742)]), 15)
        s.part([(232, 640), (580, 690), (922, 640), (930, 742), (580, 806), (228, 742)], lt(s.col, .55) if not s.stripe else s.stripe); [s.line([(x, 676 + 30 * math.sin((x - 230) / 220)), (x - 4, 748 + 26 * math.sin((x - 230) / 220))], 4, dk(s.stripe or lt(s.col, .5), .7)) for x in range(290, 900, 46)]; s.dot(1002, 612, 46, s.badge)
    def flatcap(s):
        m = s.part([(230, 640), (240, 450), (420, 330), (700, 300), (930, 400), (980, 560), (900, 640), (560, 670)], s.col)
        for x in (380, 560, 760): s.fold([(620, 320), ((x + 620) / 2 + (x - 580) * .2, 450), (x, 650)], 7, m)
        s.part([(430, 600), (760, 610), (1080, 590), (1100, 660), (800, 712), (470, 700)], dk(s.col, .78)); s.line(curve([(500, 672), (790, 682), (1050, 636)], close=False), 5, lt(s.col, .3)); s.dot(620, 318, 26, dk(s.col, .8))
    def peaked(s):
        s.part([(190, 470), (330, 330), (620, 280), (930, 330), (1040, 460), (900, 560), (600, 590), (300, 560)], s.col); s.part([(300, 520), (600, 560), (900, 520), (900, 640), (600, 690), (300, 640)], dk(s.col, .7)); s.line(curve([(302, 606), (600, 652), (898, 606)], close=False), 16, s.trim); s.part([(290, 640), (600, 690), (910, 640), (840, 750), (600, 790), (360, 750)], (38, 34, 44)); s.line(curve([(400, 722), (600, 752), (720, 740)], close=False), 7, (130, 130, 150)); s.dot(600, 440, 52, s.badge); s.dot(600, 440, 22, lt(s.badge, .5)); [s.dot(x, 634, 13, s.trim) for x in (318, 882)]
    def helmet(s):
        m = s.part([(250, 700), (262, 480), (400, 300), (600, 240), (800, 300), (938, 480), (950, 700), (600, 730)], s.col); s.fold([(600, 246), (590, 480), (600, 720)], 8, m); s.fold([(420, 296), (356, 480), (350, 700)], 6, m); s.fold([(780, 296), (846, 480), (850, 700)], 6, m)
        s.part([(222, 650), (600, 690), (978, 650), (984, 730), (600, 776), (216, 730)], s.trim); [s.dot(x, 698 + 34 * math.sin((x - 216) / 768 * math.pi), 11, lt(s.trim, .4)) for x in range(270, 960, 82)]; s.part([(560, 250), (540, 120), (600, 40), (720, 30), (850, 110), (900, 260), (800, 180), (700, 170), (640, 250)], s.badge); [s.line(curve([(610 + i * 14, 236 - i * 8), (640 + i * 40, 130 - i * 8), (690 + i * 48, 96 + i * 26)], close=False), 5, dk(s.badge, .6)) for i in range(4)]
    def tin(s):
        m = s.part([(330, 600), (370, 420), (600, 330), (830, 420), (870, 600), (600, 640)], s.col); s.part([(110, 640), (330, 560), (600, 590), (870, 560), (1090, 640), (860, 720), (600, 740), (340, 720)], s.col); s.line(curve([(150, 652), (380, 706), (600, 716), (820, 706), (1050, 652)], close=False), 6, dk(s.col, .6)); s.dot(600, 352, 17, dk(s.col, .7)); s.dot(450, 470, 26, dk(s.col, .8)); [s.line([(x, y), (x + 34, y - 10)], 5, dk(s.col, .75)) for x, y in ((700, 470), (760, 540), (420, 560))]
    def tricorn(s):
        Q = [(90, 560, 1), (330, 400), (600, 330), (870, 400), (1110, 560, 1), (900, 690), (600, 740), (300, 690)]; s.part(Q, s.col); s.line(curve([(140, 566), (320, 662), (600, 706), (880, 662), (1060, 566)], close=False), 18, s.trim); s.line(curve([(140, 548), (340, 430), (600, 364), (860, 430), (1060, 548)], close=False), 9, s.trim); s.dot(760, 540, 62, s.badge); s.dot(760, 540, 36, (238, 232, 220)); s.dot(760, 540, 15, s.badge)
    def widebrim(s):
        s.part([(330, 600), (350, 380), (440, 300), (600, 350), (760, 300), (850, 380), (870, 600), (600, 640)], s.col); s.fold([(480, 322), (560, 420), (600, 356)], 7); s.part([(326, 540), (600, 580), (874, 540), (878, 612), (600, 654), (322, 612)], dk(s.col, .5)); s.part([(60, 560), (200, 620), (600, 640), (1000, 620), (1140, 540), (1080, 690), (840, 760), (600, 776), (360, 760), (130, 700)], s.col); s.line(curve([(110, 640), (330, 730), (600, 748), (870, 730), (1100, 610)], close=False), 6, lt(s.col, .3)); s.part([(560, 560), (640, 560), (640, 636), (560, 636)], s.badge, False, 9)
    def chef(s):
        s.part([(330, 520), (180, 420), (200, 230), (380, 180), (600, 100), (820, 180), (1000, 230), (1020, 420), (870, 520), (600, 550)], s.col, shade=.2); [s.fold(P, 7) for P in ([(420, 200), (440, 300), (400, 380)], [(780, 200), (750, 300), (790, 390)], [(600, 200), (610, 300), (596, 360)])]; m = s.part([(330, 480), (600, 500), (870, 480), (890, 760, 1), (600, 790), (310, 760, 1)], s.col, shade=.2); [s.line([(x, 498), (600 + (x - 600) * 1.07, 700)], 4, dk(s.col, .78)) for x in range(372, 860, 48)]; s.part([(312, 690, 1), (600, 720), (888, 690, 1), (890, 768, 1), (600, 798), (310, 768, 1)], s.trim, shade=.2)
    def bandana(s):
        m = s.part([(250, 690), (262, 500), (420, 340), (640, 310), (850, 390), (946, 560), (950, 690), (600, 740)], s.col); [s.dot(300 + 118 * i + 59 * (j % 2), 430 + 76 * j, 17, s.stripe or (240, 236, 226)) for j in range(4) for i in range(6) if cv2.pointPolygonTest(np.float32(curve([(290, 670), (300, 520), (440, 385), (640, 355), (830, 425), (905, 570), (908, 670), (600, 700)])), (300 + 118 * i + 59 * (j % 2), 430 + 76 * j), False) > 0]; s.part([(930, 640), (1030, 560), (1090, 610), (1000, 680), (1090, 760), (1010, 800), (930, 700)], dk(s.col, .85)); s.fold([(260, 640), (600, 690), (940, 640)], 8); s.dot(944, 666, 28, s.col)
    def bonnet(s):
        s.part([(300, 700), (240, 480), (380, 290), (640, 240), (880, 330), (960, 520), (900, 700), (600, 640)], s.col); [s.fold([(x, 300 + abs(x - 620) * .18), ((x + 600) / 2 + (x - 600) * .35, 430), (600 + (x - 600) * 1.2, 590)], 6) for x in (470, 560, 660, 760)]; F = [(230 + i * 78, (690 if i % 2 else 742) - 80 * math.sin(math.pi * i / 9.5)) for i in range(10)]; s.part(F + [(x, y - 92) for x, y in F[::-1]], s.trim); s.part([(150, 760), (240, 690), (300, 780), (210, 850)], s.badge); s.dot(262, 742, 26, dk(s.badge, .8))
    def straw(s):
        m = s.part([(350, 600), (370, 400), (600, 350), (830, 400), (850, 600), (600, 640)], s.col); [s.line(curve([(330, y), (600, y + 40), (870, y)], close=False), 4, dk(s.col, .72), m) for y in range(390, 600, 34)]; s.part([(346, 540), (600, 582), (854, 540), (858, 610), (600, 654), (342, 610)], s.trim); b = s.part([(90, 640), (330, 580), (600, 640), (870, 580), (1110, 640), (860, 740), (600, 764), (340, 740)], s.col); [s.line(curve([(90 + d, 640 + d * .1), (340, 740 - d * .45), (600, 764 - d * .5), (860, 740 - d * .45), (1110 - d, 640 + d * .1)], close=False), 4, dk(s.col, .72), b) for d in (40, 90, 140)]


if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); A = dict(nightcap=((188, 52, 48), dict(stripe=(236, 226, 206))), flatcap=((120, 92, 62), {}), peaked=((236, 236, 240), dict(trim=(214, 170, 70))), helmet=((156, 164, 176), dict(badge=(206, 40, 40))), tin=((110, 112, 66), {}), tricorn=((38, 52, 120), dict(badge=(200, 40, 40))), widebrim=((128, 84, 48), {}), chef=((246, 246, 248), dict(trim=(226, 228, 236))), bandana=((52, 110, 196), {}), bonnet=((236, 228, 214), dict(trim=(250, 246, 238), badge=(160, 60, 90))), straw=((222, 184, 106), dict(trim=(150, 40, 44))))
    for k, (c, q) in A.items(): print(Hat(k, c, **q).save(os.path.join(d, k + '.png')))
