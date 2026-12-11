"""C16 Rick facial hair library (owner 02:23Z Dec 8: "copy facial hair options that Rick has exactly ... Copy it 100%").
30 styles from the census of all 24 Rick videos (/home/user/fh_census, census_sheet.jpg). 27 are auto-traced from Rick's own frame
(trace16.py -> fh_c16_auto.json: layered polygons, ink + fill + comb/highlight layers), 3 occluded beards by hand (hand16.py).
Use: cast.json character key "fh16": "<style>" (or env FH16=<style> for tests). FH16ON=1 or apply(cast, force=True) wraps cast.head().
Placement (Rick's own placement, kept clear of the expression per owner Dec 5 10:33Z):
  stache      bottom sits Rick's own gap above the face's mouth top, centred on the mouth; mouth slides down (<=70 px) if the
              moustache cannot fit under the eyes (Rick's moustached faces carry the mouth lower), then squash to >= 0.7
  chin        beards: head geometry (chin = 932), the face's mouth is redrawn on top
  under_mouth beard top = mouth bottom
  stubble     dots on the jaw, mouth on top
3/4 faces: the piece is foreshortened by the eye spacing and rotated with the eye line, centred on the (slid) mouth."""
import os, json, math
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = {}
def load():
    if LIB: return LIB
    LIB.update(json.load(open(os.path.join(HERE, 'fh_c16_auto.json'))))
    import importlib.util as u
    s = u.spec_from_file_location('hand16', os.path.join(HERE, 'hand16.py')); m = u.module_from_spec(s); s.loader.exec_module(m)
    LIB.update(m.build())
    for k, v in LIB.items():
        if v.get('cls') == 'beard': v['cls'] = 'chin'
    return LIB
STYLES = lambda: sorted(load())

def _draw(st, W, H, ox, oy, fsx=1.0, ang=0.0, sy=1.0, K=(50, 28, 42), ss=2):
    """render style st with anchor at (ox, oy); returns RGBA W x H"""
    big = Image.new('RGBA', (W * ss, H * ss), (0, 0, 0, 0))
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(p):
        x, y = p[0] * fsx, p[1] * sy
        return ((ox + x * ca - y * sa) * ss, (oy + x * sa + y * ca) * ss)
    for ly in st['layers']:
        m = Image.new('L', big.size, 0); d = ImageDraw.Draw(m)
        for p in ly['polys']:
            if not p['hole']: d.polygon([T(q) for q in p['pts']], fill=255)
        for p in ly['polys']:
            if p['hole']: d.polygon([T(q) for q in p['pts']], fill=0)
        col = tuple(K[:3]) if ly['fill'] == 'K' else tuple(ly['fill'][:3])
        big.paste(col + (255,), (0, 0), m)
        if ly.get('ink'):
            dd = ImageDraw.Draw(big)
            for p in ly['polys']:
                P = [T(q) for q in p['pts']]; dd.line(P + P[:1], fill=tuple(K[:3]) + (255,), width=int(ly['ink'] * ss), joint='curve')
    if st.get('lines'):
        # strands are clipped to the first layer's shape
        cm = Image.new('L', big.size, 0); d = ImageDraw.Draw(cm)
        for p in st['layers'][0]['polys']:
            if not p['hole']: d.polygon([T(q) for q in p['pts']], fill=255)
        ln = Image.new('RGBA', big.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(ln)
        for l in st['lines']: dl.line([T(q) for q in l['pts']], fill=tuple(l['col']) + (255,), width=int(l['w'] * ss), joint='curve')
        a = np.minimum(np.array(ln.getchannel('A')), np.array(cm)); ln.putalpha(Image.fromarray(a)); big.alpha_composite(ln)
    return big.resize((W, H), Image.LANCZOS)

def features(im, PT):
    """mouth mask/box, eye boxes and ink colour, read from the finished head texture (works for traced, drawn and glasses faces)"""
    import cv2
    a = np.array(im).astype(int); H, W = a.shape[:2]
    L = a[..., :3].mean(2); op = a[..., 3] > 200
    yy, xx = np.mgrid[:H, :W]; r = np.hypot(xx - 512, yy - (PT + 527))
    dark = (L < 110) & op & (r < 340)
    n, lab, st, cen = cv2.connectedComponentsWithStats(dark.astype(np.uint8))
    ink = tuple(int(v) for v in np.median(a[PT + 905:PT + 925, 500:525, :3].reshape(-1, 3), 0))
    mouth = [i for i in range(1, n) if st[i, 1] >= PT + 640 and st[i, 2] < 470 and st[i, 3] < 230 and st[i, 4] > 150]
    eyes = sorted([i for i in range(1, n) if PT + 470 < cen[i][1] < PT + 660 and st[i, 4] > 700 and st[i, 2] < 260], key=lambda i: -st[i, 4])[:2]
    M = np.isin(lab, mouth) if mouth else None
    mb = None
    if M is not None:
        ys, xs = np.nonzero(M); mb = [xs.min(), ys.min(), xs.max(), ys.max()]
        # the mouth's own interior (teeth, tongue): non-skin pixels inside its box
        sk = np.median(a[PT + 600:PT + 640, 380:420, :3].reshape(-1, 3), 0)
        box = np.zeros_like(M); box[mb[1]:mb[3] + 1, mb[0]:mb[2] + 1] = True
        M = M | (box & (np.abs(a[..., :3] - sk).sum(2) > 60) & op)
        M = cv2.dilate(M.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    E = [(st[i, 0], st[i, 1], st[i, 0] + st[i, 2], st[i, 1] + st[i, 3], cen[i][0], cen[i][1]) for i in eyes]
    return dict(M=M, mb=mb, eyes=sorted(E, key=lambda e: e[4]), ink=ink)

def put(im, name, PT, front_dx=None):
    """draw style `name` onto a finished head texture (RGBA, head disc at PT)"""
    import cv2
    st = load()[name]; W, H = im.size; F = features(im, PT); cls = st['cls']
    out = im.copy()
    fsx, ang = 1.0, 0.0
    if len(F['eyes']) == 2:
        (_, _, _, _, x1, y1), (_, _, _, _, x2, y2) = F['eyes']
        ang = max(-25, min(25, math.degrees(math.atan2(y2 - y1, x2 - x1))))
        if front_dx: fsx = max(0.65, min(1.0, (x2 - x1) / front_dx))
    M, mb = F['M'], F['mb']
    if mb is None: mb = [450, PT + 706, 575, PT + 733]
    ML = None   # the mouth's own pixels, at their final place
    if M is not None: ML = Image.fromarray(np.dstack([np.array(im)[..., :3], (M * 255).astype(np.uint8)]).astype(np.uint8))
    mx = (mb[0] + mb[2]) / 2.0
    eyeb = max(e[3] for e in F['eyes']) if F['eyes'] else PT + 620
    eyeb = max(eyeb, PT + 650)   # round 3: face2 lid/arc eyes can miss the area filter; never let a moustache climb onto the eyes
    sy = 1.0
    if cls == 'stache':
        h = st['h']; gap = st['gap'] if st.get('gap') is not None else 6.0
        gap = max(gap, -0.35 * h) if h >= 45 else max(gap, 10.0)   # a covering moustache may overlap the mouth top; the mouth is redrawn over it
        need = (eyeb + 14) - (mb[1] - gap - h)
        if need > 0 and M is not None:
            mdy = int(min(110, need, PT + 870 - mb[3]))
            if mdy > 0:   # Rick's moustached faces carry the mouth lower: slide the mouth down
                rgb = cv2.inpaint(np.ascontiguousarray(np.array(out)[..., :3]).astype(np.uint8), M.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA)
                base = np.array(out); base[..., :3] = np.where(M[..., None], rgb, base[..., :3]); out = Image.fromarray(base)
                sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.alpha_composite(ML, (0, mdy)); ML = sh; out.alpha_composite(ML)
                mb = [mb[0], mb[1] + mdy, mb[2], mb[3] + mdy]; need -= mdy
        if need > 0: sy = max(0.6, 1 - need / h)
        layer = _draw(st, W, H, mx, mb[1] - gap, fsx, ang, sy, F['ink'])
    elif cls == 'jaw':
        layer = _draw(jaw_style(st, mb, mx, PT), W, H, 0, 0, 1.0, 0.0, 1.0, F['ink'])
    elif cls == 'under_mouth':
        layer = _draw(st, W, H, mx, max(PT + 741, mb[3] + 6) if st.get('h', 999) < 200 else PT + 741, fsx, ang, 1.0, F['ink'])   # resting mouth line: an open mouth drops over it
    else:   # chin / stubble: head geometry; slides a little with the face on a turn
        dx = (mx - 512) * 0.5 if abs(mx - 512) > 25 else 0
        layer = _draw(st, W, H, dx, PT, fsx, 0.0, 1.0, F['ink'])
    out.alpha_composite(layer)
    if ML is not None and not st.get('own_mouth'): out.alpha_composite(ML)   # the expression wins: the mouth is redrawn over any hair that reaches it
    return out

def jaw_style(sp, mb, mx, PT, HW=811.0):
    """Rick beards start right under the mouth: top edge at the mouth bottom (+ sp['top'] HW), across the face to the disc outline,
    round the jaw, hanging sp['depth'] HW below the chin. On a 3/4 face the hanging part follows the mouth toward the turned side."""
    import random
    cx, cy, R = 512.0, PT + 527.0, 0.47 * HW; chin = PT + 932.0
    ty = PT + 740 + sp.get('top', 0.02) * HW   # the face's resting mouth line (an open shout mouth drops into the beard, as in Rick #22 0:10)
    a = math.degrees(math.asin(max(-1, min(1, (ty - cy) / R))))
    sh = (mx - 512) * 0.8
    d = sp['depth'] * HW; tip = sp.get('tip', 0) * HW; fz = sp.get('fuzz', 0) * HW; rr = random.Random(sp.get('seed', 1))
    w = R * math.cos(math.radians(a))   # face half-width at the mouth line
    # Rick's beard silhouettes (#22 0:10/0:41, #03 0:12, #17 0:42, #25 0:55): top edge a shallow arc under the mouth rising toward the
    # ears, sides nearly straight down (slight taper), rounded or pointed bottom d below the chin; it follows the mouth on a 3/4 turn
    topc = [(cx + u * w, ty - 0.06 * HW * abs(u) ** 2) for u in np.linspace(-1, 1, 9)]
    yb = chin + 0.45 * d
    bot = []
    for i, u in enumerate(np.linspace(1, -1, 17)):
        y = yb + (chin + d - yb) * (1 - abs(u) ** 2.2) + (tip if abs(u) < 0.07 else 0)
        y += (fz if i % 2 else -0.4 * fz) + rr.uniform(-.3, .3) * fz
        bot.append((cx + sh * (1 - abs(u)) + u * w * 0.9, y))
    P = topc + [(cx + w * 0.97, (ty + yb) / 2)] + bot + [(cx - w * 0.97, (ty + yb) / 2)]
    st = dict(layers=[dict(fill=sp['fill'], ink=sp.get('ink', 0), polys=[dict(pts=[list(p) for p in P], hole=False)])], lines=[])
    if sp.get('strands'):
        s_ = sp['strands']
        for x in s_['xs']: st['lines'].append(dict(col=s_['col'], w=s_['w'], pts=[[cx + x * HW + sh * 0.6, ty + 0.06 * HW], [cx + x * HW * 0.85 + sh * 0.8, chin + s_['len'] * HW]]))
    if sp.get('hatch'):
        s_ = sp['hatch']; rh = random.Random(31)
        for _ in range(s_['n']):
            x = cx + rh.uniform(-.38, .38) * HW + sh * 0.6; y = rh.uniform(ty + 0.05 * HW, chin + 0.15 * HW)
            st['lines'].append(dict(col=s_['col'], w=s_['w'], pts=[[x, y], [x + 0.02 * HW, y + 0.07 * HW]]))
    return st

def need_bottom(name):
    """texture rows needed below the 1024 head square"""
    st = load().get(name)
    if st and st['cls'] in ('jaw', 'under_mouth'): return int(st.get('depth', 0.45) * 811 + 60)
    if not st or st['cls'] not in ('chin', 'stubble'): return 0
    ys = [q[1] for l in st['layers'] for p in l['polys'] for q in p['pts']]
    return int(max(0, max(ys) - 1024 + 30))

def apply(cast, force=False):
    if getattr(cast, '_FH16', False): return
    if not force and os.environ.get('FH16ON') != '1' and not os.environ.get('FH16'): return
    X = cast.X; orig = cast.head; opads = X.pads; load()
    def style(c): return os.environ.get('FH16') or c.get('fh16')
    def pads(c):
        t, b = opads(c); s = style(c)
        return (t, max(b, need_bottom(s))) if s in LIB else (t, b)
    def head(name, fk, **kw):
        # face2 probes (P={'only': ...}) pass straight through; any other P (eyeline look cards: P={'look': ...}) keeps the
        # moustache (Dec 11 fix: v6 S12 gent lost his approved handlebar because lookcards passed P and skipped fh16)
        if kw and (set(kw) != {'P'} or 'only' in (kw.get('P') or {})): return orig(name, fk, **kw)
        c = cast.C[name]; s = style(c); spec = c['faces'].get(fk, ['', '', '', '']); ex = spec[3] if len(spec) > 3 else ''
        if s not in LIB or 'backview' in ex or 'back3q' in ex: return orig(name, fk, **kw)
        keep = {k: c.pop(k) for k in ('fhair', 'mustache', 'stache_small', 'stubble', 'beard') if k in c}
        of = X.rick_outfit(c); rc = X.rick_char(c); sv = []
        for D_ in (of, rc):
            if D_ and D_.get('fh'): sv.append((D_, D_['fh'])); D_['fh'] = []
        X.pads = opads
        try: im = orig(name, fk, **kw)
        finally:
            X.pads = pads; c.update(keep)
            for D_, v in sv: D_['fh'] = v
        PT, PB = opads(c)
        if im.height == 1024: PT = 0
        nb = pads(c)[1]; Hn = PT + 1024 + max(nb, im.height - PT - 1024)
        if Hn != im.height:
            big = Image.new('RGBA', (1024, Hn), (0, 0, 0, 0)); big.alpha_composite(im, (0, 0)); im = big
        return put(im, s, PT, getattr(cast, 'FRONT_EYE_DX', None))
    X.pads = pads; cast.head = head; cast._FH16 = True
