"""face2 (thread "Make faces move like Rick's", Dec 8 2026): one clean face per expression, built from LABELLED PARTS.

Why: the old route draws whole auto-traced Rick frames (rick_face_traces.json) through 3 patch layers. Many traces came from angled
frames and carry doubled brows, missing brows, one-sided eyes, eye-line 'mouths', faces with no mouth (owner Dec 8 01:41Z list).
face2 rebuilds every expression from parts that are each checked once:
  browL, browR  : Rick's neutral brow (traced), placed + rotated per brow type
  eyeL, eyeR    : Rick's lid-and-dot eye (traced, neutral) or a drawn Rick eye type (dot, ring, arc, closed lid, chevron, ...)
  mouth         : the expression's own traced mouth when clean (one group, centred), else a drawn Rick mouth
  extras        : sweat / tears / blush stay with cast's ex tokens (drawn once by cast.extras)
Every part has numeric params (dx, dy, rot, scale, lid 'open', pupil look) so the motion planner can make in-betweens
(half lids, brow dips/raises, mouth size ramps, eye darts) without new art.
Output: a trace dict {'polys': [...]} that cast.head() draws exactly like a Rick trace, so hair, hats, facial hair, turns,
skin and ink all keep working.  apply(cast) installs it for every non-glasses character."""
import json, math, copy, os
import numpy as np, cv2
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
S = 2
W = 754.0                       # head (skin) width in card px (faces152 W)
CX = 512.0
EY = 540.0                      # eye line (neutral, after the G154 raise)
EXL, EXR = 416.0, 625.0         # eye centres (neutral trace)
BROW_DY = -107.0                # brow centre above the eye line (neutral trace 433 vs 540)
MOUTH_Y = 684.0                 # mouth centre (neutral)
ST_EYE, ST_BROW, ST_MOUTH = 0.033 * W, 0.042 * W, 0.041 * W
MAROON = (58, 20, 24); TONGUE = (200, 80, 90); PINK = (214, 110, 120); WHITE = (252, 250, 248)


def w(f): return f * W


# ---------------------------------------------------------------- raster helpers (2x supersampled masks -> polys)
def _canvas():
    m = Image.new('L', (1024 * S, 1024 * S), 0); return m, ImageDraw.Draw(m)


def _s(P): return [(x * S, y * S) for x, y in P]


def m_stroke(P, st):
    m, d = _canvas(); Q = _s(P); r = st * S / 2
    d.line(Q, fill=255, width=max(1, int(round(st * S))), joint='curve')
    for x, y in (Q[0], Q[-1]): d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return np.array(m)


def m_ell(cx, cy, rx, ry):
    m, d = _canvas(); d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=255); return np.array(m)


def m_poly(P):
    m, d = _canvas()
    if len(P) >= 3: d.polygon(_s(P), fill=255)
    return np.array(m)


def m_polys(polys):
    m, d = _canvas()
    for p in polys:
        if len(p['pts']) >= 3: d.polygon(_s(p['pts']), fill=255)
    return np.array(m)


def dil(mk, r):
    k = max(1, int(round(r * S))); return cv2.dilate(mk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))


def ero(mk, r):
    k = max(1, int(round(r * S))); return cv2.erode(mk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))


def to_polys(mk, fill, min_area=25):
    cs, hier = cv2.findContours((mk > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    out = []
    if hier is None: return out
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1: continue           # holes are handled by drawing the inner colour on top
        if cv2.contourArea(c) < min_area * S * S: continue
        c = cv2.approxPolyDP(c, 0.6, True)
        out.append(dict(fill=fill, z=2, pts=[[float(x) / S, float(y) / S] for x, y in c[:, 0, :]]))
    return out


def K(mk): return to_polys(mk, 'K')
def C(mk, rgb): return to_polys(mk, list(rgb))


def xform(polys, cx, cy, dx=0.0, dy=0.0, rot=0.0, sx=1.0, sy=None, mirror=False):
    """scale/rotate about (cx, cy), then move by (dx, dy); mirror flips x about cx first"""
    sy = sx if sy is None else sy; a = math.radians(rot); ca, sa = math.cos(a), math.sin(a); out = []
    for p in polys:
        Q = []
        for x, y in p['pts']:
            u, v = x - cx, y - cy
            if mirror: u = -u
            u, v = u * sx, v * sy
            Q.append([cx + u * ca - v * sa + dx, cy + u * sa + v * ca + dy])
        if mirror: Q = Q[::-1]
        out.append(dict(p, pts=Q))
    return out


def bbox(polys):
    xs = [q[0] for p in polys for q in p['pts']]; ys = [q[1] for p in polys for q in p['pts']]
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None


# ---------------------------------------------------------------- the Rick part bank (from the traces, once)
_T = None
BANK = {}


def _load(traces):
    """traces = cast.TRACES after faces152 (raised + thickened). Builds BANK from clean front traces."""
    global _T
    _T = traces
    import sys; sys.path.insert(0, HERE)
    from parse2 import parse
    BANK['parse'] = parse
    r = parse(traces['neutral'])
    def part(rr, role): return [copy.deepcopy(p) for p, ro in zip(rr['polys'], rr['proles']) if ro == role]
    eL = part(r, 'eyeL'); bL = part(r, 'browL')
    b = bbox(eL); BANK['lid'] = (eL, ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), b)
    b = bbox(bL); BANK['brow'] = (bL, ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), b)
    # the dot part of the lid eye: everything of the eye mask below the lid stroke
    eb = BANK['lid'][2]; mk = m_polys(eL)
    rows = (mk > 127).sum(1) / S        # ink width per (supersampled) row
    ys = np.nonzero(rows > 0)[0]
    wide = ys[rows[ys] > 0.75 * (eb[2] - eb[0])]
    BANK['lid_y'] = float(wide.max()) / S if len(wide) else eb[1] + 15   # bottom of the lid stroke
    BANK['lid_top'] = eb[1]


def _mouth_of(key):
    """one mouth group from a trace: the largest dark component below the eyes, plus pieces and colours touching it"""
    t = _T.get(key)
    if t is None: return None
    r = BANK['parse'](t)
    ps = [p for p, ro in zip(r['polys'], r['proles']) if ro == 'mouth']
    return copy.deepcopy(ps) if ps else None


# ---------------------------------------------------------------- drawn Rick parts
def eye(kind, side, open_=1.0, look=(0.0, 0.0), sx=1.0):
    """side -1 = screen-left eye, +1 = screen-right. open_ 1 = as drawn, 0.5 = half lid, 0 = closed. look = pupil shift (W units)."""
    if kind == 'none': return []           # eyes covered (Rick's cool shades: lenses only, nothing peeks above)
    cx = EXL if side < 0 else EXR; cy = EY; nose = 1 if side < 0 else -1
    lx, ly = w(look[0]), w(look[1])
    if kind in ('closed',) or (open_ <= 0.05 and kind not in ('happy', 'squeeze')):
        hw = w(0.148) / 2 * sx; sg = w(0.018)
        P = [(cx + hw * u, cy - sg / 2 + sg * (1 - u * u)) for u in np.linspace(-1, 1, 24)]
        return K(m_stroke(P, w(0.033)))
    if kind in ('lid', 'angry', 'sad', 'low', 'side', 'up', 'down', 'tired'):
        ps, (pcx, pcy), b = BANK['lid']
        rot = {'angry': nose * 14.0, 'sad': -nose * 12.0}.get(kind, 0.0)
        lid_drop = {'low': 0.30, 'tired': 0.18}.get(kind, 0.0)
        lid_drop = lid_drop + (1 - open_) * (1 - lid_drop) * 0.75
        mk = m_polys(xform(ps, pcx, pcy, mirror=(side > 0)))
        # split: lid stroke rows vs dot below
        lidy = BANK['lid_y']; top = BANK['lid_top']
        Y = np.arange(1024 * S)[:, None] / S
        lidm = mk.copy(); lidm[(Y[:, 0] > lidy + 1)] = 0
        dot = mk.copy(); dot[(Y[:, 0] <= lidy + 1)] = 0
        # the dot moves with the look and under a lowered lid; the lid stroke moves down with lid_drop
        dh = (b[3] - lidy)
        drop = lid_drop * dh
        dot = np.roll(dot, int(round(max(-w(0.03), min(w(0.03), lx)) * S)), 1)
        dot[(Y[:, 0] <= lidy + drop + 1)] = 0
        lidm = np.roll(lidm, int(round(drop * S)), 0)
        mk = np.maximum(lidm, dot)
        pk = K(mk)
        pk = xform(pk, pcx, pcy, dx=cx - pcx, dy=cy - pcy + ly, rot=rot, sx=sx, sy=1.0)
        return pk
    if kind == 'dot':
        rx, ry = w(0.096) / 2 * sx, w(0.132) / 2 * max(0.12, open_)
        return K(m_ell(cx + lx, cy + ly, rx, ry))
    if kind == 'ring':           # wide eyes: ring + centred pupil (G157 sizes)
        R = w(0.121) * sx; ry = R * max(0.15, open_)
        mk = m_ell(cx, cy, R, ry); inner = ero(mk, w(0.030))
        out = K(np.where(inner > 127, 0, mk).astype(np.uint8)) + C(inner, WHITE)
        if open_ > 0.4: out += K(m_ell(cx + lx, cy + ly, w(0.034), w(0.034) * min(1, open_ * 1.3)))
        return out
    if kind == 'happy':          # upward arc (laugh / beam)
        hw = w(0.075) * sx; hh = w(0.050) * max(0.3, open_)
        P = [(cx + hw * math.cos(math.radians(a)), cy + w(0.02) - hh * math.sin(math.radians(a))) for a in np.linspace(10, 170, 20)]
        return K(m_stroke(P, w(0.036)))
    if kind == 'squeeze':        # > <  (apex toward the nose)
        hw, hh = w(0.075) * sx, w(0.055)
        return K(m_stroke([(cx - nose * hw, cy - hh), (cx + nose * hw, cy), (cx - nose * hw, cy + hh)], w(0.038)))
    if kind == 'star':
        out = eye('dot', side, open_, look, sx)
        r = w(0.022); P = []
        for k in range(8):
            a = math.pi / 4 * k; rr = r if k % 2 == 0 else r * 0.35
            P.append((cx - w(0.012) + rr * math.cos(a), cy - w(0.025) + rr * math.sin(a)))
        out += C(m_poly(P), (255, 236, 120))
        return out
    if kind == 'spiral':         # hypnotized: ring with an inner ring
        R = w(0.115) * sx; mk = m_ell(cx, cy, R, R); inner = ero(mk, w(0.026))
        out = K(np.where(inner > 127, 0, mk).astype(np.uint8)) + C(inner, WHITE)
        r2 = w(0.062); m2 = m_ell(cx, cy, r2, r2); i2 = ero(m2, w(0.022))
        out += K(np.where(i2 > 127, 0, m2).astype(np.uint8)) + K(m_ell(cx, cy, w(0.018), w(0.018)))
        return out
    if kind == 'spiral_lid':     # round 3: the APPROVED spiral eye (same sizes/line weights) cut by the approved lid line
        R = w(0.115) * sx; ly_ = cy - R + 2 * R * (1 - max(0.2, open_))
        Y = np.arange(1024 * S)[:, None] / S; keep = lambda m: np.where(Y > ly_, m, 0).astype(m.dtype)
        mk = m_ell(cx, cy, R, R); inner = ero(mk, w(0.026))
        out = K(keep(np.where(inner > 127, 0, mk).astype(np.uint8))) + C(keep(inner), WHITE)
        r2 = w(0.062); m2 = m_ell(cx, cy, r2, r2); i2 = ero(m2, w(0.022))
        out += K(keep(np.where(i2 > 127, 0, m2).astype(np.uint8))) + K(keep(m_ell(cx, cy, w(0.018), w(0.018))))
        hw = (R * R - (ly_ - cy) ** 2) ** 0.5 if abs(ly_ - cy) < R else R * 0.3
        lidP = [(cx - hw * 1.08 + 2.16 * hw * t, ly_) for t in np.linspace(0, 1, 12)]
        return out + K(m_stroke(lidP, w(0.033)))
    if kind in ('ringlid', 'spirallid'):
        # Dec 9 (owner No on dazed/look_down/sleepy/hypnotized_lids "no concrete emotion"): Rick draws these as WHITE eyes with an
        # ink ring and a straight upper lid cutting across (03_01618 dazed, 22_00412 look_down, 03_01332 sleepy, F_24_01621 hypnotized
        # lids: red spirals). open_ = visible fraction below the lid; look moves the pupil (clamped inside the white).
        R = w(0.104) * sx; ry = R * 0.80      # Rick 03_01618: wide white ovals, a small skin gap between them
        full = m_ell(cx, cy, R, ry); inner = ero(full, w(0.013))   # thin ring: cast inks every part again on top
        lidf = max(0.18, min(1.0, open_)); lidy = cy + ry - 2 * ry * lidf      # lid line y (screen)
        Y = np.arange(1024 * S)[:, None] / S
        cut = (Y >= lidy).astype(np.uint8)
        ring = np.where(inner > 127, 0, full).astype(np.uint8) * cut
        wh = (inner * cut).astype(np.uint8)
        out = K(ring) + C(wh, WHITE)
        if kind == 'spirallid':
            P = [(cx + w(0.0036) * t * math.cos(t), cy + w(0.0036) * t * math.sin(t)) for t in np.linspace(0.6, 17.0, 120)]
            sp = (m_stroke(P, w(0.016)) > 127) & (wh > 127)
            out += C(sp.astype(np.uint8) * 255, (214, 70, 52))
        else:
            pr = w(0.030); px = cx + max(-R + pr + w(0.025), min(R - pr - w(0.025), lx)); py = max(lidy + pr * 0.6, min(cy + ry - pr - w(0.025), cy + ly))
            pm = (m_ell(px, py, pr, pr) > 127) & (wh > 127)
            out += K(pm.astype(np.uint8) * 255)
        out += K(m_stroke([(cx - R * 0.98, lidy), (cx + R * 0.98, lidy)], w(0.020)))   # the lid line itself
        return out
    if kind == 'ringup':         # look_up (Rick 04_01164, 24_00021): big white eyes, pupils pressed to the top
        R = w(0.104) * sx; mk = m_ell(cx, cy, R, R * 0.95); inner = ero(mk, w(0.013))
        out = K(np.where(inner > 127, 0, mk).astype(np.uint8)) + C(inner, WHITE)
        pr = w(0.034); out += K(((m_ell(cx + lx, cy - R * 0.44 + ly * 0, pr, pr) > 127) & (inner > 127)).astype(np.uint8) * 255)
        return out
    raise ValueError(kind)


def zzz():
    """round 3 sleepy cue [INFERRED: Rick has no clean sleepy face]: three ink Zs rising to the upper right of the head"""
    out = []
    for i, (zx, zy, zs) in enumerate(((EXR + w(0.30), EY - w(0.02), 0.050), (EXR + w(0.38), EY - w(0.14), 0.065), (EXR + w(0.47), EY - w(0.29), 0.080))):
        h = w(zs); P = [(zx - h / 2, zy - h / 2), (zx + h / 2, zy - h / 2), (zx - h / 2, zy + h / 2), (zx + h / 2, zy + h / 2)]
        out += K(m_stroke(P, w(0.018)))
    return out


def sweat(side=1, cx=None, cy=None):
    """Rick's sweat drop (03_01618 dazed, 04_00628): light blue teardrop with an ink ring at the upper outer brow"""
    cx = (EXR + w(0.17)) if cx is None else cx; cy = (EY - w(0.17)) if cy is None else cy
    r = w(0.044); P = [(cx + r * math.cos(a), cy + r * 1.1 * math.sin(a)) for a in np.linspace(-0.25 * math.pi, 1.25 * math.pi, 30)] + [(cx, cy - r * 2.4)]
    mk = m_poly(P); inner = ero(mk, w(0.010))
    return K(np.where(inner > 127, 0, mk).astype(np.uint8)) + C(inner, (156, 206, 240))


BROWS = {   # dy (px, + = down), rot (deg, + = inner end down), arch scale (y), thick
    'flat': (0, 0, 0.55, 1.0), 'arch': (0, 0, 1.0, 1.0), 'high': (-38, 0, 1.25, 1.0), 'raised': (-24, 0, 1.0, 1.0),
    'angry': (18, 20, 0.6, 1.15), 'sad': (-6, -18, 0.8, 1.0), 'worried': (-22, -22, 0.8, 1.0), 'lowflat': (14, 6, 0.5, 1.0),
    'V': (22, 28, 0.4, 1.35), 'none': None}


def brow(kind, side, dy=0.0, rot=0.0, look=0.0):
    if kind == 'none' or BROWS.get(kind) is None: return []
    bdy, brot, arch, thick = BROWS[kind]
    ps, (pcx, pcy), b = BANK['brow']
    cx = (EXL if side < 0 else EXR) - (6 if side < 0 else -6); cy = EY + BROW_DY
    nose = 1 if side < 0 else -1
    P = xform(ps, pcx, pcy, mirror=(side > 0), sx=1.0, sy=arch)
    if thick != 1.0:
        mk = m_polys(P); P = K(dil(mk, (thick - 1) * ST_BROW / 2))
    r = nose * (brot + rot)     # screen rotation: inner end (toward the nose) down for +brot
    return xform(P, pcx, pcy, dx=cx - pcx + w(look), dy=cy - pcy + bdy + dy, rot=r)


def mouth_drawn(kind, cx=CX, cy=MOUTH_Y, sx=1.0, sy=1.0):
    if kind == 'smirk':          # Rick 03_01334 skeptical: flat on one side, curling up at the other end
        hw = w(0.085) / 2 * sx; hh = w(0.030) * sy
        P = [(cx - hw + 2 * hw * t, cy + hh * 0.25 * math.sin(math.pi * t) - hh * max(0, (t - 0.55) / 0.45) ** 1.6) for t in np.linspace(0, 1, 14)]
        return K(m_stroke(P, ST_MOUTH))
    if kind == 'tick':
        hw = w(0.065) / 2 * sx
        return K(m_stroke([(cx - hw, cy - 1), (cx, cy - 2), (cx + hw, cy + 4)], ST_MOUTH))
    if kind == 'line':
        hw = w(0.09) / 2 * sx; return K(m_stroke([(cx - hw, cy), (cx + hw, cy)], ST_MOUTH))
    if kind in ('smile', 'smallsmile', 'frown'):
        hw = w(0.10 if kind == 'smile' else 0.065) * sx; hh = w(0.040) * sy * (-1 if kind == 'frown' else 1)
        P = [(cx + hw * u, cy - hh / 2 + hh * (1 - u * u)) for u in np.linspace(-1, 1, 20)]
        return K(m_stroke(P, ST_MOUTH))
    if kind == 'o':
        return K(m_ell(cx, cy, w(0.045) * sx, w(0.0475) * sy))
    if kind == 'O':
        e = m_ell(cx, cy + w(0.02), w(0.075) * sx, w(0.095) * sy)
        return K(e) + C(ero(e, w(0.024)), MAROON)
    if kind == 'D':              # open D with tongue
        hw = w(0.26) / 2 * sx; dp = w(0.13) * sy; top = cy - dp / 2
        m, d = _canvas(); d.pieslice([(cx - hw) * S, (top - dp) * S, (cx + hw) * S, (top + dp) * S], 0, 180, fill=255)
        outer = np.array(m); inner = ero(outer, w(0.015))
        tg = (m_ell(cx, top + dp - w(0.015), w(0.06) * sx, w(0.045) * sy) > 127) & (inner > 127)
        return K(dil(outer, w(0.015))) + C(inner, MAROON) + C(tg.astype(np.uint8) * 255, TONGUE)
    if kind == 'wavy':
        hw = w(0.13) * sx
        P = [(cx + hw * u, cy + w(0.018) * math.sin(u * math.pi * 2.2)) for u in np.linspace(-1, 1, 40)]
        return K(m_stroke(P, w(0.034)))
    raise ValueError(kind)


# ---------------------------------------------------------------- the expression table
# eyes: (L, R) types; brows: (L, R) types; mouth: 'tr' = own trace mouth, 'tr:<face>' = another trace's mouth, or a drawn kind
# mx: keep the trace mouth's sideways offset (off-centre Rick mouths, rule 333b) up to this fraction of W; look: pupil shift
SPEC = {}
def _sp(keys, eyes, brows, mouth='tr', **kw):
    for k in keys.split(): SPEC[k] = dict(eyes=eyes, brows=brows, mouth=mouth, **kw)
_sp('neutral deadpan deadpan_tick talk_lens talk_D talk_o talk_teeth talk_pursed', ('lid', 'lid'), ('arch', 'arch'))
_sp('determined', ('angry', 'angry'), ('angry', 'angry'))
_sp('stern', ('lid', 'lid'), ('lowflat', 'lowflat'))
_sp('angry annoyed frown', ('angry', 'angry'), ('angry', 'angry'))
_sp('angry_squint', ('low', 'low'), ('angry', 'angry'))
_sp('angry_teeth rage_red', ('angry', 'angry'), ('V', 'V'))
_sp('rage shout_teeth snarl shout', ('angry', 'angry'), ('V', 'V'))
_sp('sad sad_tears', ('sad', 'sad'), ('sad', 'sad'))
SPEC['sad_tears']=dict(SPEC['sad'], mouth='tr:sad')
_sp('worried', ('ring', 'ring'), ('worried', 'worried'), mouth='frown')
_sp('sad_tilt', ('dot', 'dot'), ('worried', 'worried'), mouth='frown')
_sp('nervous', ('happy', 'happy'), ('worried', 'worried'))
_sp('smile', ('dot', 'dot'), ('arch', 'arch'), mx=0.08)
_sp('innocent', ('dot', 'dot'), ('high', 'high'), mx=0.05)
_sp('eager grin starstruck_x', ('dot', 'dot'), ('arch', 'arch'))
_sp('starstruck', ('star', 'star'), ('high', 'high'))
_sp('oh', ('dot', 'dot'), ('raised', 'raised'), mx=0.06)
_sp('smug smug_grin proud', ('lid', 'lid'), ('flat', 'flat'), mx=0.08)
_sp('hmm_curly', ('lid', 'lid'), ('flat', 'high'), mx=0.08)
_sp('skeptical', ('lid', 'low'), ('high', 'angry'), mouth='line', mo=(0.07, 0.0, 0.7), browL=-22, browR=4)   # round 3: one brow way up, the other pressed down, flat mouth pushed aside
_sp('side_eye', ('side', 'side'), ('flat', 'raised'), mouth='tick', mo=(0.05, 0.0, 1.0), look=(0.035, 0.0))   # Dec 9: traced mouth was a broken stub; Rick side-eye = short off-centre tick
_sp('squint', ('low', 'low'), ('lowflat', 'lowflat'), mx=0.05)
_sp('dazed', ('ring', 'ring'), ('high', 'lowflat'), mouth='wavy', openL=0.8, openR=0.8, lookL=(-0.035, -0.035), lookR=(0.04, 0.03), sweat=True)   # round 3: pupils drifting apart, uneven brows, wobbly mouth, sweat
_sp('happy open_smile laugh beam_open cheesy_grin smug_laugh', ('happy', 'happy'), ('arch', 'arch'))
_sp('grin_closed_teeth content closed_O asleep blink sigh closed_annoyed', ('closed', 'closed'), ('arch', 'arch'))
_sp('closed_annoyed', ('closed', 'closed'), ('angry', 'angry'))
_sp('sigh', ('closed', 'closed'), ('sad', 'sad'), mouth='frown')
_sp('asleep', ('closed', 'closed'), ('flat', 'flat'), mouth='o')
_sp('blink', ('closed', 'closed'), ('arch', 'arch'), mouth='tr:neutral', blink_dip=1)
_sp('blink_half', ('lid', 'lid'), ('arch', 'arch'), mouth='tr:neutral', open_=0.5)
_sp('content', ('closed', 'closed'), ('arch', 'arch'), mouth='smile')
_sp('squeeze wince wince_o ouch laugh_squeeze cry_laugh', ('squeeze', 'squeeze'), ('angry', 'angry'))
_sp('ouch', ('squeeze', 'squeeze'), ('sad', 'sad'))
_sp('cry_laugh', ('squeeze', 'squeeze'), ('sad', 'sad'), mouth='D')
_sp('surprise shock panic terrified stunned startle ring_blush_smile ring_zigzag panic_rings manic_grin', ('ring', 'ring'), ('high', 'high'))
_sp('panic', ('ring', 'ring'), ('worried', 'worried'))
_sp('terrified', ('ring', 'ring'), ('worried', 'worried'))
_sp('manic_grin', ('ring', 'ring'), ('high', 'high'), mouth='tr:eager')
_sp('look_up', ('ring', 'ring'), ('high', 'high'), mouth='o', look=(0.0, -0.075), mo=(0.0, 0.0, 0.8))   # round 3: approved ring eyes, pupils pinned to the top
_sp('look_down', ('ring', 'ring'), ('lowflat', 'lowflat'), mouth='line', open_=0.78, look=(0.0, 0.052))   # round 3: approved ring eyes, lids lowered, pupils at the bottom
_sp('queasy', ('low', 'low'), ('sad', 'sad'), mouth='wavy')
_sp('whistle', ('lid', 'lid'), ('raised', 'raised'), mouth='o', mo=(0.04, 0.02, 0.55))
_sp('wink_grin', ('dot', 'happy'), ('arch', 'angry'))
_sp('crazy_wink', ('squeeze', 'ring'), ('angry', 'high'), mx=0.0)
_sp('fired_up', ('dot', 'dot'), ('V', 'V'))
_sp('dot_sweat', ('dot', 'dot'), ('worried', 'worried'))
_sp('tongue', ('lid', 'lid'), ('flat', 'raised'), mx=0.10)
_sp('hypnotized', ('spiral', 'spiral'), ('flat', 'flat'), mouth='tick')
_sp('hypnotized_lids', ('spiral_lid', 'spiral_lid'), ('high', 'high'), mouth='o', open_=0.6, mo=(0.0, 0.0, 0.8))   # round 3: approved spiral eyes under a lid, slack mouth
_sp('sleepy', ('lid', 'lid'), ('sad', 'sad'), mouth='O', open_=0.12, mo=(0.0, 0.0, 0.85), zzz=True)   # round 3: eyes almost shut, drooping brows, yawn, Zs [INFERRED cue]
_sp('wink', ('lid', 'happy'), ('arch', 'angry'), mouth='tr:smug', mx=0.08)
_sp('proud_blush', ('happy', 'happy'), ('arch', 'arch'), mouth='tr:happy')
_sp('stunned', ('ring', 'ring'), ('high', 'high'), mouth='o')
_sp('startle', ('ring', 'ring'), ('high', 'high'), mouth='O')
_sp('cool_shades', ('none', 'none'), ('flat', 'flat'), mouth='tr:smug_grin', shades=1)
SPEC['talkA'] = dict(eyes=('lid', 'lid'), brows=('arch', 'arch'), mouth='tr:talk_D')
SPEC['talk_lens']['msx_default'] = 0.78
SPEC['cry_laugh']['P0'] = dict(msx=0.8)                      # tears fall at the cheeks; the D mouth stays clear of them
SPEC['cool_shades']['P0'] = dict(bdy=-26, mdy=0.05, msx=0.85)  # brows above the frame, grin below the lenses
SPEC['talkB'] = dict(eyes=('lid', 'lid'), brows=('arch', 'arch'), mouth='tr:talk_lens')
SPEC['talkC'] = dict(eyes=('lid', 'lid'), brows=('arch', 'arch'), mouth='tr:talk_o')
SPEC['talkD'] = dict(eyes=('lid', 'lid'), brows=('arch', 'arch'), mouth='tr:deadpan_tick')
NO_FACE = ('back',)


def _mouth(spec, key, P):
    m = spec.get('mouth', 'tr'); mo = spec.get('mo')
    if m.startswith('tr'):
        src = key if m == 'tr' else m.split(':', 1)[1]
        ps = _mouth_of(src)
        if not ps: ps = mouth_drawn('tick')
        b = bbox(ps); mcx, mcy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        mx = spec.get('mx', 0.0); keep = max(-w(mx), min(w(mx), mcx - CX))
        # vertical: keep its own height below the eye line, clamped to Rick's range (0.15-0.30 W under the eye line)
        r = BANK['parse'](_T[src]); oy = mcy - r['ey']; oy = max(w(0.13), min(w(0.30), oy))
        tx = CX + keep + w(P.get('mdx', 0.0)); ty = EY + oy + w(P.get('mdy', 0.0)); d0 = SPEC.get(src, {}).get('msx_default', 1.0)
        return xform(ps, mcx, mcy, dx=tx - mcx, dy=ty - mcy, sx=d0 * P.get('msx', 1.0), sy=d0 * P.get('msy', P.get('msx', 1.0)))
    cx = CX + (w(mo[0]) if mo else 0.0); cy = MOUTH_Y + (w(mo[1]) if mo else 0.0) + w(P.get('mdy', 0.0))
    s = (mo[2] if mo else 1.0)
    return mouth_drawn(m, cx + w(P.get('mdx', 0.0)), cy, sx=s * P.get('msx', 1.0), sy=s * P.get('msy', P.get('msx', 1.0)))


def build(key, **P):
    """-> trace dict for one expression with motion params P:
       open_ (lid 0..1), openL/openR, look=(dx,dy) W, bdy (brow px, + down), browL/browR extra dy, brot, msx/msy/mdx/mdy (mouth)"""
    spec = SPEC.get(key)
    if spec is None: return None
    P = {**spec.get('P0', {}), **P}          # per-face default placement (checked by qa.py touch/edge)
    out = []
    mix = P.get('mix') or {}
    spec_e = SPEC.get(mix.get('eyes', key), spec); spec_b = SPEC.get(mix.get('brows', key), spec)
    mkey = mix.get('mouth', key); spec_m = SPEC.get(mkey, spec)
    if key in NO_FACE: return dict(polys=[], src='face2:' + key)
    lk = P.get('look', spec.get('look', (0.0, 0.0)))
    op = P.get('open_', spec.get('open_', 1.0))
    only = P.get('only')
    for i, side in enumerate((-1, 1)):
        o = P.get('openL' if side < 0 else 'openR', op)
        sd = 'L' if side < 0 else 'R'
        lk_ = P.get('lookL' if side < 0 else 'lookR', spec_e.get('lookL' if side < 0 else 'lookR', lk))   # round 3: per-eye look (dazed: pupils drift apart)
        o = P.get('openL' if side < 0 else 'openR', spec_e.get('openL' if side < 0 else 'openR', o))
        if only in (None, 'eye' + sd): out += [dict(p, role='eye' + sd) for p in eye(spec_e['eyes'][i], side, open_=o, look=lk_)]
        bd = P.get('bdy', 0.0) + P.get('browL' if side < 0 else 'browR', spec_b.get('browL' if side < 0 else 'browR', 0.0))
        if only in (None, 'brow' + sd): out += [dict(p, role='brow' + sd) for p in brow(spec_b['brows'][i], side, dy=bd, rot=P.get('brot', 0.0), look=lk[0] * 0.25)]
    if only in (None, 'mouth'): out += [dict(p, role='mouth') for p in _mouth(spec_m, mkey, P)]
    if spec.get('sweat') and only in (None, 'browR'): out += [dict(p, role='browR') for p in sweat()]
    if spec.get('zzz') and only in (None, 'browR'): out += [dict(p, role='browR') for p in zzz()]   # drawn with the brow group (no brows on dazed)
    return dict(polys=out, src='face2:' + key, score=1.0, head_w_px=W)


# ---------------------------------------------------------------- structural checker (runs on build() output)
def check(t, key=''):
    """exactly one brow per side, one eye per side, one mouth group, nothing stray; parts inside the face"""
    r = BANK['parse'](t); iss = list(r['issues'])
    if key in NO_FACE: return []
    return iss


_HL = {}
def hairline(cast, name):
    """lowest hair/hat pixel per column (x 280-744, rows 150-560) on this character's FINAL front card (all costume layers on)
    with an empty face"""
    im = cast.head(name, 'neutral@F', P={'only': '__none__'})
    c = cast.C[name]; pt = im.size[1] - 1024 - (cast.X.pads(c)[1] or 0) if im.size[1] > 1024 else 0
    A = np.asarray(im.convert('RGBA')).astype(int)[pt:pt + 1024]
    sk = np.array(cast.X.skin_rgb(c.get('skin'), cast.SK[:3]))
    d1 = np.abs(A[..., :3] - sk).sum(-1); d2 = np.abs(A[..., :3] - sk * getattr(cast, 'CREASE', 0.9)).sum(-1)
    non = (A[..., 3] > 128) & (d1 > 60) & (d2 > 30)     # grey hair sits near the 0.9 crease tone: keep that band tight
    H = np.zeros(1024, int)
    op = A[..., 3] > 128
    for x in range(280, 745):
        o = np.nonzero(op[:560, x])[0]
        if not len(o): continue
        y0 = o[0]                         # top of the card's opaque part in this column (hair, hat or head outline)
        col = non[y0:560, x]              # hair/hat = the run that hangs from there; a moustache or glasses lower down is not hair
        # the face starts where 16+ skin rows follow in a row (a thin sheen/highlight line inside the hair is not the face)
        run = np.convolve((~col).astype(int), np.ones(16, int), 'valid')
        st = np.nonzero(run == 16)[0]
        H[x] = y0 + (st[0] - 1 if len(st) else len(col) - 1)
    return H


def clear_hair(cast, name, t, margin=16, cap=60):
    """Rick: brows are never hidden by hair or a hat. Per brow, the lowest hair/hat pixel over its columns (front card rendered
    with no face) must sit >= margin px above the brow top; else the brow moves down (max cap px; stays >= 14 px above its eye)."""
    if name not in _HL: _HL[name] = hairline(cast, name)
    H = _HL[name]; FD = 0
    out = list(t['polys'])
    for sd in ('L', 'R'):
        bp = [p for p in out if p.get('role') == 'brow' + sd]
        if not bp: continue
        mk = m_polys(bp)[::S, ::S]; cols = np.nonzero(mk.any(0))[0]
        if not len(cols): continue
        tops = np.argmax(mk[:, cols] > 0, 0) + FD
        need = max(0, int(max(H[c] + margin - tp for c, tp in zip(cols, tops) if 0 <= c < 1024)))
        if need <= 0: continue
        ep = [p for p in out if p.get('role') == 'eye' + sd]
        room = (min(q[1] for p in ep for q in p['pts']) - max(q[1] for p in bp for q in p['pts']) - 14) if ep else cap
        mv = min(need, cap, max(0, room))
        out = [dict(p, pts=[[q[0], q[1] + mv] for q in p['pts']]) if p.get('role') == 'brow' + sd else p for p in out]
    return dict(t, polys=out)


_DROP = {}
FH_EXTRA_GAP = 20
GLASSES_KINDS = ('archivist', 'teen', 'grandma', 'fishwife')
HIGH_BROWS = ('shock', 'surprise', 'stunned', 'look_up', 'worried', 'ring_zigzag', 'dot_sweat', 'smile', 'grin', 'nervous')


def _brow_need(H, t, margin=16):
    need = 0
    for sd in ('L', 'R'):
        bp = [p for p in t['polys'] if p.get('role') == 'brow' + sd]
        if not bp: continue
        mk = m_polys(bp)[::S, ::S]; cols = np.nonzero(mk.any(0))[0]
        if not len(cols): continue
        tops = np.argmax(mk[:, cols] > 0, 0)
        need = max(need, int(max(H[c] + margin - tp for c, tp in zip(cols, tops) if 0 <= c < 1024)))
    return need


def feat_drop(cast, name, cap=120):
    """low fringes (bowl cuts, bangs): Rick draws the whole feature group lower under the hair so even raised brows show.
    One constant drop per character (worst raised-brow face), so the face never jumps between expressions."""
    if name in _DROP: return _DROP[name]
    if name in GLASSES_KINDS: _DROP[name] = 0; return 0      # the costume thread owns the glasses faces
    if name not in _HL: _HL[name] = hairline(cast, name)
    H = _HL[name]; need = 0
    for k in SPEC:
        if k in NO_FACE: continue
        try: t = build(k)
        except KeyError: continue          # spec whose source trace this build does not carry
        if t: need = max(need, _brow_need(H, clear_hair(cast, name, t)))   # only what clear_hair cannot fix
    _DROP[name] = d = int(min(cap, max(0, need + 4))) if need > 0 else 0
    return d


def drop_feats(t, d, mouth_share=1.0):
    """eyes + brows move the full drop; the mouth only part of it (the chin does not move)"""
    if not d: return t
    return dict(t, polys=[dict(p, pts=[[q[0], q[1] + (d * mouth_share if p.get('role') == 'mouth' else d)] for q in p['pts']])
                          for p in t['polys']])


_CHIN = {}


def chin_line(cast, name):
    """per column, the lowest face-skin pixel of the empty front card (the chin outline) in face coordinates"""
    im = cast.head(name, 'neutral@F', P={'only': '__none__'})
    c = cast.C[name]; pt = im.size[1] - 1024 - (cast.X.pads(c)[1] or 0) if im.size[1] > 1024 else 0
    A = np.asarray(im.convert('RGBA')).astype(int)[pt:pt + 1024]
    skin = (A[..., 3] > 128) & (A[..., :3].sum(-1) > 450)     # light face incl. the shaded lower cheek; ink/hair are dark
    Cn = np.full(1024, 1024)
    for x in range(1024):
        ys = np.nonzero(skin[500:, x])[0]
        if len(ys): Cn[x] = 500 + ys.max()
    return Cn


def chin_clear(cast, name, t, margin=34):
    """Rick's mouths never touch the chin outline: lift (then shrink) the mouth so every point sits >= margin px inside"""
    if name not in _CHIN: _CHIN[name] = chin_line(cast, name)
    Cn = _CHIN[name]
    mp = [p for p in t['polys'] if p.get('role') == 'mouth']
    if not mp: return t
    ep0 = [p for p in t['polys'] if p.get('role', '').startswith('eye')]
    if ep0:   # Rick: clear skin between eyes and mouth; a mouth that rides into an eye moves down first
        eb0 = max(q[1] for p in ep0 for q in p['pts']); mt0 = min(q[1] for p in mp for q in p['pts'])
        dn = (eb0 + 26) - mt0
        if dn > 0:
            t = dict(t, polys=[dict(p, pts=[[q[0], q[1] + dn] for q in p['pts']]) if p.get('role') == 'mouth' else p for p in t['polys']])
            mp = [p for p in t['polys'] if p.get('role') == 'mouth']
    over = max(q[1] - (Cn[int(min(1023, max(0, q[0])))] - margin) for p in mp for q in p['pts'])
    if over <= 0: return t
    ep = [p for p in t['polys'] if p.get('role', '').startswith('eye')]
    mt = min(q[1] for p in mp for q in p['pts']); mb = max(q[1] for p in mp for q in p['pts'])
    eb = max(q[1] for p in ep for q in p['pts']) if ep else mt - 200
    up = min(over, max(0.0, mt - (eb + 26)))
    s_ = 1.0 if up >= over else max(0.6, (mb - mt - (over - up)) / max(1.0, mb - mt))
    cx = sum(q[0] for p in mp for q in p['pts']) / sum(len(p['pts']) for p in mp)
    return dict(t, polys=[dict(p, pts=[[cx + (q[0] - cx) * s_, mt - up + (q[1] - mt) * s_] for q in p['pts']])
                          if p.get('role') == 'mouth' else p for p in t['polys']])


def mouth_floor(cast, name, t, gap=36, chin=880):
    """characters with a hand-traced outfit moustache (guestM): Rick carries the mouth BELOW the moustache, never under it"""
    c = cast.C[name]; of = cast.X.rick_outfit(c) or {}
    fh = of.get('fh') or []
    mp = [p for p in t['polys'] if p.get('role') == 'mouth']
    if not mp: return t
    if fh: fb = max(q[1] for p in fh for q in p['poly'])
    elif c.get('fhair') and c['fhair'] not in getattr(cast, 'FH_JAW', ()):
        # drawn moustache (cast._fh_fit): it needs ~0.8 of its height + 36 px between the eye bottoms and the mouth top, else it
        # is squashed or dropped. Rick's moustached faces carry the mouth lower (17_004, 22_005, 04_007): give it that room.
        ep = [p for p in t['polys'] if p.get('role', '').startswith('eye')]
        if not ep: return t
        fb = max(q[1] for p in ep for q in p['pts']) + 150 - gap   # room for the moustache well clear of the eyes
    else: return t
    mt = min(q[1] for p in mp for q in p['pts']); mbot = max(q[1] for p in mp for q in p['pts'])
    dy = max(0.0, fb + gap - mt); s_ = 1.0
    if mbot + dy > chin: s_ = max(0.55, (chin - (mt + dy)) / max(1.0, mbot - mt))
    cx = sum(q[0] for p in mp for q in p['pts']) / sum(len(p['pts']) for p in mp)
    return dict(t, polys=[dict(p, pts=[[cx + (q[0] - cx) * s_, mt + dy + (q[1] - mt) * s_] for q in p['pts']]) if p.get('role') == 'mouth' else p for p in t['polys']])



# ---------------------------------------------------------------- per-angle placement (Dec 9 2026, 3/4 faults: FM2 open list)
# At L/R angles cast.head slides the whole feature group by the turn (face x -> card x + DX) while hair, hats and the head
# outline slide less, so a placement checked on the FRONT card lets wide mouths reach the outline and brows reach the hair.
# Rick (G53/G151 3/4 frames): every feature stays inside the head with clear skin round it at every angle; the mouth narrows
# on the turned side rather than touching the outline. Fixes below use the empty card AT THAT ANGLE, mapped into face coords.
_DX = {}; _AH = {}; _SK = {}; _PROBE = [False]
ANG_MARGIN = 30          # px of clear skin between any feature and the outline / hair at a turned angle (front chin rule uses 34)


def _empty(cast, name, ang):
    im = cast.head(name, 'neutral@' + ang, P={'only': '__none__'})
    c = cast.C[name]; pt = im.size[1] - 1024 - (cast.X.pads(c)[1] or 0) if im.size[1] > 1024 else 0
    return np.asarray(im.convert('RGBA')).astype(int)[pt:pt + 1024], pt


def turn_dx(cast, name, ang):
    """measured card-x minus face-x of the feature group at this angle (probe: the neutral mouth)"""
    k = (name, ang)
    if k in _DX: return _DX[k]
    if ang in ('', 'F'): _DX[k] = 0; return 0
    A, pt = _empty(cast, name, ang)
    _DX[k] = 0     # probe guard: angle_fit inside this head() call sees dx 0 and the probe is not used for placement
    _PROBE[0] = True
    try: im = cast.head(name, 'neutral@' + ang, P={'only': 'mouth'})
    finally: _PROBE[0] = False; M = np.asarray(im.convert('RGBA')).astype(int)[pt:pt + 1024]
    d = np.abs(M - A).sum(-1) > 60; xs = np.nonzero(d.any(0))[0]
    t = build('neutral'); q = [p[0] for P in t['polys'] if P.get('role') == 'mouth' for p in P['pts']]
    _DX[k] = int(round(((xs.min() + xs.max()) / 2) - (min(q) + max(q)) / 2)) if len(xs) and q else 0
    return _DX[k]


def _ang_maps(cast, name, ang):
    """(hairline H in face coords, distance-to-not-skin map in card coords, dx) for this angle"""
    k = (name, ang)
    if k in _AH: return _AH[k]
    A, pt = _empty(cast, name, ang); c = cast.C[name]; dx = turn_dx(cast, name, ang)
    sk = np.array(cast.X.skin_rgb(c.get('skin'), cast.SK[:3]))
    d1 = np.abs(A[..., :3] - sk).sum(-1); d2 = np.abs(A[..., :3] - sk * getattr(cast, 'CREASE', 0.9)).sum(-1)
    op = A[..., 3] > 128; non = op & (d1 > 60) & (d2 > 30)
    skin = op & ~non
    H = np.zeros(1024, int)
    for x in range(60, 965):
        o = np.nonzero(op[:560, x])[0]
        if not len(o): continue
        y0 = o[0]; col = non[y0:560, x]
        run = np.convolve((~col).astype(int), np.ones(16, int), 'valid'); st = np.nonzero(run == 16)[0]
        xf = x - dx
        if 0 <= xf < 1024: H[xf] = y0 + (st[0] - 1 if len(st) else len(col) - 1)
    # the face = the largest skin blob (ears / neck strips do not count as room)
    n_, lab, stt, _ = cv2.connectedComponentsWithStats(skin.astype(np.uint8), 8)
    if n_ > 1: skin = lab == (1 + int(np.argmax(stt[1:, 4])))
    D = cv2.distanceTransform(skin.astype(np.uint8), cv2.DIST_L2, 5)
    _AH[k] = (H, D, dx)
    return _AH[k]


def _pts(t, role_pred):
    return [q for p in t['polys'] if role_pred(p.get('role', '')) for q in p['pts']]


def _room(D, dx, pts):
    """smallest clear-skin distance over the points (card px); outside the face = 0"""
    m = 1e9
    for x, y in pts:
        xi, yi = int(round(x + dx)), int(round(y))
        m = min(m, float(D[yi, xi]) if 0 <= xi < 1024 and 0 <= yi < 1024 else 0.0)
    return m


def angle_fit(cast, name, ang, t, margin=ANG_MARGIN):
    """turned angles only: (1) brows below the hairline measured on this angle's card; (2) every part keeps `margin` px of skin
    to the outline/hair: slide it toward the face centre (<= 60 px), then narrow it about its centre (mouth >= 0.6, brows/eyes
    >= 0.8); (3) the mouth keeps 26 px under the eyes (chin_clear rule)"""
    if ang in ('', 'F') or name in GLASSES_KINDS or _PROBE[0]: return t
    H, D, dx = _ang_maps(cast, name, ang)
    if name not in _HL: _HL[name] = hairline(cast, name)
    Hf = _HL[name]; _HL[name] = np.maximum(Hf, H)
    try: t = clear_hair(cast, name, t)
    finally: _HL[name] = Hf
    cxf = 512 - dx * 0.0       # face-coord centre of the feature group stays at the canvas centre
    out = list(t['polys'])
    for role, smin in (('mouth', 0.6), ('browL', 0.8), ('browR', 0.8), ('eyeL', 0.85), ('eyeR', 0.85)):
        P = [p for p in out if p.get('role') == role]
        if not P: continue
        pts = [q for p in P for q in p['pts']]
        if _room(D, dx, pts) >= margin: continue
        mx = sum(q[0] for q in pts) / len(pts); my = sum(q[1] for q in pts) / len(pts)
        best = None
        for s_ in [1.0, 0.95, 0.9, 0.85, 0.8, 0.75, 0.7, 0.65, 0.6]:
            if s_ < smin: break
            for sh in range(0, 61, 6):
                for sy in ((0,) if role != 'mouth' else (0, -6, -12)):
                    sx_ = sh if mx < cxf else -sh
                    pp = [[mx + (q[0] - mx) * s_ + sx_, my + (q[1] - my) * (1 - (1 - s_) * 0.4) + sy] for q in pts]
                    r = _room(D, dx, pp)
                    if r >= margin: best = (s_, sx_, sy); break
                    if best is None or (isinstance(best, list) and r > best[0]): best = [r, s_, sx_, sy]
                if isinstance(best, tuple): break
            if isinstance(best, tuple): break
        s_, sx_, sy = best if isinstance(best, tuple) else best[1:]
        out = [dict(p, pts=[[mx + (q[0] - mx) * s_ + sx_, my + (q[1] - my) * (1 - (1 - s_) * 0.4) + sy] for q in p['pts']])
               if p.get('role') == role else p for p in out]
    return dict(t, polys=out)


def install_classify(cast):
    """cast._classify for face2 traces reads the role tags instead of guessing (moustache fit, mouth shift, glasses)"""
    if getattr(cast, '_classify_pre_f2', None): return
    old = cast._classify; cast._classify_pre_f2 = old
    def _classify(t):
        P = t.get('polys') or []
        if not any(p.get('role') for p in P): return old(t)
        eyes = []
        for sd in ('L', 'R'):
            ps = [p for p in P if p.get('role') == 'eye' + sd and len(p['pts']) >= 3]
            if ps:
                e = max(ps, key=lambda p: cast._pinfo(p)[2] * cast._pinfo(p)[3]); eyes.append((e,) + cast._pinfo(e))
        ey = sum(e[2] for e in eyes) / len(eyes) if eyes else 560
        mouth = [p for p in P if p.get('role') == 'mouth' and len(p['pts']) >= 3]
        return eyes, ey, mouth
    cast._classify = _classify


def apply(cast, chars=None, skip_glasses=True):
    # Rick: a drawn moustache sits clearly ABOVE the mouth (rvk cast._fh_fit lands its lower curls on the mouth top): +30 px gap
    if not getattr(cast, '_F2_FHGAP', False):
        _fo = cast._fh_fit
        def _fh_fit(*a, **k):
            if len(a) < 6: k['gap'] = k.get('gap', 22) + FH_EXTRA_GAP
            return _fo(*a, **k)
        cast._fh_fit = _fh_fit; cast._F2_FHGAP = True
    """install face2 for every face key of the given (default: all non-glasses) characters"""
    _load(cast.TRACES)
    chars = chars or [n for n, c in cast.C.items() if not (skip_glasses and (c.get('glasses') or c.get('glasses16') or
                      ((cast.X.rick_outfit(c) or {}).get('glasses'))))]
    if getattr(cast, '_FACE2', None): cast._FACE2['chars'].update(chars); return cast._FACE2
    orig = cast.head; F2 = dict(chars=set(chars), cache={}, params={})
    cast.TRACES.pop('smile_3q', None)

    def head(name, fk, P=None):
        if name not in F2['chars']: return orig(name, fk)
        tb = fk.split('@')[0]
        P_ = dict(P or F2['params'].get((name, fk), {})); only = P_.pop('only', None)
        t = build(tb, **P_)
        if t is None: return orig(name, fk)
        if only == '__none__': t = dict(t, polys=[])
        else:
            t = drop_feats(t, feat_drop(cast, name)); t = clear_hair(cast, name, t); t = mouth_floor(cast, name, t); t = chin_clear(cast, name, t)
            t = angle_fit(cast, name, fk.split('@')[1] if '@' in fk else '', t)   # Dec 9: 3/4 fit on this angle's own card   # fixes are decided on the WHOLE face, then filtered
            if only: t = dict(t, polys=[p for p in t['polys'] if p.get('role') == only])
        old = cast.TRACES.get(tb, None); cast.TRACES[tb] = t
        try: return orig(name, fk)
        finally:
            if old is None: cast.TRACES.pop(tb, None)
            else: cast.TRACES[tb] = old
    try:
        import faces152 as _f
        if not getattr(_f, '_f2guard', False):
            _cb = _f._clear_brows
            _f._clear_brows = lambda c_, t, *a, **k: t if str(t.get('src', '')).startswith('face2') else _cb(c_, t, *a, **k)
            _f._f2guard = True
    except ImportError: pass
    install_classify(cast)
    cast.head = head; cast._FACE2 = F2
    return F2
