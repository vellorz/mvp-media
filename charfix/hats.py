"""hats.py: hats for people who had none, painted on every card and cut out again as layers for track M's worn.py (owner Dec 22: hats react to
movement). A hat is one drawing per view, in the same place on every expression, above the highest raised brow, inside the old card size.
  baker1 = baker's hat, dad = flat cap (painted in the kit, so they wear them in every scene)
  hatman = crowd3 + straw hat (old queue, striped shirt with braces, third in line), rainman = crowd4 + rain hat (today's queue, raincoat): new head kinds, only the queue's faces
usage: python3 hats.py KITDIR [--sheet OUT.png]        once; marks <kind>_hat.json. Layers go to hatlayers/<kind>/<view>_{mask,hat,under}.png"""
import os, sys, re, glob, json, shutil
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); INK = (50, 28, 42); S, LINE, EDGE = 3, 10, -275
QUEUE = 'neutral smile happy surprise skeptical hmm_curly laugh look_up look_down content sleepy annoyed'.split()
WEAR = {'baker1': ('baker1', 'toque'), 'dad': ('dad', 'flatcap'), 'hatman': ('crowd3', 'straw'), 'rainman': ('crowd4', 'rainhat')}


class Hat:
    def __init__(s, cy): s.c = np.zeros((1024 * S, 1024 * S, 4), np.uint8); s.E = cy + EDGE
    def poly(s, p, col, line=LINE):
        p = np.round((np.array(p, float) + (512, s.E)) * S).astype(np.int32); cv2.fillPoly(s.c, [p], (*col, 255), cv2.LINE_AA)
        if line: cv2.polylines(s.c, [p], True, (*INK, 255), line * S, cv2.LINE_AA)
    def line(s, p, w=5, col=INK): cv2.polylines(s.c, [np.round((np.array(p, float) + (512, s.E)) * S).astype(np.int32)], False, (*col, 255), w * S, cv2.LINE_AA)
    def lobes(s, L, col):
        for grow, c in ((LINE / 2 + 2, INK), (-LINE / 2 + 1, col)):
            for x, y, rx, ry in L: cv2.ellipse(s.c, (int((512 + x) * S), int((s.E + y) * S)), (int((rx + grow) * S), int((ry + grow) * S)), 0, 0, 360, (*c, 255), -1, cv2.LINE_AA)
    def out(s):
        a = s.c[..., 3:].astype(np.float32) / 255; rgb = cv2.resize(s.c[..., :3] * a, (1024, 1024), interpolation=cv2.INTER_AREA); a = cv2.resize(a, (1024, 1024), interpolation=cv2.INTER_AREA)[..., None]
        X = np.arange(1024)[None, :, None]; return rgb * (1.02 - .15 * np.clip((X - 520) / 300, 0, 1)), a


def arc(y, hw, sag, a=-1, b=1, x0=0): return [(x0 + hw * t, y + sag * (1 - t * t)) for t in np.linspace(a, b, 50)]
def dome(hw, h, x0=0, p=2.4, y=0): return [(x0 + hw * np.sign(np.cos(t)) * abs(np.cos(t)) ** (2 / p), y - h * np.sin(t) ** (2 / p)) for t in np.linspace(0, np.pi, 70)]


def toque(h, v):
    k = {'F': 0, 'Q': 26, 'P': 48, 'B': 0}[v]; W = (250, 248, 244)
    h.lobes([(-205 + k * .4, -122, 112, 84), (205 + k * .4, -126, 112, 84), (-78 + k, -164, 124, 86), (92 + k, -166, 122, 84), (0, -92, 230, 62)], W)
    for x, y in ((-128, -108), (4, -120), (138, -110)): h.line([(x + k, y - 34), (x + k - 8 + x * .05, y), (x + k, y + 28)], 5)
    h.poly(arc(-74, 296, 20) + arc(0, 312, 20)[::-1], (240, 236, 230))
    for t in np.linspace(-.84, .84, 7): h.line([(296 * t, -74 + 20 * (1 - t * t) + 12), (311 * t, 20 * (1 - t * t) - 12)], 4, (190, 182, 178))


def flatcap(h, v):
    k = {'F': 0, 'Q': 1, 'P': 1.7, 'B': 0}[v]; C = (132, 100, 70); D = (104, 76, 54)
    h.poly(dome(334, 164, 14 * k, 2.6, 12)[::1] + arc(12, 326, 22)[0:0] + [(-334 + 14 * k, 12)] + arc(12, 330, 22), C)
    for t in (-.55, 0, .55): h.line([(330 * t * .8 + 14 * k, -128 + 60 * abs(t)), (330 * t, 24 - 12 * abs(t))], 4, D)
    for t in (-90, -46): h.line([(x, y) for x, y in arc(t, 300 - abs(t) * .5, 10)], 4, D)
    if v != 'B':
        if v == 'P': h.poly([(120, 18), (300, 4), (408, 34), (398, 50), (300, 46), (140, 40)], D)
        else: a, b = (-.70, .70) if v == 'F' else (-.38, .98); t = np.linspace(a, b, 40); u = (t - a) / (b - a); up = [(326 * q, 10 + 22 * (1 - q * q)) for q in t]; h.poly(up + [(x * 1.02, y + 36 * np.sin(np.pi * w) ** .6) for (x, y), w in zip(up, u)][::-1], D)
    h.lobes([(14 * k, -154, 22, 11)], D)


def straw(h, v):
    k = {'F': 0, 'Q': 14, 'P': 24, 'B': 0}[v]; C, D = (240, 206, 122), (206, 164, 84)
    h.poly([(430 * np.cos(t) + k, -4 + (52 if np.sin(t) > 0 else 40) * np.sin(t)) for t in np.linspace(0, 6.283, 90)], C)
    h.poly([(-246, -14)] + [(x * .94 + k * .4, y - 14) for x, y in dome(240, 196, 0, 4)][::-1] + arc(-14, 246, 22)[::-1], C)
    h.poly(arc(-74, 243, 22) + arc(-18, 246, 22)[::-1], (196, 48, 44))
    for y in (-172, -138, -106): h.line(arc(y, 222 - (y < -150) * 10, 14), 3, D)
    for t in np.linspace(.25, 2.9, 9): h.line([(300 * np.cos(t) + k, 6 + 34 * np.sin(t)), (402 * np.cos(t) + k, -2 + 46 * np.sin(t))], 3, D)


def rainhat(h, v):
    k = {'F': 0, 'Q': 18, 'P': 34, 'B': 0}[v]; C, D = (250, 200, 40), (214, 160, 22); b = {'F': 0, 'Q': 26, 'P': 46, 'B': 0}[v]
    h.poly(arc(-34, 318, 22) + [(384 - b * .4, 26), (330, 40)] + arc(24, 330, 24)[::-1] + [(-340, 44 + b), (-392 - b * .4, 32 + b)], C)
    h.poly(dome(316, 214, 0, 2.8, -26)[::-1] + arc(-26, 316, 24)[::-1], C)
    for t in (-.42, .42): h.line([(300 * t * .5 + k, -232 + 16), (300 * t * .92 + k, -140), (306 * t + k, -14)], 5, D)
    h.line(arc(-44, 314, 24), 5, D)


def layer(design, v, cy): h = Hat(cy); globals()[design](h, v); return h.out()


def put(j):
    src, dst, rgb, a = j; c = np.array(Image.open(src).convert('RGBA')).astype(np.float32); A = c[..., 3:] / 255; o = rgb + c[..., :3] * A * (1 - a); oa = a + A * (1 - a)
    Image.fromarray(np.dstack([o / np.maximum(oa, 1e-4), oa * 255]).clip(0, 255).round().astype(np.uint8)).save(dst)


def cuts(od):                                # worn.py punches the hat out of the face card with the mask grown 4 px
    for p in glob.glob(od + '/*_mask.png'): cv2.imwrite(p.replace('_mask', '_cut'), cv2.dilate(cv2.imread(p, 0), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))))


def view(name): v = name.split('@')[1] if '@' in name else 'B' if re.search(r'_h_back$', name) else 'F'; g = 'F' if v[1:] == '1' else 'Q' if v[0] in 'RL' else v[0]; return g, v[-1] == 'L' or v[0] == 'L'


def main():
    d = os.path.join(sys.argv[1], 'face2cards'); bd = os.path.join(sys.argv[1], 'bodycards'); sheet = sys.argv[3] if '--sheet' in sys.argv else None; cv2.setNumThreads(1)
    if sheet: out = Image.new('RGB', (4 * 300, len(WEAR) * 300), (170, 200, 170))
    for r, (kind, (src, design)) in enumerate(WEAR.items()):
        mark = os.path.join(d, f'{kind}_hat.json')
        if os.path.exists(mark) and not sheet: print('already hatted', kind); continue
        L = {v: layer(design, v, 544) for v in 'FQPB'}
        if sheet:
            for i, (v, f) in enumerate((('F', 'smile@F'), ('Q', 'happy@QR'), ('P', 'neutral@PR'), ('B', 'back@B'))): put((f'{d}/{src}_h_{f}.png', '/tmp/_h.png', *L[v])); im = Image.open('/tmp/_h.png'); im.thumbnail((290, 290)); out.paste(im, (i * 300, r * 300), im)
            continue
        od = os.path.join(HERE, 'hatlayers', kind); os.makedirs(od, exist_ok=True); import newfaces as N
        for v, f in (('F', 'neutral@F'), ('QR', 'neutral@QR'), ('PR', 'neutral@PR'), ('B', 'back@B')):
            rgb, a = L[v[0]]; u = np.array(Image.open(f'{d}/{src}_h_{f}.png').convert('RGBA')); u = N.bare(u)[0] if v in ('F', 'QR') else u
            hat = np.dstack([rgb / np.maximum(a, 1e-4), a * 255]).clip(0, 255).round().astype(np.uint8); m = (a[..., 0] * 255).round().astype(np.uint8)
            for w, im in (('mask', m), ('hat', hat), ('under', u)):
                for vv, x in ((v, im), (v[0] + 'L', im[:, ::-1])) if v[-1] == 'R' else ((v, im),): Image.fromarray(x).save(f'{od}/{vv}_{w}.png')
        cuts(od); jobs = []
        for p in glob.glob(f'{d}/{src}_h_*.png'):
            n = os.path.basename(p)[:-4]; key = re.sub(r'^.*?_h_|[@+].*$', '', n)
            if kind != src and (key not in QUEUE + ['back', 'blink'] or '+t' in n): continue
            g, left = view(n); rgb, a = L[g]; jobs.append((p, p if kind == src else p.replace(f'{src}_h_', f'{kind}_h_'), rgb[:, ::-1] if left else rgb, a[:, ::-1] if left else a))
        with Pool(4) as pool: pool.map(put, jobs, chunksize=16)
        if kind != src:
            for p in glob.glob(f'{bd}/{src}_blegs*.png'): shutil.copy(p, p.replace(f'{src}_blegs', f'{kind}_blegs'))
        json.dump(dict(hat=design, cards=len(jobs), src=src), open(mark, 'w')); print('HAT', kind, design, len(jobs), 'cards', flush=True)
    if sheet: out.save(sheet)


if __name__ == '__main__': main()
