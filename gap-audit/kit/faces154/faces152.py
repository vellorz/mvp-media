"""faces152 (G154 face redraw): patch on top of /root/cc/src/cast.py. Does not edit cast.py or rick_face_traces.json.

    import cast, faces152; faces152.apply(cast)          # then cast.head(name, fk) as usual

What apply() changes (all in memory, on cast.TRACES and cast.C):
  1. RAISE: every traced face's polys move up DY px (0.046 W). Re-measured on square Rick crops (G154): eye line 0.479 W above the
     chin (n=285, IQR 0.460-0.502); ours 0.432 W. G152's 0.579 was inflated by non-square crop resizing (box aspect 1.26).
  2. THICKEN: thin ink lines are dilated to Rick's (re-measured) strokes: brows 0.042 W, eye arcs 0.028 W drawn (= 0.033 by
     parse.py, Rick's yardstick), mouth lines 0.041 W. Filled shapes (dots, lids, lens mouths, rings) are left as they are.
  3. CLOSED EYES: flat dashes in closed-eye faces are replaced by a down-sagging lid curve (0.18 W box, sag 0.018 W, stroke 0.033 W).
     blink is rebuilt from neutral (same brows/mouth, lids shut); new blink_half = neutral with the upper half of each eye lidded.
  4. NEW FACES (teacher by default, every angle): deadpan_tick, hmm_curly, grin_closed_teeth, laugh_squeeze, fired_up, dot_sweat,
     talk_lens, talk_D, talk_o, talk_teeth, talk_pursed, blink_half.
Units: W = head skin width on the 1024 card = 754 px. Eye line of the new cards = neutral's after the raise (~y 543).
  5. HAIR CLEARANCE: cast.head is wrapped; a brow the raise pushed under a character's hair/hat is moved back down (at most DY).
"""
import copy, math
import numpy as np, cv2
from PIL import Image, ImageDraw

W = 754.0                      # teacher card head (skin) width, px (parse.py on teacher_h_neutral@F)
DY = 35                        # feature raise, px (0.046 W = Rick 0.479 - ours 0.432, medians; see G154)
TGT = {'brow': 0.042, 'eye': 0.028, 'mouth': 0.041}   # strokes as fraction of W; eye 0.028 drawn = 0.033 by parse.py (Rick arcs 0.033 by the same yardstick)
LID_W, LID_SAG, LID_ST = 0.148, 0.018, 0.033   # centreline width (+ caps = 0.18 W box), sag, stroke
EY = 543                       # eye line of new cards (neutral after the raise)
EX = 105                       # eye centre offset from x=512 (neutral trace eyes: 416 / 625)
CX = 512
MAROON = (58, 20, 24); TONGUE = (200, 80, 90); PINK = (214, 110, 120); SWEATC = (120, 190, 255)
CLOSED_FACES = ('content', 'closed_annoyed', 'sigh', 'asleep', 'smug_laugh')
S = 2                          # raster supersampling for poly <-> mask

def w(f): return f * W

# ---------- poly / mask helpers ----------
def _mask_of(polys, shape=(1024, 1024)):
    m = Image.new('L', (shape[1] * S, shape[0] * S), 0); d = ImageDraw.Draw(m)
    for p in polys: d.polygon([(q[0] * S, q[1] * S) for q in p['pts']], fill=255)
    return np.array(m)

def _polys_of(mask, fill, z=2, min_area=30):
    cs, _ = cv2.findContours((mask > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    out = []
    for c in cs:
        if cv2.contourArea(c) < min_area * S * S: continue
        c = cv2.approxPolyDP(c, 0.6, True)
        out.append(dict(fill=fill, z=z, pts=[[float(x) / S, float(y) / S] for x, y in c[:, 0, :]]))
    return out

def _thick(mask):   # thickest point of a mask, card px
    if mask.max() == 0: return 0.0
    return 2 * float(cv2.distanceTransform((mask > 127).astype(np.uint8), cv2.DIST_L2, 5).max()) / S

def _dilate(mask, r):
    k = max(1, int(round(r * S)))
    return cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))

def _info(p):
    xs = [q[0] for q in p['pts']]; ys = [q[1] for q in p['pts']]
    return dict(cx=sum(xs) / len(xs), cy=sum(ys) / len(ys), x0=min(xs), x1=max(xs), y0=min(ys), y1=max(ys), w=max(xs) - min(xs), h=max(ys) - min(ys))

def _canvas():
    m = Image.new('L', (1024 * S, 1024 * S), 0); return m, ImageDraw.Draw(m)

def _s(pts): return [(x * S, y * S) for x, y in pts]

def _stroke(pts, st):
    """mask of a round-capped polyline (card px)"""
    m, d = _canvas(); P = _s(pts); r = st * S / 2
    d.line(P, fill=255, width=int(round(st * S)), joint='curve')
    for x, y in (P[0], P[-1]): d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return np.array(m)

def _ellipse(cx, cy, rx, ry):
    m, d = _canvas(); d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=255); return np.array(m)

def _poly(pts):
    m, d = _canvas(); d.polygon(_s(pts), fill=255); return np.array(m)

def _erode(mask, r):
    k = max(1, int(round(r * S)))
    return cv2.erode(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))

def K(mask): return _polys_of(mask, 'K')
def C(mask, rgb): return _polys_of(mask, list(rgb))

# ---------- trace surgery ----------
def _eye_line(cast, t):
    return cast._classify(t)[1]

def _split(cast, t):
    """-> (brows, eyes, mouth, other) lists of polys, by position against the eye line"""
    eyes, ey, mouth = cast._classify(t); mid = set(id(p) for p in mouth)
    eyeids = set(id(e[0]) for e in eyes)
    B, E, M, O = [], [], [], []
    for p in t['polys']:
        i = _info(p)
        if id(p) in mid: M.append(p)
        elif id(p) in eyeids: E.append(p)
        elif i['cy'] < ey - 45 and i['w'] > 2.2 * i['h']: B.append(p)
        elif abs(i['cy'] - ey) <= 60: E.append(p)
        else: O.append(p)
    # duplicates (z 0 and z 2 copies) of an eye are eyes too
    ekeys = set((round(_info(p)['cx']), round(_info(p)['cy'])) for p in E)
    for L in (B, O):
        for p in list(L):
            if (round(_info(p)['cx']), round(_info(p)['cy'])) in ekeys and p['fill'] == 'K' and L is O: L.remove(p); E.append(p)
    return B, E, M, O, ey

def _thicken(cast, t):
    B, E, M, O, ey = _split(cast, t)
    role = {}
    for p in B: role[id(p)] = 'brow'
    for p in E: role[id(p)] = 'eye'
    for p in M: role[id(p)] = 'mouth'
    out = []
    for p in t['polys']:
        r = role.get(id(p))
        if p['fill'] != 'K' or r is None: out.append(p); continue
        m = _mask_of([p]); th = _thick(m); tg = w(TGT[r])
        if th >= tg - 1.5 or th > w(0.05) or th <= 0: out.append(p); continue   # filled shapes / already thick
        ps = _polys_of(_dilate(m, (tg - th) / 2), 'K', p.get('z', 2))
        out.extend(ps if ps else [p])
    return dict(t, polys=out)

def _shift(t, dy, dx=0):
    return dict(t, polys=[dict(p, pts=[[q[0] + dx, q[1] + dy] for q in p['pts']]) for p in t['polys']])

def lid_curve(cx, cy, wf=LID_W, sag=LID_SAG, st=LID_ST, n=24):
    """closed eye: down-sagging curve (ends up, middle down), centre (cx, cy) = middle of the eye it replaces"""
    hw = w(wf) / 2; sg = w(sag)
    pts = [(cx + hw * u, cy - sg / 2 + sg * (1 - u * u)) for u in np.linspace(-1, 1, n)]
    return K(_stroke(pts, w(st)))

def _closed_eyes(cast, t):
    """replace the eye polys of a closed-eye trace with sagging lid curves at the same centres"""
    B, E, M, O, ey = _split(cast, t)
    if not E: return t
    groups = {}
    for p in E: groups.setdefault(0 if _info(p)['cx'] < 512 else 1, []).append(p)
    keep = [p for p in t['polys'] if all(p is not e for e in E)]
    new = []
    for g in groups.values():
        x0 = min(_info(p)['x0'] for p in g); x1 = max(_info(p)['x1'] for p in g)
        y0 = min(_info(p)['y0'] for p in g); y1 = max(_info(p)['y1'] for p in g)
        new += lid_curve((x0 + x1) / 2, (y0 + y1) / 2)
    return dict(t, polys=keep + new)

def _parts(cast, name, T):
    B, E, M, O, ey = _split(cast, T[name]); return B, E, M

# ---------- drawn parts (spec, W units corrected for G152's vertical stretch) ----------
def tick_mouth(cy, cx=CX + w(0.01)):          # deadpan tick: 0.106 x 0.044, stroke 0.041, slight downturn
    hw = w(0.106 - 0.041) / 2
    return K(_stroke([(cx - hw, cy - 1), (cx, cy - 2), (cx + hw, cy + 4)], w(0.041)))

def hmm_mouth(cy):                             # curly inverted V: peak at cy, arms fall 0.05 W, tips hook up 0.016 W, 0.30 wide
    a = w(0.13); f = w(0.05); hk = w(0.016)
    pts = [(CX - a - w(0.02), cy + f - hk), (CX - a, cy + f), (CX - a * 0.55, cy + f * 0.75), (CX - a * 0.2, cy + f * 0.15), (CX, cy),
           (CX + a * 0.2, cy + f * 0.15), (CX + a * 0.55, cy + f * 0.75), (CX + a, cy + f), (CX + a + w(0.02), cy + f - hk)]
    return K(_stroke(pts, w(0.047)))

def d_mouth(cy_top, wf=0.26, depth=0.13, ol=0.03, tongue=(0.12, 0.045), inside=MAROON, tcol=TONGUE):
    """open D: flat top wf wide at cy_top, half-ellipse bottom `depth` deep, ink outline, dark inside, tongue on the bottom"""
    hw = w(wf) / 2; dp = w(depth)
    m, d = _canvas()
    d.pieslice([(CX - hw) * S, (cy_top - dp) * S, (CX + hw) * S, (cy_top + dp) * S], 0, 180, fill=255)
    outer = np.array(m); m2 = _dilate(outer, w(ol) / 2); inner = _erode(outer, w(ol) / 2)
    out = K(m2) + C(inner, inside)
    if tongue:
        tw, th = w(tongue[0]) / 2, w(tongue[1])
        tg = _ellipse(CX, cy_top + dp - w(ol) / 2, tw, th) & inner
        out += C(tg, tcol)
    return out

def lens_mouth(cy, wf=0.25, hf=0.065, teeth=0.022):
    """teeth slot: ink lens (flatter top) with a white tooth band along the top inside"""
    hw = w(wf) / 2; hh = w(hf) / 2
    top = [(CX + hw * u, cy - hh * 0.7 * (1 - u * u) ** 0.7) for u in np.linspace(-1, 1, 24)]
    bot = [(CX + hw * u, cy + hh * 1.3 * (1 - u * u) ** 0.7) for u in np.linspace(1, -1, 24)]
    lens = _poly(top + bot); out = K(lens)
    if teeth:
        inner = _erode(lens, w(0.012))
        band = _poly([(CX - hw, 0), (CX + hw, 0), (CX + hw, cy - hh * 0.2 + w(teeth) * 0.5), (CX - hw, cy - hh * 0.2 + w(teeth) * 0.5)])
        out += C(inner & band, (250, 248, 246))
    return out

def o_mouth(cy, rx=0.045, ry=0.0475, inside=None, rim=0.025):
    e = _ellipse(CX, cy, w(rx), w(ry))
    if inside is None: return K(e)
    return K(e) + C(_erode(e, w(rim)), inside)

def crescent_grin(cy_top, wf=0.46, hf=0.143, ol=0.035, nteeth=7):
    """tooth-row crescent: nearly straight top, curved bottom, white band with separate vertical tooth lines"""
    hw = w(wf) / 2; h = w(hf)
    top = [(CX + hw * u, cy_top + w(0.012) * u * u) for u in np.linspace(-1, 1, 30)]
    bot = [(CX + hw * u, cy_top + h * (1 - u ** 2) ** 0.8 + w(0.012)) for u in np.linspace(1, -1, 30)]
    outer = _poly(top + bot); ink = _dilate(outer, w(ol) / 2)
    inner = _erode(outer, w(ol) / 2)
    teeth = inner & _poly([(CX - hw, cy_top - 5), (CX + hw, cy_top - 5), (CX + hw, cy_top + h * 0.55), (CX - hw, cy_top + h * 0.55)])
    out = K(ink) + C(inner, MAROON) + C(teeth, (252, 250, 248))
    for k in range(nteeth - 1):
        x = CX - hw + 2 * hw * (k + 1) / nteeth
        out += K(_stroke([(x, cy_top), (x, cy_top + h * 0.5)], w(0.014)) & teeth)
    return out

def chevron(cx, cy, point, wf=0.15, hf=0.11, st=0.038):
    """> (point=+1, apex on the right) or < (point=-1)"""
    hw = w(wf) / 2; hh = w(hf) / 2
    return K(_stroke([(cx - point * hw, cy - hh), (cx + point * hw, cy), (cx - point * hw, cy + hh)], w(st)))

def dot_eye(cx, cy, wf=0.096, hf=0.132): return K(_ellipse(cx, cy, w(wf) / 2, w(hf) / 2))

def v_brows(cy, wf=0.23, st=0.05, drop=0.04):
    out = []
    for sx in (-1, 1):
        x = CX + sx * w(0.15)
        out += K(_stroke([(x - sx * w(wf) / 2, cy + w(drop) / 2), (x + sx * w(wf) / 2, cy - w(drop) / 2)], w(st)))   # inner end low
    return out

def half_lid(cast, t):
    """G151 half-lid in-between: upper half of each lid eye covered, a lid stroke across the eye middle"""
    B, E, M, O, ey = _split(cast, t)
    groups = {}
    for p in E: groups.setdefault(0 if _info(p)['cx'] < 512 else 1, []).append(p)
    keep = [p for p in t['polys'] if all(p is not e for e in E)]
    new = []
    for g in groups.values():
        m = _mask_of(g); x0 = min(_info(p)['x0'] for p in g); x1 = max(_info(p)['x1'] for p in g)
        y0 = min(_info(p)['y0'] for p in g); y1 = max(_info(p)['y1'] for p in g); ym = y0 + (y1 - y0) * 0.5
        m[: int(ym * S), :] = 0
        lidline = _stroke([(x0 + 4, ym + 2), ((x0 + x1) / 2, ym), (x1 - 4, ym + 2)], w(0.04))
        new += K(np.maximum(m, lidline))
    return dict(t, polys=keep + new)

def sweat_tok(ex): return ex + ('+sweat' if 'sweat' not in ex else '')

# ---------- new faces ----------
def build_new(cast, T):
    """T = already raised + thickened traces. Returns {face: (trace, spec)}"""
    neu = T['neutral']; Bn, En, Mn = _parts(cast, 'neutral', T)
    sk = T['skeptical']; Bs, Es, Ms = _parts(cast, 'skeptical', T)
    gr = T['grin']; Bg, Eg, Mg = _parts(cast, 'grin', T)
    dp = T['deadpan']; Bd, Ed, Md = _parts(cast, 'deadpan', T)
    la = T['laugh']; Bl, El, Ml = _parts(cast, 'laugh', T)
    eyl = _split(cast, neu)[4]
    xL = np.mean([(_info(p)['x0'] + _info(p)['x1']) / 2 for p in En if _info(p)['cx'] < 512])
    xR = np.mean([(_info(p)['x0'] + _info(p)['x1']) / 2 for p in En if _info(p)['cx'] >= 512])
    lidc = []
    for x in (xL, xR): lidc += lid_curve(x, eyl)
    md = lambda dyf: eyl + w(dyf)                       # mouth y from the eye line
    lens = [p for p in Md if p['fill'] == 'K']          # Rick's own lens (deadpan trace = a talk mouth)
    lc = sum(_info(p)['cy'] for p in lens) / len(lens); lx = sum(_info(p)['cx'] for p in lens) / len(lens)
    lens = [dict(p, pts=[[q[0] - lx + CX, q[1] - lc + md(0.197)] for q in p['pts']]) for p in lens]
    def tr(name, polys, src): return dict(src='g154:' + src, score=0, head_w_px=W, polys=polys)
    F = {}
    F['deadpan_tick'] = (tr('deadpan_tick', Bn + En + tick_mouth(md(0.179)), 'neutral eyes/brows + tick 0.106x0.044 W'), ['lid', 'Lflat', 'line'])
    F['talk_lens'] = (tr('talk_lens', Bn + En + lens, 'neutral + Rick deadpan-trace lens'), ['lid', 'Lflat', 'line'])
    F['talk_D'] = (tr('talk_D', Bn + En + d_mouth(md(0.197) - w(0.065)), 'neutral + open D'), ['lid', 'Lflat', 'open'])
    F['talk_o'] = (tr('talk_o', Bn + En + o_mouth(md(0.197)), 'neutral + small o'), ['lid', 'Lflat', 'o'])
    F['talk_teeth'] = (tr('talk_teeth', Bn + En + lens_mouth(md(0.197)), 'neutral + teeth slot'), ['lid', 'Lflat', 'line'])
    F['talk_pursed'] = (tr('talk_pursed', Bn + En + o_mouth(md(0.197), 0.05, 0.05, inside=PINK), 'neutral + pursed pink o'), ['lid', 'Lflat', 'o'])
    F['hmm_curly'] = (tr('hmm_curly', Bs + Es + hmm_mouth(md(0.17)), 'skeptical eyes/brows + hmm mouth'), ['lid', 'Lraise', 'wavy'])
    F['grin_closed_teeth'] = (tr('grin_closed_teeth', Bn + lidc + crescent_grin(md(0.14)), 'closed lids + crescent tooth grin'), ['closed', 'Lflat', 'toothy'])
    # laugh_squeeze: >< chevrons pointing in, Rick's laugh-trace open D + tongue (scaled 1.2 about its top), sweat drop
    Mls = []
    lt = min(_info(p)['y0'] for p in Ml); lmx = sum(_info(p)['cx'] for p in Ml) / len(Ml)
    for p in Ml: Mls.append(dict(p, pts=[[CX + (q[0] - lmx) * 1.25, md(0.12) + (q[1] - lt) * 1.2] for q in p['pts']]))
    F['laugh_squeeze'] = (tr('laugh_squeeze', chevron(xL, eyl, +1) + chevron(xR, eyl, -1) + Mls, '>< + laugh D + tongue'), ['squeeze', 'none', 'laugh', 'sweat'])
    gx = sorted([p for p in Eg if p['fill'] == 'K'], key=lambda p: _info(p)['cx'])
    F['fired_up'] = (tr('fired_up', v_brows(eyl - w(0.15)) + dot_eye(xL, eyl, 0.10, 0.135) + dot_eye(xR, eyl, 0.10, 0.135) +
                        d_mouth(md(0.155), wf=0.30, depth=0.15, tongue=(0.14, 0.05), inside=(110, 28, 34), tcol=(214, 90, 100)), 'V brows + dots + open D'),
                     ['dot', 'Langry', 'open'])
    F['dot_sweat'] = (tr('dot_sweat', dot_eye(CX - w(0.125), eyl, 0.082, 0.115) + dot_eye(CX + w(0.125), eyl, 0.082, 0.115) +
                         o_mouth(md(0.207), 0.0575, 0.0285, inside=(200, 80, 90), rim=0.02), 'dot eyes, no brows, small open mouth'),
                      ['dot', 'none', 'o', 'sweat'])
    F['blink_half'] = (tr('blink_half', half_lid(cast, neu)['polys'], 'neutral half lid (G151)'), ['half', 'Lflat', 'line'])
    F['blink'] = (tr('blink', Bn + lidc + Mn, 'neutral with closed sagging lids'), ['closed', 'Lflat', 'line'])
    return F

# ---------- hair / hat clearance (per character) ----------
_HAIR = {}
def hairline(cast, name):
    """lowest hair/hat pixel above the brows per column (x 280-744) of this character's front card, rendered with no features"""
    if name in _HAIR: return _HAIR[name]
    c = cast.C[name]; key = '__g154_empty'
    cast.TRACES[key] = dict(polys=[]); c['faces'][key + '@F'] = ['none', 'none', 'none', 'tq0']
    try: im = cast._g154_head(name, key + '@F')
    finally: cast.TRACES.pop(key, None); c['faces'].pop(key + '@F', None)
    pt = cast.X.pads(c)[0]
    A = np.asarray(im.convert('RGBA')).astype(int)[pt:pt + 1024]
    sk = np.array(cast.X.skin_rgb(c.get('skin'), cast.SK[:3]))
    d1 = np.abs(A[..., :3] - sk).sum(-1); d2 = np.abs(A[..., :3] - sk * cast.CREASE).sum(-1)
    non = (A[..., 3] > 128) & (d1 > 70) & (d2 > 50)
    H = np.zeros(1024, int)
    for x in range(280, 745):
        col = non[150:560, x]; ys = np.nonzero(col)[0]
        H[x] = 150 + ys.max() if len(ys) else 0
    _HAIR[name] = H; return H

def _clear_brows(cast, t, H, cap, margin=14):
    """move brows that the raise pushed under the hair/hat back down (at most `cap` px, i.e. never below their unraised place)"""
    B = _split(cast, t)[0]; mv = {}
    for p in B:
        i = _info(p); x0, x1 = int(max(280, i['x0'])), int(min(744, i['x1']))
        if x1 <= x0: continue
        # per-column poly top vs hairline
        m = _mask_of([p])[::S, ::S][:, x0:x1]; tops = np.argmax(m > 0, 0); has = (m > 0).any(0)
        need = max([H[x0 + k] + margin - tops[k] for k in range(len(tops)) if has[k]] + [0])
        if need > 0: mv[id(p)] = min(cap, need)
    if not mv: return t
    return dict(t, polys=[dict(p, pts=[[q[0], q[1] + mv[id(p)]] for q in p['pts']]) if id(p) in mv else p for p in t['polys']])

# ---------- apply ----------
APPLIED = {}
def apply(cast, chars=('teacher',), dy=DY, raise_drawn=False):
    """Patch cast in memory. chars: characters that get the new face keys. raise_drawn: also raise non-traced (drawn) features."""
    if APPLIED.get(id(cast)): return cast
    T0 = cast.TRACES; T = {}
    for k, t in T0.items():
        t2 = _shift(t, -dy)
        t2 = _thicken(cast, t2)
        if k in CLOSED_FACES: t2 = _closed_eyes(cast, t2)
        T[k] = t2
    F = build_new(cast, T)
    for k, (t, spec) in F.items(): T[k] = t
    cast.TRACES.clear(); cast.TRACES.update(T)          # same dict object: head() reads the module global
    if raise_drawn: cast.FEATDY = cast.FEATDY - dy
    for ch in chars:
        faces = cast.C[ch]['faces']
        for k, (t, spec) in F.items():
            ex0 = spec[3] if len(spec) > 3 else ''
            for ang, tq in (('', 'tq0'), ('@F', 'tq0'), ('@L1', 'tq-1'), ('@L2', 'tq-2'), ('@L3', 'tq-3'), ('@R1', 'tq1'), ('@R2', 'tq2'), ('@R3', 'tq3')):
                if ang == '' and 'neutral' not in faces: continue
                faces[k + ang] = [spec[0], spec[1], spec[2], (ex0 + '+' + tq) if ex0 else tq]
    if not hasattr(cast, '_g154_head'):
        cast._g154_head = cast.head
        def head(name, fk, _cast=cast, _dy=dy):
            tb = fk.split('@')[0]; t = _cast.TRACES.get(tb)
            if t is None or not t.get('polys'): return _cast._g154_head(name, fk)
            H = hairline(_cast, name); t2 = _clear_brows(_cast, t, H, _dy)
            if t2 is t: return _cast._g154_head(name, fk)
            _cast.TRACES[tb] = t2
            try: return _cast._g154_head(name, fk)
            finally: _cast.TRACES[tb] = t
        cast.head = head
    APPLIED[id(cast)] = True
    cast.FACES152 = dict(new=list(F), dy=dy)
    return cast

NEW_FACES = ('deadpan_tick', 'hmm_curly', 'grin_closed_teeth', 'laugh_squeeze', 'fired_up', 'dot_sweat',
             'talk_lens', 'talk_D', 'talk_o', 'talk_teeth', 'talk_pursed', 'blink_half')

if __name__ == '__main__':   # regenerate teacher @F cards into /root/g154/tex/
    import sys, os
    sys.argv = ['x']; sys.path.insert(0, '/root/cc/src'); os.chdir('/root/cc/src')
    import cast
    apply(cast)
    OUT = '/root/g154/tex/'; os.makedirs(OUT, exist_ok=True)
    only = os.environ.get('FACES')
    for fk in cast.C['teacher']['faces']:
        if not fk.endswith('@F'): continue
        if only and fk[:-2] not in only.split(','): continue
        cast.head('teacher', fk).save(f'{OUT}teacher_h_{fk}.png')
    print('done', OUT)
