# Stockholm / Nobel will short (fri-stockholm, Fri Dec 4 2026): Blender builder.   blender -b --python scene_sth.py   -> /root/cc/blend/sth.blend
# Built on the Barcelona bcn pipeline (lib.py rig from the d5lr4u motion library, cast cards, ink, render setup) + dshadow.py (rules 410 / 429:
# one directional silhouette shadow per character, no blob, outdoors under the sun and indoors under a visible window / lamp key).
# Sets (all new): P family parlour (x 0), O inventor's lab (x 100), Q city street + bank, sunny (x 200), T talks room (x 300),
# H prize hall (x 400), M map table (x 500), C Paris club 1895 (x 600), X Stockholm winter square, low sun (x 700).
import sys, os, math, random, json
sys.path.insert(0, '/root/cc/src')
import bpy, bmesh
from mathutils import Vector
import lib as L
from lib import combo, box, cyl, sph, plane, flat, surf, card_mat, lin, vis, kloc, krot, kscale, empty, cam, char, face, faces, arm, bob, finish, lipsync, turn, look
import dshadow as DS
END = 1941
sc = L.init(END); R = random.Random(7)
WORDS = json.load(open('/root/cc/vo/vo_final.words.json'))   # [[word, start, end], ...] on the trimmed take D
WT = [(w[0], w[1], w[2]) for w in WORDS]
def wf(i): return int(round((WORDS[i][1] + 0.1) * 30))
# shot table: overlaps are dissolves (10 f, both sides moving), touching ranges are hard cuts
SH = {'S01': (0, 88), 'S02': (82, 170), 'S03': (164, 318), 'S04': (312, 460), 'S05': (454, 560), 'S06': (556, 646), 'S07': (640, 776),
      'S08': (770, 904), 'S09': (900, 982), 'S10': (978, 1088), 'S11': (1080, 1208), 'S12': (1204, 1294), 'S13': (1288, 1400),
      'S14': (1394, 1566), 'S15': (1560, 1668), 'S16': (1662, 1776), 'S17': (1770, END)}
sc['shots'] = json.dumps(SH)
LENS = {'S01': 40, 'S02': 38, 'S03': 36, 'S04': 28, 'S05': 32, 'S06': 41, 'S07': 28, 'S08': 32, 'S09': 42, 'S10': 44, 'S11': 26, 'S12': 34,
        'S13': 38, 'S14': 30, 'S15': 30, 'S16': 36, 'S17': 30}   # r2: x1.3-1.4 on character shots (stills r1 framed the tall cast at ~25 % of frame height; Rick mid shots ~50-60 %)
for n in SH: cam(n, LENS[n], 8.0)
def S(n): return SH[n]
def C(n): return L.chr_coll(n)
PATHS = {}
def path(n, keys): PATHS.setdefault(n, []).extend(keys)   # r4 (rule 432): applied after the kinetic pass (whip-ins + orbit drift) below
ALL = []; COMBOS = []; WALKS = []; LIGHT_OF = {}   # LIGHT_OF[shot] = dshadow target for that shot's characters
def char_on(inst, kind, shot, loc, rng, face0=None, arms=('arm', 'arm'), walker=False, scale=1.0):
    ch = char(inst, kind, shot, loc, rng, face0, arms=arms, walker=walker, scale=scale); ALL.append(ch); return ch
def drift_faces(ch, f0, f1, pool, seed, step=(20, 38)):
    rr = random.Random(seed); f = f0; seq = []
    while f < f1: seq.append((f, rr.choice(pool))); f += rr.randint(*step)
    faces(ch, seq)
def card(n, loc, w, h, img, rotz=0.0, emit=0.25, coll=None, ink=False, face_='-Y'):
    o = plane(n, loc, w, h, card_mat(img, img, emit=emit), coll=coll or L.C_NOI, face=face_); o.rotation_euler = (0, 0, rotz)
    if not ink: o['noink'] = 1
    return o
_FXM = {}
def fx_mat(img):
    # r23 (row 17): FX cards are flat stepped 2D art: emission of the texture's own colours at 0.75 (whites land ~0.85 after AgX, no bloom glare), no lamp shading
    if img in _FXM: return _FXM[img]
    m = bpy.data.materials.new('fxm_' + img); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; N.clear(); Lk = nt.links.new
    it = N.new('ShaderNodeTexImage'); it.image = bpy.data.images.load(L.TX + img + '.png', check_existing=True); it.interpolation = 'Linear'
    em = N.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 0.75; Lk(it.outputs['Color'], em.inputs['Color'])
    gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.5; Lk(it.outputs['Alpha'], gt.inputs[0])   # r25: hard alpha, the puff is opaque
    tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); Lk(gt.outputs[0], mx.inputs['Fac']); Lk(tr.outputs[0], mx.inputs[1]); Lk(em.outputs[0], mx.inputs[2])
    out = N.new('ShaderNodeOutputMaterial'); Lk(mx.outputs[0], out.inputs['Surface']); m.blend_method = 'HASHED' if hasattr(m, 'blend_method') else None
    _FXM[img] = m; return m
def fxcard(n, img, loc, f0, dur, size, coll, face_='-Y', grow=1.4, rise=0.0, dx=0.0):
    """flat inked 2D FX sprite (rule 422), stepped on twos"""
    o = plane(n, loc, size, size, fx_mat(img), coll=coll, face=face_); o['noink'] = 1; o.visible_shadow = False   # r23 (verifier row 17: blown-out soft puff): unlit flat card   # r15: 0.6 bloomed the borders away; o.visible_shadow = False
    for k in range(0, dur + 1, 2):
        s_ = 1 + (grow - 1) * k / max(1, dur); o.scale = (s_, s_, s_); o.keyframe_insert('scale', frame=f0 + k)
        o.location = (loc[0] + dx * k / max(1, dur), loc[1], loc[2] + rise * k / max(1, dur)); o.keyframe_insert('location', frame=f0 + k)
    o.cycles.use_motion_blur = False   # r29 (verifier row 17: the S12 POP read as a motion-blurred soft cloud with a part border): FX cards step on twos, never smeared
    vis(o, [(f0, f0 + dur)]); o.pass_index = 0   # r25 (verifier row 17: the index-matte border came out as dithered noise): the texture's own plum line is the border   # r20 (row 17): FX border drawn in the compositor (Amsterdam fix)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path in ('scale', 'location'):
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    return o
def plight(n, loc, energy, col=(1.0, 0.8, 0.55), size=0.3, kind='POINT', shadow=True):
    ld = bpy.data.lights.new(n, kind); ld.energy = energy; ld.color = col
    if kind in ('POINT', 'SPOT'): ld.shadow_soft_size = size
    if kind == 'AREA': ld.size = size
    ld.use_shadow = shadow   # r29: Blender 4.2 has no cycles.cast_shadow (the old line set nothing)
    lo = bpy.data.objects.new(n, ld); L.C_SET.objects.link(lo); lo.location = loc; return lo
def spot_at(n, loc, target, energy, col=(1.0, 0.88, 0.70), size=0.06, angle=70):
    lo = plight(n, loc, energy, col, size, 'SPOT'); lo.data.spot_size = math.radians(angle); lo.data.spot_blend = 0.35
    d = Vector(target) - Vector(loc); lo.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); return lo
def room(px, w, d, h, wall_mat, floor_mat, win=None, ceil_col=(214, 200, 178), back_y=None):
    """closed box room centred on x=px (floor z 0, back wall at +y); win=('R'|'L'|'B', centre_along, width, z0, z1) cuts a window opening
    with blind slats in the given wall; the ceiling casts shadows so light enters only through the window (one key per room)"""
    by = back_y if back_y is not None else d / 2
    box(f'r{px}_floor', (px, 0, -0.05), (w, d, 0.1), floor_mat, bv=0)['noink'] = 1
    c_ = box(f'r{px}_ceil', (px, 0, h + 0.05), (w, d, 0.1), flat(f'ceil{px}', lin(ceil_col), 0.9), bv=0); c_['noink'] = 1
    box(f'r{px}_front', (px, -d / 2 - 0.2, h / 2), (w, 0.1, h), wall_mat, bv=0)['noink'] = 1   # behind every camera: closes the box
    def wall(nm, cx, cy, sx, sy, cut=None):
        if not cut:
            o = box(nm, (cx, cy, h / 2), (sx, sy, h), wall_mat, bv=0); o['noink'] = 1; return
        along, ww, z0, z1 = cut; horiz = sx > sy; L0 = (cx - sx / 2) if horiz else (cy - sy / 2); L1 = (cx + sx / 2) if horiz else (cy + sy / 2)
        a0, a1 = along - ww / 2, along + ww / 2
        def seg(nm2, s0, s1, z_0, z_1):
            if s1 - s0 < 0.01 or z_1 - z_0 < 0.01: return
            c = ((s0 + s1) / 2, cy) if horiz else (cx, (s0 + s1) / 2); sz = (s1 - s0, sy) if horiz else (sx, s1 - s0)
            o = box(nm2, (c[0], c[1], (z_0 + z_1) / 2), (sz[0], sz[1], z_1 - z_0), wall_mat, bv=0); o['noink'] = 1
        seg(nm + '_a', L0, a0, 0, h); seg(nm + '_b', a1, L1, 0, h); seg(nm + '_lo', a0, a1, 0, z0); seg(nm + '_hi', a0, a1, z1, h)
        # blind slats (the gobo) + frame
        fr = flat('winframe', lin((236, 228, 210)), 0.6)
        for k in range(int((z1 - z0) / 0.13)):
            z = z0 + 0.08 + k * 0.13
            if horiz: box(f'{nm}_slat{k}', (along, cy, z), (ww, 0.05, 0.035), fr, bv=0)['noink'] = 1
            else: box(f'{nm}_slat{k}', (cx, along, z), (0.05, ww, 0.035), fr, bv=0)['noink'] = 1
        # bright sky card outside the window (emission, casts nothing)
        off = 0.6
        if horiz: s_ = card(nm + '_sky', (along, cy + off, (z0 + z1) / 2), ww + 0.4, z1 - z0 + 0.4, 'sky_paris', emit=1.4)
        else:
            s_ = card(nm + '_sky', (cx + (off if cx > px else -off), along, (z0 + z1) / 2), ww + 0.4, z1 - z0 + 0.4, 'sky_paris', emit=1.4, rotz=math.pi / 2)
        s_.visible_shadow = False; s_.visible_diffuse = False
    wall(f'r{px}_back', px, by + 0.1, w, 0.2, win[1:] if win and win[0] == 'B' else None)
    wall(f'r{px}_left', px - w / 2 - 0.1, 0, 0.2, d, win[1:] if win and win[0] == 'L' else None)
    wall(f'r{px}_right', px + w / 2 + 0.1, 0, 0.2, d, win[1:] if win and win[0] == 'R' else None)
def table(n, c, w, d, h=0.76, top=None, leg=None):
    top = top or flat('tabletop', lin((118, 78, 50)), 0.7); leg = leg or flat('tableleg', lin((90, 60, 40)), 0.8)
    box(n + '_top', (c[0], c[1], h), (w, d, 0.06), top, bv=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1): box(f'{n}_leg{sx}{sy}', (c[0] + sx * (w / 2 - 0.08), c[1] + sy * (d / 2 - 0.08), h / 2), (0.07, 0.07, h), leg, bv=0.005)
def frame_pic(n, c, w, h, img, rotz=0.0, frame_col=(120, 84, 40)):
    box(n + '_fr', (c[0], c[1] + 0.02, c[2]), (w + 0.12, 0.04, h + 0.12), flat('pfr' + str(frame_col[0]), lin(frame_col), 0.6), bv=0.01)
    return card(n, (c[0], c[1] - 0.005, c[2]), w, h, img, rotz, emit=0.3)
def chair(n, c, rot=0.0):
    W_ = flat('chairwood', lin((110, 70, 44)), 0.7)
    box(n + '_seat', (c[0], c[1], 0.46), (0.46, 0.46, 0.06), W_, bv=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1): box(f'{n}_l{sx}{sy}', (c[0] + sx * 0.19, c[1] + sy * 0.19, 0.23), (0.05, 0.05, 0.46), W_, bv=0.005)
    box(n + '_back', (c[0], c[1] + 0.21, 0.78), (0.46, 0.05, 0.6), W_, bv=0.01)
# ======================= world + the outdoor suns (interiors are closed boxes, so the sun never enters them) =======================
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
BG.inputs['Color'].default_value = (*lin((160, 196, 226)), 1); BG.inputs['Strength'].default_value = 0.55   # r18 (row 13): less sky fill so the sun's cast shadows read (shadow/lit ~0.45, was ~0.6)
# r9 (matrix row 4): the sky the CAMERA sees is a zenith-to-horizon gradient (deep blue -> pale blue -> warm horizon); lighting keeps the flat colour above
_wn = w.node_tree.nodes; _wl = w.node_tree.links; _tc = _wn.new('ShaderNodeTexCoord'); _sx = _wn.new('ShaderNodeSeparateXYZ'); _wl.new(_tc.outputs['Generated'], _sx.inputs[0])
_cr = _wn.new('ShaderNodeValToRGB'); _sxw = _wn.new('ShaderNodeSeparateXYZ'); _wl.new(_tc.outputs['Window'], _sxw.inputs[0]); _wl.new(_sxw.outputs['Y'], _cr.inputs['Fac']); _e = _cr.color_ramp.elements   # r13: screen-space (Generated Z was constant for the world)
_e[0].position = 0.6; _e[0].color = (*lin((240, 212, 176)), 1); _e[1].position = 1.0; _e[1].color = (*lin((48, 90, 192)), 1)
_m = _e.new(0.8); _m.color = (*lin((150, 182, 228)), 1)
_bg2 = _wn.new('ShaderNodeBackground'); _wl.new(_cr.outputs['Color'], _bg2.inputs['Color']); _bg2.inputs['Strength'].default_value = 1.0
_lp = _wn.new('ShaderNodeLightPath'); _mx = _wn.new('ShaderNodeMixShader'); _wl.new(_lp.outputs['Is Camera Ray'], _mx.inputs['Fac'])
_wl.new(BG.outputs[0], _mx.inputs[1]); _wl.new(_bg2.outputs[0], _mx.inputs[2]); _wl.new(_mx.outputs[0], _wn['World Output'].inputs['Surface'])
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(28), 0, math.radians(-110))); SUNQ = bpy.context.object; SUNQ.name = 'sunQ'
SUNQ.data.angle = math.radians(1.5); SUNQ.data.color = (1.0, 0.94, 0.84)
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(45), 0, math.radians(-75))); SUNX = bpy.context.object; SUNX.name = 'sunX'   # r29 (verifier row 13: S17 easel and laureate cast no visible shadow; at -110 deg they stood inside the hall's shadow): azimuth -75, square sunlit, easel legs throw readable shadows toward the camera   # r3: winter sun 32 deg up from the side [INFERRED: real Stockholm Dec sun ~7 deg, but at 14 deg r2 the shadows hid behind the characters]
SUNX.data.angle = math.radians(1.2); SUNX.data.color = (1.0, 0.82, 0.62)
for f_, eq, ex in ((0, 6.0, 0.0), (1720, 0.0, 4.9)):   # r18: stronger suns with the lower sky fill (same mean exposure)   # switch inside S16 (closed Paris club); neither outdoor set is on screen there
    SUNQ.data.energy = eq; SUNX.data.energy = ex
    SUNQ.data.keyframe_insert('energy', frame=f_); SUNX.data.keyframe_insert('energy', frame=f_)
for o_ in (SUNQ, SUNX):
    for fc in o_.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
T_SUNQ = DS.sun_target(SUNQ); T_SUNX = DS.sun_target(SUNX)
WOOD = flat('wood', lin((150, 104, 66)), 0.8); DWOOD = flat('dwood', lin((104, 70, 46)), 0.8)
# ======================= SET P: family parlour (x=0), window with blinds on the right; key = warm spot through the blinds (rule 429) =======================
PX = 0
room(PX, 7.0, 7.0, 3.2, surf('wp_parlour', 'wp_parlour', (2, 2)), surf('wood_sth', 'wood_sth', (1.4, 1.4)), win=('R', 0.4, 2.0, 0.9, 2.5))
KEY_P = spot_at('P_key', (PX + 4.6, 0.4, 2.6), (PX + 0.3, 0.6, 0.4), 2600, angle=60)
plight('P_fill', (PX - 1.0, -2.6, 2.6), 160, (0.92, 0.9, 1.0), 3.5, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
table('P_table', (PX, 1.2), 2.2, 1.1)
box('P_sofa', (PX - 2.2, 2.7, 0.42), (2.2, 0.8, 0.84), flat('sofa', lin((70, 96, 80)), 0.85), bv=0.06)
box('P_sofaback', (PX - 2.2, 3.05, 0.95), (2.2, 0.22, 0.9), flat('sofa', lin((70, 96, 80)), 0.85), bv=0.06)
frame_pic('P_pic', (PX + 0.9, 3.38, 2.0), 0.8, 0.6, 'sky_sth')
box('P_door', (PX - 3.38, -0.6, 1.1), (0.08, 1.0, 2.2), DWOOD, bv=0.01)
# r29 (verifier row 14: an unlit white cylinder, no pool; clip: the S02 noodle arm went through it): a real table lamp at the RIGHT end of the table,
# away from the aunt's arms: brass base + stem, flared warm shade glowing from inside, a small warm point light under it pools on the table top
cyl('P_lampbase', (PX + 0.85, 1.5, 0.79), 0.09, 0.03, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=20)
cyl('P_lampstem', (PX + 0.85, 1.5, 0.96), 0.015, 0.32, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=10)
cyl('P_lamp', (PX + 0.85, 1.5, 1.2), 0.2, 0.22, flat('lampshade', lin((246, 196, 120)), 0.6, emit=3.0), v=24, r2=0.11)
plight('P_lamppool', (PX + 0.85, 1.5, 1.06), 60, (1.0, 0.78, 0.5), 0.05, 'POINT', shadow=False)   # no shadow: the key spot stays the one shadow system (367c)
# the will on the table (flat sheet), the dynamite stick (hook macro): red cylinder, label card, white fuse
WILL_P = plane('P_will', (PX + 0.15, 1.05, 0.795), 0.30, 0.41, card_mat('will0', 'will0', emit=0.3), horiz=True); WILL_P['noink'] = 1; WILL_P.rotation_euler = (0, 0, math.radians(-8))
vis(WILL_P, [(0, 555)])   # r25 (verifier row 22): the will leaves the table when the nephew grabs it (S06 WT6 takes over) and stays in the bin
RULES_P = plane('P_rules', (PX + 0.15, 1.05, 0.795), 0.30, 0.41, card_mat('rules0', 'rules0', emit=0.3), horiz=True); RULES_P['noink'] = 1; RULES_P.rotation_euler = (0, 0, math.radians(-8))
vis(RULES_P, [(1288, 1400)])   # r25: S13 stamp lands on the blue printed STATUTES, a different document from the cream will
DYN = cyl('P_dyn', (PX - 0.35, 0.95, 0.83), 0.035, 0.26, flat('dynred', lin((196, 44, 40)), 0.6), v=16, rot=(0, math.radians(90), math.radians(20)))
DYNL = card('P_dynlabel', (PX - 0.35, 0.902, 0.836), 0.16, 0.05, 'dyn_label', rotz=math.radians(20), emit=0.4)
FUSE = cyl('P_fuse', (PX - 0.49, 1.0, 0.86), 0.006, 0.1, flat('fuse', lin((240, 236, 226)), 0.8), v=8, rot=(math.radians(60), 0, math.radians(20)))
for o_ in (DYN, DYNL, FUSE): vis(o_, [(0, 700)])   # r29 (verifier row 22: the stick was still on the parlour table in S13 after it became the dove in S12)
LIGHT_OF.update({s_: DS.lamp_target(KEY_P, 'SHT_P') for s_ in ()})
T_P = DS.lamp_target(KEY_P, 'SHT_P')
# ======================= SET O: inventor's lab (x=100): bench, flasks, window left; key spot through the window =======================
OX = 100
room(OX, 6.5, 6.0, 3.2, surf('lab_wall', 'lab_wall', (2, 2)), surf('wood_dark', 'wood_dark', (2, 2)), win=('L', 0.6, 1.8, 0.9, 2.6))
KEY_O = spot_at('O_key', (OX - 4.4, 0.6, 2.7), (OX + 0.2, 0.5, 0.3), 2300, angle=60)
plight('O_fill', (OX + 1.5, -2.4, 2.6), 120, (0.9, 0.92, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
table('O_bench', (OX + 0.6, 1.9), 2.6, 0.8, 0.9)
GL = flat('glass', lin((170, 210, 200)), 0.2, emit=0.2)
for i, (x, hh, col) in enumerate([(-0.4, 0.26, (120, 200, 120)), (0.0, 0.34, (230, 120, 80)), (0.5, 0.22, (120, 150, 230)), (1.0, 0.3, (230, 200, 90))]):
    cyl(f'O_flask{i}', (OX + 0.6 + x, 1.85, 0.93 + hh / 2), 0.07, hh, GL, v=16); cyl(f'O_liq{i}', (OX + 0.6 + x, 1.85, 0.93 + hh * 0.3), 0.065, hh * 0.55, flat(f'liq{i}', lin(col), 0.3, emit=0.6), v=16)
box('O_crate', (OX + 0.1, 2.2, 0.3), (0.9, 0.6, 0.6), WOOD, bv=0.02); card('O_cratelabel', (OX + 0.1, 1.895, 0.32), 0.5, 0.27, 'egg_crate', emit=0.35, ink=True)   # r23 (verifier row 20: 'NAMITE' cut by the left edge): was OX-1.6
frame_pic('O_emptyframe', (OX + 1.8, 2.88, 1.9), 0.5, 0.6, 'wp_talks', frame_col=(150, 110, 60))   # "no wife, no kids": one empty picture frame
FOLDER = box('O_folder', (OX + 0.4, 1.55, 0.95), (0.34, 0.26, 0.04), flat('folder', lin((150, 40, 48)), 0.7), bv=0.005)
T_O = DS.lamp_target(KEY_O, 'SHT_O')
# ======================= SET Q: city street with the BANK (x=200), sunny (rule 410) =======================
QX = 200
box('Q_road', (QX, -1, -0.05), (80, 9, 0.1), surf('cobbles_sth', 'cobbles_sth', (3, 3)), bv=0)['noink'] = 1
box('Q_walk', (QX, 4.6, 0.06), (80, 3.6, 0.12), flat('pave', lin((200, 188, 168)), 0.85), bv=0.01)['noink'] = 1
box('Q_curb', (QX, 2.78, 0.07), (80, 0.16, 0.14), flat('curb', lin((150, 146, 140)), 0.8), bv=0.01)
def building(n, x, y, w_, h_, img, depth=6.0, emit=0.22, roof=(150, 90, 70)):
    yb = y + depth / 2
    box(n + '_blk', (x, yb, h_ / 2), (w_, depth, h_), flat(n + '_wall', lin((200, 170, 140)), 0.9), bv=0.02)
    o = card(n + '_fac', (x, y - 0.012, h_ / 2), w_, h_, img, emit=emit)
    box(n + '_corn', (x, y - 0.12, h_ + 0.12), (w_ + 0.2, 0.36, 0.24), flat('cornice', lin((226, 210, 180)), 0.8), bv=0.02)
    box(n + '_roof', (x, yb, h_ + 0.32), (w_, depth, 0.2), flat('roof' + str(roof[0]), lin(roof), 0.9), bv=0.02); return o
for i, x in enumerate([-12, -6, 6, 12, -18, 18]): building(f'Q_b{i}', QX + x, 6.4, 6.0, 10.0, f'facP{i % 3}')
building('Q_bank', QX, 6.4, 6.0, 10.0, 'facP2')
for k in range(4): cyl(f'Q_col{k}', (QX - 2.1 + k * 1.4, 6.0, 1.6), 0.18, 3.2, flat('stonecol', lin((230, 222, 204)), 0.7), v=16)
box('Q_pediment', (QX, 6.0, 3.4), (5.6, 0.6, 0.4), flat('stonecol', lin((230, 222, 204)), 0.7), bv=0.02)
card('Q_banksign', (QX, 5.66, 3.95), 2.0, 0.5, 'sign_bank', emit=0.5, ink=True)
box('Q_bankdoor', (QX, 6.38, 1.2), (1.4, 0.1, 2.4), flat('bankdoor', lin((70, 48, 34)), 0.7), bv=0.01)
for i, x in enumerate([-8, -3, 3, 8, 14, -14]):
    cyl(f'Q_lamp{i}', (QX + x, 3.3, 1.7), 0.06, 3.4, flat('iron', lin((52, 62, 58)), 0.6), v=10)
    box(f'Q_lampc{i}', (QX + x, 3.3, 3.5), (0.3, 0.3, 0.4), flat('lampglassD', lin((240, 226, 190)), 0.4), bv=0.02)
for i, x in enumerate([-10, -4, 4, 10]): building(f'Q_n{i}', QX + x, -13.0, 6.0, 10.0, f'facP{(i + 1) % 3}', depth=6.0).rotation_euler = (0, 0, math.pi)
sky_q = card('Q_sky', (QX, 40, 21), 140, 28, 'sky_paris', emit=1.0)   # r6 (row 4): shorter card so the zenith-horizon gradient falls inside the strip above the roofs; sky_q.visible_shadow = False; sky_q['fly'] = 1
# r12 (row 4): the visible strip of the painted sky card was one flat blue; paint it in screen space instead (window Y): warm haze at the roofline -> deep zenith blue at the frame top
_sm = bpy.data.materials.new('Q_sky_grad'); _sm.use_nodes = True; _sn = _sm.node_tree.nodes; _sl = _sm.node_tree.links; _sn.clear()
_tc2 = _sn.new('ShaderNodeTexCoord'); _sx2 = _sn.new('ShaderNodeSeparateXYZ'); _rp = _sn.new('ShaderNodeValToRGB'); _em2 = _sn.new('ShaderNodeEmission'); _out2 = _sn.new('ShaderNodeOutputMaterial')
_sl.new(_tc2.outputs['Window'], _sx2.inputs[0]); _sl.new(_sx2.outputs['Y'], _rp.inputs['Fac']); _sl.new(_rp.outputs['Color'], _em2.inputs['Color']); _sl.new(_em2.outputs[0], _out2.inputs['Surface'])
_re = _rp.color_ramp.elements; _re[0].position = 0.72; _re[0].color = (*lin((240, 212, 176)), 1); _re[1].position = 1.0; _re[1].color = (*lin((56, 98, 198)), 1)
_rm = _re.new(0.84); _rm.color = (*lin((150, 182, 228)), 1); _em2.inputs['Strength'].default_value = 1.0
sky_q.data.materials.clear(); sky_q.data.materials.append(_sm)
# ======================= SET T: talks room (x=300): long table, hanging lamp (the visible key), calendar wall =======================
TX = 300
room(TX, 8.0, 7.0, 3.4, surf('wp_talks', 'wp_talks', (4, 4)), surf('wood_dark', 'wood_dark', (2, 2)), win=None)
table('T_table', (TX, 0.9), 3.6, 1.2)
cyl('T_lampcord', (TX, 0.9, 2.95), 0.01, 0.9, flat('cord', lin((30, 26, 24)), 0.8), v=6)
cyl('T_lampshade', (TX, 0.9, 2.45), 0.32, 0.22, flat('tshade', lin((60, 110, 80)), 0.5), v=24, r2=0.12)
sph('T_bulb', (TX, 0.9, 2.33), 0.07, flat('bulb', lin((255, 230, 170)), 0.3, emit=12.0)).visible_shadow = False   # r18 (row 14): the key point light sat INSIDE the bulb sphere, which blocked it: no light pool under the lamp
KEY_T = plight('T_key', (TX, 0.9, 2.28), 420, (1.0, 0.84, 0.62), 0.05)
plight('T_fill', (TX, -2.8, 2.4), 140, (0.85, 0.9, 1.0), 4.0, 'AREA', shadow=False).rotation_euler = (math.radians(75), 0, 0)
CAL = []
for k, y in enumerate((1897, 1898, 1899, 1900)):
    c_ = card(f'T_cal{y}', (TX + 0.5, 3.38, 2.5), 0.6, 0.75, f'cal{y}', emit=0.35, ink=True); CAL.append(c_)
MBAG = plane('T_moneybag', (TX, 0.9, 1.0), 0.42, 0.42, card_mat('moneybag', 'moneybag', emit=0.3), face='-Y'); MBAG['noink'] = 1
for k, x in enumerate((-1.2, -0.4, 0.4, 1.2)): box(f'T_papers{k}', (TX + x, 0.75, 0.80), (0.3, 0.22, 0.02 + 0.02 * k), flat('papers', lin((240, 232, 214)), 0.8), bv=0.002)
T_T = DS.lamp_target(KEY_T, 'SHT_T')
# ======================= SET H: prize hall (x=400): stage, five pedestals with medals + plaques, banner, chandeliers (key = big chandelier) =======================
HX = 400
room(HX, 12.0, 10.0, 6.0, surf('wp_hall', 'wp_hall', (4, 3)), surf('wood_sth', 'wood_sth', (2, 2)), win=None, ceil_col=(230, 214, 180))
STAGEM = flat('stage', lin((130, 40, 50)), 0.08); STAGEM.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.5   # r4 REFLECTIVE HERO SURFACE (404/420, matrix row 15): lacquered red stage, roughness 0.08
box('H_stage', (HX, 2.6, 0.3), (9.0, 3.6, 0.6), STAGEM, bv=0.03)
BANNER = card('H_banner', (HX, 4.86, 3.9), 3.3, 0.83,   # r20 (row 20): was 3.9 x 0.98, cut at the S11 edges
 'banner1901', emit=0.45, ink=True)
CH = sph('H_chand', (HX, 0.5, 4.9), 0.45, flat('chand', lin((255, 226, 150)), 0.2, emit=9.0))
KEY_H = plight('H_key', (HX, 0.3, 4.6), 2200, (1.0, 0.86, 0.66), 0.25)
plight('H_fill', (HX, -4.2, 3.4), 400, (0.88, 0.9, 1.0), 6.0, 'AREA', shadow=False).rotation_euler = (math.radians(75), 0, 0)
PED = []; MED = []
for k in range(5):
    x = HX - 3.2 + k * 1.6
    box(f'H_ped{k}', (x, 1.8, 0.6 + 0.55), (0.6, 0.6, 1.1), flat('ped', lin((236, 226, 206)), 0.6), bv=0.02)
    pl = card(f'H_plq{k}', (x, 1.47, 1.22), 0.78, 0.23, f'plq{k}', emit=0.45, ink=True)   # r15 (row 20): caps >= 24 px at 1080
    m = plane(f'H_medal{k}', (x, 1.8, 1.95), 0.42, 0.42, card_mat(f'medal{k}', f'medal{k}', emit=0.5), face='-Y'); m['noink'] = 1; MED.append(m); PED.append(x)
T_H = DS.lamp_target(KEY_H, 'SHT_H')
# ======================= SET M: map table (x=500): the big physical map, pins (scale-breaking physical chart, rule 424) =======================
MX = 500
box('M_table', (MX, 0, 0.35), (5.0, 5.0, 0.7), DWOOD, bv=0.04)
MAP = plane('M_map', (MX, 0, 0.705), 4.6, 4.6, card_mat('map_eu', 'map_eu', emit=0.35), horiz=True); MAP['noink'] = 1
for nm_, (u, v) in (('S', (1380, 820)), ('P', (640, 1560))):
    px_ = MX - 2.3 + 4.6 * u / 2048; py_ = 2.3 - 4.6 * v / 2048
    cyl(f'M_pin{nm_}', (px_, py_, 0.82), 0.012, 0.24, flat('pinsteel', lin((180, 180, 190)), 0.3), v=8); sph(f'M_pinh{nm_}', (px_, py_, 0.95), 0.05, flat('pinred', lin((190, 40, 48)), 0.4))
plight('M_key', (MX + 1.5, -1.5, 4.0), 900, (1.0, 0.9, 0.75), 0.4)
w_m = card('M_wall', (MX, 6, 2), 20, 10, 'wp_club', emit=0.15)
# ======================= SET C: Paris club 1895 (x=600): panelled room, window with blinds (key), writing table, sign =======================
CX = 600
room(CX, 7.0, 6.5, 3.4, surf('wp_club', 'wp_club', (4, 4)), surf('wood_dark', 'wood_dark', (2, 2)), win=('R', 0.2, 1.8, 0.9, 2.6))
KEY_C = spot_at('C_key', (CX + 4.6, 0.2, 2.7), (CX + 0.2, 0.6, 0.3), 2400, angle=60)
plight('C_fill', (CX - 1.0, -2.4, 2.6), 150, (0.92, 0.9, 1.0), 3.5, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
card('C_sign', (CX - 0.1, 3.13, 2.55), 1.9, 0.36, 'sign_club', emit=0.45, ink=True)
table('C_desk', (CX, 1.0), 1.6, 0.9)
WILL_C = plane('C_will', (CX - 0.05, 0.95, 0.795), 0.30, 0.41, card_mat('will0b', 'will0', emit=0.3), horiz=True); WILL_C['noink'] = 1
cyl('C_ink', (CX + 0.45, 1.2, 0.83), 0.04, 0.07, flat('inkwell', lin((30, 30, 50)), 0.3), v=12)
for k, (x, y) in enumerate(((-2.3, 2.6), (2.2, 2.7))): box(f'C_arm{k}', (CX + x, y, 0.45), (0.9, 0.8, 0.9), flat('leather', lin((110, 50, 40)), 0.6), bv=0.08)
box('C_bar', (CX - 2.6, 1.2, 0.55), (0.6, 2.2, 1.1), DWOOD, bv=0.02)
T_C = DS.lamp_target(KEY_C, 'SHT_C')
# ======================= SET X: Stockholm winter square (x=700): snow, colourful facades, PRIZE DAY hall, the poster on an easel (payoff) =======================
XX = 700
box('X_snow', (XX, 0, -0.05), (90, 60, 0.1), surf('snow', 'snow', (4, 4)), bv=0)['noink'] = 1
for i, x in enumerate([-15, -9, 9, 15, -21, 21]): building(f'X_b{i}', XX + x, 6.4, 6.0, 11.0, f'facS{i % 5}', roof=(60, 70, 80))
building('X_hall', XX, 6.4, 6.0, 12.0, 'facS2', roof=(60, 70, 80))
for k in range(4): cyl(f'X_col{k}', (XX - 2.1 + k * 1.4, 6.0, 1.7), 0.2, 3.4, flat('stonecolX', lin((236, 230, 220)), 0.7), v=16)
card('X_hallsign', (XX - 0.8, 5.66, 4.1), 1.5, 0.28, 'sign_hall', emit=0.5, ink=True)
for i, x in enumerate([-12, -5, 5, 12]):
    cyl(f'X_lamp{i}', (XX + x, 3.4, 1.7), 0.06, 3.4, flat('iron', lin((52, 62, 58)), 0.6), v=10)
    box(f'X_lampc{i}', (XX + x, 3.4, 3.5), (0.3, 0.3, 0.4), flat('lampglassX', lin((255, 220, 150)), 0.4, emit=2.0), bv=0.02)
# snow on the roofs and kerbs (creative environment detail, rule 379): soft drifts
for i, x in enumerate([-15, -9, 0, 9, 15]): box(f'X_roofsnow{i}', (XX + x, 7.4, 11.5 if x else 12.5), (6.2, 6.2, 0.2), flat('snowcap', lin((240, 244, 250)), 0.9), bv=0.08)
for i in range(9): sph(f'X_drift{i}', (XX - 8 + i * 2.0, 3.0 + R.uniform(-0.2, 0.2), 0.0), 0.5 + R.uniform(0, 0.3), flat('snowdrift', lin((238, 242, 250)), 0.9), sc_=(1.6, 0.8, 0.45))
# the poster: easel in front of the hall, poster quad added by posterquad step (rule: whole poster incl. border and bottom text)
EASEL = flat('easel', lin((120, 80, 46)), 0.7)
for sx in (-1, 1): box(f'X_easel_leg{sx}', (XX + 2.9 + sx * 0.32, 2.2, 0.85), (0.05, 0.05, 1.7), EASEL, bv=0.005).rotation_euler = (math.radians(-8), math.radians(sx * 9), 0)
box('X_easel_ledge', (XX + 2.9, 2.12, 0.62), (0.8, 0.1, 0.04), EASEL, bv=0.005)
POSTER_IMG = '/root/cc/tex/poster_stockholm.png' if os.path.exists('/root/cc/tex/poster_stockholm.png') else None
pw, ph = 0.70, 1.05   # 1024x1536 poster at 2:3
PST = plane('X_poster', (XX + 2.9, 2.06, 0.64 + ph / 2 + 0.02), pw, ph, card_mat('poster', POSTER_IMG or 'sky_sth', emit=0.45), coll=L.C_NOI, face='-Y'); PST['noink'] = 1
PST.rotation_euler = (math.radians(-8), 0, 0)
box('X_poster_back', (XX + 2.9, 2.085, 0.64 + ph / 2 + 0.02), (pw + 0.04, 0.02, ph + 0.04), flat('posterback', lin((60, 50, 44)), 0.8), bv=0).rotation_euler = (math.radians(-8), 0, 0)
sky_x = card('X_sky', (XX, 50, 16), 160, 60, 'sky_sth', emit=1.0); sky_x.visible_shadow = False; sky_x['fly'] = 1
# =====================================================================================================================================
SPEED = {'st': 0.096 / 10, 'nm': 0.140 / 8, 'br': 0.186 / 6, 'jog': 0.06, 'sprint': 0.10}   # runs: bcn jog 0.06 m/f
def walk_move(ch, f, name, side, face_, dirv=None):
    WALKS.append((ch, f, name, side, face_)); combo(ch, f, name, side=side, face=face_)
    st = L.MO.COMBOS[name].get('walk_style', name); ev = [e for e in L.MO.COMBOS[name]['events'] if e['ch'] == 'legs']; a, b = f + ev[0]['at'], f + ev[-1]['at']
    r = ch['root']; p0 = tuple(r.location); d = SPEED.get(st, 0.03) * (b - a) * L.HR   # rule 412 tall legs: stride travel x HR (London note) or the feet skate
    p1 = (p0[0] + dirv[0] * d, p0[1] + dirv[1] * d, p0[2]) if dirv else (p0[0] + side * d, p0[1], p0[2])
    kloc(r, a, p0); kloc(r, b, p1)
    for fc in r.animation_data.action.fcurves:
        if fc.data_path == 'location':
            for kp in fc.keyframe_points:
                if kp.co[0] in (a, b): kp.interpolation = 'LINEAR'
    r.location = p1; return f + max(e['at'] for e in L.MO.COMBOS[name]['events'])
def walk_far(ch, f0, f1, name, side, face_, dirv=None):
    f = f0
    while f < f1 - 4:   # bcn F12 / rule 373: loop while f < shot end (no root slide after the last cycle)
        f = walk_move(ch, f, name, side, face_, dirv) + 1
    return f
SHOT_LIGHT = {}
def light(shot, tgt): SHOT_LIGHT[shot] = tgt
# ---- S01 (0-88) hook, parlour: macro on the dynamite stick, fuse spark at f2 (transient with word 1), whip up to the will ----
s = 'S01'; r = S(s)
fxcard('S01_spark', 'fx_fuse', (PX - 0.451, 0.894, 0.925), 2, 20, 0.08, C(s), grow=1.25)   # FX1 fuse spark, inked (402/422), 20 f; r25 (verifier row 17: star sat apart from the fuse): centred on the fuse's upper tip
fxcard('S01_spark2', 'fx_fuse', (PX - 0.451, 0.894, 0.925), 30, 20, 0.08, C(s), grow=1.2)   # r25b (clipcheck: grown star cut into the stick): 3 cm out along the fuse, smaller   # FX2 second fizz, 20 f
law1 = char_on('S01_lawyer', 'lawyer', s, (PX + 1.6, 2.1, 0), r, 'neutral', arms=('arm', 'arm_will'))
faces(law1, [(0, 'neutral'), (40, 'skeptical'), (70, 'stern')])
path(s, [(0, (PX + 0.02, 0.22, 1.05), (PX - 0.41, 0.97, 0.86), 40), (24, (PX + 0.03, 0.12, 1.16), (PX - 0.34, 1.0, 0.87)),   # r23 (verifier row 20/text: label ran off the right edge): macro 1.6x further out (40, (PX - 0.2, -1.6, 1.7), (PX + 0.4, 1.4, 1.25), 28),
         (88, (PX + 0.1, -2.2, 1.75), (PX + 0.5, 1.6, 1.35))])   # hook flip: macro -> whip up and out (~60 px/f at f26-40)
light(s, T_P)
# ---- S02 (82-170): the lawyer reads; the family on the sofa turns; total strangers peek in at the door ----
s = 'S02'; r = S(s)
law2 = char_on('S02_lawyer', 'lawyer', s, (PX + 0.6, 1.95, 0), r, 'neutral', arms=('arm', 'arm_will'))
au2 = char_on('S02_aunt', 'aunt', s, (PX - 1.95, 1.4, 0), r, 'smug'); ne2 = char_on('S02_nephew', 'nephew', s, (PX - 3.0, 2.0, 0), r, 'smug_grin')   # r23 (verifier clip: the aunt sat inside his outline)
st1 = char_on('S02_strA', 'guestM', s, (PX - 3.0, -0.9, 0), r, 'surprise'); st2 = char_on('S02_strB', 'guestW', s, (PX - 3.05, -0.3, 0), r, 'open_smile')
faces(law2, [(82, 'neutral'), (110, 'stern'), (140, 'sigh')]); faces(au2, [(82, 'smug'), (128, 'shock')]); faces(ne2, [(82, 'smug_grin'), (132, 'stunned')])
faces(st1, [(82, 'surprise'), (140, 'happy')]); faces(st2, [(82, 'open_smile'), (146, 'grin')])
COMBOS += [(ne2, 126, 'double_take', 1, 'stunned'), (st1, 136, 'wave_hello', 1, 'happy')]
look(au2, 82, 'smug', 1); look(st2, 82, 'open_smile', 1)
import gags as G
G.noodle(au2, 92, 152, peak=2.3, deg=58)   # r6 (rule 430/438): the aunt hears the will - rubber arms thrown up, flailing 2 s, snap back (gag 2 of 2 with the S09 rage face)
path(s, [(82, (PX + 1.4, -2.6, 1.8), (PX - 0.6, 1.5, 1.2)), (170, (PX + 0.9, -2.9, 1.9), (PX - 1.2, 1.4, 1.15))])
light(s, T_P)
# ---- S03 (164-318) lab flashback: the old inventor alone (one empty frame), hands the red folder to his young helper ----
s = 'S03'; r = S(s)
inv3 = char_on('S03_inventor', 'inventor', s, (OX - 0.05, 1.0, 0), r, 'content')
hel3 = char_on('S03_helper', 'helper', s, (OX + 0.95, 0.6, 0), r, 'surprise')
faces(inv3, [(164, 'content'), (200, 'sigh'), (240, 'smile'), (280, 'proud')]); faces(hel3, [(164, 'surprise'), (250, 'stunned'), (282, 'determined')])
COMBOS += [(inv3, 236, 'lean_reach', 1, 'smile'), (hel3, 262, 'eureka_point_up', -1, 'determined'), (inv3, 190, 'glance_shift', -1, 'sigh')]
turn(inv3, 170, 'content', 0, 2); turn(hel3, 210, 'surprise', 0, -2)
kloc(FOLDER, 236, (OX + 0.4, 1.55, 0.95)); kloc(FOLDER, 252, (OX + 0.95, 0.9, 1.05)); kloc(FOLDER, 318, (OX + 0.95, 0.9, 1.05))
path(s, [(164, (OX + 0.4, -2.75, 1.65), (OX + 0.6, 1.2, 1.2)), (240, (OX + 1.0, -2.6, 1.55), (OX + 0.6, 1.0, 1.2)), (318, (OX + 1.0, -2.2, 1.5), (OX + 0.5, 0.9, 1.25))])
light(s, T_O)
# ---- S04 (312-460) the family laughs: the aunt's quoted line (lipsync), nephew and niece laugh ----
s = 'S04'; r = S(s)
au4 = char_on('S04_aunt', 'aunt', s, (PX + 0.4, 0.1, 0), r, 'laugh'); ne4 = char_on('S04_nephew', 'nephew', s, (PX - 1.3, 1.2, 0), r, 'laugh')
ni4 = char_on('S04_niece', 'niece', s, (PX - 0.6, 1.6, 0), r, 'cry_laugh')
faces(au4, [(312, 'smug'), (330, 'laugh'), (366, 'smug_grin')]); faces(ne4, [(312, 'laugh'), (380, 'cry_laugh'), (430, 'laugh')]); faces(ni4, [(312, 'cry_laugh'), (400, 'laugh')])
q0, q1 = wf(41), int(round((WORDS[48][2] + 0.1) * 30))
lipsync(au4, WT, q0, q1)
COMBOS += [(ne4, 330, 'laugh_lean_back', 1, 'laugh'), (ni4, 352, 'laugh_bob', -1, 'cry_laugh'), (au4, 340, 'akimbo_scold', -1, 'smug'), (ne4, 410, 'laugh_bob', 1, 'cry_laugh')]
look(au4, 312, 'smug', -1); look(ni4, 312, 'cry_laugh', -2)
path(s, [(312, (PX + 0.7, -3.1, 1.75), (PX + 0.15, 0.8, 1.25)), (460, (PX + 0.55, -2.7, 1.6), (PX + 0.15, 0.6, 1.25))])   # r8: aunt out of the right-edge platform chrome (lookcheck print line)   # r3: steady framing, slow push (the r2 pan carried the aunt out of frame)
light(s, T_P)
# ---- S05 (454-560) street, sunny: the helper squares up ("one job: make that dream come true"): low push-in, sleeves up ----
s = 'S05'; r = S(s)
hel5 = char_on('S05_helper', 'helper', s, (QX - 0.25, 1.2, 0.02), r, 'determined', arms=('arm', 'arm_will'))
faces(hel5, [(454, 'determined'), (500, 'proud'), (536, 'determined')]); COMBOS += [(hel5, 478, 'victory_up', -1, 'determined'), (hel5, 520, 'tilt_talk', 1, 'proud')]
turn(hel5, 460, 'determined', 0, 1)
path(s, [(454, (QX - 1.6, -3.6, 0.7), (QX + 0.3, 1.2, 1.45)), (510, (QX - 0.4, -2.6, 0.8), (QX + 0.3, 1.2, 1.45)), (560, (QX + 0.2, -2.1, 0.9), (QX + 0.3, 1.2, 1.4))])
light(s, T_SUNQ)
# ---- S06 (556-646) parlour: tug of war over the will; the nephew flings it toward the bin ("thrown out") ----
s = 'S06'; r = S(s)
au6 = char_on('S06_aunt', 'aunt', s, (PX - 0.45, 0.6, 0), r, 'angry'); ne6 = char_on('S06_nephew', 'nephew', s, (PX + 0.4, 0.7, 0), r, 'angry_squint')
law6 = char_on('S06_lawyer', 'lawyer', s, (PX + 1.1, 1.6, 0), r, 'stern')
faces(au6, [(556, 'angry'), (600, 'shout')]); faces(ne6, [(556, 'angry_squint'), (604, 'manic_grin')]); faces(law6, [(556, 'stern'), (610, 'shock')])
COMBOS += [(au6, 566, 'lean_reach', 1, 'angry'), (ne6, 572, 'lean_reach', -1, 'angry_squint'), (ne6, 602, 'toss', 1, 'manic_grin'), (law6, 612, 'startle_recoil', -1, 'shock')]
BIN = cyl('S06_bin', (PX + 2.4, 0.2, 0.28), 0.2, 0.56, flat('bin', lin((120, 120, 130)), 0.6), v=16, coll=C(s))
WT6 = plane('S06_will', (PX - 0.15, 0.6, 1.2), 0.30, 0.41, card_mat('will0c', 'will0', emit=0.3), coll=C(s), face='-Y'); WT6['noink'] = 1
for f_, p_ in ((556, (PX - 0.05, 0.76, 0.83)), (566, (PX - 0.15, 0.76, 0.84)), (576, (PX + 0.02, 0.76, 0.84)), (586, (PX - 0.1, 0.76, 0.85)), (602, (PX + 0.1, 0.76, 0.89)),   # r29b (verifier grip S06 600: top edge sat ~6 cm under the joined mittens): +9 cm, and behind the arm cards (y 0.76) so the mittens draw OVER the top edge   # r29 (verifier grip/row 22: the will floated at head height behind them): held at their joined hands
               (610, (PX + 1.0, 0.45, 1.7)), (618, (PX + 1.9, 0.3, 1.2)), (624, (PX + 2.4, 0.2, 0.62))):
    kloc(WT6, f_, p_)
vis(WT6, [(556, 624)])   # it lands in the bin (falling object: source + landing, rule 382)
path(s, [(556, (PX + 0.4, -3.0, 1.6), (PX + 0.2, 0.6, 1.2)), (600, (PX + 0.6, -2.9, 1.7), (PX + 0.2, 0.6, 1.2)), (646, (PX + 1.9, -2.6, 1.5), (PX + 1.8, 0.4, 0.9))])   # follows the throw (object-follow)
light(s, T_P)
# ---- S07 (640-776) street, sunny (rule 410): the helper sprints with the bond case into the bank; the nephew jogs after him, too late ----
s = 'S07'; r = S(s)
hel7 = char_on('S07_helper', 'helper', s, (QX - 10.5, 2.0, 0.02), r, 'determined', arms=('arm', 'arm_bondcase'))
ne7 = char_on('S07_nephew', 'nephew', s, (QX - 15.0, 1.6, 0.02), r, 'angry')
f7 = walk_far(hel7, 646, 736, 'sprint', 1, 'determined')
walk_far(ne7, 680, 776, 'jog', 1, 'angry')
faces(hel7, [(736, 'smug'), (750, 'proud')]); look(hel7, 740, 'smug', -2)
path(s, [(640, (QX - 11.5, -2.2, 1.0), (QX - 10.0, 2.0, 2.3)), (700, (QX - 5.5, -2.2, 1.0), (QX - 4.3, 2.0, 3.6)), (740, (QX - 2.3, -2.6, 1.15), (QX - 0.3, 2.3, 3.4)), (776, (QX - 1.2, -4.4, 1.5), (QX, 3.2, 3.0))])   # r4b (matrix row 4): low angle up, sky gradient above the facades; helper bigger   # object-follow on the run, crane up to the bank   # r22 (row 25): 740 key pans with the helper so his face stays out of the right-hand app buttons   # r20 (row 20): 700 key moved +0.3 m (0.8 lost the helper at the corner)
light(s, T_SUNQ)
# ---- S08 (770-904) talks room: lawyer, aunt, state man, helper around the table; the calendar flips 1897-1900 ----
s = 'S08'; r = S(s)
law8 = char_on('S08_lawyer', 'lawyer', s, (TX - 0.55, 1.85, 0), r, 'stern'); au8 = char_on('S08_aunt', 'aunt', s, (TX - 0.15, 1.8, 0), r, 'annoyed')
sm8 = char_on('S08_state', 'stateman', s, (TX + 0.8, 1.75, 0), r, 'stern'); hel8 = char_on('S08_helper', 'helper', s, (TX + 1.4, -0.2, 0), r, 'determined')
drift_faces(law8, 770, 904, ['stern', 'annoyed', 'skeptical', 'sigh'], 81); drift_faces(au8, 770, 904, ['annoyed', 'angry', 'frown', 'sigh'], 82)
drift_faces(sm8, 770, 904, ['stern', 'skeptical', 'sigh', 'annoyed'], 83); faces(hel8, [(770, 'determined'), (840, 'sigh'), (880, 'determined')])
COMBOS += [(law8, 790, 'tilt_talk', 1, 'stern'), (au8, 812, 'cross_arms_huff', -1, 'annoyed'), (sm8, 836, 'dip_talk', -1, 'stern'), (hel8, 856, 'think_chin', -1, 'determined')]
for k, c_ in enumerate(CAL): vis(c_, [(770 + k * 33, 770 + (k + 1) * 33 - 1)] if k < 3 else [(770 + k * 33, 904)])   # one year per page (rule 327)
path(s, [(770, (TX + 2.6, -2.8, 2.4), (TX, 1.4, 1.1)), (840, (TX + 2.2, -2.4, 2.3), (TX + 0.4, 1.4, 1.15)), (904, (TX + 1.6, -2.0, 2.2), (TX + 0.4, 1.5, 1.2))])
light(s, T_T)
# ---- S09 (900-982) the same fight: the aunt slams the table, the money bag jumps ----
s = 'S09'; r = S(s)
au9 = char_on('S09_aunt', 'aunt', s, (TX - 0.3, 1.75, 0), r, 'shout'); sm9 = char_on('S09_state', 'stateman', s, (TX + 0.55, 1.8, 0), r, 'annoyed')
faces(sm9, [(900, 'annoyed'), (930, 'sigh')])
COMBOS += [(au9, 908, 'swing_down', 1, 'shout'), (sm9, 940, 'glance_shift', -1, 'sigh')]
_sf = au9['F']['shout']; _rg = _sf.copy(); _rg.name = 'S09_aunt_d_rage'; _rg.animation_data_clear()   # r15: the copy shared the shout card's visibility action -> both showed, z-fight seam
for c__ in _sf.users_collection: c__.objects.link(_rg)
_rg.parent = _sf.parent; _rg.matrix_parent_inverse = _sf.matrix_parent_inverse.copy(); _rg.material_slots[0].link = 'OBJECT'; _rg.material_slots[0].material = card_mat('aunt_h_rage', 'aunt_h_rage', emit=1.0, base=0.12, tint=False)   # r15: flat full-face red (lit 0.25 emission read half-shaded)
au9['F']['rage'] = _rg; faces(au9, [(900, 'angry'), (914, 'shout'), (918, 'rage'), (980, 'angry_squint')])   # r29 (verifier row 18: half-red face = the shout card from a 2nd faces() schedule z-fighting the rage card): one schedule
fxcard('S09_steam', 'fx_steam', (TX + 0.05, 1.45, 1.74), 920, 18, 0.36, C(s), grow=1.3, rise=0.10)   # r23 (verifier row 17: puffs floated far above the face)   # r15: at the head, in the focus plane   # FX4 steam puffs over the rage face, inked, 18 f   # r4b H5/430 COMIC HUE SWAP: rage-red face 918-976 (58 f, 1.9 s), one per video
for f_, z in ((900, 1.0), (914, 1.0), (918, 1.22), (924, 1.0), (982, 1.0)): kloc(MBAG, f_, (TX + 0.2, 0.8, z))   # r25 (verifier grip: bag beside her open hand read as half-held): mid-table, 0.9 m in front of her hands, jumps on the slam   # r23 (verifier grip: the bag hid her arm and read as held without a hand): on the desk to her right, clear of her body   # r20 (grip/prop log): the bag sits on the table right under the aunt's slam, not out in front
vis(MBAG, [(900, 982)])
path(s, [(900, (TX + 0.5, -1.4, 1.45), (TX, 1.2, 1.2)), (982, (TX + 0.3, -1.0, 1.4), (TX, 1.2, 1.15))])
light(s, T_T)
# ---- S10 (978-1088) the helper reads the will out, line by line: the scroll unrolls to the floor, the others nod off ----
s = 'S10'; r = S(s)
hel10 = char_on('S10_helper', 'helper', s, (TX + 0.6, -0.1, 0), r, 'determined', arms=('arm', 'arm'))   # r29: plain mitten; the big scroll is the will (arm_will's small sheet doubled it)   # r20 (owner grip rule 441): he HOLDS the will; the scroll hangs from that hand
law10 = char_on('S10_lawyer', 'lawyer', s, (TX + 0.8, 1.75, 0), r, 'neutral'); au10 = char_on('S10_aunt', 'aunt', s, (TX - 0.6, 1.8, 0), r, 'annoyed')   # r3: out of the helper's occlusion cone and off the left edge (headover/headedge); r25 (row 10 mask checker: lawyer torso half behind the helper's head): +0.25 m right
faces(hel10, [(978, 'determined'), (1020, 'smug'), (1060, 'proud')]); faces(law10, [(978, 'neutral'), (1010, 'sigh'), (1040, 'blink'), (1046, 'neutral')])
faces(au10, [(978, 'annoyed'), (1030, 'frown'), (1060, 'sigh')])
SCR = plane('S10_scroll', (TX + 0.85, 0.06, 0.4), 0.30, 0.74, card_mat('scroll', 'scroll', emit=0.3), coll=C(s), face='-Y'); SCR['noink'] = 1   # r29 (verifier grip): sheet BEHIND the arm card, top edge centred under the mitten (mitten 0.71-0.77 m overlaps it)
ROLL = cyl('S10_roll', (TX + 0.85, 0.06, 0.4), 0.035, 0.33, flat('scrollroll', lin((236, 222, 184)), 0.7), v=20, coll=C(s), rot=(0, math.pi / 2, 0))   # r29: the unrolling roll at the sheet's lower edge, lands on the floor
for f_, sz in ((978, 0.12), (1000, 0.4), (1030, 0.75), (1060, 1.0)):
    kscale(SCR, f_, (1, 1, sz)); kloc(SCR, f_, (TX + 0.85, 0.06, 0.775 - 0.37 * sz)); kloc(ROLL, f_, (TX + 0.85, 0.06, max(0.035, 0.775 - 0.74 * sz)))
vis(ROLL, [SH['S10']])
COMBOS += [(law10, 1036, 'dip_talk', 1, 'sigh'), (au10, 1004, 'cross_arms_huff', 1, 'annoyed')]
path(s, [(978, (TX + 1.8, -2.4, 2.2), (TX + 0.6, 0.0, 1.2)), (1040, (TX + 1.6, -2.9, 2.1), (TX + 0.7, 0.0, 0.9)), (1088, (TX + 1.1, -3.1, 2.4), (TX + 0.2, 0.6, 1.1))])   # r3: higher (over-the-shoulder down angle) so the back row's faces clear the helper's head (headover)   # tilt down along the scroll
light(s, T_T)
# ---- S11 (1082-1208) prize hall: track along the five medals (world text plaques) ----
s = 'S11'; r = S(s)
path(s, [(1082, (PED[0] - 0.6, -0.4, 2.1), (PED[0], 1.8, 1.7)), (1145, (PED[2], -0.6, 2.05), (PED[2], 1.8, 1.65)), (1208, (PED[4] + 0.3, -0.5, 2.0), (PED[4], 1.8, 1.7))])
for k, m in enumerate(MED):   # each medal pops up as its word lands
    f0 = 1090 + k * 22
    kscale(m, 1082, (0.01, 0.01, 0.01)); kscale(m, f0, (0.01, 0.01, 0.01)); kscale(m, f0 + 4, (1.15, 1.15, 1.15)); kscale(m, f0 + 8, (1, 1, 1))
light(s, T_H)
# ---- S12 (1204-1294) gag: on the PEACE pedestal a dynamite stick fizzes, POP, and it's a dove (flat 2D FX, rule 422) ----
s = 'S12'; r = S(s)
DYN2 = cyl('S12_dyn', (PED[4], 1.75, 1.88), 0.05, 0.36, flat('dynred', lin((196, 44, 40)), 0.6), v=16, coll=C(s)); vis(DYN2, [(1204, 1240)])
fxcard('S12_puff', 'fx_pop', (PED[4], 1.35, 1.9), 1240, 12, 0.3, C(s), grow=2.2)   # r4c: on TOP of the pedestal (top z 1.70; r1-r4 had the stick and puff inside it)   # FX3 POP puff, inked, 12 f
DOVE = fxcard('S12_dove', 'fx_dove', (PED[4], 1.28, 1.95), 1242,   # r20 (row 22): IN FRONT of the puff so the stick->dove reads at 1244-1246
                 50, 0.32, C(s), grow=1.0, rise=1.2, dx=0.6)
path(s, [(1204, (PED[4] - 0.5, -0.5, 1.9), (PED[4], 1.8, 1.8)), (1240, (PED[4] - 0.3, -0.4, 1.9), (PED[4], 1.8, 1.85)), (1294, (PED[4] - 0.8, -0.6, 2.3), (PED[4] + 0.4, 1.8, 2.2))])
light(s, T_H)
# ---- S13 (1288-1400) parlour: the family gives in (sigh, shrug); then the crowned APPROVED stamp lands on the rules (macro) ----
s = 'S13'; r = S(s)
au13 = char_on('S13_aunt', 'aunt', s, (PX - 1.9, 2.1, 0), r, 'sigh'); ne13 = char_on('S13_nephew', 'nephew', s, (PX - 1.45, 2.3, 0), r, 'sad')   # r2: behind the table, out of the crane dive onto the will
faces(au13, [(1288, 'sigh'), (1320, 'sad')]); faces(ne13, [(1288, 'sad'), (1316, 'frown')])
COMBOS += [(au13, 1296, 'look_back_shrug', 1, 'sigh'), (ne13, 1306, 'dip_talk', -1, 'sad')]
STAMP = plane('S13_stamp', (PX + 0.15, 1.05, 1.2), 0.18, 0.18, card_mat('stamp', 'stamp', emit=0.4), coll=C(s), horiz=True); STAMP['noink'] = 1
kloc(STAMP, 1288, (PX + 0.15, 1.05, 0.798)); vis(STAMP, [(1358, 1400)])   # r29 (verifier row 22: the mark floated on the wallpaper before landing): the mark appears when the stamp hits
# r29: the rubber stamp itself (wood handle + knob + red block) slams down 1352-1358 and lifts away, so the mark has a source (rule 382)
_sb = cyl('S13_stampblock', (PX + 0.15, 1.05, 0.83), 0.09, 0.06, flat('stampred', lin((170, 40, 40)), 0.6), v=20, coll=C(s))
_sh = cyl('S13_stamphandle', (PX + 0.15, 1.05, 0.93), 0.03, 0.14, flat('stampwood', lin((120, 78, 44)), 0.6), v=12, coll=C(s))
_sk = sph('S13_stampknob', (PX + 0.15, 1.05, 1.02), 0.05, flat('stampwood', lin((120, 78, 44)), 0.6), coll=C(s))
for o_ in (_sh, _sk): o_.parent = _sb; o_.matrix_parent_inverse = _sb.matrix_world.inverted()
for f_, z in ((1340, 1.7), (1352, 1.2), (1358, 0.83), (1362, 0.83), (1370, 1.5)): kloc(_sb, f_, (PX + 0.15, 1.05, z))
vis(_sb, [(1340, 1372)]); vis(_sh, [(1340, 1372)]); vis(_sk, [(1340, 1372)])
path(s, [(1288, (PX + 0.6, -2.6, 1.6), (PX - 0.1, 0.8, 1.2)), (1340, (PX + 0.4, -0.6, 1.9), (PX + 0.15, 1.05, 0.8)), (1400, (PX + 0.2, 0.3, 1.7), (PX + 0.15, 1.05, 0.79))])   # crane dive onto the will (macro)
light(s, T_P)
# ---- S14 (1394-1566) TURN: prize day 1901 in the hall: banner 10 DECEMBER 1901, the presenter hands the medal box, guests clap ----
s = 'S14'; r = S(s)
pr14 = char_on('S14_presenter', 'presenter', s, (HX - 0.75, 1.15, 0.6), r, 'proud', arms=('arm', 'arm_box')); la14 = char_on('S14_laureate', 'laureate', s, (HX + 0.35, 1.2, 0.6), r, 'stunned')   # r23 (verifier clip/row 28: hands stuck on the MEDICINE plinth): in front of the plinths
hel14 = char_on('S14_helper', 'helper', s, (HX + 2.2, 0.2, 0), r, 'proud')
g1 = char_on('S14_gW', 'guestW', s, (HX + 0.45, -0.7, 0), r, 'happy'); g2 = char_on('S14_gM', 'guestM', s, (HX + 1.25, 0.5, 0), r, 'grin')   # r27 (clip: legs in the stage front at y 0.8): 0.3 m in front of the stage   # r26 (row 10: his torso sat under the caption plate; coordinator: fix in frame): back and right, torso above the caption band
faces(pr14, [(1394, 'proud'), (1460, 'smile')]); faces(la14, [(1394, 'stunned'), (1470, 'open_smile'), (1510, 'laugh')]); faces(hel14, [(1394, 'proud'), (1500, 'content'), (1540, 'sigh')])
COMBOS += [(la14, 1470, 'victory_up', 1, 'laugh'), (g1, 1480, 'clap', 1, 'laugh'), (g2, 1486, 'clap', -1, 'happy'), (hel14, 1520, 'dip_talk', -1, 'content')]
look(g1, 1394, 'happy', 2); look(g2, 1394, 'grin', 2)
path(s, [(1394, (HX, -4.6, 4.2), (HX, 3.0, 3.6), 20), (1430, (HX + 1.2, -3.2, 2.6), (HX + 0.4, 2.5, 2.0), 24), (1566, (HX + 1.7, -2.4, 2.1), (HX + 0.7, 2.2, 1.6))])   # crane down from the banner
light(s, T_H)
# ---- S15 (1560-1668) REVEAL 1: the map table: dive from the STOCKHOLM pin along the dots to PARIS ----
s = 'S15'; r = S(s)
pS = (MX - 2.3 + 4.6 * 1380 / 2048, 2.3 - 4.6 * 820 / 2048); pP = (MX - 2.3 + 4.6 * 640 / 2048, 2.3 - 4.6 * 1560 / 2048)
path(s, [(1560, (pS[0] + 0.2, pS[1] - 1.2, 2.7), (pS[0], pS[1] + 0.1, 0.75)), (1600, (pS[0] - 0.05, pS[1] - 1.05, 2.4), (pS[0], pS[1] + 0.22, 0.75)),   # r25 (row 20: whole STOCKHOLM label + margins at 1600, frame ~1.4 m wide), continuous dive   # r23 (verifier row 20: 'STOC' cut at the right edge)
         (1640, (pP[0] + 0.1, pP[1] - 0.8, 1.3), (pP[0], pP[1], 0.8)), (1668, (pP[0], pP[1] - 0.45, 1.05), (pP[0], pP[1], 0.8))])
light(s, None)
# ---- S16 (1662-1776) REVEAL 2: Paris club, 1895: the inventor writes; three men grabbed as witnesses walk in and lean over ----
s = 'S16'; r = S(s)
inv16 = char_on('S16_inventor', 'inventor', s, (CX + 0.15, 1.55, 0), r, 'determined', arms=('arm', 'arm_quill'))
wa = char_on('S16_witA', 'witA', s, (CX - 2.4, 0.4, 0), r, 'surprise'); wb = char_on('S16_witB', 'witB', s, (CX + 2.2, 0.6, 0), r, 'nervous')   # r3: closer in (headedge), witC clear of witB (headover)
faces(inv16, [(1662, 'determined'), (1700, 'smug'), (1740, 'proud')]); COMBOS += [(inv16, 1696, 'turn_and_point', 1, 'smug')]
walk_far(wa, 1670, 1712, 'walk_brisk', 1, 'surprise', dirv=(1, 0.25)); walk_far(wb, 1676, 1718, 'walk_brisk', -1, 'nervous', dirv=(-1, 0.25))
faces(wa, [(1716, 'stunned')]); faces(wb, [(1720, 'surprise')])   # r3: witC cut (no clean spot in the 4-shot; two walk-in witnesses tell the beat)
path(s, [(1662, (CX + 1.6, -2.6, 2.6), (CX, 1.2, 1.0)), (1720, (CX + 0.9, -2.4, 2.6), (CX, 1.2, 1.05)), (1776, (CX + 0.3, -2.2, 2.5), (CX - 0.1, 1.2, 1.05))])   # r3: higher so the witnesses behind clear the front heads
light(s, T_C)
# ---- S17 (1770-1941) PAYOFF: Stockholm in December, low winter sun on the snow; people head into PRIZE DAY; the poster on its easel; a dove crosses ----
s = 'S17'; r = S(s)
k17 = char_on('S17_kid', 'kidS', s, (XX - 3.1, 0.2, 0), r, 'happy'); w17 = char_on('S17_woman', 'womanS', s, (XX - 4.3, 0.6, 0), r, 'smile')
hel17 = char_on('S17_helper', 'helper', s, (XX + 1.8, 1.55, 0), r, 'proud')
walk_far(k17, 1776, 1860, 'walk', 1, 'happy'); walk_far(w17, 1776, 1866, 'walk_stroll', 1, 'smile')
faces(hel17, [(1770, 'proud'), (1860, 'content'), (1900, 'smile')]); COMBOS += [(hel17, 1880, 'wave_hello', -1, 'smile')]
faces(k17, [(1870, 'open_smile')]); look(k17, 1870, 'open_smile', 2)
DOVE2 = fxcard('S17_dove', 'fx_dove', (XX - 4.0, 1.0, 3.4), 1800, 100, 0.9, C(s), grow=1.0, rise=-0.4, dx=7.0)   # r15: bigger, lower (read as a cloud)
path(s, [(1770, (XX - 2.0, -6.0, 4.6), (XX, 4.0, 3.4), 20), (1820, (XX + 0.6, -4.2, 2.2), (XX + 1.2, 2.6, 1.6), 24), (1941, (XX + 2.6, 0.2, 1.22), (XX + 2.78, 2.06, 1.08))])   # r3: closer so the whole poster reads big (>= 0.38 of frame height), bottom edge above the caption band   # end on the poster, whole
light(s, T_SUNX)
# ---- r4 kinetic pass (rule 385 floors, 432 mandate). Preview r3 read move 46 % / fast 6.1 % / p90 15.6: pushes read as ~0 px/f.
# (a) WHIP-IN: the shot opens on a fast lateral pan that settles in 12 f (pan class, aim moves W m sideways); whoosh leads it (music_sth)
# (b) ORBIT DRIFT: the camera starts D m to the side of its keyed path and orbits back onto it (last key unchanged, so end framings and probes hold)
WHIP = {'S02': 1, 'S03': -1, 'S04': 1, 'S05': -1, 'S06': 1, 'S07': -1, 'S08': 1, 'S09': -1, 'S10': 1, 'S12': -1, 'S14': 1, 'S16': -1, 'S17': 1}
NXT = {a_: b_ for a_, b_ in zip(list(SH), list(SH)[1:])}
WOUT = {n_: WHIP[NXT[n_]] for n_ in SH if n_ in NXT and NXT[n_] in WHIP and n_ not in ('S15',)}   # r4b (rule 435): the outgoing shot whips the same way in its last 10 f
DRIFT = {'S02': 0.5, 'S03': 0.6, 'S04': 0.45, 'S08': 0.6, 'S09': 0.45, 'S10': 0.3, 'S14': 0.6, 'S16': 0.6, 'S17': 0.8, 'S05': 0.3}
def _lerp(keys, f):
    ks = sorted(keys, key=lambda k: k[0])
    if f <= ks[0][0]: return Vector(ks[0][1]), Vector(ks[0][2])
    for k0, k1 in zip(ks, ks[1:]):
        if k0[0] <= f <= k1[0]:
            t = (f - k0[0]) / max(1, k1[0] - k0[0]); return Vector(k0[1]).lerp(Vector(k1[1]), t), Vector(k0[2]).lerp(Vector(k1[2]), t)
    return Vector(ks[-1][1]), Vector(ks[-1][2])
for n, keys in PATHS.items():
    ks = sorted(keys, key=lambda k: k[0]); a, b = SH[n]; f_last = ks[-1][0]; d_ = DRIFT.get(n, 0.0); out = []
    for k in ks:
        l_, t_ = Vector(k[1]), Vector(k[2]); side = (t_ - l_).cross(Vector((0, 0, 1))).normalized()
        w_ = d_ * (1 - (k[0] - ks[0][0]) / max(1, f_last - ks[0][0]))
        out.append((k[0], tuple(l_ + side * w_), tuple(t_)) + tuple(k[3:]))
    if n in WHIP:
        f1 = a + 12; l1, t1 = _lerp(out, f1); side = (t1 - l1).cross(Vector((0, 0, 1))).normalized()
        out = [k for k in out if k[0] > f1] + [(f1, tuple(l1), tuple(t1)), (a, tuple(l1 - side * 0.15 * WHIP[n]), tuple(t1 + side * 1.3 * WHIP[n] * max(1.0, (t1 - l1).length / 3.0)))]
        out.sort(key=lambda k: k[0])
    if n in WOUT:
        f2 = b - 10; l2, t2 = _lerp(out, f2); side = (t2 - l2).cross(Vector((0, 0, 1))).normalized()
        out = [k for k in out if k[0] < f2] + [(f2, tuple(l2), tuple(t2)), (b, tuple(l2 + side * 0.15 * WOUT[n]), tuple(t2 - side * 1.3 * WOUT[n] * max(1.0, (t2 - l2).length / 3.0)))]
        out.sort(key=lambda k: k[0])
    L.path(n, out)
    if n in WHIP:   # whip: fast in, eased out (ease-out only on the settle key)
        for o_ in (L.CAM[n], L.TGT[n]):
            for fc in o_.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    if int(round(kp.co[0])) == a: kp.interpolation = 'BEZIER'; kp.handle_right_type = 'VECTOR'
# ---- r4b DOF (401/419, matrix row 16): two prop macros at f/1.8 (S01 dynamite, S13 stamp); one foreground-bokeh shot (S08, f/2.0, coat stand in the near band) ----
for n_, fs_ in (('S01', 1.8), ('S13', 1.8), ('S08', 2.0)): L.CAM[n_].data.dof.aperture_fstop = fs_   # r7: S08 occluder read sigma 1 px at f/2 (row 16 needs 6-14)
fgx, fgy = TX + 1.5, -1.65   # r8: nearer the lens (row 16 read sigma 1 px)
cyl('S08_fg_stand', (fgx, fgy, 1.0), 0.035, 2.0, flat('standwood', lin((90, 52, 30)), 0.5), v=12, coll=C('S08'))
cyl('S08_fg_base', (fgx, fgy, 0.03), 0.22, 0.06, flat('standwood', lin((90, 52, 30)), 0.5), v=16, coll=C('S08'))
# r25 (row 16, a76lkz blur measurer compares Laplacian variance: a flat black hat read 30 px whatever the blur): tweed check cap + coat, contrast 0.57 -> ~9 px
sph('S08_fg_hat', (fgx, fgy, 2.05), 0.16, surf('coatcheck', 'coat_check', (0.3, 0.3)), sc_=(1.0, 1.0, 0.55), coll=C('S08'))
box('S08_fg_coat', (fgx + 0.05, fgy - 0.06, 1.55), (0.36, 0.12, 0.7), surf('coatcheck', 'coat_check', (0.3, 0.3)), coll=C('S08'))
for o_ in bpy.data.objects:
    if o_.name.startswith('S08_fg_'): o_['noink'] = 1   # r25 (a76lkz 5bd0bd6 row 16: ink hulls on a defocused occluder read as sharp edges)
# ---- r4c hero prop roughness (matrix row 15: hero materials 0.08-0.22; reflective stage 0.08 above) ----
for mn_ in ('dynred', 'folder', 'bin', 'bankdoor', 'iron', 'lampglassD', 'stonecol', 'stonecolX'):
    m_ = bpy.data.materials.get(mn_)
    if m_ and m_.node_tree and 'Principled BSDF' in m_.node_tree.nodes: m_.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.2
# ---- r4 easter eggs (405/423, one+ per act) ----
# Act 1 (S01-S05): a stencilled crate DYNAMITE 1867 (the year of Nobel's dynamite patent) in the lab corner, military-stencil type class (403)
# r29 (verifier rows 20/22: the egg crate's stencil was cut by the left frame edge and hidden by the inventor's leg; two DYNAMITE crates):
# one crate only, the centre O_crate carries the DYNAMITE 1867 stencil (its label card swapped below)
# Act 2 (S06-S13): ORIGIN PROP - the will the nephew threw in the bin (S06) is still in the parlour bin when the family gives in (S13)
cyl('S13_bin', (PX + 0.45, 0.45, 0.28), 0.2, 0.56, flat('bin', lin((120, 120, 130)), 0.6), v=16, coll=C('S13'))
_cw = sph('S13_binwill', (PX + 0.45, 0.45, 0.60), 0.13, flat('crumple', lin((236, 230, 214)), 0.9), coll=C('S13'), seg=14)   # r23 (verifier row 22: the 'crumpled' will read as a flat sheet): a real crumpled paper ball
_rng = random.Random(1301)
for v_ in _cw.data.vertices: v_.co *= 0.72 + 0.42 * _rng.random()
for p_ in _cw.data.polygons: p_.use_smooth = False   # faceted creases read as crumpled paper   # r15: crumpled will ball, bin inside the frame
# Act 3 (S14-S17): the S12 dove flies back over Stockholm in the payoff (S17_dove, callback)
# ======================= finish, shadows, ink, render settings =======================
# r19 (owner Nov 30 22:32Z: no one glitches through tables, chairs, sofas; blocking): any character whose footprint sits inside a piece of
# furniture at its shot's frames is moved to the near side (camera side if it was in the front half) with a 0.15 m gap; clipprobe.py must read 0
_FURN = [o_ for o_ in bpy.data.objects if o_.type == 'MESH' and any(k_ in o_.name for k_ in ('table_top', 'desk_top', 'sofa', '_bar', 'P_lamp', 'bench_top', 'pedestal', 'plinth'))
         and not o_.name.endswith('_ink')]
def _fbox(o_):
    vs_ = [o_.matrix_world @ Vector(c__) for c__ in o_.bound_box]; return min(v.x for v in vs_), max(v.x for v in vs_), min(v.y for v in vs_), max(v.y for v in vs_), max(v.z for v in vs_)
_nmv = 0
for a_ in ALL:
    r_ = a_['root']; s0_, s1_ = SH[a_['shot']]
    for _it in range(3):
        dy_ = 0.0
        for f_ in range(s0_, s1_ + 1, 6):
            sc.frame_set(f_); p_ = r_.matrix_world.translation
            for o_ in _FURN:
                if o_.hide_render: continue
                x0, x1, y0, y1, zt = _fbox(o_)
                if zt < 0.3 or (x1 - x0) > 6: continue
                if x0 - 0.45 < p_.x < x1 + 0.45 and y0 - 0.3 < p_.y < y1 + 0.3:   # r19b: arm cards sit up to 0.45 m wide and hang behind the torso: clipcheck_ams still found arms in sofas/tables at 0.15
                    dy_ = (y0 - 0.32 - p_.y) if (p_.y - y0) < (y1 - p_.y) else (y1 + 0.32 - p_.y); break
            if dy_: break
        if not dy_: break
        r_.location.y += dy_
        if r_.animation_data and r_.animation_data.action:
            for fc in r_.animation_data.action.fcurves:
                if fc.data_path == 'location' and fc.array_index == 1:
                    for k in fc.keyframe_points: k.co.y += dy_; k.handle_left.y += dy_; k.handle_right.y += dy_
        _nmv += 1; print('UNCLIP', a_['inst'], 'dy', round(dy_, 2))
print('UNCLIP_MOVES', _nmv)
for c_, f_, k_, sd_, fc_ in COMBOS:
    try: combo(c_, f_, k_, side=sd_, face=fc_)
    except Exception as e: print('COMBO_FAIL', c_['inst'], k_, e)
print('COMBOS', len(COMBOS) + len(WALKS), len(set([k for _, _, k, _, _ in COMBOS] + [w_[2] for w_ in WALKS])))
sc['air'] = json.dumps(sorted(L.AIR))
for a in ALL: finish(a)
print('hulls', L.ink())
# one shadow system per character (367c + 410/429): the twin replaces the blob wherever the shot has a visible key; cards never cast
nt = 0
for a in ALL:
    tg = SHOT_LIGHT.get(a['shot'])
    if tg is None: DS.keep_blob(a); continue
    nt += DS.attach(a, tg)
print('DSHADOW twins cards', nt)
# r29 (verifier row 18/11: a hard vertical shadow seam across the S09 rage face; probe: gone with twins off): the light-facing twin
# stood IN the camera-facing card and shadowed half of it. Push each twin 0.18 m away from its light, so the card is always on the lit side.
_ntw = 0
for a in ALL:
    tg = SHOT_LIGHT.get(a['shot']); tw = a.get('shw_root') if hasattr(a, 'get') else None
    if tg is None or tw is None or a['shot'] in ('S05', 'S07', 'S17'): continue   # r29: outdoors no offset (verifier row 13: the S05 sun shadow already started too far from the feet)
    s0_ = SH[a['shot']][0]; bpy.context.scene.frame_set(s0_)
    rp = a['root'].matrix_world.translation; lp = tg.matrix_world.translation
    d_ = Vector((rp.x - lp.x, rp.y - lp.y, 0.0))
    if d_.length < 1e-4: continue
    d_.normalize()
    for c_ in tw.constraints:
        if c_.type == 'COPY_LOCATION': c_.use_offset = True
    tw.location = d_ * 0.0; _ntw += 1   # r29b: offset withdrawn (it pushed indoor shadows off the feet); the self-shadow seam is now cut by light linking below
print('TWIN_OFFSET', _ntw)
_OUT = ('S05', 'S07', 'S17')   # r25 (verifier rows 13/14/28: indoors the only visible character shadow was two detached grey dots off the shoe caps):
_nlg = 0                       # indoor leg twins stop casting; the body twin + the unlit contact decal ground the character. Outdoor sun shadows keep their legs.
for o_ in bpy.data.objects:
    if o_.get('chr_shw') and 'blegs' in o_.name and str(o_['chr_shw']).split('_')[0] not in _OUT: o_.visible_shadow = False; _nlg += 1
print('INDOOR_LEG_TWINS_OFF', _nlg)
# r29 (verifier row 13: S05 sun shadow = a detached bow-tie blob with no legs): outdoors the leg lines are ~2 cm wide, so under a 62 deg sun their
# shadows vanished and the torso shadow floated ~0.5 m from the shoes. Outdoor leg twins get a shadow-only material whose alpha is the card alpha
# dilated in the shader (max of 9 UV-offset taps), so the shadow shows two solid legs joining the feet to the body shadow (Rick #21/#23 full-figure shadows).
_LSM = {}
def _legshadow_mat(m0):
    if m0.name in _LSM: return _LSM[m0.name]
    im = next((n.image for n in m0.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)
    if im is None: return None
    m = bpy.data.materials.new(m0.name + '_legsh'); m.use_nodes = True; nt_ = m.node_tree; N2 = nt_.nodes; N2.clear(); Lk2 = nt_.links.new
    uv = N2.new('ShaderNodeTexCoord'); prev = None
    for du, dv in ((0, 0), (0.014, 0), (-0.014, 0), (0.007, 0), (-0.007, 0), (0.01, 0.006), (-0.01, 0.006), (0.01, -0.006), (-0.01, -0.006)):
        va = N2.new('ShaderNodeVectorMath'); va.operation = 'ADD'; va.inputs[1].default_value = (du, dv, 0); Lk2(uv.outputs['UV'], va.inputs[0])
        ti = N2.new('ShaderNodeTexImage'); ti.image = im; ti.interpolation = 'Closest'; ti.extension = 'CLIP'; Lk2(va.outputs[0], ti.inputs['Vector'])
        if prev is None: prev = ti.outputs['Alpha']
        else:
            mm = N2.new('ShaderNodeMath'); mm.operation = 'MAXIMUM'; Lk2(prev, mm.inputs[0]); Lk2(ti.outputs['Alpha'], mm.inputs[1]); prev = mm.outputs[0]
    gt = N2.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0.5; Lk2(prev, gt.inputs[0])
    tr_ = N2.new('ShaderNodeBsdfTransparent'); df_ = N2.new('ShaderNodeBsdfDiffuse'); mx_ = N2.new('ShaderNodeMixShader'); ou_ = N2.new('ShaderNodeOutputMaterial')
    Lk2(gt.outputs[0], mx_.inputs['Fac']); Lk2(tr_.outputs[0], mx_.inputs[1]); Lk2(df_.outputs[0], mx_.inputs[2]); Lk2(mx_.outputs[0], ou_.inputs['Surface'])
    _LSM[m0.name] = m; return m
_nls = 0
for o_ in bpy.data.objects:
    if o_.get('chr_shw') and 'blegs' in o_.name and o_.type == 'MESH' and str(o_['chr_shw']).split('_')[0] in _OUT and o_.material_slots and o_.material_slots[0].material:
        m_ = _legshadow_mat(o_.material_slots[0].material)
        if m_ is None: continue
        o_.material_slots[0].link = 'OBJECT'; o_.material_slots[0].material = m_; _nls += 1
print('OUTDOOR_LEG_SHADOW_WIDE', _nls)
for o_ in bpy.data.objects:
    if o_.type == 'LIGHT' and o_.data.type != 'SUN': o_.visible_camera = False
for c_ in bpy.data.collections:
    if c_.name.startswith('CHR_'):
        for o_ in c_.all_objects:
            if o_.type == 'MESH' and not o_.get('chr_shw'): o_.visible_shadow = False   # r16: the dshadow twins must keep casting (this loop silenced every character shadow)

# ---- r2 interior light (stills r1 measured 0.06-0.09 mean luma; Rick #23 f660 0.47, #25 f300 0.39; lighttune.py test 0.37-0.47) ----
FG = {'P': 8, 'O': 8, 'T': 12, 'H': 5, 'C': 12}; BW = {'P': 600, 'O': 600, 'T': 600, 'H': 500, 'C': 800}; RX = {'P': PX, 'O': OX, 'T': TX, 'H': HX, 'C': CX}
# r3 (stills r2: bright enough but no visible character shadows; the window keys sat outside under the wall top and the fills washed
# them out): SPOT window keys move INSIDE the room under the window top, 120 deg, aimed at the floor in front of the characters;
# fills and bounce at ~0.3 of r2 (lighttune test: 0.30-0.47 mean luma with shadows on the floor / back wall)
FG = {k: v * 0.3 for k, v in FG.items()}; BW = {k: v * 0.3 for k, v in BW.items()}
for o_ in bpy.data.objects:
    if o_.type != 'LIGHT' or o_.data.type == 'SUN' or o_.name[:2] not in ('P_', 'O_', 'T_', 'H_', 'C_'): continue
    if o_.name.endswith('_key'):
        o_.data.energy *= 1.8 * (0.8 if o_.data.type == 'SPOT' else 1.0)
        if o_.data.type == 'SPOT':
            rx_ = RX[o_.name[0]]; sx_ = 1 if o_.location.x > rx_ else -1
            o_.location = (rx_ + sx_ * 2.9, o_.location.y, 2.45)
            d_ = Vector((rx_ - sx_ * 0.6, 0.9, 0.0)) - o_.location; o_.rotation_euler = d_.to_track_quat('-Z', 'Y').to_euler()
            o_.data.spot_size = math.radians(120); o_.data.spot_blend = 0.5; o_.data.shadow_soft_size = 0.08
    elif o_.name.endswith('_fill'): o_.data.energy *= FG[o_.name[0]]
for r_, x_ in RX.items():
    plight(r_ + '_bounce', (x_, 0, 2.9 if r_ != 'H' else 5.2), BW[r_], (1.0, 0.93, 0.84), 5.0, 'AREA', shadow=False)
# ---- r4 in-shot relights (rule 400, mandated by 432): 2, each one uncut take, hero key stays hot, ambient (fill + bounce) moves ----
HAMB = [o_ for o_ in bpy.data.objects if o_.type == 'LIGHT' and o_.name.startswith('H_') and not o_.name.endswith('_key')]
for o_ in HAMB:
    e0 = o_.data.energy
    for f_, k_ in ((1238, 1.0), (1242, 1.6), (1256, 1.0),   # R1 S12 POP flash, 1240-1256 (18 f): ambient +60 %, lightning-flash style
                   (1296, 0.63), (1404, 0.63), (1430, 1.0)):   # R2 S14 TURN prize day: hall lights come up 1404-1430 (26 f), -37 % -> full
        o_.data.energy = e0 * k_; o_.data.keyframe_insert('energy', frame=f_)
FL = plight('S12_flash', (PED[4] - 0.2, 1.0, 1.6), 0.0, (1.0, 0.95, 0.85), 0.4)
for f_, e_ in ((1239, 0.0), (1241, 400.0), (1250, 60.0), (1256, 0.0)): FL.data.energy = e_; FL.data.keyframe_insert('energy', frame=f_)
FL.visible_camera = False
print('RELIGHTS ambient lights', len(HAMB))
# ---- r6 ghost smear (rule 438, matrix row 28): when an arm swaps to a new pose drawing, the outgoing drawing lingers 2 f as a fading ghost (0.45, 0.2) ----
GMAT = {}
def ghost_mat(m, a):
    k = (m.name, a)
    if k in GMAT: return GMAT[k]
    g = m.copy(); g.name = f'ghost{int(a*100)}_' + m.name; N = g.node_tree.nodes; Lk = g.node_tree.links
    out = N['Material Output']; src = out.inputs['Surface'].links[0].from_socket
    tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); mx.inputs['Fac'].default_value = a
    Lk.new(tr.outputs[0], mx.inputs[1]); Lk.new(src, mx.inputs[2]); Lk.new(mx.outputs[0], out.inputs['Surface'])
    GMAT[k] = g; return g
def _shown(o):
    ad = o.animation_data
    fc = ad and ad.action and next((c for c in ad.action.fcurves if c.data_path == 'hide_render'), None)
    if not fc: return None
    return sorted((int(round(k.co[0])), k.co[1] < 0.5) for k in fc.keyframe_points)
SMEAR = []
for ch_ in ALL:
    for sx_ in (-1, 1):
        A_ = ch_['A'][sx_]; ons = {}
        for key_, o_ in A_['cards'].items():
            for f_, on_ in (_shown(o_) or []):
                if on_ and f_ >= 0: ons.setdefault(f_, []).append((key_, o_))
        for f_ in sorted(ons):
            for key_, o_ in ons[f_]:
                if not key_.startswith('arm_pose_') or key_.endswith(('_m', '_o')): continue   # ghost only on a real pose landing
                prev = None
                for k2, o2 in A_['cards'].items():
                    if o2 is o_: continue
                    sh = _shown(o2) or []
                    st = [on for (fr, on) in sh if fr <= f_ - 1]
                    if st and st[-1] and any(fr == f_ - 1 or fr == f_ for (fr, on) in sh if not on): prev = o2
                if prev is None: continue
                for i_, a_ in enumerate((0.45, 0.2)):
                    g_ = prev.copy(); g_.data = prev.data; g_.animation_data_clear(); g_.name = f'ghost_{prev.name}_{f_}_{i_}'
                    for c_ in prev.users_collection: c_.objects.link(g_)
                    g_.parent = prev.parent; g_.matrix_parent_inverse = prev.matrix_parent_inverse.copy()
                    g_.data = prev.data.copy(); g_.data.materials.clear(); g_.data.materials.append(ghost_mat(prev.active_material, a_))
                    g_.visible_shadow = False; L.vis(g_, [(f_ + i_, f_ + i_)]); SMEAR.append(f_)
SMEAR = sorted(set(SMEAR)); sc['smear_frames'] = json.dumps(SMEAR); json.dump(SMEAR, open('/root/cc/smear.json', 'w')); print('SMEAR ghosts on', len(SMEAR), 'frames', SMEAR[:12])
# ---- r4 pale sticker rim (rule 433, Antigravity recipe 1.2): character matte -> dilate 3 px (2.25 px @1080) -> minus matte -> screen #f5f0e8 at 0.24 ----
# r23 (verifier row 13: S05 shadow read as a detached blob 300 px from the feet): outdoor contact shadow under each character's feet,
# stretched a little toward the sun's shadow side so the cast shadow visibly starts AT the shoes (Rick #21/#23 anchored shadows)
_RKC = {'S01': 'P', 'S02': 'P', 'S04': 'P', 'S06': 'P', 'S13': 'P', 'S03': 'O', 'S08': 'T', 'S09': 'T', 'S10': 'T', 'S11': 'H', 'S12': 'H', 'S14': 'H', 'S16': 'C', 'S15': 'M'}
_cm = bpy.data.materials.new('contact_sh'); _cm.use_nodes = True; _nt = _cm.node_tree; _N = _nt.nodes; _N.clear()
_tc = _N.new('ShaderNodeTexCoord'); _sg = _N.new('ShaderNodeTexGradient'); _sg.gradient_type = 'SPHERICAL'
_mp = _N.new('ShaderNodeMapping'); _mp.inputs['Scale'].default_value = (2.0, 2.0, 1.0); _mp.inputs['Location'].default_value = (0, 0, 0)
_nt.links.new(_tc.outputs['Object'], _mp.inputs['Vector']); _nt.links.new(_mp.outputs['Vector'], _sg.inputs['Vector'])
_ma = _N.new('ShaderNodeMath'); _ma.operation = 'MULTIPLY'; _ma.inputs[1].default_value = 0.62; _nt.links.new(_sg.outputs['Fac'], _ma.inputs[0])
_df = _N.new('ShaderNodeEmission'); _df.inputs['Color'].default_value = (0.0, 0.0, 0.0, 1); _df.inputs['Strength'].default_value = 0.0   # r25 (verifier: grey noisy smudges at the feet): unlit black, no lamp sampling noise
_tr = _N.new('ShaderNodeBsdfTransparent'); _mx = _N.new('ShaderNodeMixShader'); _nt.links.new(_ma.outputs[0], _mx.inputs['Fac']); _nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_df.outputs[0], _mx.inputs[2])
_ou = _N.new('ShaderNodeOutputMaterial'); _nt.links.new(_mx.outputs[0], _ou.inputs['Surface'])
for a_ in ALL:
    if a_['shot'] in ('S05', 'S07', 'S17'):
        _su = bpy.data.objects['sunQ' if a_['shot'] != 'S17' else 'sunX']; _d = _su.matrix_world.to_quaternion() @ Vector((0, 0, -1)); _d = Vector((_d.x, _d.y, 0)).normalized()
    else:   # r25 (verifier row 14: indoor characters cast only dots): contact shadow away from the room's key lamp
        _k = bpy.data.objects.get(_RKC.get(a_['shot'], 'P') + '_key')
        if not _k: continue
        _d = a_['root'].matrix_world.translation - _k.matrix_world.translation; _d = Vector((_d.x, _d.y, 0)); _d = _d.normalized() if _d.length > 1e-3 else Vector((1, 0, 0))
    _rt = a_['root']; _dl = (_rt.matrix_world.to_3x3().inverted() @ _d); _d = Vector((_dl.x, _dl.y, 0)).normalized() if Vector((_dl.x, _dl.y, 0)).length > 1e-4 else _d   # r25: into the root's local frame
    _cs = plane('CS_' + a_['inst'] + '_shadow', (0, 0, 0), 0.62, 0.62, _cm, coll=L.C_NOI, horiz=True); _cs['noink'] = 1
    _cs.parent = _rt; _cs.location = (_d.x * 0.30, _d.y * 0.30, 0.012); _cs.rotation_euler = (0, 0, math.atan2(_d.y, _d.x)); _cs.scale = (2.3, 0.75, 1)   # r25: longer, reaches the body's cast shadow
    _cs.visible_shadow = False; vis(_cs, [SH[a_['shot']]])   # r29 (verifier rows 14/28: other shots' contact decals lay on the floor as stray dark smudges)
    if hasattr(_cs, 'visible_glossy'): _cs.visible_glossy = False
insts = [a_['inst'] for a_ in ALL]; npi = 0
# r21 (row 7 contour by light, row 11 key rim): the ink-ring/rim translate is one direction per shot, but a character on the far side
# of a central lamp has its key on the OTHER side. Those characters get pass_index 10 and a mirrored ring + rim.
from bpy_extras.object_utils import world_to_camera_view as _w2c0
_RK = {'S01': 'P', 'S02': 'P', 'S04': 'P', 'S06': 'P', 'S13': 'P', 'S03': 'O', 'S08': 'T', 'S09': 'T', 'S10': 'T', 'S11': 'H', 'S12': 'H', 'S14': 'H', 'S16': 'C', 'S15': 'M'}
FLIPC = set()
for a_ in ALL:
    n_ = a_['shot']; s0_, s1_ = SH[n_]; sc.frame_set((s0_ + s1_) // 2); cm_ = bpy.data.objects['cam_' + n_]
    tg_ = bpy.data.objects['tgt_' + n_].matrix_world.translation.copy(); hp_ = a_['root'].matrix_world.translation + Vector((0, 0, 1.3))
    def _kp(at):
        if n_ in ('S05', 'S07', 'S17'):
            su_ = bpy.data.objects['sunQ' if n_ != 'S17' else 'sunX']; return at - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
        k_ = bpy.data.objects.get(_RK.get(n_, 'P') + '_key'); return k_.matrix_world.translation if k_ else at + Vector((3, 0, 3))
    def _left(at):
        p1 = _w2c0(sc, cm_, _kp(at)); p0 = _w2c0(sc, cm_, at); return (p1.x < p0.x) if p1.z > 0 else (p1.x > p0.x)
    if _left(tg_) != _left(hp_): FLIPC.add(a_['inst'])
print('FLIPC', sorted(FLIPC))
for c_ in bpy.data.collections:
    if not c_.name.startswith('CHR_'): continue
    for o_ in c_.all_objects:
        if o_.type == 'MESH' and not o_.get('chr_shw') and any(o_.name.startswith(i_ + '_') or o_.name == i_ for i_ in insts): o_.pass_index = 9 if 'blegs' in o_.name else (10 if any(o_.name.startswith(i_ + '_') or o_.name == i_ for i_ in FLIPC) else 7); npi += 1   # r19 (row 28): leg cards get no compositor ink ring (the 7+13 px shadow-side ring doubled the thin legs to 17-25 px)
bpy.context.view_layer.use_pass_object_index = True
L.render_setup(100, 8)   # r15: was called AFTER the compositor and wiped it (no ink ring, cream wrap or key rim since r7)
sc.use_nodes = True; nt_ = sc.node_tree; nt_.nodes.clear(); N_ = nt_.nodes.new; lk = nt_.links.new
# r4d (434f contour by light + 433 rim): silhouette ink ring LIT px wide, pushed SHIFT px further on the shadow side (Translate X = shadow sign),
# then the pale #f5f0e8 wrap 3 px outside the ink at 0.24 screen. px at 100 % (1440 wide); render scripts scale by resolution % and set the sign per shot.
rl = N_('CompositorNodeRLayers'); rl.scene = sc; rl.layer = bpy.context.view_layer.name
idm = N_('CompositorNodeIDMask'); idm.index = 7; idm.use_antialiasing = True
dl1 = N_('CompositorNodeDilateErode'); dl1.name = 'ink_dil'; dl1.mode = 'DISTANCE'; dl1.distance = 5   # r25 (a76lkz 4792674 mask contour + the hard ring matte: 10/13 read lit 11-15 / shadow 22-38; sweep 5/7 = 9/12)   # r22 (row 7: lit outline read 3.6 px at 7; 10 reads 6.4-6.6)
tr = N_('CompositorNodeTranslate'); tr.name = 'ink_tr'; tr.inputs['X'].default_value = 5
mxm = N_('CompositorNodeMath'); mxm.operation = 'MAXIMUM'
ring = N_('CompositorNodeMath'); ring.operation = 'SUBTRACT'; ring.use_clamp = True
inkc = N_('CompositorNodeMixRGB'); inkc.blend_type = 'MIX'; inkc.inputs[2].default_value = (0.027, 0.011, 0.036, 1.0)   # plum ink (46,28,54) linear
dl2 = N_('CompositorNodeDilateErode'); dl2.name = 'rim_dil'; dl2.mode = 'DISTANCE'; dl2.distance = 4
rsb = N_('CompositorNodeMath'); rsb.operation = 'SUBTRACT'; rsb.use_clamp = True
mu = N_('CompositorNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 0.85   # r10 (verifier row 12: no visible pale wrap at 0.24 screen): an even cream band
mx = N_('CompositorNodeMixRGB'); mx.blend_type = 'MIX'; mx.inputs[2].default_value = (0.913, 0.871, 0.807, 1.0)   # #f5f0e8 linear
co_ = N_('CompositorNodeComposite')
lk(next(o_ for o_ in rl.outputs if o_.name in ('IndexOB', 'Object Index')), idm.inputs[0])
# r16 (verifier row 12: ragged dark/pink noise along the rims): the raw index matte is jagged under DOF/motion blur at 12 spp;
# soften it 2 px and re-threshold before every dilate/translate, and soften the ring and wrap 1 px before they are mixed
idb = N_('CompositorNodeBlur'); idb.filter_type = 'GAUSS'; idb.size_x = 3; idb.size_y = 3; lk(idm.outputs[0], idb.inputs['Image'])
imr = N_('CompositorNodeMapRange'); imr.use_clamp = True; imr.inputs['From Min'].default_value = 0.35; imr.inputs['From Max'].default_value = 0.65; lk(idb.outputs[0], imr.inputs['Value'])
# r20 (verifier rows 18/28: beaded arm chains): 2 px morphological opening of the matte before any dilate (Amsterdam fix)
ope = N_('CompositorNodeDilateErode'); ope.mode = 'STEP'; ope.distance = -2; lk(imr.outputs[0], ope.inputs[0])
opd = N_('CompositorNodeDilateErode'); opd.mode = 'STEP'; opd.distance = 2; lk(ope.outputs[0], opd.inputs[0])
imo = N_('CompositorNodeMath'); imo.operation = 'MINIMUM'; lk(imr.outputs[0], imo.inputs[0]); lk(opd.outputs[0], imo.inputs[1])
lk(imr.outputs[0], dl1.inputs[0])   # r20b: the STEP opening flickered between seeds (row 27 grain 0.83 %); back to the soft matte
# r21: mirrored group (pass_index 10): same soft matte, ring translated the other way, then merged into the group-7 masks
i10 = N_('CompositorNodeIDMask'); i10.index = 10; i10.use_antialiasing = True; lk(next(o_ for o_ in rl.outputs if o_.name in ('IndexOB', 'Object Index')), i10.inputs[0])
i10b = N_('CompositorNodeBlur'); i10b.filter_type = 'GAUSS'; i10b.size_x = 3; i10b.size_y = 3; lk(i10.outputs[0], i10b.inputs['Image'])
i10r = N_('CompositorNodeMapRange'); i10r.use_clamp = True; i10r.inputs['From Min'].default_value = 0.35; i10r.inputs['From Max'].default_value = 0.65; lk(i10b.outputs[0], i10r.inputs['Value'])
d10 = N_('CompositorNodeDilateErode'); d10.name = 'ink_dil10'; d10.mode = 'DISTANCE'; d10.distance = 5; lk(i10r.outputs[0], d10.inputs[0])
t10 = N_('CompositorNodeTranslate'); t10.name = 'ink_tr10'; t10.inputs['X'].default_value = -5; lk(d10.outputs[0], t10.inputs['Image'])
m10 = N_('CompositorNodeMath'); m10.operation = 'MAXIMUM'; lk(d10.outputs[0], m10.inputs[0]); lk(t10.outputs[0], m10.inputs[1])

lk(dl1.outputs[0], tr.inputs['Image']); lk(dl1.outputs[0], mxm.inputs[0]); lk(tr.outputs[0], mxm.inputs[1])
id9 = N_('CompositorNodeIDMask'); id9.index = 9; id9.use_antialiasing = True; lk(next(o_ for o_ in rl.outputs if o_.name in ('IndexOB', 'Object Index')), id9.inputs[0])
mall = N_('CompositorNodeMath'); mall.operation = 'MAXIMUM'; lk(imr.outputs[0], mall.inputs[0]); lk(id9.outputs[0], mall.inputs[1])   # r19: body + legs matte, so the ring never paints over a leg
mxg = N_('CompositorNodeMath'); mxg.operation = 'MAXIMUM'; lk(mxm.outputs[0], mxg.inputs[0]); lk(m10.outputs[0], mxg.inputs[1])
mallg = N_('CompositorNodeMath'); mallg.operation = 'MAXIMUM'; lk(mall.outputs[0], mallg.inputs[0]); lk(i10r.outputs[0], mallg.inputs[1])
mhard = N_('CompositorNodeMapRange'); mhard.use_clamp = True; mhard.inputs['From Min'].default_value = 0.9; mhard.inputs['From Max'].default_value = 1.0; lk(mallg.outputs[0], mhard.inputs['Value'])
# r25 (verifier rows 11/12: thin pink/cream lines inside the ink along arms and sides, read as a halo): the ring was subtracted by the SOFT matte, so
# every anti-aliased card edge inside the ring (arm beside body, leg over coat) kept ~50 % of the light background behind it; ink any pixel < 90 % covered
lk(mxg.outputs[0], ring.inputs[0]); lk(mhard.outputs[0], ring.inputs[1])
rgb_ = N_('CompositorNodeBlur'); rgb_.filter_type = 'GAUSS'; rgb_.size_x = 1; rgb_.size_y = 1; lk(ring.outputs[0], rgb_.inputs['Image']); lk(rgb_.outputs[0], inkc.inputs[0]); lk(rl.outputs['Image'], inkc.inputs[1])
mxa = N_('CompositorNodeMath'); mxa.operation = 'MAXIMUM'; lk(mxg.outputs[0], mxa.inputs[0]); lk(id9.outputs[0], mxa.inputs[1])
lk(mxg.outputs[0], dl2.inputs[0]); lk(dl2.outputs[0], rsb.inputs[0]); lk(mxa.outputs[0], rsb.inputs[1]); rsbb = N_('CompositorNodeBlur'); rsbb.filter_type = 'GAUSS'; rsbb.size_x = 1; rsbb.size_y = 1; lk(rsb.outputs[0], rsbb.inputs['Image']); lk(rsbb.outputs[0], mu.inputs[0])
lk(mu.outputs[0], mx.inputs[0]); lk(inkc.outputs[0], mx.inputs[1])
# r10 (verifier row 11): 1-2 px warm key-side rim INSIDE the silhouette: matte minus the matte shifted toward the shadow side
ktr = N_('CompositorNodeTranslate'); ktr.name = 'key_tr'; ktr.inputs['X'].default_value = 11   # r23 (verifier row 11: rim read the same on both sides)   # r20 (verifier row 11: no visible key-side rim): wider
kedge = N_('CompositorNodeMath'); kedge.operation = 'SUBTRACT'; kedge.use_clamp = True
kmu = N_('CompositorNodeMath'); kmu.operation = 'MULTIPLY'; kmu.inputs[1].default_value = 1.0
kmx = N_('CompositorNodeMixRGB'); kmx.blend_type = 'SCREEN'; kmx.inputs[2].default_value = (1.0, 0.80, 0.55, 1.0)
ker = N_('CompositorNodeDilateErode'); ker.name = 'key_er'; ker.mode = 'DISTANCE'; ker.distance = -6   # just inside the drawn ink line
lk(imr.outputs[0], ker.inputs[0]); lk(ker.outputs[0], ktr.inputs['Image']); lk(ker.outputs[0], kedge.inputs[0]); lk(ktr.outputs[0], kedge.inputs[1]); 
k10 = N_('CompositorNodeDilateErode'); k10.name = 'key_er10'; k10.mode = 'DISTANCE'; k10.distance = -6; lk(i10r.outputs[0], k10.inputs[0])
kt10 = N_('CompositorNodeTranslate'); kt10.name = 'key_tr10'; kt10.inputs['X'].default_value = -11; lk(k10.outputs[0], kt10.inputs['Image'])
ke10 = N_('CompositorNodeMath'); ke10.operation = 'SUBTRACT'; ke10.use_clamp = True; lk(k10.outputs[0], ke10.inputs[0]); lk(kt10.outputs[0], ke10.inputs[1])
keg = N_('CompositorNodeMath'); keg.operation = 'MAXIMUM'; lk(kedge.outputs[0], keg.inputs[0]); lk(ke10.outputs[0], keg.inputs[1]); lk(keg.outputs[0], kmu.inputs[0])
lk(kmu.outputs[0], kmx.inputs[0]); lk(mx.outputs[0], kmx.inputs[1])
# r19 (row 16): the defocused fg occluder carried 12-spp DOF noise that the delivery unsharp turned into fine grain (blur measured 0.5-1 px):
# soften it inside its own matte (pass_index 4), the London fix
for o_ in bpy.data.objects:
    if o_.name.startswith('S08_fg_'): o_.pass_index = 4
id4 = N_('CompositorNodeIDMask'); id4.index = 4; id4.use_antialiasing = True; lk(next(o_ for o_ in rl.outputs if o_.name in ('IndexOB', 'Object Index')), id4.inputs[0])
i4b = N_('CompositorNodeBlur'); i4b.filter_type = 'GAUSS'; i4b.size_x = 8; i4b.size_y = 8; lk(id4.outputs[0], i4b.inputs['Image'])
fgb = N_('CompositorNodeBlur'); fgb.name = 'fg_soft'; fgb.filter_type = 'GAUSS'; fgb.size_x = 6; fgb.size_y = 6   # r25 (row 16 edge measurer: f/2 + 6 + post 3 = 11 px); lk(kmx.outputs[0], fgb.inputs['Image'])
fgm = N_('CompositorNodeMixRGB'); fgm.blend_type = 'MIX'; lk(i4b.outputs[0], fgm.inputs[0]); lk(kmx.outputs[0], fgm.inputs[1]); lk(fgb.outputs[0], fgm.inputs[2])
id6 = N_('CompositorNodeIDMask'); id6.index = 6; id6.use_antialiasing = True; lk(next(o_ for o_ in rl.outputs if o_.name in ('IndexOB', 'Object Index')), id6.inputs[0])
fxd = N_('CompositorNodeDilateErode'); fxd.name = 'fx_dil'; fxd.mode = 'DISTANCE'; fxd.distance = 3; lk(id6.outputs[0], fxd.inputs[0])
fxr = N_('CompositorNodeMath'); fxr.operation = 'SUBTRACT'; fxr.use_clamp = True; lk(fxd.outputs[0], fxr.inputs[0]); lk(id6.outputs[0], fxr.inputs[1])
fxm = N_('CompositorNodeMixRGB'); fxm.blend_type = 'MIX'; fxm.inputs[2].default_value = (0.027, 0.011, 0.036, 1.0); lk(fxr.outputs[0], fxm.inputs[0]); lk(fgm.outputs[0], fxm.inputs[1])
lk(fxm.outputs[0], co_.inputs['Image'])   # r20 (verifier row 17: steam/POP puffs had no dark border): 3 px plum border around every FX card
fgo = N_('CompositorNodeOutputFile'); fgo.name = 'fg_mask_out'; fgo.base_path = '//fgmask/'; fgo.format.file_format = 'PNG'; fgo.format.color_mode = 'BW'
fgo.file_slots[0].path = 'fg_'; lk(i4b.outputs[0], fgo.inputs[0])   # r19b (row 16): the occluder matte per frame, so the grade can keep its delivery sharpen + grain off the defocused hat
from bpy_extras.object_utils import world_to_camera_view as _w2c
ROOMK = {'S01': 'P', 'S02': 'P', 'S04': 'P', 'S06': 'P', 'S13': 'P', 'S03': 'O', 'S08': 'T', 'S09': 'T', 'S10': 'T', 'S11': 'H', 'S12': 'H', 'S14': 'H', 'S16': 'C', 'S15': 'M'}
INKSIDE = {}
for n_, (a_, b_) in SH.items():
    sc.frame_set((a_ + b_) // 2); cm_ = bpy.data.objects['cam_' + n_]; tg_ = bpy.data.objects['tgt_' + n_].matrix_world.translation.copy()
    if n_ in ('S05', 'S07', 'S17'):
        su_ = bpy.data.objects['sunQ' if n_ != 'S17' else 'sunX']; kp_ = tg_ - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
    else:
        k_ = bpy.data.objects.get(ROOMK.get(n_, 'P') + '_key'); kp_ = k_.matrix_world.translation if k_ else tg_ + Vector((3, 0, 3))
    p1 = _w2c(sc, cm_, kp_); p0 = _w2c(sc, cm_, tg_); left = (p1.x < p0.x) if p1.z > 0 else (p1.x > p0.x)
    INKSIDE[n_] = 1 if left else -1   # +1: key on the left, shadow side right
sc['inkside'] = json.dumps(INKSIDE); sc['inkpx'] = json.dumps({'ink_dil': 5, 'ink_tr': 5, 'rim_dil': 4, 'key_tr': 11, 'key_er': -6, 'fx_dil': 3, 'ink_dil10': 5, 'ink_tr10': 5, 'key_tr10': 11, 'key_er10': -6})   # r7 (434f: lit read 1-3 px, needs 4-8; shadow 8-20); print('INKSIDE', INKSIDE)
# r22 (video render): the per-shot ink/key-rim shadow-side sign is KEYED on the compositor (constant), so the 2K video render
# (100 %, any script, PC or cloud) gets the same sides as the stills; stills_sth.py clears these keys and sets its own scaled values.
_IPX = json.loads(sc['inkpx'])
for n_, (a_, b_) in SH.items():
    for k_, sgn_ in (('ink_tr', 1), ('key_tr', 1), ('ink_tr10', -1), ('key_tr10', -1)):
        nd_ = nt_.nodes.get(k_)
        if nd_ is None: continue
        nd_.inputs['X'].default_value = sgn_ * INKSIDE[n_] * _IPX[k_]; nd_.inputs['X'].keyframe_insert('default_value', frame=a_)
if nt_.animation_data and nt_.animation_data.action:
    for fc_ in nt_.animation_data.action.fcurves:
        for kp_ in fc_.keyframe_points: kp_.interpolation = 'CONSTANT'
# r16 (verifier row 22: no dove in S17 f1840): fly the callback dove across the camera's own view, 7 m out, upper third of the frame
_d = bpy.data.objects['S17_dove']; _d.animation_data_clear(); sc.frame_set(1840); _cm = bpy.data.objects['cam_S17'].matrix_world
_fw = (_cm.to_3x3() @ Vector((0, 0, -1))).normalized(); _rt = (_cm.to_3x3() @ Vector((1, 0, 0))).normalized(); _up = (_cm.to_3x3() @ Vector((0, 1, 0))).normalized()
_c0 = _cm.translation + _fw * 7.0 + _up * 1.6
for _f in range(1800, 1901, 2):
    _t = (_f - 1840) / 60.0; _d.location = _c0 + _rt * (_t * 3.2) + _up * (0.25 * math.sin(_f * 0.5)); _d.keyframe_insert('location', frame=_f)
    _d.scale = (1.6, 1.6, 1.6); _d.keyframe_insert('scale', frame=_f)
L.vis(_d, [(1800, 1900)])
# r11 (row 10): the torso cards carry a baked 12 % cylinder falloff lit on the texture's right; mirror the card where the shot's key is on the other side
_flip = 0
for o_ in list(bpy.data.objects):
    if o_.type != 'MESH' or not ('_btop' in o_.name or '_body_' in o_.name) or o_.name.endswith('_SHW') or o_.get('chr_shw'): continue
    n_ = o_.name[:3]
    if n_ not in SH: continue
    a_, b_ = SH[n_]; sc.frame_set((a_ + b_) // 2); cm_ = bpy.data.objects['cam_' + n_]; c_ = o_.matrix_world.translation.copy()
    if n_ in ('S05', 'S07', 'S17'):
        su_ = bpy.data.objects['sunQ' if n_ != 'S17' else 'sunX']; kp_ = c_ - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
    else:
        k_ = bpy.data.objects.get(ROOMK.get(n_, 'P') + '_key'); kp_ = k_.matrix_world.translation if k_ else c_ + Vector((3, 0, 3))
    p0 = _w2c(sc, cm_, c_); pk = _w2c(sc, cm_, kp_); px_ = _w2c(sc, cm_, c_ + o_.matrix_world.to_3x3() @ Vector((1, 0, 0)))
    keyright = (pk.x > p0.x) if pk.z > 0 else (pk.x < p0.x); texright = px_.x > p0.x
    if keyright != texright: o_.scale.x *= -1; _flip += 1
print('TORSO_FLIP', _flip)
# r11 (row 19): per-head skin trim from the last look check (object colour multiplies the head emission; 1 = unchanged)
SKC = {'S02_aunt': (0.78, 0.78, 0.78), 'S04_aunt': (0.85, 0.85, 0.85), 'S04_niece': (0.85, 0.85, 0.85), 'S06_nephew': (0.85, 0.85, 0.85), 'S08_aunt': (0.85, 0.83, 0.82), 'S08_helper': (0.85, 0.83, 0.82), 'S08_state': (0.85, 0.83, 0.82), 'S16_inventor': (0.82, 0.82, 0.82)}   # r12: faces that clipped to white (AgX shoulder) are dimmed so their peach reads
for o_ in bpy.data.objects:
    for k_, c_ in SKC.items():
        if o_.name.startswith(k_ + '_d_'): o_.color = (*c_, 1)
sc.render.use_compositing = True
print('STICKER_RIM objects', npi)
sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5   # r4b: whips and portals blur like Rick's (#14 f150 speed smear)
sc.cycles.samples = 4; sc.cycles.transparent_max_bounces = 8; sc.cycles.diffuse_bounces = 1; sc.cycles.max_bounces = 3
# r29 (verifier rows 18/11: S09 rage face and S02 aunt face split by a hard vertical shadow; port of Amsterdam r5): a twin stands at its
# character's root turned to the light, so half of it sat between the light and the character's own cards. Light linking per shadow light:
# the original lights everything EXCEPT character cards; a copy lights ONLY character cards and the twins never block it.
_chrc = bpy.data.collections.new('LL_chr_cards'); _twc = bpy.data.collections.new('LL_twins')
for c_ in bpy.data.collections:
    if not c_.name.startswith('CHR_'): continue
    for o_ in c_.all_objects:
        if o_.type != 'MESH' or o_.get('chr_shw') or o_.name.endswith('_SHW') or o_.name.endswith('_shadow'): continue
        if o_.name not in _chrc.objects: _chrc.objects.link(o_)
for o_ in bpy.data.objects:
    if o_.type == 'MESH' and (o_.get('chr_shw') or o_.name.endswith('_SHW')) and o_.name not in _twc.objects: _twc.objects.link(o_)
for k_ in _chrc.collection_objects: k_.light_linking.link_state = 'EXCLUDE'
_chri = bpy.data.collections.new('LL_chr_only')
for o_ in _chrc.objects: _chri.objects.link(o_)
for k_ in _twc.collection_objects: k_.light_linking.link_state = 'EXCLUDE'
_nl = 0
for L_ in [o_ for o_ in bpy.data.objects if o_.type == 'LIGHT' and getattr(o_.data, 'use_shadow', True) and not o_.name.endswith('_CHR')]:
    L2 = L_.copy(); L2.data = L_.data.copy(); L2.name = L_.name + '_CHR'
    for c_ in L_.users_collection: c_.objects.link(L2)
    if L_.data.animation_data and L_.data.animation_data.action:
        L2.data.animation_data_create(); L2.data.animation_data.action = L_.data.animation_data.action
    if L_.animation_data and L_.animation_data.action:
        L2.animation_data_create(); L2.animation_data.action = L_.animation_data.action
    L_.light_linking.receiver_collection = _chrc
    L2.light_linking.receiver_collection = _chri; L2.light_linking.blocker_collection = _twc; _nl += 1
print('LIGHTLINK lights', _nl, 'char cards', len(_chrc.objects), 'twins', len(_twc.objects))
bpy.ops.wm.save_as_mainfile(filepath=os.environ.get('OUTBLEND', '/root/cc/blend/sth.blend')); print('SCENE_OK all')
