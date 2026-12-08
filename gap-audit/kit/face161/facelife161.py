"""facelife161 (G161 face accents): half-lid / closed-lid drawings for every eye type, a Rick-tuned blink planner, accent ramps,
mouth-shrink in-betweens and a 2D card compositor. Builds on faces152 (G154/G157 cards) and face158 (G158 clip).
Does not edit /root/cc/src or /root/cc/tex. Measured basis: G151 (blinks, swaps, mouth ramp R11) and G161 (accent onsets).

    import sys; sys.path[:0] = ['/root/cc/src', '/root/mm/gap-audit/kit/faces154', '/root/mm/gap-audit/kit/face161']
    import facelife161 as FL
    FL.build_lid_cards()                      # -> /root/g161/tex/teacher_h_<face>_half@<ang>.png and _shut (all faces, 8 angles)
    plan = FL.plan_face(180, 'deadpan_tick', swaps=[(40, 'grin'), (120, 'frown', 'ramp')], seed=3)   # per-frame states
    plan = FL.add_accents(plan, [('blush', 30, 90), ('tears', 60, 100), ('sweat', 119, 179)])
    C = FL.Composer('/root/g161/clip_tex/'); keys = [C.card(s) for s in plan]   # one full-opacity card per frame

Cards: <face>_half and <face>_shut sit beside the faces152 cards, so lib_faces_patch.finish (which looks for '<face>_half')
picks the right half-lid per face. Eye types (EYE_TYPE): lid, dot, squint -> 'cover' (upper half of the eye lidded, lid
stroke across the middle, pupil kept where it was); ring, almond, arc, chevron -> 'squash' (eye squashed to ~50 % height about
its centre, ink re-thickened: Rick R4/R7 ovals, R6 arcs -> lines); closed -> the face itself (no blink); none -> no blink.
"""
import os, sys, math, random, hashlib, copy
import numpy as np
# G165 (rickpack): cv2 and PIL are imported LAZILY inside the card-building functions, so the module imports in Blender 4.2's
# Python (which has neither). plan_face / patch_finish / blink_events / stats need only numpy (G163 bug 1).
def _cv2():
    import cv2; return cv2
def _pil():
    from PIL import Image, ImageDraw, ImageFilter; return Image, ImageDraw, ImageFilter

TEX = '/root/g164/tex/'                     # G164: regenerated with the turned-card fix (G161 set: /root/g161/tex/)
SRC_TEX = '/root/g157/tex/'                 # latest faces152 cards (84 faces x 8 angles)
ANGLES = ('@F', '@L1', '@L2', '@L3', '@R1', '@R2', '@R3', '')
W = 754.0                                   # head skin width on the 1024 card (faces152.W)
INK = (38, 26, 34, 255)
SKIN = (251, 244, 241, 255)
LID_ST = 0.033                              # closed-lid stroke, W (G154 closed eye: Rick 0.034)
HALF_ST = 0.033                             # half-lid stroke across the eye middle, W
SQUASH = 0.5                                # half-lid height for ring / almond / arc / chevron eyes (G151 B2)

# ------------------------------------------------------------------------------------------------ eye types (every card face)
_T = {
    'lid': 'angry angry_teeth annoyed deadpan deadpan_tick determined frown hmm_curly look_down neutral proud rage rage_red sad '
           'shout_teeth side_eye skeptical smug smug_grin snarl stern talk_D talk_lens talk_o talk_pursed talk_teeth tongue sad_tears whistle',
    'dot': 'dot_sweat eager fired_up grin innocent oh queasy sad_tilt smile starstruck startle wink wink_grin',
    'squint': 'angry_squint squint',
    'ring': 'crazy_wink look_up manic_grin panic_rings ring_blush_smile ring_zigzag shock stunned surprise terrified worried hypnotized',
    'almond': 'dazed panic',
    'arc': 'cheesy_grin cry_laugh happy laugh nervous open_smile',
    'chevron': 'laugh_squeeze ouch shout',
    'closed': 'asleep blink closed_O closed_annoyed content grin_closed_teeth sigh smug_laugh',
    'none': 'back cool_shades hypnotized_lids sleepy beam_open blink_half squeeze wince wince_o rage_red',   # rage_red: eyes and brows are one poly
}
EYE_TYPE = {f: t for t, fs in _T.items() for f in fs.split()}
OP = {'lid': 'cover', 'dot': 'cover', 'squint': 'cover', 'ring': 'squash', 'almond': 'squash', 'arc': 'squash', 'chevron': 'squash',
      'closed': 'self', 'none': 'self'}
BLINKS = ('lid', 'dot', 'squint', 'ring', 'almond')     # types that get plain blinks; arc/chevron/closed/none blink only inside swaps

def eye_type(face): return EYE_TYPE.get(face.split('@')[0].replace('_half', '').replace('_shut', ''), 'lid')

# ------------------------------------------------------------------------------------------------ cast access
_CAST = None
def get_cast():
    """cast with faces152 applied (G154 + G157 rounds). Cached per process."""
    global _CAST
    if _CAST is None:
        sys.argv = sys.argv[:1] or ['x']
        for p in ('/root/cc/src', '/root/mm/gap-audit/kit/faces154'):
            if p not in sys.path: sys.path.insert(0, p)
        cwd = os.getcwd(); os.chdir('/root/cc/src')
        import cast, faces152
        faces152.apply(cast); os.chdir(cwd)
        _CAST = cast
    return _CAST

# eye polys the generic split misreads (trace coords): face -> (x0, y0, x1, y1) box; polys whose centre is inside are the eyes
EYE_BOX = {'cheesy_grin': (230, 430, 700, 540), 'dazed': (300, 440, 720, 540), 'queasy': (320, 380, 640, 505),
           'rage': (280, 460, 600, 540), 'innocent': (450, 380, 820, 480)}

def _eye_polys(cast, k, t):
    import faces152 as F
    if k in EYE_BOX:
        x0, y0, x1, y1 = EYE_BOX[k]
        return [p for p in t['polys'] if x0 <= F._info(p)['cx'] <= x1 and y0 <= F._info(p)['cy'] <= y1]
    return F._split(cast, t)[1]

def _parts(cast, k, t):
    import faces152 as F
    B, E, M, O, ey = F._split(cast, t)
    E = _eye_polys(cast, k, t); eid = set(id(p) for p in E)
    return [p for p in B if id(p) not in eid], E, [p for p in M if id(p) not in eid]

_MIRROR = []    # cast._mirror_trace before the G164 wrapper (wrapper passes pre-mirrored stripped 3/4 traces through)
def render(fk, strip=(), name='teacher'):
    """card for face key fk ('smile@L2') with some parts removed: strip subset of ('eyes', 'brows', 'mouth'). RGBA uint8 array."""
    cast = get_cast(); base = fk.split('@')[0]; ang = fk[len(base):]
    if not _MIRROR:
        _MIRROR.append(cast._mirror_trace)
        cast._mirror_trace = lambda tt, side, _f=_MIRROR[0]: tt if tt.get('_g164_mirrored') else _f(tt, side)
    if not strip: return np.array(cast.head(name, fk).convert('RGBA'))
    faces = cast.C[name]['faces']; spec = list(faces[fk])
    tb = base; t = cast.TRACES.get(tb)
    tmp = '__g161_' + '_'.join(sorted(strip))
    keys = [tmp + ang]
    head = cast.head
    if t is not None and t.get('polys'):
        # G164 fix: parts are tagged on the untouched trace, then the full trace goes through the same faces152 turn path as the
        # full card (brow clearance + look(): group slide, narrower look-side eye, mouth re-centred under the eyes), and only then
        # are the parts dropped. Before G164 the stripped trace went through look() itself, where the missing eyes changed the
        # classification (brows read as eyes, mouth re-centred on another midpoint), so the "no eyes" card had its mouth and
        # brows moved and the eye mask caught mouth ink on every look-turned card (@L1-3 / @R1-3 without a _3q trace).
        def tag(tt, kk):
            B, E, M = _parts(cast, kk, tt); role = {}
            for L, r in ((B, 'B'), (E, 'E'), (M, 'M')):
                for p in L: role[id(p)] = r
            return dict(tt, polys=[dict(p, _g164=role.get(id(p), 'O')) for p in tt['polys']])
        drop = set(r for r, part in (('E', 'eyes'), ('B', 'brows'), ('M', 'mouth')) if part in strip)
        def cut(tt):   # polys look() redrew have no tag: they are eyes
            return dict(tt, polys=[{k: v for k, v in p.items() if k != '_g164'} for p in tt['polys'] if p.get('_g164', 'E') not in drop])
        if hasattr(cast, '_g154_head'):
            import faces152 as F
            tt = tag(t, tb); tt = F._clear_brows(cast, tt, F.hairline(cast, name), cast.FACES152['dy'])
            a = ang[1:]
            if a[:1] in ('L', 'R') and not (a[1:] in ('2', '3') and cast.TRACES.get(tb + '_3q')):
                tt = F.look(cast, tt, (1 if a[0] == 'R' else -1) * int(a[1:]), tb)
            cast.TRACES[tmp] = cut(tt); head = cast._g154_head        # already turned: skip the patched head's second pass
        else:
            cast.TRACES[tmp] = cut(tag(t, tb))
        if cast.TRACES.get(tb + '_3q'):
            # cast._mirror_trace re-centres a 3/4 trace on the mean of its poly centres, so a stripped 3/4 trace would slide too:
            # mirror the FULL trace here and mark the cut so head() leaves it where it is
            q = tag(cast.TRACES[tb + '_3q'], tb + '_3q')
            if ang[1:2] in ('L', 'R'): q = dict(_MIRROR[0](q, ang[1]), _g164_mirrored=True)
            cast.TRACES[tmp + '_3q'] = cut(q)
    else:   # drawn (untraced) face: blank the spec parts
        for i, part in enumerate(('eyes', 'brows', 'mouth')):
            if part in strip: spec[i] = 'none'
    faces[tmp + ang] = spec
    try:
        return np.array(head(name, tmp + ang).convert('RGBA'))
    finally:
        cast.TRACES.pop(tmp, None); cast.TRACES.pop(tmp + '_3q', None); faces.pop(tmp + ang, None)

def layer_mask(full, stripped, thr=10):
    d = np.abs(full.astype(int) - stripped.astype(int)).sum(-1)
    return d > thr

# ------------------------------------------------------------------------------------------------ eye geometry on a card
def eye_groups(mask, min_area=120):
    """connected eye groups (lid + dot, ring + pupil) -> list of dicts x0 y0 x1 y1 cx cy m (bool mask of the group)"""
    cv2 = _cv2(); m8 = mask.astype(np.uint8)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))
    n, lab = cv2.connectedComponents(cv2.dilate(m8, k), 8)
    out = []
    for i in range(1, n):
        g = (lab == i) & mask
        if g.sum() < min_area: continue
        ys, xs = np.nonzero(g)
        if xs.max() - xs.min() > 0.30 * W:            # two touching eyes (panic_rings, worried, ring_zigzag): split at the emptiest column
            a0, a1 = xs.min(), xs.max(); col = g.sum(0)[a0:a1 + 1]; th = len(col) // 3
            cut = a0 + th + int(np.argmin(col[th:2 * th + 1]))
            parts = [g.copy(), g.copy()]; parts[0][:, cut:] = False; parts[1][:, :cut] = False
        else:
            parts = [g]
        for g in parts:
            if g.sum() < min_area: continue
            ys, xs = np.nonzero(g)
            out.append(dict(x0=xs.min(), y0=ys.min(), x1=xs.max(), y1=ys.max(), cx=(xs.min() + xs.max()) / 2, cy=(ys.min() + ys.max()) / 2, m=g))
    return sorted(out, key=lambda e: e['cx'])

def _ink_line(d, pts, st, fill=INK):
    d.line(pts, fill=fill, width=int(round(st)), joint='curve')
    r = st / 2
    for x, y in (pts[0], pts[-1]): d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

def _paste(dst, src, m):
    o = dst.copy(); o[m] = src[m]; return o

def half_from(full, noeye, mask, typ):
    cv2 = _cv2(); Image, ImageDraw, _ = _pil()
    op = OP.get(typ, 'cover')
    if op == 'self': return full.copy()
    out = noeye.copy()
    groups = eye_groups(mask)
    if op == 'cover':
        out = full.copy()
        im = Image.fromarray(out); d = ImageDraw.Draw(im)
        for g in groups:
            ym = g['y0'] + 0.5 * (g['y1'] - g['y0'])
            cov = cv2.dilate(g['m'].astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool); cov[int(ym):, :] = False
            a = np.array(im); a[cov] = noeye[cov]; im = Image.fromarray(a); d = ImageDraw.Draw(im)
            gw = g['x1'] - g['x0']; hw = gw / 2 - 4 if gw > 0.16 * W else max(gw / 2 + 8, 0.06 * W)   # wide lid bars: no overhang, so the two lids stay apart
            _ink_line(d, [(g['cx'] - hw, ym + 3), (g['cx'], ym), (g['cx'] + hw, ym + 3)], HALF_ST * W)
        return np.array(im)
    # squash: eye pixels scaled to SQUASH height about the group's centre, ink re-thickened vertically
    for g in groups:
        x0, y0, x1, y1 = g['x0'] - 3, g['y0'] - 3, g['x1'] + 4, g['y1'] + 4
        gm = cv2.dilate(g['m'].astype(np.uint8), np.ones((3, 3), np.uint8))[y0:y1, x0:x1]
        px = full[y0:y1, x0:x1]
        h = y1 - y0; nh = max(6, int(round(h * SQUASH)))
        px2 = cv2.resize(px, (x1 - x0, nh), interpolation=cv2.INTER_AREA)
        m2 = cv2.resize(gm.astype(np.float32), (x1 - x0, nh), interpolation=cv2.INTER_AREA) > 0.35
        ink = (px2[..., :3].astype(int).sum(-1) < 330) & m2
        st = max(2, int(round(0.012 * W)))                     # restore about half the lost vertical stroke
        ink2 = cv2.dilate(ink.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_RECT, (1, 2 * st + 1))).astype(bool)
        px2[ink2] = INK; m2 = m2 | ink2
        ty = int(round(g['cy'] - nh / 2))
        reg = out[ty:ty + nh, x0:x1]; reg[m2] = px2[m2]; out[ty:ty + nh, x0:x1] = reg
    return out

def lid_curve_px(d, cx, cy, wpx, sag=0.018 * W, st=LID_ST * W):
    hw = wpx / 2
    pts = [(cx + hw * u, cy - sag / 2 + sag * (1 - u * u)) for u in np.linspace(-1, 1, 24)]
    _ink_line(d, pts, st)

def shut_from(full, noeye, mask, typ):
    Image, ImageDraw, _ = _pil()
    if OP.get(typ) == 'self': return full.copy()
    im = Image.fromarray(noeye.copy()); d = ImageDraw.Draw(im)
    for g in eye_groups(mask):
        wpx = min(max(0.75 * (g['x1'] - g['x0']), 0.148 * W), 0.20 * W)
        cy = g['cy'] if typ not in ('lid', 'squint') else g['y0'] + 0.45 * (g['y1'] - g['y0'])
        lid_curve_px(d, g['cx'], cy, wpx)
    return np.array(im)

def lid_cards(fk, typ=None):
    """(half, shut, full, noeye, eye mask) arrays for one face key"""
    typ = typ or eye_type(fk)
    full = render(fk); noeye = render(fk, ('eyes',)); m = layer_mask(full, noeye)
    return half_from(full, noeye, m, typ), shut_from(full, noeye, m, typ), full, noeye, m

def _one(fk_out):
    fk, out = fk_out; Image = _pil()[0]
    base = fk.split('@')[0]; ang = fk[len(base):]
    h, s, *_ = lid_cards(fk)
    Image.fromarray(h).save(f'{out}teacher_h_{base}_half{ang}.png'); Image.fromarray(s).save(f'{out}teacher_h_{base}_shut{ang}.png')
    return fk

def build_lid_cards(faces=None, angles=ANGLES, out=TEX, procs=4):
    """write <face>_half and <face>_shut cards for every teacher face (or `faces`) at every angle into out/"""
    os.makedirs(out, exist_ok=True)
    cast = get_cast(); fs = sorted(set(k.split('@')[0] for k in cast.C['teacher']['faces'] if not k.startswith('__')))
    jobs = [(f + a, out) for f in (faces or fs) for a in angles if f + a in cast.C['teacher']['faces']]
    if os.environ.get('SKIP_EXISTING'):
        jobs = [(fk, o) for fk, o in jobs if not os.path.exists(f"{o}teacher_h_{fk.split('@')[0]}_shut{fk[len(fk.split('@')[0]):]}.png")]
    if procs > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(procs) as P:
            for _ in P.imap_unordered(_one, jobs, chunksize=4): pass
    else:
        for j in jobs: _one(j)
    return len(jobs)

def register(cast_or_L=None, out=TEX):
    """faces dict entries for the new cards (so lib/LF can key '<face>_half'): copies each base face's spec"""
    cast = get_cast(); F = cast.C['teacher']['faces']
    for k in list(F):
        b = k.split('@')[0]; a = k[len(b):]
        if b.startswith('__'): continue
        for suf in ('_half', '_shut'):
            if os.path.exists(f'{out}teacher_h_{b}{suf}{a}.png'): F[b + suf + a] = list(F[k])
    return F

# ------------------------------------------------------------------------------------------------ blink planner (G151, Rick)
RATE = (0.50, 0.85)      # closures per s on a featured face, swap covers included (G151: 0.85 close faces, 0.51 plain blinks)

def _shape(r, close_up):
    """'H' half, 'C' closed. Close-ups: 80 % half 1 / closed 2 / half 1; else closed 2 with a half out (10 %) or none (10 %).
    Medium faces: about half the blinks get a half frame."""
    x = r.random()
    if close_up:
        if x < 0.80: return 'HCCH'
        return 'CCH' if x < 0.90 else 'CC'
    return 'HCCH' if x < 0.25 else 'CCH' if x < 0.50 else 'CC'

def plan_face(n, face0, swaps=(), seed=0, rate=0.68, close_up=True, cover=0.5, talk=(), talk_faces=None, fps=30):
    """Per-frame face states for one held, featured face.
    swaps: [(frame, new_face[, style])], style 'blink' (hidden under a closure, mouth leads 1 f), 'ramp' (mouth shrinks through
    in-between drawings over ~6 f, then the new face; set via mouth_ramp), 'pop' (1 f change), or None = auto (`cover` share
    of swaps go under a blink, the rest pop). talk: [(f0, f1)] speech ranges (mouth from faces_rick.talk_plan on ones over
    talk_faces, smallest first; blinks only at line onset/end).
    Closures land at `rate` per s overall (clamped to 0.50-0.85), irregular: clustered doubles 3-11 f apart, holds with none.
    Returns a list of dicts: face (eyes+brows source), mouth (mouth source), eyes 'open'|'half'|'shut', bdy (brow dip px),
    ramp (None or (src_face, sx, sy)), swap (True on the frame a swap starts)."""
    r = random.Random(seed); rate = min(max(rate * r.uniform(0.85, 1.15), RATE[0]), RATE[1])   # shot-to-shot spread
    S = [dict(face=face0, mouth=face0, eyes='open', bdy=0, ramp=None, swap=False, ev=None) for _ in range(n)]
    busy = np.zeros(n + 12, bool); hard = np.zeros(n + 12, bool)   # busy: 6 f clear around events; hard: the event frames only
    cur = face0
    sw = sorted([(s[0], s[1], s[2] if len(s) > 2 else None) for s in swaps])
    styles = []
    for f, new, st in sw:
        if st is None: st = 'blink' if r.random() < cover else 'pop'
        styles.append(st)
    # 1) swaps
    for (f, new, _), st in zip(sw, styles):
        for g in range(f, n): S[g].update(face=new, mouth=new)
        if st == 'blink':
            # mouth leads 1 f: f = new mouth (old eyes, half 80 % on close-ups), f+1..f+2 closed with the new brows, f+3 new eyes half
            half_in = close_up and r.random() < 0.8
            S[f].update(face=cur, eyes='half' if half_in else 'open', ev='cover')
            for g in (f + 1, f + 2):
                if g < n: S[g].update(eyes='shut', bdy=6, ev='cover')
            if f + 3 < n: S[f + 3].update(eyes='half', bdy=6, ev='cover')
            for g, d in zip(range(f + 4, f + 8), (6, 4, 2, 0)):
                if g < n: S[g]['bdy'] = d
            busy[max(0, f - 6):f + 10] = True; hard[max(0, f - 2):f + 6] = True
        elif st == 'ramp':
            for k, (sx, sy) in enumerate(RAMP_WH):          # mouth shrinks over len(RAMP_WH) f, then the new mouth
                g = f + k
                if g < n: S[g].update(face=cur, mouth=cur, ramp=(cur, sx, sy), ev='ramp')
            g = f + len(RAMP_WH)                             # lids lower as the new face lands (R11 f62-63): half 2 f
            for h in (g, g + 1):
                if h < n: S[h].update(eyes='half', ev='ramp')
            busy[max(0, f - 6):f + len(RAMP_WH) + 8] = True; hard[max(0, f - 2):f + len(RAMP_WH) + 4] = True
        else:
            busy[max(0, f - 6):f + 6] = True; hard[max(0, f - 2):f + 3] = True
        S[f]['swap'] = True
        cur = new
    # 2) talk: mouth on ones, eyes/brows still
    tf = set()
    if talk:
        sys.path.insert(0, '/root/cc/src'); import faces_rick as FR
        order = talk_faces or ['deadpan_tick', 'talk_pursed', 'talk_o', 'talk_teeth', 'talk_lens', 'talk_D']
        tp = FR.talk_plan(list(talk), seed=seed, levels=len(order))
        for a, b in talk:
            for g in range(a, min(b + 1, n)):
                ks = [h for h in tp if h <= g]; lv = tp[max(ks)] if ks else 0
                S[g]['mouth'] = order[lv]; tf.add(g)
    # 3) plain blinks to bring closures to `rate`
    n_cover = sum(1 for st in styles if st == 'blink')
    want = max(0, int(round(rate * n / fps)) - n_cover)
    def can(f0, L, dbl=False):
        if f0 < 2 or f0 + L + 4 >= n: return False
        if (hard[f0 - 1:f0 + L + 2] if dbl else busy[f0 - 2:f0 + L + 4]).any(): return False
        if eye_type(S[f0]['face']) not in BLINKS or S[f0]['face'] != S[f0 + L]['face']: return False
        mid = [g for g in range(f0, f0 + L) if g in tf]
        return not mid or f0 <= min(tf) + 2 or any(abs(f0 - a) <= 3 or abs(f0 - b) <= 3 for a, b in talk)   # talk: onset/end only
    placed = 0; tries = 0
    while placed < want and tries < 4000:
        tries += 1
        # stratified but jittered: slot i of `want`, uniform inside its slot; 25 % make a double 3-11 f after the previous
        i = placed
        lo = int(n * i / max(want, 1)); hi = int(n * (i + 1) / max(want, 1))
        f0 = r.randint(lo, max(lo, hi - 1)) if tries < 1500 else r.randint(2, n - 8)
        dbl = bool(placed) and r.random() < 0.25 and tries < 1500
        if dbl: f0 = last + r.randint(3, 11)          # doubles / clusters (R1, R2, R4, R5): next blink 3-11 f after the last
        shp = _shape(r, close_up)
        if not can(f0, len(shp), dbl): continue
        for k, c in enumerate(shp):
            S[f0 + k].update(eyes='half' if c == 'H' else 'shut', bdy=6 if c == 'C' or (k and shp[k - 1] == 'C') else 0, ev='blink')
        e = f0 + len(shp)
        for g, d in zip(range(e, e + 4), (6, 4, 2, 0)):
            if g < n and S[g]['ev'] is None: S[g]['bdy'] = d
        busy[max(0, f0 - 6):e + 6] = True; hard[max(0, f0 - 1):e + 1] = True
        last = e; placed += 1
    return S

def closures(S):
    """[(first_frame, frames)] of every lid closure (a run of shut frames)"""
    out = []; i = 0
    while i < len(S):
        if S[i]['eyes'] == 'shut':
            j = i
            while j < len(S) and S[j]['eyes'] == 'shut': j += 1
            out.append((i, j - i)); i = j
        else: i += 1
    return out

def stats(S, fps=30):
    """closure rate, half-frame share, swap count, shortest expression hold (frames) — the G151 checks"""
    cl = closures(S); n = len(S)
    halves = sum(1 for (a, L) in cl if (a > 0 and S[a - 1]['eyes'] == 'half') or (a + L < n and S[a + L]['eyes'] == 'half'))
    sw = [i for i, s in enumerate(S) if s['swap']]
    holds = np.diff([0] + sw + [n]).tolist()
    gaps = np.diff([a for a, _ in cl]).tolist()
    return dict(closures=len(cl), per_s=round(len(cl) / (n / fps), 2), with_half=halves, swaps=len(sw), holds=holds, gaps=gaps,
                covered=sum(1 for s in sw if any(a in range(s, s + 3) for a, _ in cl)))

# ------------------------------------------------------------------------------------------------ mouth ramp + accents (G161)
# R11 (#06 f57-62, measured): the grin keeps its drawing and shrinks with an ease-in (slow first): width 1.00 .98 .96 .93 .87
# then ~.72, height 1.00 .95 .90 .86 .73 then ~.5, then the new small mouth pops in. 5 in-between frames + the new mouth = 6 f.
RAMP_WH = ((0.98, 0.95), (0.96, 0.90), (0.93, 0.86), (0.87, 0.73), (0.72, 0.50))

def ramp_profile(n, kind='ease_in'):
    """0..1 over n frames, n=1 is a pop"""
    if n <= 1: return [1.0]
    u = np.linspace(1.0 / n, 1.0, n)
    return [float(x) for x in (u if kind == 'linear' else 1 - (1 - u) ** 2 if kind == 'ease_out' else u ** 0.8)]

# Rick onsets (G161, frame-by-frame; probes in /root/g161/scratch/blushq.py, sheets in /root/g161/scratch/):
#   blush: in-shot onset n=1 (#14 emperor f176-178: 59 / 72 / 100 % of the settled pink area) -> 3 f, ease-out (fast first).
#          #05 f458-463, #14 courtier f675-678, #10 f1204-1208 arrive already on through a cut/crossfade (no in-shot ramp).
#   tears: ease in over 3-5 f (#14 emperor f194-196 = 3 f; #14 courtier f701-706 = 5 f) and fade out over 3 f (G151 R6).
#   sweat: pops on in 1 f (R11 f57, 1 f before the mouth; #25 f406 on the head-turn frame) and pops off in 1 f (#25 f444).
#   head tint (rage flush): 5-6 f ease-out and holds (R7, G117).
ACCENT = dict(blush=dict(on=3, off=1, curve='ease_out'), tears=dict(on=4, off=3, curve='linear'),
              sweat=dict(on=1, off=1, curve='linear'), tint=dict(on=5, off=1, curve='ease_out'))

def add_accents(S, events):
    """events: [(kind, f_on, f_off[, on_frames])]. Adds s['acc'] = {kind: alpha 0..1} (+ 'tears_phase' for the drop loop)."""
    n = len(S)
    for s in S: s.setdefault('acc', {})
    for ev in events:
        kind, a, b = ev[:3]; on = ev[3] if len(ev) > 3 else ACCENT[kind]['on']; off = ACCENT[kind]['off']
        up = ramp_profile(on, ACCENT[kind]['curve'])
        for g in range(a, min(b, n)):
            k = g - a; al = up[k] if k < len(up) else 1.0
            if off > 1 and g >= b - off: al = min(al, (b - g) / (off + 1))
            S[g]['acc'][kind] = round(al, 3)
            if kind == 'tears': S[g]['acc']['tears_phase'] = g % 3            # drops stream on a 3 f loop (#14 f723-735)
    return S

def sweat_before(swap_frame, hold):
    """sweat event that pops 1 f before a face change (R11 f57) and holds `hold` frames"""
    return ('sweat', swap_frame - 1, swap_frame - 1 + hold)

# ------------------------------------------------------------------------------------------------ 2D compositor
class Composer:
    """Builds one full-opacity card per distinct frame state from per-face layers rendered at @F (or `ang`).
    Layers: bare (no eyes/brows/mouth), eyes (open/half/shut), brows (shifted by the dip), mouth (scaled for ramps), accents."""
    def __init__(self, out, ang='@F', name='teacher'):
        self.out = out; self.ang = ang; self.name = name; self.L = {}; os.makedirs(out, exist_ok=True)

    def layers(self, face):
        if face in self.L: return self.L[face]
        fk = face + self.ang
        nmx = self.name   # G165: any cast member with faces152 applied (was teacher-only)
        full = render(fk, name=nmx)
        ne = render(fk, ('eyes',), nmx); nb = render(fk, ('brows',), nmx); nm = render(fk, ('mouth',), nmx)
        bare = render(fk, ('eyes', 'brows', 'mouth'), nmx)
        em = layer_mask(full, ne); typ = eye_type(face)
        half = half_from(full, ne, em, typ); shut = shut_from(full, ne, em, typ)
        hm = layer_mask(half, ne) | em; sm = layer_mask(shut, ne) | em
        g = eye_groups(em)
        D = dict(full=full, bare=bare, eyes=dict(open=(full, em), half=(half, hm), shut=(shut, sm)),
                 brows=(full, layer_mask(full, nb)), mouth=(full, layer_mask(full, nm)), groups=g,
                 eyeline=float(np.mean([e['cy'] for e in g])) if g else 560.0,
                 cx=float(np.mean([e['cx'] for e in g])) if len(g) == 2 else 512.0)
        self.L[face] = D; return D

    def compose(self, s):
        cv2 = _cv2()
        F = self.layers(s['face']); M = self.layers(s['ramp'][0] if s.get('ramp') else s['mouth'])
        out = F['bare'].copy()
        # mouth (possibly an in-between: the source mouth scaled about its centre)
        px, m = M['mouth']
        if s.get('ramp'):
            _, sx, sy = s['ramp']; ys, xs = np.nonzero(m)
            x0, x1, y0, y1 = xs.min() - 2, xs.max() + 3, ys.min() - 2, ys.max() + 3
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            crop = px[y0:y1, x0:x1].copy(); cm = m[y0:y1, x0:x1].astype(np.float32)
            nw, nh = max(4, int(round((x1 - x0) * sx))), max(4, int(round((y1 - y0) * sy)))
            c2 = cv2.resize(crop, (nw, nh), interpolation=cv2.INTER_AREA); m2 = cv2.resize(cm, (nw, nh), interpolation=cv2.INTER_AREA) > 0.4
            ink = (c2[..., :3].astype(int).sum(-1) < 330) & m2           # keep stroke weight: thin strokes shrink less than the shape
            if sy < 0.9:
                k = max(1, int(round((1 - sy) * 0.008 * W)))
                ink = cv2.dilate(ink.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_RECT, (1, 2 * k + 1))).astype(bool) & \
                    cv2.dilate(m2.astype(np.uint8), np.ones((2 * k + 1, 2 * k + 1), np.uint8)).astype(bool)
                c2[ink] = INK; m2 = m2 | ink
            tx, ty = int(round(cx - nw / 2)), int(round(cy - nh / 2))
            reg = out[ty:ty + nh, tx:tx + nw]; reg[m2] = c2[m2]
        else:
            out[m] = px[m]
        # brows, dipped on blinks (B3)
        px, m = F['brows']; d = int(s.get('bdy', 0))
        if d:
            px = np.roll(px, d, 0); m = np.roll(m, d, 0); m[:d] = False
            hole = F['brows'][1] & ~m; out[hole] = F['bare'][hole]
        out[m] = px[m]
        # eyes
        px, m = F['eyes'][s.get('eyes', 'open')]; out[m] = px[m]
        acc = s.get('acc') or {}
        if acc: out = self.accents(out, F, acc)
        return out

    def accents(self, a, F, acc):
        Image, ImageDraw, ImageFilter = _pil()
        R = self.layers('neutral')                      # blush and sweat sit at fixed card places, so they never jump with a face swap
        im = Image.fromarray(a); cx, ey = R['cx'], R['eyeline']
        if acc.get('tint'):
            t = acc['tint']; A = np.array(im).astype(np.float32)
            sk = (np.abs(A[..., :3] - np.array(SKIN[:3])).sum(-1) < 40) & (A[..., 3] > 200)
            tgt = np.array((236, 150, 118), np.float32)          # Rick rage flush L72 a37 b29 (G117)
            A[sk, :3] = A[sk, :3] * (1 - t) + tgt * t; im = Image.fromarray(A.astype(np.uint8))
        if acc.get('blush'):
            lay = Image.new('L', im.size, 0); d = ImageDraw.Draw(lay)
            for sx in (-1, 1):
                x = cx + sx * 0.205 * W; y = ey + 0.13 * W; rx, ry = 0.06 * W, 0.028 * W
                d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=int(255 * acc['blush']))
            lay = lay.filter(ImageFilter.GaussianBlur(5))
            col = Image.new('RGBA', im.size, (242, 160, 168, 255)); al = np.array(lay).astype(np.float32) / 255 * 0.85
            A = np.array(im).astype(np.float32); C = np.array(col).astype(np.float32)
            inside = A[..., 3] > 200
            A[..., :3] = np.where(inside[..., None], A[..., :3] * (1 - al[..., None]) + C[..., :3] * al[..., None], A[..., :3])
            im = Image.fromarray(A.astype(np.uint8))
        if acc.get('tears'):
            im = self._overlay(im, lambda d: self._tears(d, F, acc.get('tears_phase', 0)), acc['tears'])
        if acc.get('sweat'):
            im = self._overlay(im, lambda d: self._drop(d, cx - 0.31 * W, ey - 0.17 * W, 0.045 * W, (160, 210, 250, 255)), acc['sweat'])
        return np.array(im)

    def _overlay(self, im, draw, alpha):
        Image, ImageDraw, _ = _pil()
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); draw(ImageDraw.Draw(lay))
        if alpha < 1:
            A = np.array(lay); A[..., 3] = (A[..., 3].astype(np.float32) * alpha).astype(np.uint8); lay = Image.fromarray(A)
        base = im.copy(); base.alpha_composite(lay); return base

    @staticmethod
    def _drop(d, x, y, r, fill):
        """teardrop: round bottom radius r at (x, y), point up; ink outline 0.011 W"""
        st = int(round(0.011 * W)); pts = [(x, y - 2.3 * r)]
        for a in np.linspace(-0.15 * math.pi, 1.15 * math.pi, 20): pts.append((x + r * math.cos(a), y + r * math.sin(a)))
        d.polygon(pts, fill=INK)
        inner = [(x, y - 2.3 * r + st * 1.6)] + [(x + (r - st) * math.cos(a), y + (r - st) * math.sin(a)) for a in np.linspace(-0.15 * math.pi, 1.15 * math.pi, 20)]
        d.polygon(inner, fill=fill)
        d.ellipse([x - 0.45 * r, y - 0.2 * r, x - 0.1 * r, y + 0.25 * r], fill=(255, 255, 255, 255))

    def _tears(self, d, F, ph):
        """two short streams of drops under each eye's outer half (Rick #14: pale blue, ink outline), stepping on a 3 f loop"""
        for g in F['groups'][:2]:
            side = -1 if g['cx'] < 512 else 1
            x = g['cx'] + side * 0.05 * W; y = g['y1'] + 0.03 * W
            for k in range(3):
                yy = y + (k + ph / 3.0) * 0.075 * W; xx = x + side * (k + ph / 3.0) * 0.022 * W
                self._drop(d, xx, yy, 0.022 * W * (1 - 0.12 * k), (190, 226, 248, 255))

    def card(self, s, prefix='c161'):
        """write the composite for state s (if new) and return its key ('c161_<hash>'); textures at out/teacher_h_<key>.png"""
        sig = repr((s['face'], s['mouth'], s.get('eyes'), s.get('bdy'), s.get('ramp'), sorted((s.get('acc') or {}).items()), self.ang))
        key = prefix + '_' + hashlib.md5(sig.encode()).hexdigest()[:10]
        p = f'{self.out}{self.name}_h_{key}.png'
        if not os.path.exists(p): _pil()[0].fromarray(self.compose(s)).save(p)
        return key

# ------------------------------------------------------------------------------------------------ builder hooks (lib.py scenes)
def blink_events(n, face, seed=0, rate=0.68, close_up=True):
    """plain blinks for one held face of n frames: [(offset, 'half'|'shut')]. Arc / chevron / closed / none eyes get none."""
    return [(i, s['eyes']) for i, s in enumerate(plan_face(n, face, seed=seed, rate=rate, close_up=close_up)) if s['eyes'] != 'open']

def link_tex(farm, src=TEX):
    """symlink the G161 half / shut cards into a scene's tex farm (a dir that L.TX points at)"""
    os.makedirs(farm, exist_ok=True); k = 0
    for fn in os.listdir(src):
        p = os.path.join(farm, fn)
        if not os.path.lexists(p): os.symlink(os.path.join(src, fn), p); k += 1
    return k

def register_lib(L, name='teacher', tex=TEX):
    """add '<face>_half<ang>' / '<face>_shut<ang>' keys to L.CI[name]['faces'] for every card in tex (call before L.char)"""
    F = L.CI[name]['faces']; k = 0
    for fn in os.listdir(tex):
        if not fn.startswith(name + '_h_'): continue
        key = fn[len(name) + 3:-4]; b = key.split('@')[0]; a = key[len(b):]
        base = b.rsplit('_', 1)[0]
        if key not in F and base + a in F: F[key] = list(F[base + a]); k += 1
    return k

def patch_finish(L, rate=0.68):
    """wrap L.finish (after lib_faces_patch) so each held face blinks with the G161 planner: 0.5-0.85 closures/s, irregular,
    half 1 / closed 2 / half 1 on close-ups (ch['closeup']), and the half / closed frames use that face's own '<face>_half<ang>'
    and '<face>_shut<ang>' cards (fallback 'blink<ang>'). Brow dips need the 2D Composer (face161clip) and are not done here."""
    import re, zlib
    if getattr(L, '_g161', False): return
    pre = getattr(L, '_finish_pre573', None) or L.finish
    def finish(ch, blink_every=34):
        a, b = ch['rng']; seq = sorted(ch['faces'], key=lambda x: x[0]); talk = set(ch.get('_talkframes', ()))
        ded = {}
        for f, k in seq:
            if f <= b: ded[max(a, f)] = k
        if a not in ded: ded[a] = seq[0][1] if seq else list(ch['F'])[0]
        keys = sorted(ded.items()); fin = dict(keys)
        for i, (f, k) in enumerate(keys):
            nx = keys[i + 1][0] if i + 1 < len(keys) else b + 1
            if k.startswith('blink') or k.startswith('talk') or re.match(r'.*_t\d(@.*)?$', k) or k.split('@')[0].endswith(('_half', '_shut')):
                continue
            if nx - f < 12: continue
            base = k.split('@')[0]; ang = k[len(base):]
            seed = (zlib.crc32(ch['inst'].encode()) + f * 31) & 0xffff
            ev = {}
            for off, st in blink_events(nx - f, base, seed=seed, rate=rate, close_up=ch.get('closeup', False)):
                g = f + off
                if g in talk: continue
                want = base + ('_half' if st == 'half' else '_shut') + ang
                if want not in ch['F']:
                    want = ('blink' + ang if 'blink' + ang in ch['F'] else 'blink' if 'blink' in ch['F'] else None) if st == 'shut' else None
                if want: ev[g] = want
            for g in sorted(ev):
                fin[g] = ev[g]
                if g + 1 not in ev and g + 1 < nx: fin[g + 1] = k            # back to the held face after the closure
        ch['faces'] = sorted(fin.items())
        return pre(ch, blink_every=10 ** 6)
    L.finish = finish; L._g161 = True

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'cards':
        fs = os.environ.get('FACES'); angs = os.environ.get('ANG')
        n = build_lid_cards(fs.split(',') if fs else None, tuple(angs.split(',')) if angs else ANGLES, procs=int(os.environ.get('PROCS', '4')))
        print('lid cards', n, TEX)
