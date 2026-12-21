"""Costume pop (owner Dec 21 03:22Z "his characters pop, ours don't"; RICK_SET_LOOK_SPEC section 9, charpop.py: Rick costume
chroma p75 24.9 vs ours 16-21). Rick's costumes carry (1) a small repeating pattern in a darker/brighter tone of the base
cloth (scale, studs, weave, plaid, quilting), (2) black ink on every costume detail (belts, flaps, collars, buttons, rims),
(3) one saturated accent per character, (4) colours that contrast with the set (picked per shot: see set_contrast()).
This pass edits every torso card of a kind (<kind>_btop*.png: front, back, q, every _btop_y+NNN turn) in place, once
(costumepop.json in the folder records the kinds done). Faces are untouched (face whiteness = owner decision).
usage: python3 costumepop.py BODYDIR kind[,kind|all]"""
import os, sys, glob, json
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bodyturn import cloth_mask

INK = (49, 27, 41)
SAT, VAL = 1.30, 1.04            # cloth chroma lift toward Rick's p75
DETAIL_INK = 5                   # px, inner ink line (outline is ~15 px on the 800 px card; Rick inner lines are thinner)
PATTERN = {   # kind -> pattern (Rick: chainmail scale, studded quilt, plaid/tweed weave)
    'monk': 'weave', 'shopman': 'twill', 'teacher': 'oxford', 'postman': 'twill', 'soldier': 'studs', 'fishwife': 'knit',
    'archivist': 'tweed', 'guestW': 'dots', 'guestM': 'tweed', 'choirman': 'quilt', 'gent': 'twill', 'sailor': None,
    'girl': 'dots', 'girlF': 'check', 'kidS': 'check', 'boyF': 'check', 'boyL': 'check', 'grandma': 'check',
    'organbuilder': 'twill', 'singerM': 'quilt', 'singerW': 'dots', 'teen': 'check', 'womanS': 'dots'}
BELT_IF_PLAIN = True             # a costume with no drawn detail gets a belt + buckle (ink + accent), like Rick's soldiers
NO_BELT = {'shopman'}           # apron costume: the apron is the cloth, it needs no belt


def pattern_mask(kind, H, W, box):
    x0, y0 = box
    Y, X = np.mgrid[0:H, 0:W]; X = X - x0; Y = Y - y0
    p = PATTERN.get(kind, 'weave')
    m = np.zeros((H, W), np.float32)
    if p is None: return m, None
    if p in ('weave', 'knit'):
        s = 12 if p == 'weave' else 16
        m = (((X + Y) % s) < 2).astype(np.float32) * 0.6 + (((X - Y) % s) < 2).astype(np.float32) * 0.6
        if p == 'knit': m = (((X % 16) < 3) & (((Y + (X // 16) * 8) % 16) < 10)).astype(np.float32)
    elif p == 'tweed':
        rng = np.random.default_rng(7); n = rng.random((H // 3 + 1, W // 3 + 1)).astype(np.float32)
        n = cv2.resize(n, (W, H), interpolation=cv2.INTER_NEAREST)
        m = (n > 0.80).astype(np.float32) * 0.8 + ((((X + 2 * Y) % 22) < 2)).astype(np.float32) * 0.5
    elif p == 'oxford':
        m = ((X % 8) < 2).astype(np.float32) * 0.35 + ((Y % 8) < 2).astype(np.float32) * 0.35
    elif p == 'twill':
        m = (((X + Y) % 10) < 3).astype(np.float32) * 0.55
    elif p in ('dots', 'studs'):
        s = 26 if p == 'dots' else 30
        cx = (X + (Y // s % 2) * s // 2) % s - s / 2; cy = Y % s - s / 2
        m = ((cx ** 2 + cy ** 2) < (4.5 if p == 'dots' else 5.5) ** 2).astype(np.float32)
    elif p == 'check':
        s = 34
        m = (((X % s) < 6) | ((Y % s) < 6)).astype(np.float32) * 0.7 + ((((X % s) < 6) & ((Y % s) < 6))).astype(np.float32) * 0.3
    elif p == 'quilt':
        s = 34
        m = ((((X + Y) % s) < 3) | (((X - Y) % s) < 3)).astype(np.float32)
        cx = (X + Y) % s - s / 2; cy = (X - Y) % s - s / 2
        m = np.maximum(m, ((cx ** 2 + cy ** 2) < 16).astype(np.float32))   # a stud in each diamond (Rick #35 guard)
    return np.clip(m, 0, 1), p


def pop_card(rgba, kind, yaw=0, belt=None):
    """belt: True/False = the front card's choice, so a belt never appears or disappears on a turn; None = decide here.
    The buckle sits at the front of the body and moves with the turn (hidden from behind)."""
    out = rgba.copy().astype(np.float32)
    a = rgba[..., 3] > 128
    if not a.any(): return rgba
    H, W = a.shape
    inner = cv2.erode(a.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))) > 0
    rgb = rgba[..., :3].astype(np.float32)
    cloth = cloth_mask(rgb, inner) & inner
    lum = rgb.mean(2)
    detail = inner & ~cloth & (lum > 70)
    detail = cv2.morphologyEx(detail.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    ys, xs = np.nonzero(a)
    # (4-) plain costume: add a belt with a buckle at 72 % of the torso height
    if belt is None: belt = needs_belt(rgba, kind)
    if belt:
        y_b = int(ys.min() + 0.72 * (ys.max() - ys.min()))
        bm = inner & (np.abs(np.arange(H)[:, None] - y_b) < 13)
        out[bm, :3] = (92, 58, 40)
        r = np.nonzero(a[y_b])[0]; t = np.radians(yaw); cxm = int(r.mean() + (r[-1] - r[0]) / 2 * np.sin(t)); hb = int(17 * abs(np.cos(t))) + 1
        buck = np.zeros((H, W), bool)
        if np.cos(t) > 0.05: buck[y_b - 15:y_b + 16, max(0, cxm - hb):cxm + hb + 1] = True
        buck &= inner
        out[buck, :3] = (236, 190, 48)
        detail = detail | bm | buck
        cloth = cloth & ~detail
    # (1) cloth chroma lift
    c8 = np.clip(out[..., :3], 0, 255).astype(np.uint8)
    hsv = cv2.cvtColor(c8, cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 1] = np.where(cloth, np.clip(hsv[..., 1] * SAT, 0, 255), hsv[..., 1])
    hsv[..., 2] = np.where(cloth, np.clip(hsv[..., 2] * VAL, 0, 255), hsv[..., 2])
    out[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    # (2) pattern in a darker tone of the cloth (studs: gold = the accent)
    m, p = pattern_mask(kind, H, W, (xs.min(), ys.min()))
    if p:
        m = m * cloth
        if p == 'studs':
            out[m > 0.5, :3] = (226, 186, 70)
        else:
            k = 0.70 if p not in ('oxford',) else 0.82
            out[..., :3] = out[..., :3] * (1 - m[..., None] * (1 - k))
    # (3) black ink around every costume detail (belts, flaps, collars, buttons, badges)
    n, lab, st, _ = cv2.connectedComponentsWithStats(detail.astype(np.uint8), 8)
    ring = np.zeros((H, W), bool)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] < 40: continue
        d = lab == i
        ring |= (cv2.dilate(d.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * DETAIL_INK + 1,) * 2)) > 0) & ~d
    ring &= inner
    out[ring, :3] = INK
    # (4) one saturated accent: the most colourful detail gets a chroma lift
    if n > 1:
        best, bs = None, 0
        for i in range(1, n):
            if st[i, cv2.CC_STAT_AREA] < 150: continue
            col = out[lab == i][:, :3].mean(0); s = col.max() - col.min()
            if s > bs: best, bs = i, s
        if best is not None and bs > 30:
            d = lab == best
            c8 = np.clip(out[..., :3], 0, 255).astype(np.uint8)
            hsv = cv2.cvtColor(c8, cv2.COLOR_RGB2HSV).astype(np.float32)
            hsv[..., 1] = np.where(d, np.clip(hsv[..., 1] * 1.4, 0, 255), hsv[..., 1])
            out[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    return np.clip(out, 0, 255).astype(np.uint8)


def needs_belt(rgba, kind):
    """plain front (almost no drawn detail) -> the whole costume gets a belt, on every view"""
    a = rgba[..., 3] > 128; rgb = rgba[..., :3].astype(np.float32)
    inner = cv2.erode(a.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))) > 0
    d = inner & ~(cloth_mask(rgb, inner) & inner) & (rgb.mean(2) > 70)
    d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return bool(BELT_IF_PLAIN and kind not in NO_BELT and d.sum() < 0.02 * inner.sum())


def set_contrast(costume_rgb, set_rgb):
    """(4) pick-time check for a shot: costume vs the set behind it. Rick's pairs differ by >= 25 in L or >= 40 deg in hue.
    Returns (dL, dHue, ok)."""
    def lab(c): return cv2.cvtColor(np.uint8([[c]]), cv2.COLOR_RGB2LAB)[0, 0].astype(float)
    def hue(c): return cv2.cvtColor(np.uint8([[c]]), cv2.COLOR_RGB2HSV)[0, 0, 0] * 2.0
    dl = abs(lab(costume_rgb)[0] - lab(set_rgb)[0]) * 100 / 255
    dh = abs(hue(costume_rgb) - hue(set_rgb)); dh = min(dh, 360 - dh)
    return round(dl, 1), round(dh, 1), bool(dl >= 25 or dh >= 40)


def lift(rgba, f):
    """extra cloth chroma lift on an already-popped card (only the dominant cloth; details, ink and pattern-free greys stay)"""
    a = rgba[..., 3] > 128
    inner = cv2.erode(a.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))) > 0
    cloth = cloth_mask(rgba[..., :3].astype(np.float32), inner) & inner
    hsv = cv2.cvtColor(np.ascontiguousarray(rgba[..., :3]), cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 1] = np.where(cloth, np.clip(hsv[..., 1] * f, 0, 255), hsv[..., 1])
    out = rgba.copy(); out[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    return out


def normalize(rgba):
    """Rick costume fills are mid-value and clean (rick-pop REPORT s9, 13 characters: V 0.45-0.85, S 0.3-0.88, median about
    0.6 / 0.55). Moves the cloth's median V/S into that band, keeping its own shading and pattern; whites/greys (S < 0.12) keep
    their saturation."""
    a = rgba[..., 3] > 128
    inner = cv2.erode(a.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))) > 0
    cloth = cloth_mask(rgba[..., :3].astype(np.float32), inner) & inner
    if cloth.sum() < 500: return rgba, None
    hsv = cv2.cvtColor(np.ascontiguousarray(rgba[..., :3]), cv2.COLOR_RGB2HSV).astype(np.float32)
    v, sat = hsv[..., 2] / 255, hsv[..., 1] / 255
    mv, ms = float(np.median(v[cloth])), float(np.median(sat[cloth]))
    tv = min(max(mv, 0.38 if mv < 0.25 else 0.55), 0.82)       # black suits stay dark (V 0.38), others mid-value
    ts = ms if ms < 0.25 else min(max(ms, 0.40), 0.75)          # cream/white/grey cloth keeps its low saturation
    hsv[..., 2] = np.where(cloth, np.clip(v * tv / max(mv, 1e-3), 0, 1) * 255, hsv[..., 2])
    hsv[..., 1] = np.where(cloth, np.clip(sat * ts / max(ms, 1e-3), 0, 1) * 255, hsv[..., 1])
    out = rgba.copy(); out[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    return out, (round(mv, 2), round(ms, 2), round(tv, 2), round(ts, 2))


if __name__ == '__main__':
    d, ks = sys.argv[1], sys.argv[2]
    if '--normalize' in sys.argv:   # usage: costumepop.py BODYDIR all --normalize  (cloth median V/S into Rick's band)
        logp = os.path.join(d, 'costumepop.json'); done = json.load(open(logp))
        for k in (sorted(done) if ks == 'all' else ks.split(',')):
            ref = None
            for p in sorted(glob.glob(os.path.join(d, f'{k}_btop*.png'))):
                out, r = normalize(np.array(Image.open(p).convert('RGBA')))
                Image.fromarray(out).save(p)
                if p.endswith('_btop.png'): ref = r
            done[k]['vs_from_to'] = ref; print('NORM', k, ref, flush=True)
        json.dump(done, open(logp, 'w'), indent=1); sys.exit(0)
    if '--lift' in sys.argv:     # usage: costumepop.py BODYDIR all --lift 1.2  (recorded per kind as lift)
        f = float(sys.argv[sys.argv.index('--lift') + 1])
        logp = os.path.join(d, 'costumepop.json'); done = json.load(open(logp))
        for k in (sorted(done) if ks == 'all' else ks.split(',')):
            for p in sorted(glob.glob(os.path.join(d, f'{k}_btop*.png'))):
                Image.fromarray(lift(np.array(Image.open(p).convert('RGBA')), f)).save(p)
            done[k]['lift'] = round(done[k].get('lift', 1.0) * f, 3); print('LIFT', k, done[k], flush=True)
        json.dump(done, open(logp, 'w'), indent=1); sys.exit(0)
    if ks == 'all': ks = sorted({os.path.basename(p)[:-9] for p in glob.glob(os.path.join(d, '*_btop.png'))})
    else: ks = ks.split(',')
    logp = os.path.join(d, 'costumepop.json')
    done = json.load(open(logp)) if os.path.exists(logp) else {}
    for k in ks:
        if k in done: print('POP', k, 'already done'); continue
        fs = sorted(glob.glob(os.path.join(d, f'{k}_btop*.png')))
        from wrapcostume import yaw_of
        belt = needs_belt(np.array(Image.open(os.path.join(d, f'{k}_btop.png')).convert('RGBA')), k)
        for p in fs:
            Image.fromarray(pop_card(np.array(Image.open(p).convert('RGBA')), k, yaw_of(os.path.basename(p)) or 0, belt)).save(p)
        done[k] = dict(pattern=PATTERN.get(k, 'weave'), cards=len(fs))
        print('POP', k, done[k], flush=True)
    json.dump(done, open(logp, 'w'), indent=1)
