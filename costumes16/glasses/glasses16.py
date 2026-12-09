"""C16 glasses kit (costume thread, Dec 7 2026). GLASSES16=1.  apply(cast) wraps cast.head().

Why: today glasses are drawn at FIXED head positions (cast.eyes(glasses=) rings, or rick_outfits 'glasses' rings/polys), so they do not
follow the expression's eyes (whistle, side_eye, surprise put the eyes outside or on the frame; G51), a character with c['glasses']
loses its traced Rick face entirely (head(): `_tr=None if c.get('glasses')`), frames are ~0.015 HW (Rick 0.018-0.029), and the 3/4
face slide never moves them.

Rick (C16_GLASSES.md, 9 faces in #06 #12 #13 #23 + G152 n=51):
  * lens centred ON each eye (lid line crosses the upper third, dot inside), brows ABOVE the frame (never hidden), lenses CLEAR
    (inside = face colour within 1-3 L), no glint on clear lenses.
  * round: d 0.21-0.23 HW, stroke 0.018-0.02, bridge a thinner straight bar in the upper third; dark grey / brown / black.
  * rect: 0.26 x 0.20 HW, corner r 0.04, stroke 0.024, grey (105,98,100).
  * cat-eye: 0.275 x 0.19 HW, straight top rising to an upswept outer wing, round bottom, stroke 0.029, dark red-brown (85,45,50),
    lenses almost touching (bridge ~0.02).
  * 3/4 or side look: the pair slides with the face group, and a TEMPLE ARM runs from the far lens' outer edge back to the head outline,
    rising ~12 deg (#13 49.5). Head roll (tiltL/R) rolls them with the head.
  * half (browline) and sun are INFERRED (no clear Rick frame): half = thick top bar + thin lower rim; sun = dark filled lens with
    one diagonal glint.
Spec per character: c['glasses16'] = {'type': round|rect|cat|half|sun, 'col': [r,g,b]} (optional); else derived from c['glasses']
(colour, type round) or the rick_outfits glasses (polys -> cat, shape rect -> rect, else round)."""
import math, os
from PIL import Image, ImageDraw

INK = (38, 22, 30)
TYPES = {   # w, h (HW), stroke (HW), bridge stroke factor, default colour
    'round': dict(w=0.225, h=0.225, s=0.020, bs=0.7, col=(52, 44, 48)),
    'rect':  dict(w=0.26, h=0.20, s=0.024, bs=1.0, col=(105, 98, 100), r=0.04),
    'cat':   dict(w=0.275, h=0.19, s=0.029, bs=1.0, col=(85, 45, 50)),
    'half':  dict(w=0.25, h=0.18, s=0.016, bs=1.0, col=(52, 40, 40)),
    'sun':   dict(w=0.26, h=0.19, s=0.024, bs=1.0, col=(30, 26, 32)),
}
SS = 3   # supersampling for clean strokes


def spec_of(cast, c):
    g = c.get('glasses16')
    if g: return dict(type=g.get('type', 'round'), col=tuple(g['col']) if g.get('col') else None)
    if c.get('glasses'): return dict(type='round', col=tuple(c['glasses'][:3]))
    of = cast.X.rick_outfit(c)
    G = (of or {}).get('glasses')
    if G:
        t = 'cat' if G.get('polys') else ('rect' if G.get('shape') == 'rect' else 'round')
        return dict(type=t, col=tuple(G['col'][:3]) if G.get('col') else None)
    return None


def _trace(cast, c, fk):
    tb = fk.split('@')[0]
    if c.get('no_trace'): return None
    tr = cast.TRACES.get(tb)
    if tr is not None and '@' in fk and fk.split('@')[1] in ('L2', 'L3', 'R2', 'R3') and cast.TRACES.get(tb + '_3q'):
        tr = cast._mirror_trace(cast.TRACES[tb + '_3q'], fk.split('@')[1][:1])
    return tr


def eye_frame(cast, c, fk):
    """eye centres (x, y) in the 1024 face space BEFORE the turn slide TD, plus the eye heights. From the traced face (same trace head()
    draws), else the drawn-eye defaults. Lid eyes split into a lid stroke + dot: the dot is the 'roundish' shape _classify picks, and
    the lid sits on its top, so the lens centre = the eye shape's centre, nudged up 0.02 HW (Rick: lid line in the upper third)."""
    tr = _trace(cast, c, fk)
    E = []
    if tr is not None:
        eyes, ey, _ = cast._classify(tr)
        E = [(e[1], e[2], e[4]) for e in eyes]
        if len(E) < 2:   # closed / arc eyes are flat, so _classify can miss them: take the two widest shapes on the eye line
            P = [cast._pinfo(p) for p in tr['polys']]
            cand = sorted([p for p in P if 430 < p[1] < 680 and p[2] > 40], key=lambda p: -p[2] * max(p[3], 6))
            pair = []
            for p in cand:
                if all(abs(p[0] - q[0]) > 120 for q in pair): pair.append(p)
                if len(pair) == 2: break
            if len(pair) == 2: E = [(p[0], p[1], max(p[3], 30)) for p in pair]
    if len(E) < 2:
        y = 520 + cast.FEATDY; E = [(cast.CX - 108, y, 120), (cast.CX + 108, y, 120)]
    E = sorted(E, key=lambda e: e[0])[:2]
    return E


def _lens_poly(t, cx, cy, w, h, side):
    """outline points of one lens (side -1 = viewer-left lens, +1 = right)"""
    pts = []
    if t in ('round',):
        for k in range(64):
            a = 2 * math.pi * k / 64; pts.append((cx + w / 2 * math.cos(a), cy + h / 2 * math.sin(a)))
    elif t == 'cat':   # straight top rising outward to a wing, rounded bottom
        o = side   # outer direction
        top_in = (cx - o * w * 0.46, cy - h * 0.30); top_out = (cx + o * w * 0.60, cy - h * 0.78)
        pts.append(top_in); pts.append(top_out)
        pts.append((cx + o * w * 0.52, cy - h * 0.10))
        for k in range(0, 33):
            a = math.pi * k / 32   # bottom half-ellipse from the outer side to the inner side
            x = cx + o * (w / 2) * math.cos(a) * 0.98; y = cy + (h * 0.55) * math.sin(a) - h * 0.02
            pts.append((x, y))
        pts.append((cx - o * w * 0.50, cy - h * 0.12))
    else:   # rect / half / sun: rounded rectangle, sun slightly rounder at the bottom
        r = min(w, h) * (0.22 if t == 'rect' else 0.30 if t == 'half' else 0.38)
        x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
        for (qx, qy, a0) in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
            for k in range(9):
                a = math.radians(a0 + 90 * k / 8); pts.append((qx + r * math.cos(a), qy + r * math.sin(a)))
    return pts


def draw_glasses(size, E, spec, HW, TD, PT, tilt=0, egg_half=None):
    """RGBA layer (size) with the glasses for eye centres E (face space), slide TD, top pad PT."""
    T = TYPES[spec['type']]; col = tuple(spec.get('col') or T['col'])
    if spec['type'] == 'sun' and spec.get('col') is None: col = T['col']
    W_, H_ = size
    L = Image.new('RGBA', (W_ * SS, H_ * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    s = max(2, int(round(T['s'] * HW * SS)))
    w, h = T['w'] * HW, T['h'] * HW
    (xl, yl, hl), (xr, yr, hr) = E
    # the pair is RIGID (one object): both lenses on one line through the eyes' mean height, rolled at most 6 deg (a squint or wink
    # must not break the frame; Rick's glasses only roll with the whole head)
    ym = (yl + yr) / 2; ang = max(-6.0, min(6.0, math.degrees(math.atan2(yr - yl, max(xr - xl, 1)))))
    half = (xr - xl) / 2 * math.tan(math.radians(ang)); yl, yr = ym - half, ym + half
    if xr - xl < 0.27 * HW:   # a wink / squint trace reads the eyes too close: keep Rick's lens spacing (centres +-0.13..0.165 HW)
        xm = (xl + xr) / 2; xl, xr = xm - 0.135 * HW, xm + 0.135 * HW
    gap = xr - xl
    minb = 0.02 * HW if spec['type'] == 'cat' else 0.055 * HW   # v2 (owner 21:48Z archivist): Rick's rect/round bridge is a visible bar ~0.05-0.06 HW
    if gap < w + minb: w = max(0.16 * HW, gap - minb)   # narrow-set eyes: lenses shrink, never overlap, bridge always shows
    if spec['type'] == 'round': h = w
    C = []
    for (x, y, eh), side in (((xl, yl, hl), -1), ((xr, yr, hr), 1)):
        cx = (x + TD) * SS; cy = (y + 0.015 * HW + PT) * SS   # v2: lid line in the lens' upper third (Rick), brows clear above the frame
        C.append((cx, cy))
        P = _lens_poly(spec['type'], cx, cy, w * SS, h * SS, side)
        if spec['type'] == 'sun':
            d.polygon(P, fill=col + (240,))
            gx, gy = cx - w * SS * 0.18, cy - h * SS * 0.12   # one diagonal glint, upper-left (light from screen-left, rule 670)
            d.line([(gx - w * SS * 0.10, gy + h * SS * 0.10), (gx + w * SS * 0.06, gy - h * SS * 0.08)], fill=(235, 240, 245, 230), width=max(2, int(0.022 * HW * SS)))
        else:
            d.polygon(P, fill=(120, 120, 130, 10))   # clear lens, a 1-3 L tint at most (Rick #06/#12)
        if spec['type'] == 'half':   # browline: thick top bar + thin lower rim
            top = [p for p in P if p[1] <= cy - h * SS * 0.18]
            d.line(P + P[:1], fill=col + (255,), width=s, joint='curve')
            d.line(sorted(top, key=lambda p: p[0]), fill=col + (255,), width=int(s * 2.4), joint='curve')
        else:
            d.line(P + P[:1], fill=col + (255,), width=s, joint='curve')
    # bridge: straight bar in the upper third (round: thinner)
    (cl, yl_), (cr, yr_) = C
    by = lambda cy: cy - h * SS * (0.28 if spec['type'] != 'cat' else 0.18)
    bl = (cl + w * SS / 2 * (0.92 if spec['type'] == 'round' else 1.0), by(yl_)); br = (cr - w * SS / 2 * (0.92 if spec['type'] == 'round' else 1.0), by(yr_))
    if br[0] > bl[0]: d.line([bl, br], fill=col + (255,), width=max(2, int(s * T['bs'])))
    # temple arm on a turned face: from the FAR lens' outer edge back to the head outline, rising ~12 deg (Rick #13 49.5)
    if abs(TD) >= 0.075 * HW and egg_half:   # from the L2/R2 turn on (TD 81 px); slight turns (L1/R1, base turn) show no arm, as Rick's fronts
        far = 1 if TD > 0 else -1   # v2 (Rick #13 49.5 re-check): the arm runs from the lens on the side the face slid TOWARD, a short bar to that edge (the ear side), not across the head
        cx, cy = C[1] if far > 0 else C[0]
        x0 = cx + far * w * SS / 2; edge = (512 + far * egg_half * 0.97) * SS
        if (edge - x0) * far > 0.04 * HW * SS:
            dy = -abs(edge - x0) * math.tan(math.radians(12))
            d.line([(x0, cy - h * SS * 0.18), (edge, cy - h * SS * 0.18 + dy)], fill=col + (255,), width=s)
    L = L.resize((W_, H_), Image.LANCZOS)
    if tilt: L = L.rotate(tilt, resample=Image.BICUBIC, center=(512, PT + 540))
    return L


def apply(cast, force=False):
    if getattr(cast, '_GLASSES16', False): return
    if not force and os.environ.get('GLASSES16') != '1': return
    orig = cast.head
    X = cast.X

    def head(name, fk):
        c = cast.C[name]; spec = spec_of(cast, c)
        if not spec: return orig(name, fk)
        saved = c.pop('glasses', None); of = X.rick_outfit(c); og = of.pop('glasses', None) if of else None
        try: im = orig(name, fk)   # with the glasses keys removed: the traced Rick face is used and no fixed rings are drawn
        finally:
            if saved is not None: c['glasses'] = saved
            if og is not None: of['glasses'] = og
        ex = c['faces'][fk][3] if len(c['faces'][fk]) > 3 else ''
        TD = X.turn_dx(c, ex); PT, PB = X.pads(c); tilt = X.head_tilt(c, ex)
        if im.size[1] == 1024: PT = 0
        # v2 (owner 21:48Z pins on whistle faces): the frame is fixed to the HEAD, not the expression. Rick's glasses keep one place on
        # the face; the eyes move inside the lenses. Use the character's neutral eye frame for this turn (deadpan, same view).
        nb = 'deadpan' + ('@' + fk.split('@')[1] if '@' in fk else '')
        EN = eye_frame(cast, c, nb if cast.TRACES.get('deadpan') is not None else fk)
        EX = eye_frame(cast, c, fk)
        # spacing + level from the neutral face; the pair as a whole follows where this expression's eyes sit (mean x, mean y),
        # clamped to 0.13 HW sideways (G152: a side look slides the whole face group 0.09-0.125 W, so the glasses go with it) so a lop-sided trace (whistle squint) can't drag the frame off the face
        HW_ = cast.RHW; mxn = (EN[0][0] + EN[1][0]) / 2; myn = (EN[0][1] + EN[1][1]) / 2
        dx_ = max(-0.13 * HW_, min(0.13 * HW_, (EX[0][0] + EX[1][0]) / 2 - mxn)); dy_ = max(-0.04 * HW_, min(0.06 * HW_, (EX[0][1] + EX[1][1]) / 2 - myn))
        E = [(EN[0][0] + dx_, myn + dy_, EN[0][2]), (EN[1][0] + dx_, myn + dy_, EN[1][2])]
        im = im.copy(); im.alpha_composite(draw_glasses(im.size, E, spec, cast.RHW, TD, PT, tilt, egg_half=cast.RHW / 2))
        return im
    cast.head = head; cast._GLASSES16 = True; cast._head_pre_glasses16 = orig


# ================================================================================================================================
# v3 (owner 21:57-21:58Z: "the lens of the glasses dont properly cover the eyes like Rick has them do", "Retrace Rick's design for
# these exactly", "make sure our eyes fall in place"). Rick's frames are drawn from hand-read polygons (rick_glasses_traces.json,
# build_rick_glasses_traces.py), fixed to the head; then the traced EYES are moved and scaled into the lens openings to Rick's in-lens
# position (eye width / opening width, lid or centre height), for every expression and view; brows are lifted clear of the frame.
import json as _json, copy as _copy
_GT = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rick_glasses_traces.json')))
_RID = {'glassesguy': 'round13', 'greyglasses': 'grey06', 'blackglasses': 'rect12', 'cateye': 'cat06'}
_TYPEK = {'round': 'round13', 'rect': 'rect12', 'cat': 'cat06', 'half': 'rect12', 'sun': 'rect12'}


def style_of(c, spec):
    k = _RID.get(c.get('rick')) or _TYPEK.get(spec['type'], 'round13'); G = _GT[k]; G['_id'] = k; return G


def _bb(P):
    xs = [p[0] for p in P]; ys = [p[1] for p in P]; return min(xs), min(ys), max(xs), max(ys)


def geometry(G, HW, xc, yn):
    """lens openings etc in trace (face) coords: pair centre x xc; the neutral eye line yn sits where Rick's eye centre sits."""
    o = [_bb(L['inner']) for L in G['lenses']]
    h = (o[0][3] - o[0][1]) * HW
    E = G['eye']
    # where the eye's centre sits in the opening (fraction of h), so the neutral eye stays at yn
    ecf = E['at'] if E['mode'] == 'centre' else min(0.9, E['at'] + 0.30)
    oc0 = ((o[0][1] + o[0][3]) / 2) * HW   # opening centre v (HW units -> px) relative to the pair origin
    yc = yn - (ecf - 0.5) * h - oc0       # pair origin y
    P = lambda pts: [(xc + u * HW, yc + v * HW) for u, v in pts]
    lenses = [dict(outer=P(L['outer']), inner=P(L['inner'])) for L in G['lenses']]
    return dict(yc=yc, xc=xc, lenses=lenses, bridge=P(G['bridge']), openings=[_bb(L['inner']) for L in lenses],
                outers=[_bb(L['outer']) for L in lenses])


EYE4 = {   # v4 eye-in-lens targets, fraction of the lens OPENING bbox (Rick lens zooms #13, #06 62.5, #12 47.8, #06 62.5)
    'round13': dict(w=0.86, mode='centre', at=0.55, dx=0.0),   # glassesguy: eye sits centre-low, a touch outward
    'grey06': dict(w=0.98, mode='top', at=0.34),                  # greyglasses: flat lid across the lens at ~0.4 H, eye hangs below
    'rect12': dict(w=0.88, mode='top', at=0.18),                  # blackglasses: lid in the top fifth, iris hangs to ~0.85 H
    'cat06': dict(w=0.95, mode='top', at=0.24),                   # cateye: lid at ~0.3 H under the top bar, iris low and big
}


# v5 (Dec 7 ~22:20Z): resting frame roll per Rick design, degrees, + = the right lens higher (counter-clockwise on screen).
# Rick #12 47.8 blackglasses: lens centroids 103.5 px apart, right lens 12.1 px higher -> 6.7 deg (the traces are levelled, see
# build_rick_glasses_traces.py l.41). The frame AND the in-lens eyes (and brows) roll together about the neutral eye-line centre.
ROLL5 = {'rect12': 6.7}
# v5: Rick #13 glassesguy neutral = open round grey pupil, no lid (z13s.png: inner lens d ~49 px, pupil d 18.5 = 0.38, grey (84,79,85),
# centred +0.07 R low). Used for the neutral/deadpan face only; other expressions keep their own eye shapes.
OPEN5 = {'round13': dict(d=0.38, dx=0.0, dy=0.035, col=(84, 79, 85))}


def _rot(P, cx, cy, deg):
    if not deg: return P
    t = math.radians(deg); c_, s_ = math.cos(t), math.sin(t)
    return [(cx + (x - cx) * c_ + (y - cy) * s_, cy - (x - cx) * s_ + (y - cy) * c_) for x, y in P]


def roll_geo(geo, cx, cy, deg):
    if not deg: return geo
    R = lambda P: _rot(P, cx, cy, deg)
    lenses = [dict(outer=R(L['outer']), inner=R(L['inner'])) for L in geo['lenses']]
    g = dict(geo); g.update(lenses=lenses, bridge=R(geo['bridge']), openings=[_bb(L['inner']) for L in lenses],
                            outers=[_bb(L['outer']) for L in lenses], roll=deg, rc=(cx, cy))
    return g


def _convex(P):
    P = sorted(set((round(a, 3), round(b, 3)) for a, b in P))
    if len(P) < 3: return P
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]   # counter-clockwise


def _clip(subj, clipper):
    """Sutherland-Hodgman: subject polygon clipped by a convex CCW polygon"""
    out = list(subj)
    n = len(clipper)
    for i in range(n):
        A, B = clipper[i], clipper[(i + 1) % n]; inp = out; out = []
        if not inp: break
        ins = lambda p: (B[0] - A[0]) * (p[1] - A[1]) - (B[1] - A[1]) * (p[0] - A[0]) >= 0
        def X(p, q):
            x1, y1 = p; x2, y2 = q; x3, y3 = A; x4, y4 = B
            den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4) or 1e-9
            t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
            return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
        S = inp[-1]
        for E in inp:
            if ins(E):
                if not ins(S): out.append(X(S, E))
                out.append(E)
            elif ins(S): out.append(X(S, E))
            S = E
    return out


def _inside(pt, poly):
    x, y = pt; ins = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1: ins = not ins
    return ins



# v7 (owner 23:58Z "there are numerous faces with broken eye drawings still"): behind glasses the traced eye scraps are replaced
# by CLEAN eyes drawn per face type inside each lens (Rick's glasses eyes are simple: #12 lid + big dark iris under it, #13 open
# grey pupil, #06 lid + iris). Matched pairs unless the face is a wink/skeptical. Brows and mouths stay traced.
T7 = {}
for _k, _v in {
    'open': 'neutral innocent eager oh tongue smile grin cheesy_grin whistle',
    'half': 'deadpan smug smug_grin frown annoyed queasy dazed proud',
    'low': 'sleepy hypnotized_lids squint',
    'wide': 'panic_rings starstruck terrified manic_grin surprise shock startle panic stunned hypnotized',
    'happy': 'beam_open smug_laugh happy laugh open_smile proud_blush',
    'closed': 'content sigh asleep blink closed_annoyed',
    'squeeze': 'wince_o ouch squeeze wince',
    'angry': 'angry_teeth shout_teeth snarl determined stern angry shout rage rage_red',
    'angry_low': 'angry_squint',
    'sad': 'sad_tilt worried nervous sad sad_tears',
    'up': 'look_up', 'down': 'look_down', 'side': 'side_eye'}.items():
    for _f in _v.split(): T7[_f] = (_k, _k)
T7.update({'cry_laugh': ('happy', 'happy'), 'skeptical': ('half', 'open'), 'wink': ('open', 'happy'), 'wink_grin': ('open', 'happy')})
STY7 = {'round13': dict(iris=(84, 79, 85), lid=False, d=0.40), 'rect12': dict(iris=(40, 30, 36), lid=True, d=0.46),
        'grey06': dict(iris=(40, 30, 36), lid=True, d=0.44), 'cat06': dict(iris=(40, 30, 36), lid=True, d=0.46)}


def _stroke(P, w):
    """polyline -> filled outline polygon of width w (square ends)"""
    L, R = [], []
    for i, (x, y) in enumerate(P):
        a = P[max(i - 1, 0)]; b = P[min(i + 1, len(P) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n * w / 2, dx / n * w / 2
        L.append((x + nx, y + ny)); R.append((x - nx, y - ny))
    return L + R[::-1]


def _ell(cx, cy, rx, ry, a0=0, a1=360, n=36):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def eyes7(kind, side, box, sty, HW):
    """clean eye polygons for one lens. box = opening bbox; side 0 = screen-left lens (its nose side is +x)."""
    ox0, oy0, ox1, oy1 = box; ow, oh = ox1 - ox0, oy1 - oy0; cx, cy = (ox0 + ox1) / 2, (oy0 + oy1) / 2
    w = 0.030 * HW; K = 'K'; ir = sty['d'] * ow / 2; IC = list(sty['iris']); nose = 1 if side == 0 else -1
    out = []
    def iris(x, y, r=ir, below=None):
        P = _ell(x, y, r, r)
        if below is not None: P = _clip(P, [(ox0 - 50, below), (ox1 + 50, below), (ox1 + 50, oy1 + 50), (ox0 - 50, oy1 + 50)])
        if len(P) >= 3: out.append({'fill': IC, 'pts': P})
    def lid(y0, y1):   # y0 at the outer end, y1 at the nose end
        xa, xb = (ox0 + 0.08 * ow, ox1 - 0.08 * ow)
        ya, yb = (y0, y1) if nose > 0 else (y1, y0)
        out.append({'fill': K, 'pts': _stroke([(xa, ya), (xb, yb)], w)})
    lidded = sty['lid']
    if kind in ('open', 'up', 'down', 'side', 'half', 'low', 'angry', 'angry_low', 'sad'):
        dy = {'up': -0.16, 'down': 0.16}.get(kind, 0.0) * oh; dx = (0.16 * ow * -nose if kind == 'side' else 0.0)
        if kind == 'side': dx = 0.16 * ow   # both irises to screen-right
        ly = {'open': 0.24, 'up': 0.20, 'down': 0.32, 'side': 0.26, 'half': 0.42, 'low': 0.55, 'angry': 0.36, 'angry_low': 0.50, 'sad': 0.34}[kind]
        y = oy0 + ly * oh
        if kind in ('angry', 'angry_low'): y0, y1 = y - 0.10 * oh, y + 0.10 * oh
        elif kind == 'sad': y0, y1 = y + 0.10 * oh, y - 0.10 * oh
        else: y0 = y1 = y
        if not lidded and kind in ('open', 'up', 'down', 'side'):
            iris(cx + dx, cy + dy)
        else:
            iy = max(y0, y1) - 0.02 * oh + ir * 0.75 + dy
            iris(cx + dx, min(iy, oy1 - ir * 0.6), below=min(y0, y1) if kind not in ('angry', 'angry_low', 'sad') else None)
            if kind in ('angry', 'angry_low', 'sad'):   # clip the iris under the slanted lid
                xa, xb = ox0 - 50, ox1 + 50; ya, yb = ((y0, y1) if nose > 0 else (y1, y0))
                sa = (yb - ya) / max(ox1 - ox0, 1)
                hp = [(xa, ya - sa * (ox0 - xa)), (xb, yb + sa * (xb - ox1)), (xb, oy1 + 80), (xa, oy1 + 80)]
                if out: out[-1]['pts'] = _clip(out[-1]['pts'], hp)
                if out and len(out[-1]['pts']) < 3: out.pop()
            lid(y0, y1)
    elif kind == 'wide':
        out.append({'fill': K, 'pts': _stroke(_ell(cx, cy, 0.34 * ow, 0.34 * ow), w * 0.8)})
        out.append({'fill': IC if not lidded else K, 'pts': _ell(cx, cy, 0.11 * ow, 0.11 * ow)})
    elif kind == 'happy':
        out.append({'fill': K, 'pts': _stroke(_ell(cx, cy + 0.14 * oh, 0.30 * ow, 0.26 * oh, 200, 340, 16), w)})
    elif kind == 'closed':
        out.append({'fill': K, 'pts': _stroke(_ell(cx, cy - 0.10 * oh, 0.30 * ow, 0.18 * oh, 20, 160, 16), w)})
    elif kind == 'squeeze':
        tip = (cx + nose * 0.20 * ow, cy); a = (cx - nose * 0.22 * ow, cy - 0.22 * oh); b = (cx - nose * 0.22 * ow, cy + 0.22 * oh)
        out.append({'fill': K, 'pts': _stroke([a, tip, b], w)})
    return out




def _toothy_grin(xc, y, HW):
    """Rick #14 cry-laugh mouth: wide dark D (flat top, round bottom), a white upper-teeth band with dividers"""
    w, d = 0.15 * HW, 0.10 * HW
    D = [(xc - w, y)] + [(xc + w * math.cos(math.radians(a)), y + d * math.sin(math.radians(a))) for a in range(0, 181, 10)][::-1][::-1]
    D = [(xc - w, y), (xc + w, y)] + [(xc + w * math.cos(math.radians(a)), y + d * math.sin(math.radians(a))) for a in range(0, 181, 10)]
    out = [{'fill': 'K', 'pts': D}]
    th = 0.045 * HW; tw = w * 0.95
    out.append({'fill': [250, 248, 245], 'pts': [(xc - tw, y + 0.008 * HW), (xc + tw, y + 0.008 * HW), (xc + w * 0.84, y + th), (xc - w * 0.84, y + th)]})
    for k in (-1, 0, 1):
        x = xc + k * tw / 2.2
        out.append({'fill': 'K', 'pts': [(x - 0.0025 * HW, y + 0.010 * HW), (x + 0.0025 * HW, y + 0.010 * HW), (x + 0.0025 * HW, y + th), (x - 0.0025 * HW, y + th)]})
    return out


MOUTH8 = {'cry_laugh': _toothy_grin}


def _inbox(a, b, m=2):
    return a != b and a[0] >= b[0] - m and a[2] <= b[2] + m and a[1] >= b[1] - m and a[3] <= b[3] + m


def fit_eyes(cast, t, geo, G, HW):
    """copy of trace t with each side's eye shapes moved/scaled into its lens opening and brows lifted above the frame."""
    t = _copy.deepcopy(t)
    eyes, ey, mouth = cast._classify(t)
    mid = (eyes[0][1] + eyes[1][1]) / 2 if len(eyes) == 2 else geo['xc']
    mids = set(id(p) for p in mouth)
    info = []
    for p in t['polys']:
        if id(p) in mids: continue
        x0, y0, x1, y1 = _bb(p['pts']); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = x1 - x0, y1 - y0
        info.append((p, cx, cy, w, h, (x0, y0, x1, y1)))
    _k7 = T7.get(G.get('_face', '')) if (os.environ.get('GLASSES16_EYE7', '1') == '1' and G.get('_id') in STY7) else None
    if os.environ.get('GLASSES16_SYM', '1') == '1' and not _k7:   # v6 (C16 23:50Z, archivist sheet): broken traces left one lens empty or
        # with a dot + offset ring; Rick's glasses faces have a matching pair. If one side's eye group is missing or < 35 % of the
        # other's area, drop it and mirror the good side about the face centre. Stray specks in the eye/brow band are dropped.
        grp = []
        for side in (0, 1):
            mine = [q for q in info if (q[1] < mid) == (side == 0) and abs(q[1] - mid) < 0.40 * HW]
            br = [q for q in mine if ey - 0.26 * HW < q[2] < ey - 0.045 * HW and q[4] < 0.75 * max(q[3], 1) and q[3] > 0.05 * HW]
            ep = [q for q in mine if q not in br and ey - 0.11 * HW < q[2] < ey + 0.12 * HW and q[4] < 0.30 * HW]
            ep += [q for q in mine if q not in ep and q not in br and any(_inbox(q[5], e[5]) for e in ep)]
            for q in mine:
                if q not in br and q not in ep and ey - 0.36 * HW < q[2] < ey and max(q[3], q[4]) < 0.05 * HW:
                    q[0]['pts'] = [q[0]['pts'][0]] * 3
            grp.append(ep)
        ar = [max([q[3] * q[4] for q in g] or [0]) for g in grp]
        lo = 0 if ar[0] < ar[1] else 1
        def _nested(g):   # shapes lying inside the largest shape's box (a pupil inside its eye ring)
            if not g: return 0
            b = max(g, key=lambda q: q[3] * q[4])[5]
            return sum(1 for q in g if q[5] != b and q[5][0] >= b[0] - 2 and q[5][2] <= b[2] + 2 and q[5][1] >= b[1] - 2 and q[5][3] <= b[3] + 2)
        nn = [_nested(g) for g in grp]
        if ar[0] and ar[1] and 0.6 < ar[0] / ar[1] < 1.67 and (nn[0] > 0) != (nn[1] > 0):   # one ring lost its pupil: mirror the full side
            lo = 0 if nn[0] < nn[1] else 1; ar[lo] = 0
        if ar[1 - lo] > 0 and ar[lo] < 0.35 * ar[1 - lo]:
            for q in grp[lo]: q[0]['pts'] = [q[0]['pts'][0]] * 3
            for q in grp[1 - lo]:
                n = _copy.deepcopy(q[0]); n['pts'] = [(2 * mid - a, b) for a, b in reversed(q[0]['pts'])]; t['polys'].append(n)
        info = []
        for p in t['polys']:
            if id(p) in mids: continue
            x0, y0, x1, y1 = _bb(p['pts']); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = x1 - x0, y1 - y0
            info.append((p, cx, cy, w, h, (x0, y0, x1, y1)))
    E = G['eye']; topf = geo['outers'][0][1]
    for side, (ox0, oy0, ox1, oy1) in enumerate(geo['openings']):
        left = side == 0
        mine = [q for q in info if (q[1] < mid) == left and abs(q[1] - mid) < 0.40 * HW]
        brows = [q for q in mine if ey - 0.26 * HW < q[2] < ey - 0.045 * HW and q[4] < 0.75 * max(q[3], 1) and q[3] > 0.05 * HW]
        eyep = [q for q in mine if q not in brows and ey - 0.11 * HW < q[2] < ey + 0.12 * HW and q[4] < 0.30 * HW]
        eyep += [q for q in mine if q not in eyep and q not in brows and any(_inbox(q[5], e[5]) for e in eyep)]   # v6: pupils of a raised eye
        k7 = T7.get(G.get('_face', '')) if os.environ.get('GLASSES16_EYE7', '1') == '1' else None
        if k7 and G.get('_id') in STY7:
            botf7 = max(o[3] for o in geo['outers']); topf7 = min(o[1] for o in geo['outers'])
            mine7 = [q for q in info if (q[1] < mid) == (side == 0) and abs(q[1] - mid) < 0.50 * HW]
            for q in mine7:   # every traced eye scrap on this side goes (3/4 traces put pupils outside the lens); clean eyes instead
                if q not in brows and ((topf7 - 0.10 * HW < q[2] < botf7 + 0.10 * HW and q[4] < 0.35 * HW) or
                                       (topf7 - 0.32 * HW < q[2] <= topf7 - 0.10 * HW and max(q[3], q[4]) < 0.08 * HW and q[4] > 0.5 * q[3])):   # + stray pupils above (round, not brows)
                    q[0]['pts'] = [q[0]['pts'][0]] * 3
            for p7 in eyes7(k7[side], side, (ox0, oy0, ox1, oy1), STY7[G['_id']], HW):
                P_ = _rot(p7['pts'], (ox0 + ox1) / 2, (oy0 + oy1) / 2, geo.get('roll', 0))
                C_ = _clip(P_, _convex(geo['lenses'][side]['inner']))
                if len(C_) >= 3: t['polys'].append({'fill': p7['fill'], 'pts': C_})
            eyep = []
        if eyep:
            # v4 (owner 21:57Z "the lens of the glasses dont properly cover the eyes like Rick has them do"): the eye FILLS the lens to
            # Rick's fraction (EYE4, measured on the Rick lens zooms), uniform scale (the expression's own shape is kept), then shrunk
            # only as far as needed to stay inside the lens opening polygon (inset margin).
            x0 = min(q[5][0] for q in eyep); y0 = min(q[5][1] for q in eyep); x1 = max(q[5][2] for q in eyep); y1 = max(q[5][3] for q in eyep)
            bw, bh = max(x1 - x0, 1), max(y1 - y0, 1); ow, oh = ox1 - ox0, oy1 - oy0
            P4 = EYE4.get(G.get('_id'), dict(w=0.75, mode='top', at=0.25))
            big = max(eyep, key=lambda q: q[3] * q[4])   # scale by the largest eye shape (a trace may stack offset copies on one side)
            s = P4['w'] * ow / max(big[3], 1)
            inner = geo['lenses'][side]['inner']; icx = sum(a for a, _ in inner) / len(inner); icy = sum(b for _, b in inner) / len(inner)
            mg = 0.035 * ow; inset = [(icx + (a - icx) * (1 - mg / max(abs(a - icx), mg * 1.01) * 0.0) - (mg if a > icx else -mg), icy + (b - icy) - (mg * 0.7 if b > icy else -mg * 0.7)) for a, b in inner]
            ccx, ccy = (x0 + x1) / 2, (y0 + y1) / 2
            tx = (ox0 + ox1) / 2 + P4.get('dx', 0.0) * ow
            # v4: Rick draws the eye UNDER the frame, so its lid runs rim to rim (#06 62.5 grey, cat): scale to the target width, cap
            # the height to the opening, then CLIP the eye to the lens opening; the frame drawn on top makes the clean edge.
            s = min(s, 0.92 * oh / bh)
            if P4['mode'] == 'centre': ty = oy0 + P4['at'] * oh
            else: ty = oy0 + P4['at'] * oh + bh * s / 2
            ty = min(ty, oy1 - 0.05 * oh - bh * s / 2)
            hull = _convex(inner)
            if G.get('_neutral') and G.get('_id') in OPEN5:   # v5: Rick's neutral eye type for this design replaces the trace's lid eye
                o5 = OPEN5[G['_id']]; r5 = o5['d'] * ow / 2; cx5 = (ox0 + ox1) / 2 + o5['dx'] * ow; cy5 = (oy0 + oy1) / 2 + o5['dy'] * oh
                eyep[0][0]['pts'] = [(cx5 + r5 * math.cos(2 * math.pi * k / 40), cy5 + r5 * math.sin(2 * math.pi * k / 40)) for k in range(40)]
                eyep[0][0]['fill'] = list(o5['col'])
                for q in eyep[1:]: q[0]['pts'] = [q[0]['pts'][0]] * 3
            for q in ([] if (G.get('_neutral') and G.get('_id') in OPEN5) else eyep):
                P_ = [(tx + (a - ccx) * s, ty + (b - ccy) * s) for a, b in q[0]['pts']]
                P_ = _rot(P_, tx, ty, geo.get('roll', 0))   # v5: eyes roll with the frame
                C_ = _clip(P_, hull)
                q[0]['pts'] = C_ if len(C_) >= 3 else [P_[0], P_[0], P_[0]]
            _it = 0
            if os.environ.get('G4DBG'): print('G4', G.get('_id'), side, 'bw', round(bw), 'ow', round(ow), 'oh', round(oh), 's0', round(P4['w'] * ow / bw, 3), 's', round(s, 3), 'it', _it)
        for q in brows:   # Rick: brows sit above the frame, never on or under it
            if geo.get('roll'):   # v5: brows roll with the face group
                q[0]['pts'] = _rot(q[0]['pts'], geo['rc'][0], geo['rc'][1], geo['roll']); q = (q[0],) + q[1:5] + (_bb(q[0]['pts']),)
                topf = geo['outers'][side][1]
            lim = topf - G.get('brow_gap', 0.012) * HW
            if q[5][3] > lim:
                d = q[5][3] - lim; q[0]['pts'] = [(a, b - d) for a, b in q[0]['pts']]
    # v8 (owner 01:41Z: brows doubled/missing/broken, extra mouths, "no face"): on glasses kinds with a T7 face type the WHOLE
    # upper face is drawn: every dark traced scrap except the mouth goes, a clean brow pair is drawn per eye type above the frame,
    # and the mouth is reduced to one group (the cluster around its largest piece); a missing mouth gets Rick's deadpan tick.
    if _k7 and os.environ.get('GLASSES16_FACE8', '1') == '1':
        dark = lambda f: f == 'K' or (isinstance(f, (list, tuple)) and sum(f[:3]) < 260)
        botf8 = max(o[3] for o in geo['outers']); lowq = []
        for q in info:
            if not dark(q[0].get('fill')): continue
            if q[5][1] > botf8 + 0.04 * HW: lowq.append(q)   # lower face: judged against the mouth below
            else: q[0]['pts'] = [q[0]['pts'][0]] * 3
        BT = {'open': 'arch', 'half': 'flat', 'low': 'flat', 'wide': 'high', 'happy': 'arch', 'closed': 'arch', 'squeeze': 'angry',
              'angry': 'angry', 'angry_low': 'angry', 'sad': 'sad', 'up': 'high', 'down': 'flat', 'side': 'flat'}
        bw_ = 0.040 * HW
        for side in (0, 1):
            x0, y0, x1, y1 = geo['outers'][side]; cx = (x0 + x1) / 2; L_ = 0.86 * (x1 - x0); nose = 1 if side == 0 else -1
            kind = _k7[side]; bt = BT.get(kind, 'arch')
            bt = {'cry_laugh': 'arch'}.get(G.get('_face'), bt)   # Rick #14 cry-laugh: soft arcs (high ones vanish under hair)
            if _k7[0] != _k7[1] and kind in ('open',) and G.get('_face') == 'skeptical': bt = 'high'
            base = y0 - ((0.095 if bt == 'high' else 0.060) + (0.02 if G.get('_id') == 'cat06' else 0.0)) * HW
            xo, xn = cx - nose * L_ / 2, cx + nose * L_ / 2
            if bt == 'angry': P = [(xo, base - 0.035 * HW), (cx, base - 0.005 * HW), (xn, base + 0.030 * HW)]
            elif bt == 'sad': P = [(xo, base + 0.025 * HW), (cx, base - 0.005 * HW), (xn, base - 0.035 * HW)]
            elif bt == 'flat': P = [(xo, base + 0.008 * HW), (cx, base - 0.004 * HW), (xn, base + 0.008 * HW)]
            else: P = [(xo, base + 0.018 * HW), (cx, base - 0.016 * HW), (xn, base + 0.014 * HW)]
            P = [P[0]] + [((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2 - 0.004 * HW)] + [P[1]] + \
                [((P[1][0] + P[2][0]) / 2, (P[1][1] + P[2][1]) / 2 - 0.004 * HW)] + [P[2]]
            if geo.get('roll'): P = _rot(P, geo['rc'][0], geo['rc'][1], geo['roll'])
            t['polys'].append({'fill': 'K', 'pts': _stroke(P, bw_)})
        if G.get('_face') in MOUTH8:   # a face whose traced mouth is unusable gets Rick's drawn mouth
            for p in t['polys']:
                if id(p) in mids: p['pts'] = [p['pts'][0]] * 3
            for q in lowq: q[0]['pts'] = [q[0]['pts'][0]] * 3
            t['polys'].extend(MOUTH8[G['_face']](geo['xc'], botf8 + 0.13 * HW, HW))
        live = [p for p in t['polys'] if id(p) in mids and len(set(map(tuple, p['pts']))) > 1]
        if live:
            botf8 = max(o[3] for o in geo['outers'])
            low8 = [p for p in live if (_bb(p['pts'])[1] + _bb(p['pts'])[3]) / 2 > botf8 + 0.04 * HW and dark(p.get('fill'))] or live   # a piece up at the lens is never the mouth
            big = max(low8, key=lambda p: (_bb(p['pts'])[2] - _bb(p['pts'])[0]) * max(_bb(p['pts'])[3] - _bb(p['pts'])[1], 0.02 * HW))
            bx = _bb(big['pts']); m_ = 0.012 * HW   # only pieces touching the main mouth (teeth, tongue) stay
            for p in live:
                b = _bb(p['pts'])
                if b[2] < bx[0] - m_ or b[0] > bx[2] + m_ or b[3] < bx[1] - m_ or b[1] > bx[3] + m_: p['pts'] = [p['pts'][0]] * 3
            mouth = [p for p in mouth if len(set(map(tuple, p['pts']))) > 1]
            for q in lowq:   # teeth lines inside the mouth stay; stray dark pieces elsewhere on the lower face go
                b = q[5]
                if b[2] < bx[0] - 0.02 * HW or b[0] > bx[2] + 0.02 * HW or b[3] < bx[1] - 0.02 * HW or b[1] > bx[3] + 0.02 * HW:
                    q[0]['pts'] = [q[0]['pts'][0]] * 3
        else:
            for q in lowq: q[0]['pts'] = [q[0]['pts'][0]] * 3
            my = botf8 + 0.16 * HW
            xc8 = geo['xc']; k8 = _k7[0]
            if k8 in ('happy', 'closed'): P8 = _ell(xc8, my - 0.03 * HW, 0.075 * HW, 0.04 * HW, 20, 160, 12)   # smile arc
            elif k8 == 'sad': P8 = _ell(xc8, my + 0.03 * HW, 0.06 * HW, 0.03 * HW, 200, 340, 12)              # frown arc
            else: P8 = [(xc8 - 0.05 * HW, my), (xc8 + 0.05 * HW, my - 0.006 * HW)]                                # deadpan tick
            if k8 == 'wide': t['polys'].append({'fill': 'K', 'pts': _ell(xc8, my, 0.035 * HW, 0.045 * HW)})
            else: t['polys'].append({'fill': 'K', 'pts': _stroke(P8, 0.032 * HW)})
    # v6 (C16 23:45Z): the mouth never touches the frame. Rick's glasses faces keep the mouth >= ~0.06 HW under the lens bottom
    # (#12 archivist, #13 teen, #06 grandma/fishwife); a wide nervous grin trace reached the rim. Move the whole mouth group down.
    if mouth and os.environ.get('GLASSES16_MOUTH', '1') == '1':
        botf = max(o[3] for o in geo['outers']); gap = G.get('mouth_gap', 0.06) * HW
        lowtop = lambda p: min(b for _, b in p['pts'])
        if len({id(p) for p in mouth}) > 1:   # a thin stray "mouth" piece up at the lens while the real mouth sits lower: drop it
            low = max(mouth, key=lowtop)
            for p in mouth:
                if p is not low and lowtop(p) < botf + gap and lowtop(low) >= botf + gap and max(b for _, b in p['pts']) - lowtop(p) < 0.04 * HW:
                    p['pts'] = [p['pts'][0]] * 3
            mouth = [p for p in mouth if len(set(map(tuple, p['pts']))) > 1]
        mt = min([b for p in mouth for _, b in p['pts']] or [botf + gap])
        if mt < botf + gap:
            d = botf + gap - mt
            for p in t['polys']:
                if id(p) in mids: p['pts'] = [(a, b + d) for a, b in p['pts']]
    return t


def draw_v3(size, geo, G, HW, TD, PT, tilt=0, egg_half=None):
    W_, H_ = size; col = tuple(G['col'])
    M = Image.new('L', (W_ * SS, H_ * SS), 0); d = ImageDraw.Draw(M)
    S_ = lambda P: [((x + TD) * SS, (y + PT) * SS) for x, y in P]
    for L in geo['lenses']: d.polygon(S_(L['outer']), fill=255)
    d.polygon(S_(geo['bridge']), fill=255)
    for L in geo['lenses']: d.polygon(S_(L['inner']), fill=0)
    # temple arm on a turned face: short bar from the lens on the slide side to that head edge (Rick #13 49.5)
    if abs(TD) >= 0.075 * HW and egg_half:
        far = 1 if TD > 0 else -1; ob = geo['outers'][1 if far > 0 else 0]
        x0 = (ob[2] if far > 0 else ob[0]); y0 = ob[1] + (ob[3] - ob[1]) * 0.30
        edge = 512 + far * egg_half * 0.97 - TD
        if (edge - x0) * far > 0.02 * HW:
            dy = -abs(edge - x0) * math.tan(math.radians(10)); sw = max(2, int(0.022 * HW * SS))
            d.line([S_([(x0 - far * 2, y0)])[0], S_([(edge, y0 + dy)])[0]], fill=255, width=sw)
    L = Image.new('RGBA', M.size, col + (0,)); L.putalpha(M)
    # a darker rim edge, as Rick's frames carry
    from PIL import ImageFilter
    E_ = M.filter(ImageFilter.FIND_EDGES).point(lambda v: 200 if v > 40 else 0)
    dark = Image.new('RGBA', M.size, tuple(int(v * 0.6) for v in col) + (0,)); dark.putalpha(E_)
    L.alpha_composite(dark)
    T = Image.new('L', M.size, 0); dt = ImageDraw.Draw(T)
    for Ls in geo['lenses']: dt.polygon(S_(Ls['inner']), fill=6)   # clear lens, barely tinted (Rick #06/#12)
    tint = Image.new('RGBA', M.size, (120, 120, 130, 0)); tint.putalpha(T)
    out = Image.new('RGBA', M.size, (0, 0, 0, 0)); out.alpha_composite(tint); out.alpha_composite(L)
    out = out.resize((W_, H_), Image.LANCZOS)
    if tilt: out = out.rotate(tilt, resample=Image.BICUBIC, center=(512, PT + 540))
    return out


SUB6 = {'sleepy': ('blink', 'sigh', 'content'), 'wink': ('smug', 'grin', 'happy'), 'proud_blush': ('proud', 'happy', 'smile'),
        'startle': ('shock', 'surprise'), 'stunned': ('shock', 'surprise'), 'hypnotized': ('surprise', 'shock'),
        'hypnotized_lids': ('blink', 'sigh'), 'sad_tears': ('worried', 'sad', 'nervous')}


def apply_v3(cast, force=False):
    if getattr(cast, '_GLASSES16', False): return
    if not force and os.environ.get('GLASSES16') != '1': return
    orig = cast.head; X = cast.X; HW = cast.RHW

    def head(name, fk):
        c = cast.C[name]; spec = spec_of(cast, c)
        if not spec: return orig(name, fk)
        b_, v_ = (fk.split('@') + [''])[:2]
        if b_ in SUB6 and cast.TRACES.get(b_) is None and os.environ.get('GLASSES16_SUB', '1') == '1':
            # v6: a drawn (untraced) face puts our fixed-spot eyes under the frame (they poke out / double rings): use the nearest
            # traced Rick face of that kind, whose eyes go INTO the lenses.
            for alt in SUB6[b_]:
                k_ = alt + ('@' + v_ if v_ else '')
                if cast.TRACES.get(alt) is not None and k_ in c['faces']: return head(name, k_)
        G = style_of(c, spec)
        nb = 'deadpan' + ('@' + fk.split('@')[1] if '@' in fk else '')
        EN = eye_frame(cast, c, nb if cast.TRACES.get('deadpan') is not None else fk)
        yn = (EN[0][1] + EN[1][1]) / 2
        geo = geometry(G, HW, 512, yn)
        roll = (c.get('glasses16') or {}).get('roll', ROLL5.get(G['_id'], 0.0))
        G['_neutral'] = fk.split('@')[0] in ('deadpan', 'neutral')
        G['_face'] = fk.split('@')[0]
        geo = roll_geo(geo, 512, yn, roll)
        tb = fk.split('@')[0]; t0 = cast.TRACES.get(tb)
        saved = c.pop('glasses', None); of = X.rick_outfit(c); og = of.pop('glasses', None) if of else None
        om = cast._mirror_trace
        try:
            if t0 is not None: cast.TRACES[tb] = fit_eyes(cast, t0, geo, G, HW)
            cast._mirror_trace = lambda t, s: fit_eyes(cast, om(t, s), geo, G, HW)
            im = orig(name, fk)
        finally:
            if t0 is not None: cast.TRACES[tb] = t0
            cast._mirror_trace = om
            if saved is not None: c['glasses'] = saved
            if og is not None: of['glasses'] = og
        if tb.startswith('back'): return im   # v6: back of the head shows no glasses (rule 606: blank head; frames sit on the face)
        ex = c['faces'][fk][3] if len(c['faces'][fk]) > 3 else ''
        TD = X.turn_dx(c, ex); PT, PB = X.pads(c); tilt = X.head_tilt(c, ex)
        if im.size[1] == 1024: PT = 0
        im = im.copy(); im.alpha_composite(draw_v3(im.size, geo, G, HW, TD, PT, tilt, egg_half=HW / 2))
        return im
    cast.head = head; cast._GLASSES16 = True; cast._head_pre_glasses16 = orig


if os.environ.get('GLASSES16_V', '3') == '3':
    apply = apply_v3
