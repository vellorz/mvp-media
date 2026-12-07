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
Round 2 (G157, apply(round2=True, looks=True)):
  6. smug redrawn frontal (neutral lid eyes/brows + a one-sided smirk centred under the eyes).
  7. Ring pupils centred in their whites (surprise, manic_grin, terrified, panic_rings); mouths more than 0.05 W off the eye
     midpoint are moved under it (front traces only).
  8. New faces: ring_zigzag, ring_blush_smile, crazy_wink, closed_O.
  9. SIDE LOOKS: @L1/@R1 and @L2/@R2 slide the whole eye+brow+mouth group 0.09 / 0.125 W (cast's tq slide was 0.053 / 0.107);
     at every side level the dot moves inside each lid 0.13 of the lid width toward the look side, the look-side eye is 10 %
     narrower, and the mouth is kept under the eye midpoint. Ring pupils stay centred.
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


# =====================================================================================================================
# ROUND 2 (G157): frontal smug, centred ring pupils, four new drawings, side looks that slide the whole group.
# Sizes are square-crop Rick medians (G154 remeasure, /root/g157/stats_sq.py), fraction of head width W.
# =====================================================================================================================
WHITE = (255, 252, 250); BLUSH = (240, 150, 160)
RING_R, RING_ST, RING_PUP = 0.121, 0.030, 0.068      # ring eye 0.242 x 0.244, stroke 0.030, pupil 0.067-0.072 (n=7+4)
RING_DX = 0.134                                       # ring centres +-0.134 W (sep 0.263-0.276)
# side looks: total slide of the whole group per turn level (cast TD = 0.053 / 0.107 / 0.169 W at levels 1/2/3)
LOOK_SLIDE = {1: 0.09, 2: 0.125}                     # Rick 0.08-0.15 W (G152 s.3: 10@43.2 -0.10, 21@50.2 +0.09)
LOOK_PUPIL = 0.13                                     # dot moves inside the lid by 0.10-0.17 of the lid width
LOOK_NARROW = 0.90                                    # eye on the look side drawn ~10 % narrower
MOUTH_LOPSIDED = ('crazy_wink',)
LOOK_OWN = ('side_eye', 'look_up', 'look_down', 'wink', 'wink_grin')   # already drawn looking somewhere: pupils left as drawn
MOUTH_FIX = ('sigh',)                # G152: mouths slid off the eye midline on front traces
FRONT_TOL = 0.03                                      # front traces whose eye midpoint is > 0.03 W off the head centre are re-centred                      # cards whose mouth is meant to sit off the eye midline

def _xf(polys, fn):
    return [dict(p, pts=[list(fn(q[0], q[1])) for q in p['pts']]) for p in polys]

def _rot(polys, deg, cx, cy, dx=0, dy=0):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    return _xf(polys, lambda x, y: (cx + (x - cx) * ca - (y - cy) * sa + dx, cy + (x - cx) * sa + (y - cy) * ca + dy))

def ring_eye(cx, cy, pup=RING_PUP, r=RING_R, st=RING_ST):
    o = _ellipse(cx, cy, w(r), w(r)); i = _ellipse(cx, cy, w(r - st), w(r - st))
    out = K(o) + C(i, WHITE)
    if pup: out += K(_ellipse(cx, cy, w(pup) / 2, w(pup) / 2))
    return out

def centre_pupils(t):
    """ring eyes: move every small ink pupil to the centre of the white it sits in (Rick: |offset| <= 6 % of ring width in 26/30)"""
    whites = [p for p in t['polys'] if p['fill'] != 'K' and _info(p)['w'] > 80 and min(p['fill']) > 200]
    if not whites: return t
    mv = {}
    for wp in whites:
        a = _info(wp); wx, wy = (a['x0'] + a['x1']) / 2, (a['y0'] + a['y1']) / 2
        for p in t['polys']:
            if p['fill'] != 'K': continue
            b = _info(p)
            if b['w'] < 0.6 * a['w'] and a['x0'] < b['cx'] < a['x1'] and a['y0'] < b['cy'] < a['y1']:
                mv[id(p)] = (wx - (b['x0'] + b['x1']) / 2, wy - (b['y0'] + b['y1']) / 2)
    if not mv: return t
    return dict(t, polys=[dict(p, pts=[[q[0] + mv[id(p)][0], q[1] + mv[id(p)][1]] for q in p['pts']]) if id(p) in mv else p for p in t['polys']])

def _eye_mid(cast, t):
    """x offset of the two classified eyes' midpoint from the head centre, or None"""
    eyes = cast._classify(t)[0]
    if len(eyes) != 2: return None
    return (eyes[0][1] + eyes[1][1]) / 2 - CX

def centre_mouth(cast, t, tol=0.05):
    """put the mouth under the eye midpoint (Rick: median offset 0.000, IQR +-0.02) when it sits more than tol W off"""
    B, E, M, O, ey = _split(cast, t)
    if not M or len(E) < 2: return t, 0.0
    em = _eye_mid(cast, t)
    mid = CX + em if em is not None else (min((_info(p)['x0'] + _info(p)['x1']) / 2 for p in E) + max((_info(p)['x0'] + _info(p)['x1']) / 2 for p in E)) / 2
    mx = (min(_info(p)['x0'] for p in M) + max(_info(p)['x1'] for p in M)) / 2
    d = mid - mx
    if abs(d) <= w(tol): return t, 0.0
    ids = set(id(p) for p in M)
    return dict(t, polys=[dict(p, pts=[[q[0] + d, q[1]] for q in p['pts']]) if id(p) in ids else p for p in t['polys']]), d / W

def smirk(cy, cx=CX + w(0.005), st=0.041):
    """smug: small one-sided smile, 0.141 x 0.068 W box (stroke 0.041), level left end, right end curling up (Rick 05@9.8, n=42)"""
    pts = [(cx + w(u), cy + w(v)) for u, v in ((-0.050, -0.002), (-0.030, 0.006), (-0.010, 0.011), (0.010, 0.011), (0.028, 0.006), (0.042, -0.004), (0.050, -0.016))]
    return K(_stroke(pts, w(st)))

def zigzag_mouth(cy, wf=0.30, amp=0.036, n=6, st=0.045):
    """ring_zigzag: wobbly zigzag, n teeth, 0.35 x 0.09 W box (Rick 01@13.8: 0.349 x 0.088, stroke 0.052)"""
    hw = w(wf) / 2; pts = []
    for k in range(2 * n + 1):
        x = CX - hw + 2 * hw * k / (2 * n); y = cy + (w(amp) / 2 if k % 2 else -w(amp) / 2)
        pts.append((x, y))
    return K(_stroke(pts, w(st)))

def arch_brow(cx, cy, wf=0.15, arch=0.02, st=0.042):
    hw = w(wf) / 2
    return K(_stroke([(cx - hw, cy + w(arch) * 0.6), (cx - hw * 0.4, cy - w(arch) * 0.2), (cx, cy - w(arch) * 0.4), (cx + hw * 0.5, cy - w(arch) * 0.2), (cx + hw, cy + w(arch) * 0.6)], w(st)))

def flat_brow(cx, cy, wf=0.15, st=0.042):
    hw = w(wf) / 2
    return K(_stroke([(cx - hw, cy + 2), (cx, cy - 2), (cx + hw, cy + 2)], w(st)))

def tall_O(cy, wf=0.21, hf=0.286, ol=0.032):
    """closed_O: tall open O (Rick 22@35.8: 0.209 x 0.286), ink rim, maroon inside, tongue in the lower quarter"""
    o = _ellipse(CX, cy, w(wf) / 2, w(hf) / 2); i = _erode(o, w(ol))
    tg = _ellipse(CX, cy + w(hf) * 0.36, w(wf) * 0.33, w(hf) * 0.16) & i
    return K(o) + C(i, MAROON) + C(tg, TONGUE)

def build_round2(cast, T):
    """-> {face: (trace, spec)} for the round-2 cards (smug replaces the old trace)"""
    neu = T['neutral']; Bn, En, Mn = _parts(cast, 'neutral', T)
    eyl = _split(cast, neu)[4]
    xL = np.mean([(_info(p)['x0'] + _info(p)['x1']) / 2 for p in En if _info(p)['cx'] < 512])
    xR = np.mean([(_info(p)['x0'] + _info(p)['x1']) / 2 for p in En if _info(p)['cx'] >= 512])
    xm = (xL + xR) / 2
    md = lambda dyf: eyl + w(dyf)
    rL, rR = CX - w(RING_DX), CX + w(RING_DX)
    def tr(src, polys): return dict(src='g157:' + src, score=0, head_w_px=W, polys=polys)
    def lidc_at(x, y): return lid_curve(x, y)
    F = {}
    # 1. smug, frontal: neutral lid eyes and brows, centred one-sided smirk at the smug mouth depth (0.187 W)
    F['smug'] = (tr('neutral eyes/brows + one-sided smirk 0.141x0.068 at +0.187', Bn + En + smirk(md(0.187), cx=xm + w(0.005))), None)
    # 3. new drawings
    F['ring_zigzag'] = (tr('rings, tiny centred pupils 0.041, no brows, zigzag 0.35x0.09 at +0.228, sweat',
                           ring_eye(rL, eyl, 0.041) + ring_eye(rR, eyl, 0.041) + zigzag_mouth(md(0.228))), ['ring', 'none', 'wavy', 'sweat'])
    bl = []
    for sx in (-1, 1): bl += C(_ellipse(CX + sx * w(0.20), md(0.115), w(0.045), w(0.022)), BLUSH)
    F['ring_blush_smile'] = (tr('rings, pupils 0.068, arched brows -0.196, blush ovals, small open smile 0.176x0.072 at +0.194',
                                arch_brow(rL, eyl - w(0.196), 0.17) + arch_brow(rR, eyl - w(0.196), 0.17) + ring_eye(rL, eyl) + ring_eye(rR, eyl) + bl +
                                d_mouth(md(0.194) - w(0.03), wf=0.15, depth=0.06, ol=0.028, tongue=(0.06, 0.02))), ['ring', 'Lflat', 'smile'])
    g = crescent_grin(md(0.22), wf=0.37, hf=0.15)
    g = _rot(g, -12, CX, md(0.28), dx=-w(0.05))   # Rick: 0.39 wide, -0.16 x on a turned head; front card uses -0.05 so side looks stay on the head
    F['crazy_wink'] = (tr('> squint (viewer left) + ring with centred pupil 0.06 + crescent tooth grin 0.37 tilted 12 deg, -0.05 x',
                          chevron(rL, eyl, +1, wf=0.15, hf=0.12, st=0.04) + ring_eye(rR, eyl, 0.06, r=0.115) + g), ['squeeze', 'none', 'toothy'])
    F['closed_O'] = (tr('closed sagging lids + flat brows -0.172 + tall O 0.209x0.286 at +0.228 with tongue',
                        flat_brow(xL, eyl - w(0.172), 0.174) + flat_brow(xR, eyl - w(0.172), 0.174) + lidc_at(xL, eyl) + lidc_at(xR, eyl) + tall_O(md(0.228))),
                     ['closed', 'Lflat', 'open'])
    # 5. stern (27 Rick faces): his stern is neutral-spaced lid eyes (sep 0.265, eye line as deadpan), BOTH brows tilted down toward
    #    the nose (0.183 W, stroke 0.042, ~0.03 W drop), and a short flat mouth 0.150 W (stroke 0.046) at +0.195. The old trace had
    #    eyes 0.206 apart, 0.056 W low, and one brow raised (read as skeptical).
    sb = []
    for x, sx in ((xL, -1), (xR, 1)):
        hw = w(0.183 - 0.042) / 2; y = eyl - w(0.150)
        sb += K(_stroke([(x - sx * hw, y + w(0.016)), (x, y), (x + sx * hw, y - w(0.014))], w(0.042)))
    hw = w(0.150 - 0.046) / 2; my = md(0.195)
    line = K(_stroke([(xm - hw, my), (xm, my - 1), (xm + hw, my + 3)], w(0.046)))
    F['stern'] = (tr('neutral lid eyes + both brows tilted in + flat mouth 0.150 at +0.195', sb + En + line), None)
    return F

# ---------- side looks ----------
def _lid_split(mask):
    """lid eye mask -> (lid part, hanging dot) or None if this is not a lid-with-dot eye. The lid part keeps the whole lid band
    (including the dot's top inside it); only the dot below the lid's lower edge is taken out, so the lid keeps its weight."""
    tot = (mask > 127).sum()
    if tot == 0: return None
    k = int(round(w(0.06) * S)) | 1
    dot = cv2.morphologyEx(mask, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    n, lab, st, _ = cv2.connectedComponentsWithStats((dot > 127).astype(np.uint8), 8)
    if n != 2: return None
    fr = st[1, 4] / tot; dw, dh = st[1, 2], st[1, 3]
    ys, xs = np.nonzero(mask > 127); mw = xs.max() - xs.min()
    if not (0.12 < fr < 0.80) or dw > 0.7 * mw or dh < 0.7 * dw: return None
    d0, d1 = st[1, 0], st[1, 0] + dw
    cols = [x for x in range(xs.min(), xs.max() + 1) if (x < d0 - 2 or x > d1 + 2) and (mask[:, x] > 127).any()]
    if len(cols) < 6: return None
    near = [x for x in cols if min(abs(x - d0), abs(x - d1)) < w(0.03) * S] or cols
    lb = int(max(np.nonzero(mask[:, x] > 127)[0].max() for x in near))           # lid lower edge next to the dot
    dcy = st[1, 1] + dh / 2
    if dcy < lb - 2: return None                                                   # dot must hang below the lid line
    lid = mask.copy(); low = (dot > 127); low[:lb + 1, :] = False
    lid[low] = 0
    br = cv2.morphologyEx(lid, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (int(dw * 1.4) | 1, 1)))
    br[lb + 1:, :] = 0
    return np.maximum(lid, br), dot

def look(cast, t, lv, name=''):
    """side look at turn level lv (-3..3): extra group slide (levels 1-2), dot slides inside each lid toward the look side,
    eye on the look side ~10 % narrower, mouth kept under the eye midpoint. Ring pupils stay centred (Rick: rings almost never look aside)."""
    if lv == 0: return t
    pupils = name not in LOOK_OWN
    sd = 1 if lv > 0 else -1; a = abs(lv)
    B, E, M, O, ey = _split(cast, t)
    groups = {}
    for p in E: groups.setdefault(0 if _info(p)['cx'] < 512 else 1, []).append(p)
    eids = set(id(p) for p in E); new = []
    gcx = {}
    for gi, g in groups.items():
        x0 = min(_info(p)['x0'] for p in g); x1 = max(_info(p)['x1'] for p in g); cx = (x0 + x1) / 2; gcx[gi] = cx
        if any(p['fill'] != 'K' for p in g): new += g; continue          # rings (white inside) and coloured eyes: unchanged
        m = _mask_of(g); sp = _lid_split(m) if pupils else None
        lookside = (gi == 1) == (sd > 0)
        if sp is None:
            out = m
        else:
            lid, dot = sp
            ddx = sd * LOOK_PUPIL * (x1 - x0)
            dxs = np.nonzero(dot > 127)[1] / S
            room = (x1 - x0) / 2 - (dxs.max() - dxs.min()) / 2 - w(0.012)  # dot stays inside the lid ends
            ddx = max(-room, min(room, ddx)) if room > 0 else 0
            Mx = np.float32([[1, 0, ddx * S], [0, 1, 0]])
            dot2 = cv2.warpAffine(dot, Mx, (dot.shape[1], dot.shape[0]))
            out = np.maximum(lid, dot2)
        if lookside:
            Mx = np.float32([[LOOK_NARROW, 0, (1 - LOOK_NARROW) * cx * S], [0, 1, 0]])
            out = cv2.warpAffine(out, Mx, (out.shape[1], out.shape[0]))
        new += _polys_of(out, 'K', 2)
    polys = [p for p in t['polys'] if id(p) not in eids] + new
    t2 = dict(t, polys=polys)
    if t.get('_lopsided') is None: t2, _ = centre_mouth(cast, t2, tol=0.02)
    ex = w(LOOK_SLIDE[a]) - cast.X.turn_dx({}, f'tq{a}') if a in LOOK_SLIDE and not t.get('_lopsided') else 0   # lopsided grins would leave the head
    return _shift(t2, 0, sd * ex) if ex else t2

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
def apply(cast, chars=('teacher',), dy=DY, raise_drawn=False, round2=True, looks=True):
    """Patch cast in memory. chars: characters that get the new face keys. raise_drawn: also raise non-traced (drawn) features.
    round2 (G157): frontal smug, centred ring pupils, mouths under the eyes, ring_zigzag/ring_blush_smile/crazy_wink/closed_O.
    looks (G157): @L1-3/@R1-3 cards slide the whole group 0.09/0.125 W (levels 1/2), dot inside the lid toward the look side."""
    if APPLIED.get(id(cast)): return cast
    T0 = cast.TRACES; T = {}
    for k, t in T0.items():
        t2 = _shift(t, -dy)
        t2 = _thicken(cast, t2)
        if k in CLOSED_FACES: t2 = _closed_eyes(cast, t2)
        T[k] = t2
    F = build_new(cast, T)
    for k, (t, spec) in F.items(): T[k] = t
    MOVED = {}
    if round2:
        for k in list(T):
            T[k] = centre_pupils(T[k])                                  # G157 item 2
            if T[k].get('side') or k.endswith('_3q') or k in LOOK_OWN + MOUTH_LOPSIDED: continue
            off = _eye_mid(cast, T[k])
            if off is not None and w(FRONT_TOL) < abs(off) <= w(0.12):   # larger offsets are misparsed eyes: left alone
                T[k] = _shift(T[k], 0, -off); MOVED[k + ':group'] = round(-off / W, 3)
            if k in MOUTH_FIX:
                T[k], d = centre_mouth(cast, T[k])                      # G157: mouth under the eyes
                if d: MOVED[k] = round(d, 3)
        F2 = build_round2(cast, T)
        for k, (t, spec) in F2.items():
            if k in MOUTH_LOPSIDED: t['_lopsided'] = True
            T[k] = t
            if spec is not None: F[k] = (t, spec)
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
        def head(name, fk, _cast=cast, _dy=dy, _looks=looks):
            tb = fk.split('@')[0]; t = _cast.TRACES.get(tb)
            if t is None or not t.get('polys'): return _cast._g154_head(name, fk)
            H = hairline(_cast, name); t2 = _clear_brows(_cast, t, H, _dy)
            ang = fk.split('@')[1] if '@' in fk else ''
            if _looks and ang[:1] in ('L', 'R') and not (ang[1:] in ('2', '3') and _cast.TRACES.get(tb + '_3q')):
                t2 = look(_cast, t2, (1 if ang[0] == 'R' else -1) * int(ang[1:]), tb)
            if t2 is t: return _cast._g154_head(name, fk)
            _cast.TRACES[tb] = t2
            try: return _cast._g154_head(name, fk)
            finally: _cast.TRACES[tb] = t
        cast.head = head
    APPLIED[id(cast)] = True
    cast.FACES152 = dict(new=list(F), dy=dy, mouth_moved=MOVED if round2 else {})
    return cast

NEW_FACES = ('deadpan_tick', 'hmm_curly', 'grin_closed_teeth', 'laugh_squeeze', 'fired_up', 'dot_sweat',
             'talk_lens', 'talk_D', 'talk_o', 'talk_teeth', 'talk_pursed', 'blink_half',
             'ring_zigzag', 'ring_blush_smile', 'crazy_wink', 'closed_O')   # last four: round 2 (G157)

if __name__ == '__main__':   # regenerate teacher cards: OUT (default /root/g157/tex/), all angles; FACES=a,b limits the set; ANG=@F,@L1 limits angles
    import sys, os
    sys.argv = ['x']; sys.path.insert(0, '/root/cc/src'); os.chdir('/root/cc/src')
    import cast
    apply(cast)
    OUT = os.environ.get('OUT', '/root/g157/tex/'); os.makedirs(OUT, exist_ok=True)
    only = os.environ.get('FACES'); angs = os.environ.get('ANG')
    n = 0
    for fk in cast.C['teacher']['faces']:
        b, a = fk.split('@') if '@' in fk else (fk, '')
        if only and b not in only.split(','): continue
        if angs and ('@' + a if a else '') not in angs.split(','): continue
        cast.head('teacher', fk).save(f'{OUT}teacher_h_{fk}.png'); n += 1
    print('done', n, OUT, 'mouth moved:', cast.FACES152['mouth_moved'])
