"""monkfaces.py (J1): new monk expressions for the owner's note of Dec 22 ("Match his expression to each one", "create as many new, unique
expressions as you need"). Paints features on a blank head taken from the kit's own cards, for the views F, QR and QL.
  python monkfaces.py KIT/face2cards OUTDIR [SHEET.jpg]      -> OUTDIR/monk_h_NAME@VIEW.png"""
import sys, os, math
from PIL import Image, ImageChops, ImageDraw
KD, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
INK, EYE, WHITE, RED, PINK, TEAR = (48, 28, 40), (14, 8, 14), (255, 255, 255), (110, 24, 34), (226, 120, 124), (150, 205, 240)
VIEW = {'F': (0, 1), 'QR': (219, .784), 'QL': (1024 - 219 - .784 * 1024, .784)}
LX, RX, EY, BY, MX, MY = 414, 622, 536, 436, 516, 684   # eyes, brows, mouth on the front card
S = 2


def blank(v):
    ims = [Image.open(f'{KD}/monk_h_{k}@{v}.png').convert('RGBA') for k in ('look_up', 'sad', 'worried', 'asleep', 'surprise', 'smile', 'whistle', 'closed_annoyed', 'content', 'look_down')]
    m = ims[0].convert('RGB')
    for i in ims[1:]: m = ImageChops.lighter(m, i.convert('RGB'))
    m = m.convert('RGBA'); m.putalpha(ims[6].getchannel('A')); return m


class P:
    def __init__(s, v): s.im = blank(v).resize((1024 * S, 1024 * S)); s.d = ImageDraw.Draw(s.im); s.a, s.k = VIEW[v]
    def x(s, x): return (s.a + s.k * x) * S
    def el(s, cx, cy, rx, ry, fill, out=None, w=0):
        X = s.x(cx); rx *= s.k * S; ry *= S; cy *= S
        if out: s.d.ellipse((X - rx, cy - ry, X + rx, cy + ry), fill=out); rx -= w * S; ry -= w * S
        s.d.ellipse((X - rx, cy - ry, X + rx, cy + ry), fill=fill)
    def line(s, pts, w, c=INK, taper=0):
        """smooth stroke through pts (Catmull-Rom), round ends; taper 0..1 thins the ends"""
        q = [pts[0]] + list(pts) + [pts[-1]]; o = []
        for i in range(1, len(q) - 2):
            a, b, e, g = q[i - 1:i + 3]
            for j in range(24):
                t = j / 24; o.append(tuple(.5 * (2 * b[n] + (e[n] - a[n]) * t + (2 * a[n] - 5 * b[n] + 4 * e[n] - g[n]) * t * t + (3 * b[n] - a[n] - 3 * e[n] + g[n]) * t ** 3) for n in (0, 1)))
        o.append(pts[-1])
        for i, (x, y) in enumerate(o):
            r = w / 2 * S * (1 - taper * abs(2 * i / (len(o) - 1) - 1) ** 2); s.d.ellipse((s.x(x) - r, y * S - r, s.x(x) + r, y * S + r), fill=c)
    def poly(s, pts, c): s.d.polygon([(s.x(x), y * S) for x, y in pts], fill=c)
    # ---- parts. tilt > 0 = inner end up (sad), < 0 = inner end down (sly, angry)
    def brows(s, tilt=0, up=0, l=None, r=None, w=30):
        for cx, sg, o in ((LX - 6, 1, l), (RX + 6, -1, r)):
            t, u = o if o else (tilt, up); y = BY - u
            s.line([(cx - 62, y + sg * t), (cx, y - 14), (cx + 62, y - sg * t)], w, taper=.25)
    def dots(s, dx=0, dy=0, rx=34, ry=48):
        for c in (LX, RX): s.el(c + dx, EY + dy, rx, ry, EYE)
    def big(s, dx=0, dy=0, r=78, p=30, lid=0, shine=False):
        for c in (LX, RX):
            s.el(c, EY, r, r + 6, WHITE, INK, 13); s.el(c + dx, EY + dy, p, p + 4, EYE)
            if shine: s.el(c + dx - 10, EY + dy - 12, 10, 11, WHITE); s.el(c + dx + 12, EY + dy + 12, 5, 6, WHITE)
            if lid:   # skin lid over the top part
                h = EY - r - 6 + lid * 2 * (r + 6)
                s.poly([(c - r - 14, EY - r - 14), (c + r + 14, EY - r - 14), (c + r + 14, h), (c - r - 14, h)], (253, 244, 241)); s.line([(c - r - 2, h), (c, h - 5), (c + r + 2, h)], 15)
    def half(s, dx=0, dy=0, bag=False):
        """tired eyes: pupil under a heavy lid"""
        for c in (LX, RX):
            s.el(c + dx, EY + 12 + dy, 30, 34, EYE); s.poly([(c - 60, EY - 40), (c + 60, EY - 40), (c + 60, EY + 6), (c - 60, EY + 6)], (253, 244, 241))
            s.line([(c - 52, EY + 10), (c, EY + 4), (c + 52, EY + 10)], 17)
            if bag: s.line([(c - 34, EY + 66), (c, EY + 76), (c + 34, EY + 66)], 9, (150, 120, 130)); s.line([(c - 22, EY + 90), (c, EY + 96), (c + 22, EY + 90)], 7, (175, 150, 155))
    def shut(s, up=False, w=19):
        for c in (LX, RX): h = -26 if up else 24; s.line([(c - 48, EY), (c, EY + h), (c + 48, EY)], w)
    def squeeze(s):
        for c, g in ((LX, 1), (RX, -1)): s.line([(c - 42 * g, EY - 34), (c + 34 * g, EY + 2)], 19); s.line([(c + 34 * g, EY + 2), (c - 42 * g, EY + 34)], 19)
    def mouth(s, h=20, w=60, dx=0, dy=0, t=18): s.line([(MX + dx - w, MY + dy), (MX + dx, MY + dy + h), (MX + dx + w, MY + dy)], t)


def wistful(p): p.brows(24, 22); p.big(20, -44, shine=True); p.mouth(22, 40)
def longing(p): p.brows(34, 6); p.big(4, 36, p=30, lid=.26, shine=True); p.mouth(-24, 48, dy=10)
def yawn(p): p.brows(10, 34); p.squeeze(); p.el(MX, MY + 34, 74, 98, RED, INK, 14); p.el(MX, MY + 92, 44, 28, PINK); p.el(RX + 74, EY + 34, 13, 18, TEAR, INK, 4)
def doze(p): p.brows(8, 0); p.shut(); p.mouth(16, 34)
def jolt(p): p.brows(6, 48); p.big(0, 0, r=92, p=17); p.el(MX, MY + 22, 34, 48, RED, INK, 13)
def exhausted(p): p.brows(26, -4); p.half(0, 0, bag=True); p.line([(MX - 66, MY + 16), (MX - 30, MY + 2), (MX, MY + 14), (MX + 32, MY + 2), (MX + 66, MY + 18)], 17)
def lick(p):
    p.brows(4, 34); p.big(24, -36, p=36, shine=True)
    p.el(MX + 58, MY + 14, 26, 36, PINK, INK, 11); p.line([(MX - 70, MY - 12), (MX - 10, MY + 22), (MX + 78, MY - 22)], 19)
def _hungry(p, k):
    p.brows(40, 12); p.big(-2, 34, r=84, p=40, shine=True); m = MY + 26
    p.line([(MX - 50, m + 14), (MX - 26, m - 14 - k), (MX, m - 8 + k), (MX + 26, m - 14 - k), (MX + 50, m + 14)], 18); p.line([(MX - 20, m + 34 + k), (MX + 20, m + 34 + k)], 9)
    p.el(LX - 46, EY + 96, 15, 24, TEAR, INK, 5)
def hungry1(p): _hungry(p, -5)
def hungry2(p): _hungry(p, 7)
def idea(p): p.brows(0, 46); p.big(0, -4, r=84, p=30, shine=True); p.el(MX, MY + 8, 24, 27, RED, INK, 11)
def sly(p):
    p.brows(l=(-10, 0), r=(-14, 58)); p.half(16, 4); p.line([(MX - 58, MY + 14), (MX, MY + 26), (MX + 46, MY + 4), (MX + 84, MY - 34)], 19)
def slygrin(p):
    p.brows(l=(-12, -2), r=(-16, 62)); p.half(16, 4)
    a = [(MX - 82, MY - 6), (MX - 20, MY + 12), (MX + 40, MY - 2), (MX + 96, MY - 42)]; b = [(MX + 76, MY + 22), (MX + 14, MY + 52), (MX - 46, MY + 38)]
    p.poly(a + b, WHITE); p.line(a, 17); p.line([a[-1]] + b + [a[0]], 17)
    for x in (-34, 6, 46): p.line([(MX + x, MY + 6 - max(0, x) * .35), (MX + x, MY + 44 - max(0, x) * .3)], 7)
def _peek(p, d):
    p.brows(-14, 6); p.big(d * 40, 2, r=70, p=28, lid=.24); p.line([(MX - 34 + d * 16, MY), (MX + d * 16, MY + 5), (MX + 34 + d * 16, MY)], 18)
def peekL(p): _peek(p, -1)
def peekR(p): _peek(p, 1)
def tug(p):
    p.brows(-30, -22); p.squeeze(); p.el(MX, MY + 8, 74, 38, WHITE, INK, 14); p.line([(MX - 60, MY + 8), (MX + 60, MY + 8)], 7)
    for x in (-32, 0, 32): p.line([(MX + x, MY - 22), (MX + x, MY + 38)], 7)
def tada(p):
    p.brows(4, 50); p.big(0, 0, r=76, p=34, shine=True); p.poly([(MX - 86, MY - 14), (MX, MY - 2), (MX + 86, MY - 14), (MX + 62, MY + 44), (MX, MY + 72), (MX - 62, MY + 44)], RED); p.el(MX, MY + 48, 34, 18, PINK)
    p.poly([(MX - 78, MY - 10), (MX, MY), (MX + 78, MY - 10), (MX + 68, MY + 14), (MX, MY + 22), (MX - 68, MY + 14)], WHITE); p.line([(MX - 88, MY - 14), (MX, MY), (MX + 88, MY - 14)], 17); p.line([(MX + 88, MY - 14), (MX + 56, MY + 50), (MX, MY + 72), (MX - 56, MY + 50), (MX - 88, MY - 14)], 17)
def flat(p):
    p.brows(6, -8); p.half(0, 2)
    p.line([(MX - 52, MY + 6), (MX, MY + 8), (MX + 52, MY + 6)], 18)
def shush(p):
    p.brows(l=(-14, 0), r=(-10, 44)); p.dots(0, 2, 32, 40)
    for c in (LX, RX): p.poly([(c - 50, EY - 50), (c + 50, EY - 50), (c + 50, EY - 18), (c - 50, EY - 18)], (253, 244, 241)); p.line([(c - 48, EY - 14), (c, EY - 20), (c + 48, EY - 14)], 17)
    p.el(MX, MY + 4, 17, 21, INK); p.line([(MX - 40, MY - 12), (MX - 30, MY + 4), (MX - 40, MY + 20)], 8); p.line([(MX + 40, MY - 12), (MX + 30, MY + 4), (MX + 40, MY + 20)], 8)


FN = [wistful, longing, yawn, doze, jolt, exhausted, lick, hungry1, hungry2, idea, sly, slygrin, peekL, peekR, tug, tada, shush, flat]
if __name__ == '__main__':
    sh = Image.new('RGB', (6 * 230, 3 * 230 * 1), 'grey')
    for i, f in enumerate(FN):
        for v in VIEW:
            p = P(v); f(p); im = p.im.resize((1024, 1024), Image.LANCZOS); im.save(f'{OUT}/monk_h_{f.__name__}@{v}.png')
            if v == 'QR': im.thumbnail((230, 230)); sh.paste(im, (i % 6 * 230, i // 6 * 230), im); ImageDraw.Draw(sh).text((i % 6 * 230 + 4, i // 6 * 230 + 215), f.__name__, fill='white')
    if len(sys.argv) > 3: sh.save(sys.argv[3])
    print('MONKFACES', len(FN))
