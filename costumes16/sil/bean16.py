"""BEAN16 (Dec 10 2026, owner: "copy Rick's body shape 100%"). Rick's torso is a BEAN, not our flat-bottomed capsule:
  - rounded shoulders, near-straight sides, FULLY ROUND bottom (bottom corner ellipse ~0.95 W across, ~0.75 W tall);
  - wider: front width / head width short .65 (fishwife #06 t62.5), regular .72 (teacher/organbuilder), round .90 (choirman #22);
  - chin-to-bottom ~0.94 HW at the lowest point (fishwife .96, choirman .90; rule 674 .90 was read at the flat hem side);
  - legs come out INSIDE the round bottom, close together: centres at +-0.30 of the half-width (u .35/.65), thin (~.055 HW);
  - idle arms hug the sides: mittens beside the bottom corners (not an A-splay);
  - heavy outline (~.035 HW) and a glossy highlight streak inside the lit (screen-left) edge.
Card space: 800 px wide = 0.8 m, head 430 px. apply(cast) AFTER sil16/shade16/fabric16/details16/legink16 (wraps _sil + body).
lib_apply(L) BEFORE building characters (GEO shoulder pivots + rest-hang angle). Robe/dress/cape classes keep sil16's outline."""
import math, os, inspect


W16 = {'kid': 116, 'short': 130, 'tall': 139, 'round': 185}   # half-width px (head disc 430 + ink): rig pixel scan Dec 10 02:40Z torso/head fishwife .66, teacher .70, choirman .84 vs Rick .64/.72/.90 (v1 140/155/194 read .73+); v3 grid read short .61 round .82 -> 130/185
DROP = 34                                                   # upper body moved down 34 rows (legs 1.26 -> ~1.18 HW; Rick 1.09-1.30, C16 n=13 1.20 HH)
Y0 = 98 + DROP
Y1 = 500 + DROP                                                    # lowest row of the round bottom (1050-row card)
RT = (0.62, 0.62)                                           # shoulder corner ellipse (x, y) as a share of W
RB = (1.00, 0.92)                                           # bottom corner ellipse (x, y) as a share of W
BULGE = 5
LEGU = 0.30                                                 # leg centre offset as a share of W
LEGW = 22                                                   # leg tube px (.051 HW; Rick .05, was 28)
BOUT = 15                                                   # body outline px (was 11)
REST = -2.0                                                 # idle hang angle, deg (lib default -8 splayed the arms out)
KID16 = os.environ.get('KID16', '1') == '1'   # Dec 11 Rick kids (#06 lavkid, #24 capboy, #13 pigtails): ADULT bean proportions (torso .60 W, chin-bottom .94 HW,
#   legs ~1.1 HW) scaled down whole: head .70-.75 of the adults' heads in the same shot -> KIDSCALE .72 (was BSY .82 shorter body + same head)
KIDSCALE = float(os.environ.get('KIDSCALE', .72))
KIDARM = 0.80                                               # kid arm pivots scaled (kid body BSY .82 but arm cards adult size: mittens hung .2 HW low)
SHX = 0.70                                                  # shoulder pivot x as a share of W
V3 = os.environ.get('BEAN16V', '3') == '3'           # Dec 14 v3 shape: OWNER APPROVED Dec 14 21:31Z (default; BEAN16V=2 = old v2)
TOPK = float(os.environ.get('BEAN_TOPK', .80))       # shoulder half-width / full half-width
WIDEST = float(os.environ.get('BEAN_WIDEST', .68))   # height share of the widest row
CAP = float(os.environ.get('BEAN_CAP', .14))         # height share of the rounded shoulder cap
KEEP = ('robe_ankle', 'robe_floor', 'dress_long', 'cape', 'tunic_flare', 'skirt_flare')


def pts_bean(W, y0=Y0, y1=Y1):
    if V3: return pts_bean3(W, y0, y1)
    rtx, rty = RT[0] * W, RT[1] * W; rbx, rby = RB[0] * W, RB[1] * W
    R = []
    for i in range(0, 13):                                  # shoulder: (W-rtx, y0) -> (W, y0+rty)
        a = math.radians(-90 + i * 7.5); R.append((W - rtx + rtx * math.cos(a), y0 + rty + rty * math.sin(a)))
    ys, ye = y0 + rty, y1 - rby
    for i in range(1, 20):
        t = i / 20
        R.append((W + BULGE * math.sin(math.pi * t), ys + (ye - ys) * t))
    for i in range(0, 25):                                  # bottom: (W, ye) -> (W-rbx, y1)
        a = math.radians(i * 90 / 24); R.append((W - rbx + rbx * math.cos(a), ye + rby * math.sin(a)))
    right = [(400 + x, y) for x, y in R]
    left = [(800 - x, y) for x, y in reversed(right)]
    return right + left


def pts_bean3(W, y0=Y0, y1=Y1):
    """v3 (Dec 14 bodies audit, Rick n=26 torsos): rounded narrow shoulders (top half-width TOPK x W), sides widen smoothly to full W at
    WIDEST of the height, then a full round bottom (ellipse) -> w20/w80 ~.86, widest row 65-75 %."""
    H = y1 - y0; ft = CAP; fw = WIDEST
    def hw(f):
        if f < ft:   # top cap: quarter ellipse from the centre-top to the shoulder width
            u = (ft - f) / ft; return TOPK * W * math.sqrt(max(0.0, 1 - u * u)) ** 0.6
        if f < fw:
            u = (f - ft) / (fw - ft); return W * (TOPK + (1 - TOPK) * math.sin(u * math.pi / 2))
        u = (f - fw) / (1 - fw); return W * math.sqrt(max(0.0, 1 - u * u))
    n = 80; R = [(hw(i / n), y0 + H * i / n) for i in range(n + 1)]
    right = [(400 + x, y) for x, y in R]
    left = [(800 - x, y) for x, y in reversed(right)]
    return right + left


def leg_x(kind): return int(round(LEGU * W16.get(kind, 155)))


def gloss(im, pts, W, y0, y1, ss=1.0):
    from PIL import Image, ImageDraw, ImageFilter
    """glossy streak inside the lit (left) edge + a short low tick (Rick #06/#22/#25 vests and coats)"""
    w, h = im.size; s = w / 800.0
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
    xin = 400 - W + 0.17 * W
    P = [((xin + 0.05 * W * math.sin(math.pi * t)) * s, (y0 + 0.55 * RT[1] * W + (y1 - y0 - 1.25 * RB[1] * W) * t) * s) for t in [i / 20 for i in range(21)]]
    d.line(P, fill=150, width=max(2, int(0.065 * W * s)), joint='curve')
    yb = y1 - 0.62 * RB[1] * W; xb = 400 - W * 0.62
    d.arc([(xb - 0.25 * W) * s, (yb - 0.30 * W) * s, (xb + 0.25 * W) * s, (yb + 0.30 * W) * s], 120, 175, fill=110, width=max(2, int(0.04 * W * s)))
    m = m.filter(ImageFilter.GaussianBlur(max(1, 2.5 * s)))
    gm = Image.new('L', im.size, 0); ImageDraw.Draw(gm).polygon([(x * s, y * s) for x, y in pts], fill=255)
    gm = gm.filter(ImageFilter.MinFilter(int(2 * BOUT * s) | 1))
    from PIL import ImageChops
    m = ImageChops.multiply(m, gm)
    im.paste(Image.new('RGBA', im.size, (255, 255, 255, 255)), (0, 0), m)
    return im


def apply(cast, force=False):
    if getattr(cast, '_BEAN16', False): return cast
    if not force and os.environ.get('BEAN16') != '1': return cast
    try:
        import sil16; cur = sil16._CUR; cls_of = lambda: (cast.C.get(cur[0], {}) if cur[0] else {}).get('sil')
    except Exception:
        cls_of = lambda: None
    prev = cast._sil

    def _sil(kind):
        if cls_of() in KEEP: return prev(kind)
        W = W16.get(kind, 155); P = pts_bean(W)
        return P, Y0, int(W * 0.93), int(W * 0.82), Y1
    cast._sil = _sil
    cast.BOUT = BOUT; cast.BEAN_LW = LEGW; cast.BEAN_LW32 = round(LEGW * 32 / 28)
    # legs inside the round bottom: body/split_body draw them at 400+-62
    cast.LEGHX = leg_x
    _patch_raw(cast)
    ob = cast.body

    def body(name, *a, **k):
        im = ob(name, *a, **k)
        kind = cast.C[name].get('body', 'tall')
        if cls_of() in KEEP or os.environ.get('BEAN16GLOSS', '0') != '1': return im
        return gloss(im, pts_bean(W16.get(kind, 155)), W16.get(kind, 155), Y0, Y1)
    cast.body = body
    cast._BEAN16 = True
    return cast


def _find_raw(f, cast, nm, seen=None):
    seen = seen if seen is not None else set()
    if id(f) in seen or not hasattr(f, '__code__'): return None
    seen.add(id(f))
    if f.__code__.co_filename == cast.__file__ and f.__name__ == nm: return f
    for c in (f.__closure__ or ()):
        try: v = c.cell_contents
        except ValueError: continue
        if callable(v):
            r = _find_raw(v, cast, nm, seen)
            if r is not None: return r
    return None


PATCH = {   # function -> literal swaps (all leg-tube widths follow LEGW; body/split_body legs move inside the bottom)
    'body': [('x=400+sx*62', "x=400+sx*LEGHX(C[name].get('body','tall'))"), ('LW=28', 'LW=BEAN_LW'), ("hemh=34 if cue not in('apron',) else 0", 'hemh=0')],
    'split_body': [('x=400+sx*62', "x=400+sx*LEGHX(C[name].get('body','tall'))"), ('LW=28', 'LW=BEAN_LW')],
    'run_legs': [('LW=32', 'LW=BEAN_LW32')], 'turned_legs': [('LW=32', 'LW=BEAN_LW32')],
    'walk_legs': [('LW=32', 'LW=BEAN_LW32')], 'walk2_legs': [('LW=32', 'LW=BEAN_LW32')]}


# FOOT16 (Dec 14 audit, gap AU.20): Rick standing feet .19-.20 HW long, ours .15-.19 -> ovals ~14 % longer, bottom row kept
# (FOOT_LIFT calibration), toe end grows outward. Lenient: a literal another kit already rewrote (walk16 FOOTL) is skipped.
FOOTP = {
    'body': [("d.ellipse([s(fx-30+sx*16),s(fy-14),s(fx+34+sx*16),s(fy+18)],fill=K)", "d.ellipse([s(fx-35+sx*16),s(fy-16),s(fx+38+sx*16),s(fy+18)],fill=K)")],
    'run_legs': [("d.ellipse([s_(fx-30+side*16),s_(fy-14-lift_toe),s_(fx+34+side*16),s_(fy+18-lift_toe)],fill=K)", "d.ellipse([s_(fx-35+side*16),s_(fy-16-lift_toe),s_(fx+38+side*16),s_(fy+18-lift_toe)],fill=K)")],
    'walk_legs': [("d.ellipse([s_(fx-30+side*16),s_(fy-14-lift_toe),s_(fx+34+side*16),s_(fy+18-lift_toe)],fill=K)", "d.ellipse([s_(fx-35+side*16),s_(fy-16-lift_toe),s_(fx+38+side*16),s_(fy+18-lift_toe)],fill=K)")],
    'walk2_legs': [("d.ellipse([s_(fx_-28),s_(fy-14-toe),s_(fx_+28),s_(fy+16-toe)],fill=K)", "d.ellipse([s_(fx_-32),s_(fy-16-toe),s_(fx_+32),s_(fy+16-toe)],fill=K)")]}


def _patch_raw(cast):
    """swap literals in the raw cast.py functions (wrappers keep the raw functions in closures: patch __code__ in place)"""
    for nm, pairs in PATCH.items():
        if not hasattr(cast, nm): continue
        raw = _find_raw(getattr(cast, nm), cast, nm)
        if raw is None: raise RuntimeError('bean16: raw ' + nm + ' not found')
        src = inspect.getsource(raw)
        for x, y in pairs:
            if x not in src: raise RuntimeError(f'bean16: {nm} has no {x!r}')
            src = src.replace(x, y)
        if os.environ.get('FOOT16', '1') == '1':
            for x, y in FOOTP.get(nm, []): src = src.replace(x, y)
        ns = {}; exec(compile(src, cast.__file__, 'exec'), cast.__dict__, ns)
        raw.__code__ = ns[nm].__code__


def lib_apply(L):
    """shoulder pivots on the bean sides + near-vertical idle hang (call before L.char)"""
    if getattr(L, '_BEAN16', False): return L
    for k, W in W16.items():
        if k in L.GEO: t, _, z = L.GEO[k]; L.GEO[k] = (round(t - DROP / 1000.0, 4), round(SHX * W / 1000.0, 4), z)   # shoulder z kept: mittens land at the bottom row (Rick)
    ok = L.krot; r8 = math.radians(8)

    def krot(o, f, rot, *a, **kw):
        try:
            if '_ap' in o.name and abs(rot[0]) < 1e-9 and abs(rot[2]) < 1e-9 and abs(abs(rot[1]) - r8) < 1e-6:
                rot = (0, math.copysign(math.radians(-REST), rot[1]), 0)
        except Exception: pass
        return ok(o, f, rot, *a, **kw)
    L.krot = krot
    if KID16: L.BSY['kid'] = L.BSY.get('tall', 1.075)   # kid body rows = adult (whole character scaled by KIDSCALE instead)
    oc = L.char

    def char(inst, kind, *a, **kw):
        kid = L.CI.get(kind, {}).get('body') == 'kid'
        if kid and KID16 and len(a) < 6 and kw.get('scale', 1.0) == 1.0: kw['scale'] = KIDSCALE
        ch = oc(inst, kind, *a, **kw)
        try:
            if kid and not KID16:
                for sx in (-1, 1): ch['A'][sx]['piv'].scale = (KIDARM,) * 3
        except Exception as e: print('BEAN16 kidarm skip', e)
        return ch
    L.char = char
    L._BEAN16 = True
    return L


def post(kinds=None, body_of=None):
    """Blender post-pass for an ALREADY BUILT blend (Reykjavik): move every character's head pivot down DROP rows, set the shoulder
    pivots on the bean sides and turn the idle -8 deg hang keys into REST. body_of: {kind: 'short'|'tall'|'round'|'kid'} (the cast.json
    body + body16 map). Swap the body/leg cards to bean cards separately (same file names, bodycards16 BEAN16=1)."""
    import bpy, re
    body_of = body_of or {}
    O = bpy.data.objects; r8 = math.radians(8); rr = math.radians(-REST); done = []
    seen = set()   # _SHW twins SHARE actions with their source objects: touch each action's fcurves once (motion thread 02:14Z)
    def kind_of(inst):
        for o in O:
            if not o.name.startswith(inst + '_') or o.type != 'MESH': continue
            for ms in o.material_slots:
                m = ms.material
                if not (m and m.use_nodes): continue
                for n in m.node_tree.nodes:
                    if n.type == 'TEX_IMAGE' and n.image:
                        mm = re.match(r'(.+?)_(btop|body|blegs)', os.path.basename(n.image.filepath or n.image.name))
                        if mm: return mm.group(1)
        return None
    def shift(o, dz=0.0, x=None):
        ad = o.animation_data; act = ad.action if ad and ad.action else None
        if act is not None and act.name in seen: act = None   # shared action already shifted: static values only (keys override them)
        elif act is not None: seen.add(act.name)
        fcs = [c for c in (act.fcurves if act else []) if c.data_path == 'location']
        if dz:
            fz = next((c for c in fcs if c.array_index == 2), None)
            if fz:
                for kp in fz.keyframe_points: kp.co[1] -= dz; kp.handle_left[1] -= dz; kp.handle_right[1] -= dz
            else: o.location.z -= dz
        if x is not None:
            fx_ = next((c for c in fcs if c.array_index == 0), None)
            if fx_:
                d = x - o.location.x
                for kp in fx_.keyframe_points: kp.co[1] += d; kp.handle_left[1] += d; kp.handle_right[1] += d
            else: o.location.x = x
    for hp in [o for o in O if re.search(r'_hp(_SHW)?$', o.name)]:
        inst = re.sub(r'_hp(_SHW)?$', '', hp.name); tw = '_SHW' if hp.name.endswith('_SHW') else ''
        k = kind_of(inst)
        if k is None or (kinds and k not in kinds): continue
        b = body_of.get(k, 'tall'); q = 0.82 if b == 'kid' else 1.075; W = W16.get(b, 155)
        shift(hp, DROP * q / 1000.0)
        for sx in (-1, 1):
            ap = O.get(f'{inst}_ap{sx}{tw}')
            if not ap: continue
            shift(ap, 0.0, sx * SHX * W / 1000.0)
            if b == 'kid': ap.scale = (KIDARM,) * 3
            ad = ap.animation_data; act = ad.action if ad and ad.action else None
            if act is not None and ('rot', act.name) in seen: continue
            if act is not None: seen.add(('rot', act.name))
            for c in (act.fcurves if act else []):
                if c.data_path == 'rotation_euler' and c.array_index == 1:
                    for kp in c.keyframe_points:
                        if abs(abs(kp.co[1]) - r8) < 1e-4:
                            v = math.copysign(rr, kp.co[1]); dv = v - kp.co[1]
                            kp.co[1] = v; kp.handle_left[1] += dv; kp.handle_right[1] += dv
        done.append((inst + tw, k, b))
    print('BEAN16_POST', len(done), done[:6])
    return done


def kidpost(insts=None, scale=None):
    """Blender post-pass for an ALREADY BUILT blend: turn old kids (BSY .82 short body, adult-size head) into Rick kids (KID16: adult
    body rows, whole character x KIDSCALE). Per kid instance (<inst>_body*/btop*/blegs*/bodysit cards found by texture <kind>_body...):
    every body-card plane under the root is stretched in z by 1.075/.82 about its own bottom row (feet stay on the floor); hp and the
    arm pivots ride the stretch (z about the card bottom, keyed or static); the root is scaled by KIDSCALE. insts: names to touch
    (default: every instance whose kind has body 'kid' in body_of, or env KIDS=S11_boy,...). Shared _SHW actions are touched once."""
    import bpy, re
    O = bpy.data.objects; k = 1.075 / 0.82; s = scale or KIDSCALE; seen = set(); done = []
    insts = insts or [x for x in os.environ.get('KIDS', '').split(',') if x]
    for inst in insts:
        for tw in ('', '_SHW'):
            root = O.get(inst + tw)
            if root is None: continue
            cards = [o for o in O if o.parent is root and o.type == 'MESH' and re.search(r'_(body\w*|btop\w*|blegs\w*|bodysit)$', o.name)]
            if not cards: continue
            bot = min(c.location.z - c.dimensions.z / 2 for c in cards)   # card bottom (feet) in root space
            for c in cards:
                h = c.dimensions.z; b0 = c.location.z - h / 2
                c.scale.z *= k; c.location.z = b0 + h * k / 2
            for o in [O.get(inst + '_hp' + tw)] + [O.get(f'{inst}_ap{sx}{tw}') for sx in (-1, 1)]:
                if o is None: continue
                ad = o.animation_data; act = ad.action if ad and ad.action else None
                fz = act.fcurves.find('location', index=2) if act else None
                if fz is not None and act.name not in seen:
                    seen.add(act.name)
                    for kp in fz.keyframe_points:
                        for p in (kp.co, kp.handle_left, kp.handle_right): p[1] = bot + (p[1] - bot) * k
                elif fz is None: o.location.z = bot + (o.location.z - bot) * k
                if '_ap' in o.name: o.scale = (1.0,) * 3   # kid arm pivots back to adult (body rows are adult now)
            root.scale = tuple(v * s for v in root.scale)
            done.append(inst + tw)
    print('KIDPOST', done)
    return done
