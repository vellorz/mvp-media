"""C16 hats, group H5 (period + head-wrap types from the outfit libraries lib_22_25 / lib_23_old). Costume thread, Dec 7 2026.
Conventions as hats_soft.py: fn(name, D) -> root object; origin = band bottom centre, +Z up, front faces -Y; parts parented to the
root; ink comes from Freestyle (hatrig.py / hatink_layer.py). Every part has volume (lathes, tubes, solidified shells): no single flat
slab (owner 20:19Z, bicorne). Colours sampled by eye from the Rick crops in /home/user/c16/hats/rkc/<fn>.png, sRGB -> linear.
Sources and measures: HATS_NOTES_period.md."""
import bpy, bmesh, math
from mathutils import Vector, Matrix
from hats_soft import M, _lathe, _tube, _disc, _sphere, _obj, stripe_mat, _bez

SEAT = dict(spikehelm=0.36, kabuto_horns=0.30, kabuto_antler=0.30, whitecone=0.30, officialplume=0.24, hachimaki=0.22,
            kettle_soldier=0.36, balaclava=0.50, goggles_up=0.26)


def _smooth(ob):
    for p in ob.data.polygons: p.use_smooth = True
    return ob


def _thick(ob, t, off=0.0):
    m = ob.modifiers.new('thick', 'SOLIDIFY'); m.thickness = t; m.offset = off; m.use_even_offset = True
    return ob


def _lathe_sector(name, prof, a0, a1, mat, parent, segs=48):
    """open lathed shell between angles a0..a1 (radians, 0 = +X, -pi/2 = front)"""
    bm = bmesh.new(); rings = []
    for r, z in prof:
        rings.append([bm.verts.new((r * math.cos(a0 + (a1 - a0) * k / segs), r * math.sin(a0 + (a1 - a0) * k / segs), z)) for k in range(segs + 1)])
    for a, b in zip(rings, rings[1:]):
        for k in range(segs): bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    return _smooth(_obj(name, bm, [mat], parent))


def _rivets(name, r, z, n, a0, a1, rr, mat, parent):
    for k in range(n):
        a = a0 + (a1 - a0) * k / max(1, n - 1)
        _sphere(name + f'_rv{k}', rr, (r * math.cos(a), r * math.sin(a), z), mat, parent, sub=1)


def _dome(name, R, H, z0, mats, matidx=None, n=14, flat=1.0):
    prof = [(0, z0 + H)] + [(R * math.sin(t), z0 + H * math.cos(t) ** flat) for t in [math.radians(90 * i / n) for i in range(1, n + 1)]]
    ob = _lathe(name, prof, segs=96, mats=mats, matidx=matidx); return _smooth(ob)


# 1 ---------------------------------------------------------------------------------------------------------------------------------
def spikehelm(name='spikehelm', D=0.40):
    """Rick #22 40.3 s enemy (yellow army): grey steel helmet, rounded cone 1.05 D wide rising 0.42 D, short dark spike 0.14 D,
    gold band with dark rivets at the rim, hanging steel ear/neck flaps (a lower shell 0.30 D deep round the sides and back)."""
    steel = M(name + '_steel', (176, 182, 192), rough=0.3, spec=0.65, metal=0.55)
    dark = M(name + '_dark', (70, 70, 78), rough=0.35, spec=0.5, metal=0.6)
    gold = M(name + '_gold', (214, 170, 66), rough=0.3, spec=0.6, metal=0.6)
    R = 0.52 * D
    prof = [(0, 0.56 * D)] + [(R * (t ** 0.8), 0.56 * D - 0.50 * D * t ** 1.6) for t in [i / 14 for i in range(1, 15)]] + [(R, 0.0), (0.49 * D, 0.0)]
    root = _smooth(_lathe(name, prof, segs=96, mats=[steel]))
    band = _smooth(_lathe(name + '_band', [(R + 0.012 * D, 0.075 * D), (R + 0.022 * D, 0.07 * D), (R + 0.022 * D, 0.0), (R + 0.012 * D, -0.005 * D)], segs=96, mats=[dark]))
    band.parent = root
    _rivets(name, R + 0.026 * D, 0.035 * D, 11, -math.pi / 2 - 1.5, -math.pi / 2 + 1.5, 0.016 * D, steel, root)
    sp = _smooth(_lathe(name + '_spike', [(0, 0.72 * D), (0.022 * D, 0.62 * D), (0.035 * D, 0.56 * D), (0.05 * D, 0.54 * D), (0, 0.54 * D)], segs=24, mats=[dark]))
    sp.parent = root
    # v2: two SEPARATE ear flaps at the sides (Rick #22: a hanging rounded steel plate per side with a dark rim + rivets), no
    # continuous skirt. Each flap = lathed shell sector 0.95 rad wide hanging 0.32 D, its lower edge rounded (shorter at the corners).
    for side, ac in (('L', math.pi + 0.45), ('R', -0.45)):   # v2: centred forward of the sides, over the cheeks (Rick #22)
        w = 0.85; segs = 24; bm = bmesh.new(); rows = []
        for j in range(9):
            t = j / 8; row = []
            for k in range(segs + 1):
                u = -1 + 2 * k / segs; a_ = ac + u * w / 2
                depth = 0.40 * D * (1 - abs(u) ** 2.5) ** 0.5 + 0.03 * D
                z = -depth * t; r = R + 0.004 * D + 0.04 * D * t
                row.append(bm.verts.new((r * math.cos(a_), r * math.sin(a_), z)))
            rows.append(row)
        for r0, r1 in zip(rows, rows[1:]):
            for k in range(segs): bm.faces.new((r0[k], r0[k + 1], r1[k + 1], r1[k]))
        edge = [tuple(v.co) for v in rows[-1]]
        fl = _smooth(_obj(name + '_flap' + side, bm, [steel], root)); _thick(fl, 0.03 * D)
        _tube(name + '_fe' + side, edge, [0.016 * D] * len(edge), dark, root, segs=10)
        for k, u in enumerate((-0.45, 0.0, 0.45)):
            a_ = ac + u * w / 2; z = -0.28 * D * (1 - abs(u) ** 2.5) ** 0.5; r = R + 0.045 * D
            _sphere(name + f'_frv{side}{k}', 0.018 * D, (r * math.cos(a_), r * math.sin(a_), z), dark, root, sub=1)
    return root


# 2/3 kabuto --------------------------------------------------------------------------------------------------------------------------
def _kabuto(name, D, black, gold, rivet_n=9):
    R = 0.50 * D
    root = _dome(name, R, 0.40 * D, 0.06 * D, [black], flat=0.9)
    # gold edge band where the bowl meets the shikoro
    b = _smooth(_lathe(name + '_gb', [(R + 0.006 * D, 0.10 * D), (R + 0.02 * D, 0.09 * D), (R + 0.02 * D, 0.045 * D), (R + 0.006 * D, 0.04 * D)], segs=96, mats=[gold]))
    b.parent = root
    _rivets(name, R + 0.024 * D, 0.07 * D, rivet_n, -math.pi / 2 - 1.2, -math.pi / 2 + 1.2, 0.016 * D, gold, root)
    # small front visor (mabisashi): shell sector over the brows
    vis = _lathe_sector(name + '_visor', [(R + 0.01 * D, 0.06 * D), (R + 0.10 * D, 0.02 * D), (R + 0.16 * D, 0.03 * D)], -math.pi / 2 - 0.9, -math.pi / 2 + 0.9, black, root)
    _thick(vis, 0.022 * D)
    ve = [((R + 0.16 * D) * math.cos(a), (R + 0.16 * D) * math.sin(a), 0.03 * D) for a in [-math.pi / 2 - 0.9 + 1.8 * k / 30 for k in range(31)]]
    _tube(name + '_ve', ve, [0.014 * D] * len(ve), gold, root, segs=10)
    # shikoro: 3 flared lames round the sides + back, each with a gold lower edge
    for i, (z0, z1, r0, r1) in enumerate(((0.045 * D, -0.07 * D, R + 0.02 * D, R + 0.09 * D), (-0.07 * D, -0.17 * D, R + 0.09 * D, R + 0.16 * D),
                                          (-0.17 * D, -0.26 * D, R + 0.16 * D, R + 0.23 * D))):
        a0, a1 = -math.pi / 2 + 0.85, 3 * math.pi / 2 - 0.85
        sh = _lathe_sector(name + f'_sh{i}', [(r0, z0), (r1, z1)], a0, a1, black, root)
        _thick(sh, 0.02 * D)
        ed = [(r1 * math.cos(a), r1 * math.sin(a), z1) for a in [a0 + (a1 - a0) * k / 40 for k in range(41)]]
        _tube(name + f'_se{i}', ed, [0.012 * D] * len(ed), gold, root, segs=8)
    # fukigaeshi: turned-back wings at both front corners, little volumes
    for s in (-1, 1):
        a = -math.pi / 2 + s * 0.95
        c = Vector(((R + 0.12 * D) * math.cos(a), (R + 0.12 * D) * math.sin(a) - 0.02 * D, -0.02 * D))
        _sphere(name + f'_fk{s}', 0.07 * D, c, black, root, scale=(1.0, 0.45, 0.9), sub=3)
    return root


def kabuto_horns(name='kabuto_horns', D=0.40):
    """Rick #22 40.3 s warlord (seen small, INFERRED detail): black lacquer kabuto, gold rim + rivets, flared neck lames, gold
    kuwagata = two thin crescent horns rising from the brow plate in a wide V to ~0.75 D above the bowl, gold mon on the brow."""
    black = M(name + '_blk', (34, 32, 38), rough=0.25, spec=0.6, coat=0.4)
    gold = M(name + '_gold', (226, 182, 70), rough=0.28, spec=0.6, metal=0.65)
    root = _kabuto(name, D, black, gold)
    br = _smooth(_lathe(name + '_brim', [(0.50 * D, 0.03 * D), (0.70 * D, 0.0), (0.72 * D, -0.02 * D), (0.50 * D, 0.0)], segs=128, mats=[black])); br.parent = root
    be = [(0.72 * D * math.cos(a), 0.72 * D * math.sin(a), -0.01 * D) for a in [2 * math.pi * k / 128 for k in range(129)]]
    _tube(name + '_bre', be, [0.014 * D] * len(be), gold, root, segs=8, cap=False)
    y0 = -0.52 * D
    for s in (-1, 1):
        # v2: Rick #22 kuwagata = a wide, tall, thin V from the mon; each horn bows outward and its tip turns slightly in
        pts = _bez((s * 0.05 * D, y0, 0.18 * D), (s * 0.30 * D, y0 - 0.01 * D, 0.34 * D), (s * 0.52 * D, y0 + 0.05 * D, 0.85 * D), (s * 0.44 * D, y0 + 0.08 * D, 1.20 * D), 30)
        rad = [0.016 * D * (1 - 0.5 * (i / 33) ** 1.5) for i in range(len(pts))]
        _tube(name + f'_horn{s}', pts, rad, gold, root, segs=12)
    _disc(name + '_mon', 0.075 * D, (0, y0 - 0.02 * D, 0.18 * D), gold, root, 0.02 * D)
    blk2 = M(name + '_monc', (40, 30, 20), rough=0.4, spec=0.4)
    for k in range(6):   # mon petals hint: dark spokes
        a = k * math.pi / 3
        _sphere(name + f'_mp{k}', 0.012 * D, (0.04 * D * math.cos(a), y0 - 0.035 * D, 0.18 * D + 0.04 * D * math.sin(a)), blk2, root, sub=1)
    return root


def kabuto_antler(name='kabuto_antler', D=0.40):
    """Rick #25 57.3 s general: black kabuto with gold rim + rivets, a gold hexagon crest on the brow and tall gold antlers
    (each a main beam sweeping up and out with 3 tines, i.e. 4 points per side; tips ~1.4 D above the band)."""
    black = M(name + '_blk', (36, 36, 46), rough=0.25, spec=0.6, coat=0.4)
    gold = M(name + '_gold', (232, 184, 52), rough=0.28, spec=0.6, metal=0.6)
    root = _kabuto(name, D, black, gold, rivet_n=11)
    y0 = -0.50 * D
    for s in (-1, 1):
        beam = _bez((s * 0.10 * D, y0, 0.20 * D), (s * 0.70 * D, y0 + 0.02 * D, 0.30 * D), (s * 0.78 * D, y0 + 0.08 * D, 1.05 * D), (s * 0.52 * D, y0 + 0.10 * D, 1.45 * D), 30)
        _tube(name + f'_beam{s}', beam, [0.020 * D * (1 - 0.35 * i / 30) for i in range(31)], gold, root, segs=12)
        for j, (t, dx, dz) in enumerate(((0.22, -0.20, 0.42), (0.45, -0.18, 0.40), (0.68, -0.16, 0.30))):
            # tines rise from the beam and curl inward (toward the centre line), Rick #25
            p = Vector(beam[int(t * 30)]); q = p + Vector((s * dx * D, 0.02 * D, dz * D))
            pts = _bez(tuple(p), tuple(p + Vector((s * 0.03 * D, 0, 0.18 * D))), tuple(q + Vector((s * 0.10 * D, 0, 0.0))), tuple(q), 12)
            _tube(name + f'_tine{s}{j}', pts, [0.016 * D * (1 - 0.5 * i / 12) for i in range(13)], gold, root, segs=10)
    # hex crest: thick gold hexagon with a dark inset
    hx = 0.085 * D; bm = bmesh.new()
    f_ = [bm.verts.new((hx * math.cos(k * math.pi / 3 + math.pi / 6), -0.02 * D, hx * math.sin(k * math.pi / 3 + math.pi / 6))) for k in range(6)]
    b_ = [bm.verts.new((v.co.x, 0.02 * D, v.co.z)) for v in f_]
    bm.faces.new(f_[::-1]); bm.faces.new(b_)
    for k in range(6): bm.faces.new((f_[k], f_[(k + 1) % 6], b_[(k + 1) % 6], b_[k]))
    hxo = _obj(name + '_hex', bm, [gold], root, smooth=False); hxo.location = (0, y0 - 0.03 * D, 0.17 * D)
    _disc(name + '_hexc', 0.04 * D, (0, y0 - 0.055 * D, 0.17 * D), black, root, 0.01 * D, n=6)
    return root


# 4 ---------------------------------------------------------------------------------------------------------------------------------
def whitecone(name='whitecone', D=0.40):
    """Rick #25 42.3 s 'white hat' (eboshi-like): tall soft white cone 0.80 D wide at the band, 1.35 D tall, rounded top 0.42 D wide,
    light grey vertical shading; dark charcoal band 0.07 D; a small white brim 0.06 D past the band."""
    wht = M(name + '_w', (192, 192, 194), rough=0.6, spec=0.25)   # v2 Rick #25 lit middle (196,196,198) reads grey
    dark = M(name + '_d', (52, 50, 56), rough=0.5, spec=0.3)
    Rb, Rt, H = 0.50 * D, 0.24 * D, 1.05 * D   # v2: straight sides (linear taper), low rounded top, no bell
    prof = [(0, H + 0.05 * D)] + [(Rt * math.sin(t), H + 0.05 * D - 0.07 * D * (1 - math.cos(t))) for t in [math.radians(a) for a in (30, 60, 90)]]
    prof += [(Rt + (Rb - Rt) * u, H - 0.02 * D - (H - 0.09 * D) * u) for u in [i / 10 for i in range(1, 11)]]
    root = _smooth(_lathe(name, prof + [(Rb, 0.07 * D), (0.36 * D, 0.07 * D)], segs=96, mats=[wht]))
    band = _smooth(_lathe(name + '_band', [(Rb - 0.005 * D, 0.075 * D), (Rb + 0.012 * D, 0.072 * D), (Rb + 0.012 * D, 0.01 * D), (Rb - 0.005 * D, 0.01 * D)], segs=96, mats=[dark]))
    band.parent = root
    br = _smooth(_lathe(name + '_brim', [(Rb, 0.015 * D), (Rb + 0.08 * D, -0.01 * D), (Rb + 0.08 * D, -0.03 * D), (Rb, -0.005 * D)], segs=96, mats=[dark]))   # v2 Rick: thin dark brim flare
    br.parent = root
    root.scale = (1.0, 0.92, 1.0)
    return root


# 5 ---------------------------------------------------------------------------------------------------------------------------------
def officialplume(name='officialplume', D=0.40):
    """Rick #25 16.3 s captain (Qing-style official hat): black brim 1.35 D wide, thin, upturned at the rim; red fringe dome
    (tassel ridges, lighter red highlights) 0.95 D wide, 0.26 D tall; gold knob; a teal peacock feather standing up and back from the
    knob 0.55 D with an eye (teal/blue/yellow) near the top."""
    blk = M(name + '_blk', (30, 28, 34), rough=0.4, spec=0.4)
    red = stripe_mat(name + '_red', (214, 34, 30), (150, 14, 18), 'ang', 36, 0.35, rough=0.55, spec=0.35)
    gold = M(name + '_gold', (240, 200, 70), rough=0.3, spec=0.6, metal=0.55)
    teal = M(name + '_teal', (34, 150, 110), rough=0.5, spec=0.3)
    blue = M(name + '_blue', (36, 70, 170), rough=0.4, spec=0.4); yel = M(name + '_yel', (236, 214, 90), rough=0.4, spec=0.4)
    root = _smooth(_lathe(name, [(0.47 * D, 0.03 * D), (0.62 * D, 0.035 * D), (0.68 * D, 0.065 * D), (0.69 * D, 0.06 * D), (0.66 * D, 0.025 * D),
                                 (0.62 * D, 0.0), (0.47 * D, 0.0)], segs=128, mats=[blk]))
    cr = _smooth(_lathe(name + '_crown', [(0.40 * D, 0.03 * D), (0.43 * D, 0.10 * D)], segs=96, mats=[blk])); cr.parent = root
    fr = _smooth(_lathe(name + '_fringe', [(0, 0.36 * D), (0.06 * D, 0.355 * D), (0.20 * D, 0.31 * D), (0.36 * D, 0.21 * D), (0.50 * D, 0.11 * D),
                                          (0.56 * D, 0.075 * D), (0.52 * D, 0.05 * D)], segs=96, mats=[red])); fr.parent = root
    # gold zigzag trim near the fringe hem
    zz = [(0.47 * D * math.cos(a), 0.47 * D * math.sin(a), 0.09 * D + 0.022 * D * (1 if k % 2 else -1)) for k, a in enumerate([2 * math.pi * k / 72 for k in range(73)])]
    _tube(name + '_zig', zz, [0.008 * D] * len(zz), gold, root, segs=6, cap=False)
    _sphere(name + '_knob', 0.055 * D, (0, 0, 0.40 * D), gold, root, sub=3)
    _sphere(name + '_knobb', 0.04 * D, (0, 0, 0.35 * D), gold, root, scale=(1.3, 1.3, 0.6), sub=2)
    # feather: tapered tube with a slight sway, eye near the top
    q = _bez((0, 0.0, 0.42 * D), (-0.03 * D, 0.0, 0.58 * D), (-0.07 * D, -0.02 * D, 0.72 * D), (-0.10 * D, -0.03 * D, 0.88 * D), 20)
    _tube(name + '_feather', q, [0.06 * D * math.sin(math.pi * (0.15 + 0.8 * i / 20)) ** 0.6 for i in range(21)], teal, root, segs=12).scale = (1, 0.5, 1)
    top = Vector(q[17]) + Vector((0, -0.04 * D, 0))
    for r_, m_, dy in ((0.055, yel, 0.0), (0.04, teal, 0.008), (0.024, blue, 0.016)):
        _sphere(name + f'_eye{r_}', r_ * D, (top.x, top.y - dy * D, top.z), m_, root, scale=(1, 0.35, 1.25), sub=2)
    return root


# 6 ---------------------------------------------------------------------------------------------------------------------------------
# coif removed: owner 20:42Z on the period sheet, "dont include this".

def hachimaki(name='hachimaki', D=0.40):
    """Rick #25 36.3 s camp worker: red cloth headband 0.13 D tall across the upper forehead, tilted ~12 deg (higher on the viewer's
    right), darker red edges, a knot on the viewer's right with two short tails (one white-edged). Rick heads are flat cards, so the
    band is the FRONT half only (a shell hugging the card, Y squashed), otherwise the back half shows above the head."""
    red = M(name + '_r', (212, 36, 40), rough=0.6, spec=0.3)
    dred = M(name + '_dr', (150, 20, 26), rough=0.6, spec=0.3)
    wht = M(name + '_w', (240, 236, 232), rough=0.6, spec=0.3)
    R = 0.52 * D; a0, a1 = -math.pi + 0.08, -0.08
    root = _lathe_sector(name, [(R, 0.0), (R + 0.012 * D, 0.08 * D), (R, 0.16 * D)], a0, a1, red, None, segs=64)
    _thick(root, 0.02 * D)
    for k, z in enumerate((0.004 * D, 0.156 * D)):
        hm = [((R + 0.012 * D) * math.cos(t), (R + 0.012 * D) * math.sin(t), z) for t in [a0 + (a1 - a0) * i / 64 for i in range(65)]]
        _tube(name + f'_edge{k}', hm, [0.009 * D] * len(hm), dred, root, segs=6, cap=False)
    kx, ky, kz = R * math.cos(-0.45), R * math.sin(-0.45) - 0.03 * D, 0.07 * D
    _sphere(name + '_knot', 0.065 * D, (kx, ky, kz), red, root, scale=(0.9, 0.6, 0.9), sub=3)
    for s_, col in ((1, wht), (-1, red)):
        pts = _bez((kx + 0.03 * D, ky - 0.02 * D, kz), (kx + 0.10 * D, ky - 0.04 * D, kz + s_ * 0.07 * D), (kx + 0.15 * D, ky - 0.04 * D, kz + s_ * 0.11 * D),
                   (kx + 0.17 * D, ky - 0.03 * D, kz + s_ * 0.14 * D), 10)
        tl = _tube(name + f'_tail{s_}', pts, [0.04 * D * (1 - 0.3 * i / 10) for i in range(11)], col, root, segs=10)
    root.scale = (1.0, 0.55, 1.0)
    root.rotation_euler = (0, math.radians(-12), 0)
    return root


# 8 ---------------------------------------------------------------------------------------------------------------------------------
def kettle_soldier(name='kettle_soldier', D=0.40):
    """Rick #22 7.3 s soldier (green): the commander kettle without its crest. Low steel dome 1.0 D wide, 0.36 D above the band,
    wide flat brim 1.50 D drooping a little at the rim, dark steel rivet band with round rivets, a highlight on the dome."""
    steel = M(name + '_steel', (170, 176, 186), rough=0.3, spec=0.65, metal=0.55)
    dark = M(name + '_dark', (84, 86, 96), rough=0.35, spec=0.5, metal=0.6)
    R = 0.50 * D
    prof = [(0, 0.48 * D)] + [(R * math.sin(t), 0.08 * D + 0.40 * D * math.cos(t)) for t in [math.radians(a) for a in range(10, 91, 10)]] + \
           [(R, 0.02 * D), (0.62 * D, 0.012 * D), (0.70 * D, -0.02 * D), (0.705 * D, -0.04 * D), (0.62 * D, -0.01 * D), (R, 0.0), (0.47 * D, 0.0)]
    root = _smooth(_lathe(name, prof, segs=128, mats=[steel]))
    band = _smooth(_lathe(name + '_band', [(R + 0.004 * D, 0.10 * D), (R + 0.02 * D, 0.095 * D), (R + 0.02 * D, 0.025 * D), (R + 0.004 * D, 0.02 * D)], segs=96, mats=[dark]))
    band.parent = root
    _rivets(name, R + 0.024 * D, 0.06 * D, 9, -math.pi / 2 - 1.4, -math.pi / 2 + 1.4, 0.019 * D, M(name + '_rv', (226, 230, 236), rough=0.3, spec=0.6, metal=0.4), root)
    return root


# 9 ---------------------------------------------------------------------------------------------------------------------------------
def balaclava(name='balaclava', D=0.40, look=None):
    """Rick #13 51 s burglar: dark plum-black knit balaclava covering the whole head disc, fine vertical ribs, a square-cornered face
    window showing the face card; the bushy beard is a FACE item. v3 (owner 20:41Z "side angle bad"): it is HEAD-LOCKED like the head
    card (rule 605: heads stay front), so it never yaws with the body; a 3/4 look slides the face window sideways (G152: the face group
    slides 0.08-0.15 W). look = -1..1 (env HATLOOK in hatrig). SEAT 0.50 = origin at the head centre. Flat front shell, round edge."""
    import os
    look = float(os.environ.get('HATLOOK', '0')) if look is None else look
    knit = stripe_mat(name + '_knit', (72, 54, 62), (52, 38, 46), 'lin', 1 / (0.045 * D), 0.45, rough=0.85, spec=0.15, axis=(1, 0, 0))
    R = 0.535 * D; bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=48, radius=R)
    for v in bm.verts: v.co.y *= 0.16
    sx = 0.12 * D * look
    root = _obj(name, bm, [knit], None, smooth=True)
    _thick(root, 0.015 * D, off=1.0)
    # face window = boolean with a rounded-rect prism (clean edge; Rick ~0.58 x 0.28 D, corners r 0.06 D), brows to under the eyes
    cb = bmesh.new(); hw, hh, rr, zc = 0.30 * D, 0.17 * D, 0.07 * D, 0.11 * D; pts = []
    for cx, cz, a0 in ((hw - rr, hh - rr, 0), (-hw + rr, hh - rr, 90), (-hw + rr, -hh + rr, 180), (hw - rr, -hh + rr, 270)):
        for k in range(7):
            t = math.radians(a0 + 15 * k); pts.append((sx + cx + rr * math.cos(t), zc + cz + rr * math.sin(t)))
    fr = [cb.verts.new((x, -0.3 * D, z)) for x, z in pts]; bk = [cb.verts.new((x, -0.005 * D, z)) for x, z in pts]
    cb.faces.new(fr); cb.faces.new(bk[::-1]); n = len(pts)
    for i in range(n): cb.faces.new((fr[i], bk[i], bk[(i + 1) % n], fr[(i + 1) % n]))
    cut = _obj(name + '_cut', cb, [knit], None, smooth=False)
    bo = root.modifiers.new('win', 'BOOLEAN'); bo.operation = 'DIFFERENCE'; bo.object = cut; bo.solver = 'EXACT'
    bpy.context.view_layer.objects.active = root
    bpy.ops.object.modifier_apply(modifier='_thick' if False else root.modifiers[0].name)
    bpy.ops.object.modifier_apply(modifier='win')
    bpy.data.objects.remove(cut)
    root['headlock'] = True
    return root


# 10 --------------------------------------------------------------------------------------------------------------------------------
def goggles_up(name='goggles_up', D=0.40, look=None):
    """Rick #08 20 s Hawaiian tourist: dive mask pushed up onto the crown. v3 (owner 20:41Z "both look bad" on v1): fat pale-aqua
    oval frame (tube 0.06 D, oval 0.84 x 0.46 D tilted back 48 deg) with a CLEAR lens (the head shows through), its lower rim
    over the head top; the strap runs behind the head card (no forehead band, Rick shows none); a yellow snorkel rises from
    the left of the frame. HEAD-LOCKED (rule 605), a 3/4 look slides it 0.08 D and yaws it 12 deg."""
    import os
    look = float(os.environ.get('HATLOOK', '0')) if look is None else look
    frame = M(name + '_fr', (164, 222, 226), rough=0.3, spec=0.5)
    lens = bpy.data.materials.new(name + '_ln'); lens.use_nodes = True; nt = lens.node_tree; bs = nt.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (0.75, 0.92, 0.95, 1); bs.inputs['Alpha'].default_value = 0.22; bs.inputs['Roughness'].default_value = 0.05
    strap = M(name + '_st', (150, 210, 214), rough=0.5, spec=0.3)
    snork = M(name + '_sn', (246, 206, 60), rough=0.35, spec=0.4)
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    rot = Matrix.Rotation(math.radians(-48), 3, 'X'); c0 = Vector((0, -0.26 * D, 0.10 * D))   # v4 (owner 20:50Z): whole ring IN FRONT of the forehead card (back rim was hidden behind it)
    a, b = 0.32 * D, 0.17 * D
    ring = [tuple(rot @ Vector((a * math.cos(t), 0, b * math.sin(t))) + c0) for t in [2 * math.pi * k / 72 for k in range(73)]]
    _tube(name + '_frame', ring, [0.04 * D] * len(ring), frame, root, segs=16, cap=False)
    inner = [tuple(rot @ Vector((0.80 * a * math.cos(t), 0, 0.72 * b * math.sin(t))) + c0 + Vector((0, -0.01 * D, 0))) for t in [2 * math.pi * k / 72 for k in range(73)]]
    _tube(name + '_hl', inner, [0.008 * D] * len(inner), frame, root, segs=8, cap=False)
    bm = bmesh.new(); c = bm.verts.new(tuple(c0)); vs = [bm.verts.new(p) for p in ring[:-1]]
    for k in range(72): bm.faces.new((c, vs[k], vs[(k + 1) % 72]))
    _obj(name + '_lens', bm, [lens], root)
    # strap behind the card: back half-ring at the frame ends
    sp = [(0.50 * D * math.cos(t), 0.04 * D + 0.30 * D * math.sin(t), 0.10 * D) for t in [math.pi * k / 40 for k in range(41)]]
    _tube(name + '_strap', sp, [0.025 * D] * len(sp), strap, root, segs=10, cap=False)
    for sgn in (-1, 1):
        e = Vector(ring[0 if sgn > 0 else 36])
        st = [tuple(e.lerp(Vector((sgn * 0.50 * D, c0.y * 0.5, c0.z)), k / 8)) for k in range(9)]
        _tube(name + f'_stub{sgn}', st, [0.03 * D] * len(st), strap, root, segs=10, cap=True)
    # snorkel: J tube from the frame's left end rising up and slightly out
    p0 = Vector(ring[36]) + Vector((-0.02 * D, 0.02 * D, 0))
    sn = [tuple(p0 + Vector((-0.06 * D * math.sin(t * 1.2), 0.01 * D, 0.55 * D * t))) for t in [k / 24 for k in range(25)]]
    _tube(name + '_snork', sn, [0.065 * D] * len(sn), snork, root, segs=14, cap=True)
    root['headlock'] = True; root['lookdx'] = 0.08 * D * look; root['lookyaw'] = -12 * look
    return root
