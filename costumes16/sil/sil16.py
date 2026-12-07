"""C16 garment silhouettes (Dec 7 2026, costume thread, fork F2). Rick varies the garment OUTLINE; our cast._sil gave every
character the same capsule. Select per character with cast.json "sil": capsule (default, unchanged) | tunic_flare | skirt_flare |
robe_ankle | robe_floor | dress_long | cape.  Optional "sil_hem" (hem row override, texture rows of 1100) and "cape" (rgb).

    import cast, sil16; sil16.apply(cast)          # monkeypatch; characters without "sil" are untouched

Numbers (C16_SILHOUETTE.md, by eye on 1080 frames, +-0.1 HW): widths are ratios to OUR capsule shoulder half-width w0 (the capsule's own mid bulge is 1.26 w0, so Rick's hem/mid ratios are applied on 1.26 w0), so the shoulder
(arm pivots, collar, head seat) is exactly the capsule's; only the outline below the chest changes. Hem rows place the floor at the
cast foot row (_my(1056) ~ 1006): legs visible below the hem match Rick's (tunic ~0.8 HH, robe_ankle ~0.45 HH, robe_floor/dress feet only).
"""
import math, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
# class -> (hem row, [(t, half-width ratio to shoulder w0)] along the side from the shoulder (t=0) to the hem (t=1), hem corner radius
#           as a share of the hem half-width, hem bulge rows (+ = convex), wavy hem amplitude rows)
CLASSES = {
 # Rick #22 t7 blue/green tunics: shoulder 0.79-0.94 HW, belt = shoulder, hem 0.97-1.09 HW (x1.16-1.23 shoulder), length 1.25-1.31 HW,
 # flare starts at the belt (~45 %), flat hem with small round corners; legs below ~0.8-1.1 HW
 'tunic_flare': dict(hem=660, prof=[(0, 1.00), (0.12, 1.18), (0.30, 1.26), (0.48, 1.26), (0.62, 1.34), (1.0, 1.52)], corner=0.14, bulge=6, wave=0),
 # Rick #22 t10 commander (brigandine + red skirt: hem 1.34 HW = x1.44 shoulder, length 1.39 HW) / #14 t42 guards (x1.29, 1.74 HW):
 # straight armour top to the belt at ~60 %, then a short skirt that kicks out; flat hem, sharp corners
 'skirt_flare': dict(hem=700, prof=[(0, 1.00), (0.12, 1.18), (0.30, 1.26), (0.56, 1.26), (0.595, 1.46), (1.0, 1.86)], corner=0.06, bulge=0, wave=0),
 # Rick #16 t14.5 priest: shoulder 0.74, mid 0.80, hem 0.87 HW (x1.18), length 1.82 HW, legs show ~0.5 HW; near-straight column
 'robe_ankle': dict(hem=820, prof=[(0, 1.00), (0.10, 1.18), (0.25, 1.26), (1.0, 1.48)], corner=0.20, bulge=4, wave=0),
 # Rick #14 t44.5 inventor / t26 emperor: shoulder 0.83, sash 0.91, hem ~1.05 HW (x1.27), length 2.1 HW, only the feet below the hem
 'robe_floor': dict(hem=975, prof=[(0, 1.00), (0.10, 1.18), (0.25, 1.26), (0.70, 1.42), (1.0, 1.62)], corner=0.12, bulge=2, wave=0),
 # v3 (Dec 7 21:30Z, C16 dress fork). MEASURED on Rick #10 t56/t58 wife (front) and t43 (3/4), #10 t25 yellow woman. Rick's long dress is a
 # CAPSULE BODICE over a near-straight skirt, not an A-line:
 #  - bodice 0.79-0.86 HW wide, band at 0.31-0.33 of neck->hem, rounded bodice bottom (inked across the skirt) at ~0.40;
 #  - skirt starts just inside the bodice (~0.96 of its width) and reaches only x1.03-1.14 of the bodice at the hem (0.85-0.95 HW);
 #  - neck->hem 2.2 HW, flat hem on the floor, legs hidden.
 # v1/v2 flared 1.20 -> 1.76 w0 (hem x1.47 of the bodice). 'bodice' builds the notch from a corner arc and _dress_body inks the arc.
 'dress_long': dict(hem=1012, prof=None, corner=0.07, bulge=0, wave=0,
                    bodice=dict(t=0.27, hw=1.15, r=0.70, skirt0=1.00, hem=1.22),
                    # v2 (Dec 7 C16 F-pat): Rick #10 t56 waist seam at 0.33 of the dress (collar->hem); traced v .32 drew the band at .335 of neck->hem (Rick .31)
                    # (cast maps v -> .07 + .93 v of the card), so detail/finish v is remapped piecewise: .32 -> .30, 0 and 1 fixed
                    vmap=[(0, 0), (0.32, 0.30), (1, 1)]),
 # Rick #17 t2 red king / teal king: ankle robe + a cape hung from the shoulders, falling behind and flaring to ~1.3-1.5 HW,
 # wavy hem just above the feet; cape in a darker cape colour, seen on both sides of the robe on a front card
 # C16 capsule_r (costume thread 20:05Z, MEASURED on F1's Rick torso masks: #12 t2, #24 t0, #07 t10, #21 t13, #12 t22, #22 t41, n=6 clean):
 # Rick's everyday torso is a straight-sided capsule, widest low (t .6-.9 = 1.00), .92-.96 through the chest, a round cap at the top
 # (.75-.90 at t .05) and a round bottom (.75-.95 at t .95); H/W 1.5-1.8. Ours was an egg: widest at mid, 58 % at the top row and
 # 67 % at the hem row. Same max width (1.25 w0) and shoulder cap, so arm pivots and the head seat do not move.
 'capsule_r': dict(hem=545, prof=[(0, 1.00), (0.06, 1.035), (0.12, 1.07), (0.2, 1.11), (0.3, 1.15), (0.45, 1.19), (0.65, 1.225), (0.85, 1.25), (1.0, 1.25)], corner=0.42, bulge=8, wave=0),   # v2 20:05Z: gentle ease out of the shoulder round (v1 jumped 13 % in t .08 = a visible step, Reykjavik sheet)
 'cape': dict(hem=900, prof=[(0, 1.00), (0.10, 1.18), (0.25, 1.26), (1.0, 1.42)], corner=0.2, bulge=4, wave=0,
              cape=dict(hem=960, prof=[(0, 1.10), (0.15, 1.40), (1.0, 2.30)], corner=0.0, bulge=0, wave=14)),
}
_CUR = [None]

def _bodice_geom(y0, w0, R_, spec, hem=None):
    """dress_long: capsule bodice (corner arc) over a straight skirt. Returns (prof, arc points right side, y of the bodice bottom)."""
    y1 = hem or spec['hem']; ys0 = y0 + R_; L = y1 - ys0; B = spec['bodice']
    yb = ys0 + B['t'] * L; hb = B['hw'] * w0; r = B['r'] * w0; ws0 = B['skirt0'] * w0
    base = [(0, 1.00), (0.06, 1.035), (0.12, 1.07), (0.2, 1.11), (min(B['t'] - 0.02, 0.26), B['hw'] - 0.01), (B['t'], B['hw'])]
    arc = []
    for i in range(1, 25):                                         # bodice corner, from the side down to the bottom
        a = math.radians(i * 90 / 24); x = hb - r + r * math.cos(a); y = yb + r * math.sin(a); arc.append((x, y))
    prof = list(base)
    for x, y in arc:
        if x < ws0: break
        prof.append(((y - ys0) / L, x / w0))
    tj = prof[-1][0] + 0.004
    prof.append((tj, ws0 / w0)); prof.append((1.0, B['hem']))
    return prof, arc, yb + r

def _outline(y0, w0, R_, spec, hem=None):
    """closed outline (cast space, centre x=400): capsule shoulder cap, then the class profile down to the hem"""
    y1 = hem or spec['hem']; prof = spec['prof'] if not spec.get('bodice') else _bodice_geom(y0, w0, R_, spec, hem)[0]
    ts = [p[0] for p in prof]; ws = [p[1] for p in prof]
    ys0 = y0 + R_                                   # sides start where the shoulder arc ends (as in the capsule)
    def hw(y):
        t = min(1, max(0, (y - ys0) / (y1 - ys0))); return w0 * float(np.interp(t, ts, ws))
    wh = hw(y1); rc = spec['corner'] * wh; right = []
    # shoulder cap (same arcs as cast._sil)
    for i in range(0, 13):
        a = math.radians(270 + i * 7.5); right.append((400 + w0 - R_ + R_ * math.cos(a), y0 + R_ + R_ * math.sin(a)))
    n = 160 if spec.get('bodice') else 40
    for i in range(1, n + 1):
        y = ys0 + (y1 - rc - ys0) * i / n; right.append((400 + hw(y) * (1 if i else 1), y))
    for i in range(1, 9):                           # hem corner
        a = math.radians(i * 90 / 8); right.append((400 + wh - rc + rc * math.cos(a), y1 - rc + rc * math.sin(a)))
    hem = []
    m = 48
    for i in range(1, m):                           # hem right -> left
        u = 1 - 2 * i / m; x = 400 + (wh - rc) * u
        y = y1 + spec['bulge'] * (1 - u * u) + spec['wave'] * math.sin(u * math.pi * 3.5) * (abs(u) ** 0.5)
        hem.append((x, y))
    left = [(800 - x, y) for x, y in reversed(right)]
    top = [(400 - w0 + R_, y0), (400 + w0 - R_, y0)]
    return top + right + hem + left, y1, wh

W16_K = {'tall': 1.12, 'short': 1.04, 'round': 0.97}   # SIL16W: widths to Rick's medians (regular .74, slim .63, round .905 HW widest)
W16_R = 0.40                # SIL16W: shoulder cap radius 0.85 -> 0.40 w0 (squarer shoulder; Rick shoulder row = 0.85 of the widest)
CLASSES['capsule_w'] = dict(hem=545, prof=[(0, 1.00), (0.06, 1.06), (0.15, 1.12), (0.28, 1.17), (0.42, 1.20), (0.6, 1.21), (1.0, 1.21)],
                            corner=0.42, bulge=8, wave=0)   # SIL16W: straight-sided below ~40 % (Rick regular mid = widest)

def make_sil(orig):
    def _sil(kind):
        pts, y0, w0, w1, y1 = orig(kind)
        nm = _CUR[0]; c = _C[0].get(nm, {}) if nm else {}
        import os as _o
        cls = c.get('sil', 'capsule_r' if _o.environ.get('SIL16CAP') == '1' else 'capsule')
        if cls not in CLASSES: return pts, y0, w0, w1, y1
        R_ = int(w0 * 0.85); spec = CLASSES[cls]
        if _o.environ.get('SIL16W') in ('1', 'shoulder') and cls in ('capsule_r', 'capsule'):
            # C16 torso width (audit/C16_TORSO_WIDTH.md, n=20 front Rick figures, 11 videos): Rick's shoulders are square
            # (shoulder row = 0.85 of the widest) and his regular torso is straight-sided (mid = widest = .74-.75 HW).
            w0 = int(round(w0 * (W16_K.get(kind, 1.0) if _o.environ.get('SIL16W') == '1' else 1.0))); R_ = int(w0 * W16_R)   # SIL16W=shoulder: square shoulders + straight sides only, widths unchanged (rvk6 renders already match Rick widest/chest, C16_PROPORTIONS); spec = CLASSES['capsule_w']
        if cls == 'cape':                           # union outline (robe + cape) so the cape travels with the torso card
            cp, cy1, cwh = _outline(y0, w0, R_, spec['cape'], c.get('cape_hem'))
            return cp, y0, w0, int(cwh), cy1
        P, Y1, WH = _outline(y0, w0, R_, spec, c.get('sil_hem'))
        return P, y0, w0, int(WH), Y1
    return _sil
_C = [None]

def _wrap(fn):
    def w(name, *a, **k):
        prev = _CUR[0]; _CUR[0] = name
        try: return fn(name, *a, **k)
        finally: _CUR[0] = prev
    w.__name__ = fn.__name__; return w

def _cape_body(cast, orig_body):
    """cape class: body() filled the union outline with the coat; repaint the cape-only area in the cape colour (cel-shaded, folds)
    and ink the robe outline over it."""
    def body(name, *a, **k):
        im = orig_body(name, *a, **k); c = cast.C[name]
        if c.get('sil') != 'cape': return im
        kind = c.get('body', 'tall'); pts, y0, w0, w1, y1 = cast._sil(kind)
        R_ = int(w0 * 0.85); robe, ry1, rwh = _outline(y0, w0, R_, CLASSES['cape'], c.get('sil_hem'))
        S = cast.SS; W, H = 800 * S, cast.H1 * S
        big = im.resize((W, H), Image.LANCZOS)
        um = Image.new('L', (W, H), 0); ImageDraw.Draw(um).polygon([(x * S, cast._my(y) * S if False else y * S) for x, y in pts], fill=255)
        um = um.filter(ImageFilter.MinFilter(2 * cast.BOUT * S // 2 + 1))
        rm = Image.new('L', (W, H), 0); ImageDraw.Draw(rm).polygon([(x * S, y * S) for x, y in robe], fill=255)
        cm = ImageChops.subtract(um, rm)
        cc = tuple(c.get('cape', [int(v * 0.72) for v in c['coat'][:3]]))
        lay = Image.new('RGBA', (W, H), cc + (255,)); d = ImageDraw.Draw(lay)
        sh = tuple(int(v * 0.70) for v in cc) + (255,)
        for sx in (-1, 1):                          # inner shadow next to the robe + two long fold lines per side
            d.polygon([(400 * S + sx * (rwh - 10) * S, (y0 + 160) * S), (400 * S + sx * (rwh + 40) * S, (y0 + 160) * S),
                       (400 * S + sx * (rwh + 90) * S, ry1 * S + 60 * S), (400 * S + sx * (rwh - 10) * S, ry1 * S + 60 * S)], fill=sh)
            for f in (0.45, 0.75):
                x0 = 400 + sx * (w0 * 1.08 + (w0 * 1.95 - w0 * 1.08) * f * 0.3); x1 = 400 + sx * (w0 * 1.95 * (0.62 + 0.3 * f))
                d.line([(x0 * S, (y0 + 200) * S), (x1 * S, (y1 - 30) * S)], fill=tuple(int(v * 0.6) for v in cc) + (255,), width=5 * S)
        big.paste(lay, (0, 0), cm)
        d = ImageDraw.Draw(big)
        d.line([(x * S, y * S) for x, y in robe + robe[:1]], fill=cast.K, width=int(cast.BOUT * S * 0.85), joint='curve')
        return big.resize(im.size, Image.LANCZOS)
    return body

def _dress_body(cast, orig_body):
    """dress_long: ink the rounded bodice bottom across the skirt (Rick #10 wife) so it reads as a capsule bodice over a skirt."""
    def body(name, *a, **k):
        im = orig_body(name, *a, **k); c = cast.C[name]
        if c.get('sil') != 'dress_long': return im
        kind = c.get('body', 'tall'); pts, y0, w0, w1, y1 = cast._sil(kind)
        R_ = int(w0 * 0.85); spec = CLASSES['dress_long']; prof, arc, ybot = _bodice_geom(y0, w0, R_, spec, c.get('sil_hem'))
        S = cast.SS; W, H = im.size[0] * S, im.size[1] * S
        if im.size[0] != 800: return im                              # only the front card geometry (turned cards keep the outline only)
        big = im.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(big)
        line = [(400 - x, y) for x, y in arc] + [(400 + x, y) for x, y in reversed(arc)]   # left corner down, flat bottom, right corner up
        view = c.get('_view16')
        if view in ('qL', 'qR'):
            # Dec 7 (Rick #10 t43, 3/4): the rounded bodice bottom is not drawn at all on a 3/4 card; only the straight waist band
            # (an outfit detail, remapped by view16) and the skirt seam show.
            return im
        if view in ('sL', 'sR'):
            # slight turn: the arc follows view16's centre-line map and its far half fades out (no Rick slight-view dress frame;
            # INFERRED from the 3/4 grammar: far details compress, then vanish)
            import sys as _s; _s.path.insert(0, '/home/user/mm/costumes16/views'); import view16 as V
            cc = V.CENTRE[view]; hw = max(abs(x - 400) for x, y in line) or 1; far_left = cc < 0.5
            pts = []
            for x, y in line:
                u = (x - 400 + hw) / (2 * hw); un = V._umap(u, cc)
                far = (u < 0.5) if far_left else (u > 0.5)
                pts.append((400 + (2 * un - 1) * hw * 1.04, y, far and y < ybot - 3))   # far corner dropped, flat bottom kept
            seg = [(x, y) for x, y, gone in pts if not gone]
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).line([(x * S, y * S) for x, y in seg], fill=cast.K, width=int(cast.BOUT * S * 0.75), joint='curve')
            m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in cast._sil(kind)[0]], fill=255)   # stays inside the (view-patched) outline
            lay.putalpha(ImageChops.multiply(lay.getchannel('A'), m)); big.alpha_composite(lay)
            return big.resize(im.size, Image.LANCZOS)
        d.line([(x * S, y * S) for x, y in line], fill=cast.K, width=int(cast.BOUT * S * 0.75), joint='curve')
        return big.resize(im.size, Image.LANCZOS)
    return body

def _vmap_pts(of, vm):
    import copy
    ts = [a for a, b in vm]; vs = [b for a, b in vm]; f = lambda v: float(np.interp(v, ts, vs)) if 0 <= v <= 1 else v
    o = copy.deepcopy(of)
    def pts(lst):
        for q in lst: q[1] = f(q[1])
    for d in o.get('details', []):
        for k in ('poly', 'line', 'fold'):
            if k in d: pts(d[k])
        if 'dot' in d: d['dot'] = [d['dot'][0], f(d['dot'][1])]
        if isinstance(d.get('region'), list): pts(d['region'])
    fin = o.get('finish')
    if isinstance(fin, dict):
        for a in fin.get('add', []):
            if 'fold' in a: pts(a['fold'])
            if isinstance(a.get('region'), list): pts(a['region'])
    return o

def _vmap_outfits(cast):
    """classes with 'vmap' remap the v of the current character's Rick outfit (details + finish) when cast asks for it"""
    try: import expressions as X
    except ImportError: return
    if getattr(X, '_sil16_vmap', False): return
    orig = X.rick_outfit
    try:
        sys.path.insert(0, '/home/user/mm/costumes16/outfits'); import stitch16 as _ST   # dashed stitching ('stitch' on a poly), Dec 7
    except ImportError:
        _ST = None
    def rick_outfit(c):
        of = orig(c)
        cls = CLASSES.get(c.get('sil', '')) if of else None
        if cls and 'vmap' in cls and not of.get('_vmapped'):
            of = _vmap_pts(of, cls['vmap']); of['_vmapped'] = True
        return _ST.expand(of) if (_ST and of) else of
    X.rick_outfit = rick_outfit; X._sil16_vmap = True

def apply(cast):
    """monkeypatch cast: _sil reads the current character's "sil"; every name-first card function sets the current character"""
    if getattr(cast, '_sil16', False): return cast
    _C[0] = cast.C
    cast._sil = make_sil(cast._sil)
    for fn in ('body', 'split_body', 'run_legs', 'turned_legs', 'walk_legs', 'walk2_legs', 'turn_top', 'bodysit'):
        if hasattr(cast, fn): setattr(cast, fn, _wrap(getattr(cast, fn)))
    cast.body = _wrap(_dress_body(cast, _cape_body(cast, cast.body)))
    _vmap_outfits(cast)
    cast._sil16 = True
    return cast

# RULE 674 (owner-approved Dec 7 21:24Z): torso chin-to-hem 0.90 HW by raising the hem. The capsule classes carry their own hem,
# which overrides cast.HEMY (Reykjavik 21:41Z), so set it here too when HEM674 is given (default 480 when RULE674=1).
import os as _o674
_h674 = _o674.environ.get('HEM674') or ('480' if _o674.environ.get('RULE674') == '1' else None)
if _h674:
    for _k in ('capsule_r', 'capsule_w'):
        if _k in CLASSES: CLASSES[_k]['hem'] = int(_h674)
