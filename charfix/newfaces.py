"""newfaces.py: new expressions drawn from scratch on a character's own bare head (owner Dec 22 02:31Z: "create as many new, unique
expressions as you need"). No noses, no ears. One drawing serves every view: eyes and mouth are found on the kind's neutral card of that
view and the drawing is hung on them, so a turned head is never a squeezed front face. The side card (@PR/@PL) carries the three-quarter
face (bl_sideface.py rule: nobody shows a blank cheek).
Writes <kind>_h_<key>@F/QR/QL/PR/PL and the micro cards +blink +blinkhalf +browup +lookL +lookR that facealive needs.
usage: python3 newfaces.py KITDIR/face2cards OUT kind[,kind] [key,key|all]       |  --sheet OUT.png KITDIR/face2cards kind[,kind]
Not for heads with glasses (crowd1, crowd5, extra1, gran)."""
import os, sys, shutil
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image
INK, WHITE, RED, PINK, BLUE = (44, 25, 36), (255, 255, 255), (92, 18, 34), (226, 92, 110), (140, 200, 240)
CY, RX, RY, S, SEP, BIG = 544., 380., 360., 2, 209., 1.14
TIGHT = ('shopman',)                                       # a moustache: the mouth hangs under it and stays small


def bare(rgba):
    """head without eyes, brows, mouth; and where they were: ((eye x left, right), eye y, (mouth x, y))"""
    h, w = rgba.shape[:2]; cy = CY + h - 1024; lum = rgba[..., :3].astype(int).mean(2); a = rgba[..., 3] > 200
    Y, X = np.mgrid[0:h, 0:w]; inner = ((X - 512) / RX) ** 2 + ((Y - cy) / RY) ** 2 < 1.02
    n, lab, st, cen = cv2.connectedComponentsWithStats(((lum < 120) & a).astype(np.uint8), 8); mask = np.zeros((h, w), np.uint8); eyes, low = [], []
    for i in range(1, n):
        x, y, ww, hh, ar = st[i]; c = lab == i
        if ar < 30 or ww > 260 or hh > 260 or y < cy - .42 * RY or not inner[c].all(): continue
        if np.ptp(rgba[c][:, :3].astype(int), 1).mean() > 40: continue                     # brown hair or moustache
        mask[c] = 1
        low.append((ar, cen[i], hh / ww))
    pairs = [(e[0] + f[0], e, f) for e in low for f in low if min(e[0], f[0]) > 700 and min(e[2], f[2]) > .5 and abs(e[1][1] - f[1][1]) < 22 and 130 < f[1][0] - e[1][0] < 290]
    eyes = list(max(pairs, key=lambda q: q[0])[1:]) if pairs else []; low = [q for q in low if eyes and q[1][1] > eyes[0][1][1] + 45]
    if len(eyes) != 2 or not low: raise ValueError(f'eyes {len(eyes)} mouth {len(low)}')
    m = max(low, key=lambda e: e[0])[1]; hole = cv2.dilate(mask, np.ones((13, 13), np.uint8)); out = rgba.copy()
    brown = (np.ptp(rgba[..., :3].astype(int), 2) > 40) & a; hole[brown] = 0
    n, lab, st, cen = cv2.connectedComponentsWithStats((brown & inner & (Y > cy + .15 * RY) & (abs(X - m[0]) < 130)).astype(np.uint8), 8)
    if n > 1:
        i = 1 + int(st[1:, 4].argmax())
        if st[i, 4] > 1500: m = (st[i, 0] + st[i, 2] / 2, st[i, 1] + st[i, 3] + 26)      # under the moustache
    out[..., :3] = cv2.inpaint(np.ascontiguousarray(rgba[..., :3]), hole, 5, cv2.INPAINT_TELEA)
    m = (m[0], min(m[1], cy + 226))                                                # low faces: room for an open mouth above the chin line
    ey = (eyes[0][1][1] + eyes[1][1][1]) / 2; free = []; L = out[..., :3].astype(int).mean(2)
    for e in eyes:                                                                  # free skin above each eye, up to hair, hat or outline
        x = int(e[1][0]); col = L[:int(ey), max(0, x - 58):x + 58] < 190; rows = np.nonzero(col.any(1))[0]; free.append(ey - (rows[-1] if len(rows) else 0))
    return out, ((eyes[0][1][0], eyes[1][1][0]), ey, m, free)


class Pen:
    """face units: px of the front card; eye(-1|1) origin = that eye, mouth origin = the mouth; +x = the character's looking side on turned heads"""
    def __init__(s, shape, at, look=0., browup=0., lid=0., tight=False):
        s.im = np.zeros((shape[0] * S, shape[1] * S, 4), np.uint8); (l, r), ey, m, free = at
        s.k = BIG * min(1.06, max(.8, (r - l) / SEP)); s.e = {-1: (l, ey), 1: (r, ey)}; s.m = m; s.free = {-1: free[0] / BIG, 1: free[1] / BIG}; s.look, s.bu, s.lid, s.tight = look, browup, lid, tight

    def pts(s, o, q): return np.round((np.array([[o[0] + x * s.k, o[1] + y * BIG] for x, y in q], float)) * S * 16).astype(np.int32)
    def line(s, o, q, w=13, c=INK):
        q = smooth(q) if len(q) > 2 else q; cv2.polylines(s.im, [s.pts(o, q)], False, (*c, 255), int(w * S), cv2.LINE_AA, 4)
        for e in (q[0], q[-1]): cv2.circle(s.im, tuple(int(v) for v in s.pts(o, [e])[0]), int(w * S * 8), (*c, 255), -1, cv2.LINE_AA, 4)
    def fill(s, o, q, c, ink=11, sm=True):
        q = smooth(q, True) if sm else q; p = [s.pts(o, q)]; cv2.fillPoly(s.im, p, (*c, 255), cv2.LINE_AA, 4)
        if ink: cv2.polylines(s.im, p, True, (*INK, 255), int(ink * S), cv2.LINE_AA, 4)
    def oval(s, o, x, y, rx, ry, c=INK, ink=0): s.fill(o, [(x + rx * np.cos(t), y + ry * np.sin(t)) for t in np.linspace(0, 6.283, 40)[:-1]], c, ink, False)
    def clip(s, o, q, fn):
        """fn draws only inside the shape q"""
        k = s.im; s.im = k.copy(); fn(); m = np.zeros(k.shape[:2], np.uint8); cv2.fillPoly(m, [s.pts(o, smooth(q, True))], 255, cv2.LINE_8, 4); s.im = np.where(m[..., None] > 0, s.im, k)

    # eyes: a = -1 left, 1 right
    def shut(s, a, up=False, w=34, dy=0): s.line(s.e[a], [(-w, 6 + dy), (0, (-20 if up else 20) + dy), (w, 6 + dy)], 13)
    def dot(s, a, rx=20, ry=33, dx=0, dy=0, shine=True):
        if s.lid > .6: return s.shut(a)
        x = dx + s.look; s.oval(s.e[a], x, dy, rx, ry * (1 - s.lid * .6))
        if shine and not s.lid: s.oval(s.e[a], x + rx * .3, dy - ry * .4, rx * .36, rx * .36, WHITE)
    def ring(s, a, r=46, p=17, dx=0, dy=0, shine=False, cut=0., low=0., ry=None):
        """round open eye; cut / low = upper / lower lid, share of the eye covered"""
        if s.lid > .6: return s.shut(a)
        o = s.e[a]; ry = ry or r; cut = max(cut, s.lid); q = [(r * np.cos(t), ry * np.sin(t)) for t in np.linspace(0, 6.283, 40)[:-1]]
        T, B = -ry + 2 * ry * cut, ry - 2 * ry * low; q = [(x, min(max(y, T), B)) for x, y in q]
        p_ = s.pts(o, q); cv2.fillPoly(s.im, [p_], (*WHITE, 255), cv2.LINE_AA, 4); keep = s.im.copy()
        s.oval(o, dx + s.look, dy, p, p)
        if shine:
            s.oval(o, dx + s.look + p * .35, dy - p * .4, p * .34, p * .34, WHITE); s.oval(o, dx + s.look - p * .35, dy + p * .4, p * .18, p * .18, WHITE)
        m = np.zeros(keep.shape[:2], np.uint8); cv2.fillPoly(m, [p_], 255, cv2.LINE_8, 4); s.im = np.where(m[..., None] > 0, s.im, keep)
        cv2.polylines(s.im, [p_], True, (*INK, 255), int(11 * S), cv2.LINE_AA, 4)
        if cut: x = r * np.sqrt(max(0, 1 - (T / ry) ** 2)); s.line(o, [(-x - 8, T), (x + 8, T)], 15)
    def lidded(s, a, open_=.45, dx=0, tilt=0):
        """Rick's bored eye: lid bar with half a pupil under it"""
        if s.lid > .6: return s.shut(a)
        o = s.e[a]; hh = 46 * open_ * (1 - s.lid); s.fill(o, [(dx + s.look - 21, 0), (dx + s.look + 21, 0), (dx + s.look + 17, hh), (dx + s.look, hh + 8), (dx + s.look - 17, hh)], INK, 0); s.line(o, [(-42, tilt * a), (42, -tilt * a)], 12)
    def squeeze(s, a, w=30): s.line(s.e[a], [(-w * -a, -24), (w * -a * 1., 0)], 13); s.line(s.e[a], [(w * -a, 0), (w * a, 24)], 13)
    def bag(s, a, dy=44, w=30): s.line(s.e[a], [(-w, dy), (0, dy + 13), (w, dy)], 7)
    def brow(s, a, y=-78, inner=0, arch=10, w=46, t=17):
        """inner > 0: inner end up (sad); < 0: inner end down (angry)"""
        d = lambda x: -inner * (-a * x / w); top = y - s.bu - max(arch, abs(inner)) - t / 2; room = s.free[a] - 24      # bare gap to the hair, Rick .06 HW
        if -top > room: y += -top - room
        if y > -40 and inner >= 0: return                                           # no room under the fringe: no brow (Rick)
        s.line(s.e[a], [(-w, y - s.bu + d(-w)), (0, y - s.bu - arch), (w, y - s.bu + d(w))], t)
    def tear(s, a, x, y, r=11): o = s.e[a]; s.fill(o, [(x, y - 2.1 * r), (x + r, y), (x + .6 * r, y + r), (x, y + 1.25 * r), (x - .6 * r, y + r), (x - r, y)], BLUE, 5)
    # mouths
    def mouth(s, q, w=13): s.line(s.m, [(x * (.8 if s.tight else 1), y * (.8 if s.tight else 1)) for x, y in q], w)
    def open(s, q, teeth=0, tongue=0, c=RED):
        q = [(x * (.7 if s.tight else 1), y * (.7 if s.tight else 1)) for x, y in q]; ys = [y for _, y in q]; xs = [x for x, _ in q]; t, b = min(ys), max(ys); s.fill(s.m, q, c, 0)
        def inside():
            if tongue: s.oval(s.m, np.mean(xs) + 4, b + 4, (max(xs) - min(xs)) * .30, (b - t) * tongue, PINK)
            if teeth: s.fill(s.m, [(min(xs) - 9, t - 30), (max(xs) + 9, t - 30), (max(xs) + 9, t + (b - t) * teeth), (min(xs) - 9, t + (b - t) * teeth)], WHITE, 6, False)
        s.clip(s.m, q, inside); cv2.polylines(s.im, [s.pts(s.m, smooth(q, True))], True, (*INK, 255), 12 * S, cv2.LINE_AA, 4)
    def grit(s, w=78, h=26, bend=0, n=5):
        k = .75 if s.tight else 1; w, h = w * k, h * k; f = lambda x: bend * (x / w) ** 2
        q = [(x, -h + f(x)) for x in np.linspace(-w, w, 9)] + [(x, h + f(x)) for x in np.linspace(w, -w, 9)]; s.fill(s.m, q, WHITE, 11)
        s.line(s.m, [(x, f(x)) for x in np.linspace(-w, w, 9)], 6)
        for x in np.linspace(-w, w, n + 2)[1:-1]: s.line(s.m, [(x, -h + f(x)), (x, h + f(x))], 6)
    def blush(s, a, x, y, rx=34, ry=15, c=(250, 176, 176)): s.oval(s.e[a], x, y, rx, ry, c)


def smooth(q, closed=False, n=10):
    q = np.array(q, float); N = len(q); out = []
    for i in range(N if closed else N - 1):
        g = lambda j: q[j % N] if closed else q[min(max(j, 0), N - 1)]
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for t in np.linspace(0, 1, n, endpoint=False): out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed: out.append(q[-1])
    return out


B = (-1, 1)
def wistful(p):      # looks up at the bubble: he can nearly feel it
    for a in B: p.ring(a, 46, 24, 9, -17, True); p.brow(a, -84, 13, 8)
    p.mouth([(-34, -4), (-6, 14), (22, 9), (40, -10)])
def homesick(p):     # 1st bubble gone: wet eyes on the ground, lower lip out
    for a in B: p.ring(a, 48, 25, 0, 14, True, cut=.24); p.brow(a, -72, 24, 4)
    p.tear(-1, -18, 62, 12); p.mouth([(-40, 16), (-16, -8), (14, -9), (38, 14)]); p.mouth([(-13, 30), (0, 34), (13, 30)], 8)
def yawn(p):         # 2nd bubble: a yawn as big as his face
    for a in B: p.shut(a, False, 38, 4); p.line(p.e[a], [(-24 * -a, -26), (30 * -a, -14)], 7); p.brow(a, -92, 12, 12)
    p.tear(1, 52, 22, 10); p.open([(-6, -48), (34, -34), (46, 16), (30, 62), (-4, 74), (-38, 60), (-50, 14), (-38, -34)], 0, .36)
def exhausted(p):    # 2nd bubble gone: lids like lead, bags, mouth hangs
    p.lidded(-1, .28, -2, -5); p.lidded(1, .5, 4, -5)
    for a in B: p.bag(a); p.line(p.e[a], [(-22, 66), (0, 73), (22, 66)], 5); p.brow(a, -58 if a < 0 else -66, 15, 2)
    p.open([(-34, -6), (0, -14), (32, 0), (24, 18), (-4, 14), (-28, 14)], 0, 0, INK)
def lick(p):         # 3rd bubble: tongue round the lips
    for a in B: p.ring(a, 48, 25, 11, -11, True); p.brow(a, -92, 4, 14)
    p.open([(-52, -20), (0, -8), (56, -26), (44, 18), (4, 34), (-36, 20)], .22, 0)
    p.fill(p.m, [(16, 8), (44, -18), (70, -34), (84, -20), (72, 6), (44, 28), (18, 30)], PINK, 10); p.line(p.m, [(34, 14), (66, -12)], 5)
def hungry(p):       # 3rd bubble gone: big wet eyes in an empty spoon, lip trembles
    for a in B: p.ring(a, 52, 33, 0, 5, True); p.brow(a, -88, 26, 0)
    p.mouth([(-50, 10), (-36, -4), (-22, 10), (-6, -6), (10, 10), (26, -6), (42, 10), (54, 0)], 12); p.line(p.m, [(-12, 30), (4, 35), (18, 29)], 7)
def effort(p):       # pushing with everything
    p.squeeze(-1); p.ring(1, 34, 11, 6, 2, False, .34, .2)
    for a in B: p.brow(a, -50, -24, 2, 50, 20)
    p.grit(84, 28, -7, 5); p.line(p.m, [(-108, -14), (-116, 6), (-104, 22)], 8); p.line(p.m, [(106, -14), (114, 6), (102, 22)], 8); p.tear(1, 78, -58, 13)
def strain_red(p):   # the second pusher: other face, cheeks full of air
    for a in B: p.blush(a, 8 * a, 84, 50, 26, (240, 140, 130)); p.ring(a, 40, 9, 0, 0, False, .16); p.brow(a, -64, -20, 0, 48, 19)
    p.oval(p.m, 0, 0, 20, 13, INK); p.line(p.m, [(-34, -22), (-44, 0), (-34, 22)], 9); p.line(p.m, [(34, -22), (44, 0), (34, 22)], 9)
def phew(p):         # done: eyes shut, air out
    for a in B: p.shut(a, False, 36); p.brow(a, -76, 10, 14)
    p.oval(p.m, 10, 0, 17, 20, RED, 10); p.line(p.m, [(52, -14), (82, -24)], 8); p.line(p.m, [(56, 4), (92, 4)], 8); p.line(p.m, [(52, 22), (80, 32)], 8); p.tear(-1, -58, -40, 12)
def best_ever(p):    # the bite of his life
    for a in B: p.ring(a, 58, 40, 0, 0, True); p.oval(p.e[a], 12, -14, 13, 13, WHITE); p.oval(p.e[a], -14, 14, 7, 7, WHITE); p.brow(a, -104, 6, 18); p.blush(a, 34 * a, 78)
    p.open([(-70, -22), (0, -10), (70, -26), (58, 26), (26, 52), (-10, 54), (-48, 32)], .26, .42)
    for x, y in ((-88, 20), (84, 24), (66, 58), (-62, 62)): p.oval(p.m, x, y, 6, 5, (196, 134, 60), 4)
def chew(p):         # thinking it over; swap with chew2 every 3 frames. No cheek line: beside the mouth it read as a nose (owner: no noses)
    p.lidded(-1, .55, 8); p.dot(1, 20, 32, 8); p.brow(-1, -64, 0, 8); p.brow(1, -92, 0, 16)
    p.mouth([(-34, 4), (-17, -7), (0, 7), (17, -5), (34, 5)], 12); p.oval(p.m, 58, 16, 6, 5, (196, 134, 60), 4)
def chew2(p):        # jaw to the other side
    p.lidded(-1, .55, 8); p.dot(1, 20, 32, 8); p.brow(-1, -60, 0, 8); p.brow(1, -96, 0, 16)
    p.mouth([(-10, 12), (6, 22), (24, 20), (40, 8)], 13); p.oval(p.m, 58, 16, 6, 5, (196, 134, 60), 4)
def stuck_grin(p):   # the laugh stops, the grin has not heard yet
    p.ring(-1, 44, 12); p.ring(1, 38, 10, 0, 0, False, .3, .16); p.brow(-1, -88, 4, 14); p.brow(1, -66, -8, 4)
    p.grit(82, 24, -16, 5); p.line(p.e[1], [(54, 20), (68, 26)], 6); p.line(p.e[1], [(52, 34), (62, 46)], 6)
def laugh_gone(p):   # nothing left: small eyes, open mouth
    for a in B: p.dot(a, 13, 17, 0, 0, False); p.brow(a, -92 if a < 0 else -78, 14, 6)
    p.open([(-24, -8), (8, -14), (32, -2), (26, 26), (2, 36), (-22, 24)], 0, .3); p.tear(-1, -64, -46, 13)
def focus(p):        # tongue in the corner, eyes on the work
    p.ring(-1, 40, 17, 6, 18, False, .3); p.ring(1, 46, 18, 6, 20, False, .12); p.brow(-1, -58, -14, 4); p.brow(1, -80, -6, 12)
    p.mouth([(-40, 0), (-10, 6), (34, -8)]); p.fill(p.m, [(14, 0), (38, -8), (52, 8), (44, 30), (24, 30)], PINK, 10); p.line(p.m, [(32, 4), (35, 18)], 5)
def sly(p):          # he has got one thing left
    p.lidded(-1, .5, 9, 4); p.dot(1, 21, 33, 9); p.brow(-1, -52, -10, 2); p.brow(1, -100, 2, 20)
    p.mouth([(-38, 10), (-8, 16), (26, 6), (52, -22)]); p.line(p.m, [(44, -32), (62, -16)], 8)
def quiet_pride(p):
    for a in B: p.shut(a, False, 36, -4); p.brow(a, -84, 7, 12); p.blush(a, 22 * a, 68, 30, 12)
    p.mouth([(-50, -10), (-24, 10), (6, 14), (34, 6), (54, -14)])
def hope(p):
    for a in B: p.ring(a, 50, 31, 5, -4, True); p.brow(a, -92, 19, 6)
    p.open([(-42, -12), (0, -4), (44, -14), (32, 16), (4, 26), (-26, 16)], .34, 0)
def inspect(p):      # one eye shut, the other on the tart
    p.shut(-1, False, 34, 4); p.brow(-1, -44, -12, 0); p.ring(1, 56, 20, 6, 4); p.brow(1, -106, 0, 20); p.mouth([(-22, 8), (0, -4), (24, -10)])
def lost_smile(p):   # the smile he offered was not taken
    for a in B: p.dot(a, 21, 32, -4, 4); p.brow(a, -80, 20, 2)
    p.mouth([(-40, 0), (-14, 4), (14, 2), (42, 6)]); p.line(p.m, [(-52, -10), (-44, 4)], 8)
def not_for_me(p):   # one look, one brow, gone
    p.lidded(-1, .5, 8); p.lidded(1, .62, 8); p.brow(-1, -54, 0, 4); p.brow(1, -100, -4, 20); p.mouth([(-34, 2), (0, -4), (30, 6), (40, 16)])
def heat_blast(p):
    for a in B: p.blush(a, 10 * a, 80, 48, 22, (246, 150, 130)); p.squeeze(a); p.brow(a, -92, 12, 12)
    p.open([(-46, -18), (0, -24), (48, -14), (38, 16), (0, 24), (-38, 14)], .4, 0); p.tear(-1, -66, -30, 13); p.tear(1, 70, -46, 13)
def eyes_both_ways(p):   # secret in the pocket
    p.ring(-1, 44, 17, 22, 0, False, .2); p.ring(1, 44, 17, 22, 0, False, .2)
    for a in B: p.brow(a, -70, -6, 4)
    p.mouth([(-22, 0), (-8, 7), (8, 7), (22, 0)])


FACES = {k: v for k, v in list(globals().items()) if callable(v) and getattr(v, '__code__', None) and v.__code__.co_varnames[:1] == ('p',) and v.__code__.co_argcount == 1}
USE = {                                                    # who needs which (plans_v2 section C); 'python3 newfaces.py --kits' redraws them all
    'kit_lisbon': {'monk': 'wistful homesick yawn exhausted lick hungry phew focus sly quiet_pride hope lost_smile heat_blast eyes_both_ways',
                   'shopman': 'stuck_grin laugh_gone inspect not_for_me eyes_both_ways sly quiet_pride phew'},
    'kit_cast2': {'soldier': 'effort strain_red phew sly not_for_me', 'boyL': 'best_ever chew chew2 hope lick'},
    'kit_draft': {**{k: 'best_ever lick hope' for k in ('mum', 'dad', 'kid1', 'kid2')}, **{k: 'focus heat_blast quiet_pride eyes_both_ways' for k in ('baker1', 'baker2')},
                  **{k: 'not_for_me inspect lick' for k in ('extra2', 'extra3')}}}
SHUT = {'yawn', 'phew', 'quiet_pride', 'heat_blast'}
VARS = {'': {}, '+blink': dict(lid=1.), '+blinkhalf': dict(lid=.5), '+browup': dict(browup=18), '+lookL': dict(look=-13), '+lookR': dict(look=13)}


def draw(base, at, key, tight=False, **kw):
    p = Pen(base.shape, at, tight=tight, **kw); FACES[key](p); L = cv2.resize(p.im.astype(np.float32) * np.r_[1, 1, 1, 1] , (base.shape[1], base.shape[0]), interpolation=cv2.INTER_AREA)
    m = cv2.resize((p.im[..., 3] > 0).astype(np.float32), (base.shape[1], base.shape[0]), interpolation=cv2.INTER_AREA); al = L[..., 3] / 255.; al = np.minimum(al, m)
    rgb = np.where(al[..., None] > 0, L[..., :3] / np.maximum(m, 1e-3)[..., None], 0); out = base.copy(); inside = base[..., 3] > 0; al = al * inside
    out[..., :3] = np.clip(base[..., :3] * (1 - al[..., None]) + np.clip(rgb, 0, 255) * al[..., None], 0, 255).astype(np.uint8); return out


def neutral(d, kind, v):
    for n in (f'{kind}_h_neutral@{v}.png', f'{kind}_h_neutral.png' if v == 'F' else ''):
        if n and os.path.exists(os.path.join(d, n)): return np.array(Image.open(os.path.join(d, n)).convert('RGBA'))


def one(j):
    d, out, kind, key = j; cv2.setNumThreads(1)
    try: bases = {v: bare(neutral(d, kind, v)) for v in ('F', 'QR')}
    except ValueError as e: return f'{kind}: {e}'
    b, at = bases['QR']; w = b.shape[1]
    for v, (b, at) in bases.items():
        for s, kw in VARS.items():
            if key in SHUT and s != '+browup': kw = {}
            a = draw(b, at, key, kind in TIGHT, **kw); f = lambda v: os.path.join(out, f'{kind}_h_{key}{s}@{v}.png')
            Image.fromarray(a).save(f(v))
            if v == 'QR':
                Image.fromarray(a).save(f('PR')); s2 = {'+lookL': '+lookR', '+lookR': '+lookL'}.get(s, s)
                for q in ('QL', 'PL'): Image.fromarray(a[:, ::-1]).save(os.path.join(out, f'{kind}_h_{key}{s2}@{q}.png'))


def main():
    if sys.argv[1] == '--sheet':
        out, d, kinds = sys.argv[2:5]; kinds = kinds.split(','); K = list(FACES); C = 200; s = Image.new('RGB', (len(K) * C // 2 + C, 2 * len(kinds) * C), (170, 200, 170)); n = -(-len(K) // 2)
        from PIL import ImageDraw
        s = Image.new('RGB', (n * C, 2 * len(kinds) * C), (170, 200, 170)); D = ImageDraw.Draw(s)
        for r, k in enumerate(kinds):
            b, at = bare(neutral(d, k, 'QR'))
            for i, key in enumerate(K):
                im = Image.fromarray(draw(b, at, key, k in TIGHT)); im.thumbnail((C - 10, C - 10)); x, y = i % n * C, (2 * r + i // n) * C; s.paste(im, (x, y + 8), im); D.text((x + 3, y), key, fill='red')
        s.save(out); return
    if sys.argv[1] == '--kits':
        J = [(f'{R}/{kit}/face2cards',) * 2 + (k, e) for R in [os.path.dirname(os.path.abspath(__file__))] for kit, c in USE.items() for k, es in c.items() for e in es.split()]
        with Pool(4) as p: bad = sorted({x for x in p.imap_unordered(one, J) if x})
        print('NEWFACES kits', len(J), 'faces, failed', bad); sys.exit(1 if bad else 0)
    d, out, kinds = sys.argv[1:4]; keys = list(FACES) if len(sys.argv) < 5 or sys.argv[4] == 'all' else sys.argv[4].split(','); os.makedirs(out, exist_ok=True)
    with Pool(4) as p: bad = sorted({x for x in p.imap_unordered(one, [(d, out, k, e) for k in kinds.split(',') for e in keys]) if x})
    print('NEWFACES', len(keys), 'faces', kinds, 'skipped', bad); sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
