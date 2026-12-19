# Salzburg / Silent Night short (wed-salzburg, Wed Dec 9 2026): Blender builder.   blender -b --python scene_slz.py   -> /root/cc/blend/slz.blend
# Built on the Stockholm sth pipeline (lib.py rig + motion library, cast cards, ink, dshadow one-shadow system, compositor ink/rim, kinetic pass).
# Sets (all new): A parsonage study at night (x 0), G schoolroom (x 100), N St Nicholas church interior (x 200), V Alpine village outdoor (x 300,
# dusk / day / night via the per-shot sun), K palace hall (x 400), W ocean crossing (x 500, outdoor), L library-archive (x 600, 1830s and 1995).
import sys, os, math, random, json
sys.path.insert(0, '/root/cc/src')
import bpy, bmesh
from mathutils import Vector
import lib as L
from lib import combo, box, cyl, sph, plane, flat, surf, card_mat, lin, vis, kloc, krot, kscale, empty, cam, char, face, faces, arm, bob, finish, lipsync, turn, look
import dshadow as DS
END = 1785
sc = L.init(END); R = random.Random(9)
WORDS = json.load(open('/root/cc/vo/vo_final.words.json'))   # [[word, start, end], ...] on vo_final.wav (take B, tempo 1.20)
WT = [(w[0], w[1], w[2]) for w in WORDS]
def wf(i): return int(round((WORDS[i][1] + 0.1) * 30))
def we(i): return int(round((WORDS[i][2] + 0.1) * 30))
# shot table: overlaps are dissolves (6 f, rule 435 5-8 f), touching ranges are hard cuts
SH = {'S01': (0, 100), 'S02': (94, 190), 'S03': (184, 250), 'S04': (244, 380), 'S05': (374, 524), 'S06': (518, 600), 'S07': (594, 700),
      'S08': (694, 790), 'S09': (784, 850), 'S10': (844, 946), 'S11': (940, 1076), 'S12': (1070, 1150), 'S13': (1144, 1256),
      'S14': (1250, 1320), 'S15': (1314, 1460), 'S16': (1454, 1590), 'S17': (1584, END)}
sc['shots'] = json.dumps(SH)
LENS = {'S01': 40, 'S02': 34, 'S03': 44, 'S04': 28, 'S05': 32, 'S06': 36, 'S07': 28, 'S08': 32, 'S09': 44, 'S10': 26, 'S11': 30, 'S12': 26,
        'S13': 28, 'S14': 44, 'S15': 32, 'S16': 34, 'S17': 28}
for n in SH: cam(n, LENS[n], 8.0)
def S(n): return SH[n]
def C(n): return L.chr_coll(n)
PATHS = {}
def path(n, keys): PATHS.setdefault(n, []).extend(keys)
ALL = []; COMBOS = []; WALKS = []
def char_on(inst, kind, shot, loc, rng, face0=None, arms=('arm', 'arm'), walker=False, scale=1.0):
    ch = char(inst, kind, shot, loc, rng, face0, arms=arms, walker=walker, scale=scale); ALL.append(ch); return ch
def drift_faces(ch, f0, f1, pool, seed, step=(20, 38)):
    rr = random.Random(seed); f = f0; seq = []
    while f < f1: seq.append((f, rr.choice(pool))); f += rr.randint(*step)
    faces(ch, seq)
WINSKY = 'sky_night'   # every interior is Christmas Eve / night: the window shows the starry sky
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
        if horiz: s_ = card(nm + '_sky', (along, cy + off, (z0 + z1) / 2), ww + 0.4, z1 - z0 + 0.4, WINSKY, emit=1.4)
        else:
            s_ = card(nm + '_sky', (cx + (off if cx > px else -off), along, (z0 + z1) / 2), ww + 0.4, z1 - z0 + 0.4, WINSKY, emit=1.4, rotz=math.pi / 2)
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
def building(n, x, y, w_, h_, img, depth=6.0, emit=0.22, roof=(150, 90, 70)):
    yb = y + depth / 2
    box(n + '_blk', (x, yb, h_ / 2), (w_, depth, h_), flat(n + '_wall', lin((200, 170, 140)), 0.9), bv=0.02)
    o = card(n + '_fac', (x, y - 0.012, h_ / 2), w_, h_, img, emit=emit)
    box(n + '_corn', (x, y - 0.12, h_ + 0.12), (w_ + 0.2, 0.36, 0.24), flat('cornice', lin((226, 210, 180)), 0.8), bv=0.02)
    box(n + '_roof', (x, yb, h_ + 0.32), (w_, depth, 0.2), flat('roof' + str(roof[0]), lin(roof), 0.9), bv=0.02); return o
# ======================= world + the outdoor suns (interiors are closed boxes, so the sun never enters them) =======================
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
BG.inputs['Color'].default_value = (*lin((120, 140, 196)), 1); BG.inputs['Strength'].default_value = 0.45
_wn = w.node_tree.nodes; _wl = w.node_tree.links; _tc = _wn.new('ShaderNodeTexCoord')
_cr = _wn.new('ShaderNodeValToRGB'); _sxw = _wn.new('ShaderNodeSeparateXYZ'); _wl.new(_tc.outputs['Window'], _sxw.inputs[0]); _wl.new(_sxw.outputs['Y'], _cr.inputs['Fac']); _e = _cr.color_ramp.elements
_e[0].position = 0.6; _e[0].color = (*lin((150, 120, 170)), 1); _e[1].position = 1.0; _e[1].color = (*lin((24, 34, 96)), 1)
_m = _e.new(0.8); _m.color = (*lin((60, 70, 140)), 1)
_bg2 = _wn.new('ShaderNodeBackground'); _wl.new(_cr.outputs['Color'], _bg2.inputs['Color']); _bg2.inputs['Strength'].default_value = 1.0
_lp = _wn.new('ShaderNodeLightPath'); _mx = _wn.new('ShaderNodeMixShader'); _wl.new(_lp.outputs['Is Camera Ray'], _mx.inputs['Fac'])
_wl.new(BG.outputs[0], _mx.inputs[1]); _wl.new(_bg2.outputs[0], _mx.inputs[2]); _wl.new(_mx.outputs[0], _wn['World Output'].inputs['Surface'])
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(60), 0, math.radians(-70))); SUNV = bpy.context.object; SUNV.name = 'sunV'; SUNV.data.angle = math.radians(1.5)
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(45), 0, math.radians(-60))); SUNW = bpy.context.object; SUNW.name = 'sunW'; SUNW.data.angle = math.radians(1.2); SUNW.data.color = (1.0, 0.94, 0.84)
# per-shot sun states [INFERRED looks]: S04 dusk (low warm), S10 next day (morning), S13/S17 Christmas night (cool moon key, warm lit windows); W ocean day
SUNSTATE = {'S04': (72, -62, 3.8, (1.0, 0.72, 0.5)), 'S10': (52, -75, 5.2, (1.0, 0.94, 0.84)), 'S13': (48, -55, 2.6, (0.72, 0.8, 1.0)), 'S17': (46, -72, 2.8, (0.74, 0.82, 1.0))}
for o_ in (SUNV, SUNW):
    o_.data.energy = 0.0; o_.data.keyframe_insert('energy', frame=0)
for n_, (el, az, en, co) in SUNSTATE.items():
    f_ = SH[n_][0] - 6
    SUNV.rotation_euler = (math.radians(el), 0, math.radians(az)); SUNV.keyframe_insert('rotation_euler', frame=f_)
    SUNV.data.energy = en; SUNV.data.keyframe_insert('energy', frame=f_); SUNV.data.color = co; SUNV.data.keyframe_insert('color', frame=f_)
    SUNV.data.energy = 0.0; SUNV.data.keyframe_insert('energy', frame=SH[n_][1] + 6)
SUNW.data.energy = 5.0; SUNW.data.keyframe_insert('energy', frame=SH['S12'][0] - 6); SUNW.data.energy = 0.0; SUNW.data.keyframe_insert('energy', frame=SH['S12'][1] + 6)
for o_ in (SUNV, SUNW):
    for ad in (o_.animation_data, o_.data.animation_data):
        if ad and ad.action:
            for fc in ad.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
def SUN_OF(shot): return SUNW if shot == 'S12' else SUNV
OUTDOOR = ('S04', 'S10', 'S12', 'S13', 'S17')
def sun_dir(shot):
    sc.frame_set((SH[shot][0] + SH[shot][1]) // 2); su = SUN_OF(shot); return su.matrix_world.to_quaternion() @ Vector((0, 0, -1))
WOOD = flat('wood', lin((150, 104, 66)), 0.8); DWOOD = flat('dwood', lin((104, 70, 46)), 0.8)
def candle(n, loc, h=0.22, coll=None, flame=True):
    cyl(n, (loc[0], loc[1], loc[2] + h / 2), 0.025, h, flat('candlewax', lin((246, 238, 214)), 0.6), v=12, coll=coll)
    if flame:
        f_ = sph(n + '_flame', (loc[0], loc[1], loc[2] + h + 0.035), 0.022, flat('flame', lin((255, 200, 90)), 0.5, emit=6.0), sc_=(1, 1, 1.8), coll=coll); f_['noink'] = 1; f_.visible_shadow = False
        return f_
def guitar(n, loc, coll=None, rot=(0, 0, 0), s=1.0):
    """3D parlour guitar [INFERRED build]: two lobes + waist (flattened spheres), dark sound hole, neck box, head; honey top, inked by the hull pass"""
    T_ = flat('guitartop', lin((226, 170, 90)), 0.4); N_ = flat('guitarneck', lin((120, 78, 46)), 0.6)
    root = empty(n, loc, coll=coll); root.rotation_euler = rot; root.scale = (s, s, s)
    for nm, z, r in (('lo', 0.0, 0.19), ('hi', 0.24, 0.145)):
        o = sph(f'{n}_{nm}', (0, 0, 0), r, T_, sc_=(1, 0.28, 1), coll=coll); o.parent = root; o.location = (0, 0, z)
    hole = cyl(f'{n}_hole', (0, 0, 0), 0.055, 0.02, flat('ghole', lin((40, 28, 24)), 0.9), v=16, coll=coll, rot=(math.pi / 2, 0, 0)); hole.parent = root; hole.location = (0, -0.055, 0.12)
    nk = box(f'{n}_neck', (0, 0, 0), (0.05, 0.03, 0.42), N_, coll=coll, bv=0.005); nk.parent = root; nk.location = (0, -0.01, 0.56)
    hd = box(f'{n}_head', (0, 0, 0), (0.08, 0.035, 0.12), N_, coll=coll, bv=0.01); hd.parent = root; hd.location = (0, -0.01, 0.82)
    for k in range(6):
        st = box(f'{n}_str{k}', (0, 0, 0), (0.003, 0.003, 0.72), flat('gstring', lin((240, 236, 226)), 0.3), coll=coll, bv=0); st.parent = root; st.location = (-0.0125 + k * 0.005, -0.03, 0.42); st['noink'] = 1
    return root
# ======================= SET A: parsonage study at night (x=0): desk, candle lamp key, wall clock, 1818 calendar, window with stars =======================
AX = 0
room(AX, 6.0, 6.0, 3.0, surf('wp_parson', 'wp_parson', (2, 2)), surf('wood_slz', 'wood_slz', (1.4, 1.4)), win=('R', 0.6, 1.6, 0.9, 2.4), ceil_col=(180, 170, 150))
KEY_A = spot_at('A_key', (AX + 1.6, 0.2, 2.2), (AX + 0.2, 1.0, 0.6), 2200, col=(1.0, 0.78, 0.5), angle=80)   # key = the desk's oil lamp side (rule 429 visible key)
plight('A_fill', (AX - 1.0, -2.4, 2.4), 120, (0.78, 0.84, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
table('A_desk', (AX + 0.3, 1.3), 1.8, 0.9)
chair('A_chair', (AX + 0.1, 2.1))
box('A_shelf', (AX - 2.2, 2.75, 1.4), (1.4, 0.4, 2.8), surf('shelf', 'shelf', (1, 1)), bv=0.02)
cyl('A_lampbase', (AX + 0.95, 1.45, 0.82), 0.08, 0.05, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=20)
cyl('A_lampglass', (AX + 0.95, 1.45, 1.0), 0.07, 0.26, flat('lampglassA', lin((255, 214, 140)), 0.3, emit=3.5), v=20, r2=0.05)
plight('A_lamppool', (AX + 0.95, 1.45, 0.98), 45, (1.0, 0.75, 0.45), 0.05, 'POINT', shadow=False)
candle('A_candle', (AX - 0.35, 1.5, 0.79))
POEM_A = plane('A_poem', (AX + 0.2, 1.15, 0.795), 0.30, 0.41, card_mat('poem0', 'poem0', emit=0.3), horiz=True); POEM_A['noink'] = 1; POEM_A.rotation_euler = (0, 0, math.radians(-6))
CLK = card('A_clock', (AX + 1.6, 2.88, 2.05), 0.46, 0.46, 'clock', emit=0.35, ink=True)
CH_H = box('A_clock_h', (AX + 1.6, 2.86, 2.05), (0.02, 0.01, 0.13), flat('clockhand', lin((40, 28, 36)), 0.8), bv=0); CH_M = box('A_clock_m', (AX + 1.6, 2.855, 2.05), (0.014, 0.01, 0.19), flat('clockhand', lin((40, 28, 36)), 0.8), bv=0)
for o_ in (CH_H, CH_M): o_.rotation_mode = 'XYZ'
def clock_at(f, hours, mins):   # hands pivot at the centre: offset along local z by half length, rotate about y
    for o_, ang, ln in ((CH_H, (hours % 12 + mins / 60) * 30, 0.13), (CH_M, mins * 6, 0.19)):
        a = math.radians(ang); o_.location = (AX + 1.6 + math.sin(a) * ln / 2, o_.location.y, 2.05 + math.cos(a) * ln / 2); o_.rotation_euler = (0, a, 0)
        o_.keyframe_insert('location', frame=f); o_.keyframe_insert('rotation_euler', frame=f)
clock_at(0, 10, 50); clock_at(190, 10, 58)   # the minute hand creeps toward midnight through S01-S02
CAL_A = frame_pic('A_cal', (AX - 0.6, 2.88, 1.9), 0.34, 0.42, 'cal1818', frame_col=(110, 76, 44))
T_A = DS.lamp_target(KEY_A, 'SHT_A')
# ======================= SET G: schoolroom (x=100): teacher's desk, blackboard, schoolhouse clock, harmonium-free (no organ claims) =======================
GX = 100
room(GX, 6.5, 6.0, 3.0, surf('school_wall', 'school_wall', (2, 2)), surf('wood_dark', 'wood_dark', (1.4, 1.4)), win=('L', 0.4, 1.6, 0.9, 2.4))
KEY_G = spot_at('G_key', (GX - 2.0, 0.4, 2.3), (GX + 0.2, 1.1, 0.5), 2200, col=(1.0, 0.8, 0.55), angle=80)
plight('G_fill', (GX + 1.5, -2.4, 2.4), 110, (0.8, 0.86, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
table('G_desk', (GX + 0.2, 1.4), 1.7, 0.85)
box('G_board', (GX - 1.2, 2.92, 1.6), (2.2, 0.06, 1.1), flat('board', lin((40, 70, 56)), 0.8), bv=0.01)
box('G_boardfr', (GX - 1.2, 2.95, 1.6), (2.36, 0.04, 1.26), DWOOD, bv=0.01)
for k in range(3): box(f'G_bench{k}', (GX - 1.8 + k * 1.0, -0.3, 0.42), (0.8, 0.35, 0.06), WOOD, bv=0.01)
candle('G_candle', (GX + 0.85, 1.5, 0.79)); candle('G_candle2', (GX + 0.65, 1.62, 0.79), h=0.16)
SHEET_G = plane('G_sheet', (GX + 0.15, 1.25, 0.795), 0.30, 0.41, card_mat('poem_blank', 'poem_blank', emit=0.3), horiz=True); SHEET_G['noink'] = 1
SHEET_G2 = plane('G_sheet2', (GX + 0.15, 1.25, 0.796), 0.30, 0.41, card_mat('poem_notes', 'poem_notes', emit=0.3), horiz=True); SHEET_G2['noink'] = 1
CLK_G = card('G_clock', (GX + 1.7, 2.88, 2.1), 0.44, 0.44, 'clock', emit=0.35, ink=True)
GH = box('G_clock_h', (GX + 1.7, 2.86, 2.1), (0.02, 0.01, 0.12), flat('clockhand', lin((40, 28, 36)), 0.8), bv=0); GM = box('G_clock_m', (GX + 1.7, 2.855, 2.1), (0.014, 0.01, 0.18), flat('clockhand', lin((40, 28, 36)), 0.8), bv=0)
def gclock_at(f, hours, mins):
    for o_, ang, ln in ((GH, (hours % 12 + mins / 60) * 30, 0.12), (GM, mins * 6, 0.18)):
        a = math.radians(ang); o_.location = (GX + 1.7 + math.sin(a) * ln / 2, o_.location.y, 2.1 + math.cos(a) * ln / 2); o_.rotation_euler = (0, a, 0)
        o_.keyframe_insert('location', frame=f); o_.keyframe_insert('rotation_euler', frame=f)
T_G = DS.lamp_target(KEY_G, 'SHT_G')
# ======================= SET N: St Nicholas church interior at midnight (x=200): nave, pews, altar with candles, arched night windows, choir rail =======================
NX = 200
room(NX, 9.0, 9.0, 5.2, surf('church_wall', 'church_wall', (2, 2)), surf('flag_slz', 'flag_slz', (2, 2)), ceil_col=(200, 190, 170))
KEY_N = spot_at('N_key', (NX + 2.6, 2.6, 4.4), (NX - 0.2, 0.6, 0.4), 3600, col=(1.0, 0.8, 0.52), angle=90)   # key = the altar candle crown (visible, upper right)
plight('N_fill', (NX - 2.0, -3.6, 3.4), 160, (0.76, 0.82, 1.0), 4.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
box('N_altar', (NX, 3.7, 0.5), (2.0, 0.8, 1.0), flat('altarstone', lin((226, 214, 190)), 0.7), bv=0.03)
card('N_altarcloth', (NX, 3.29, 0.52), 1.8, 0.8, 'altar_cloth', emit=0.3, ink=True)
for k, x in enumerate((-0.7, -0.35, 0.35, 0.7)): candle(f'N_altcand{k}', (NX + x, 3.6, 1.0), h=0.36)
for k, x in enumerate((-3.0, 3.0)):
    wn_ = card(f'N_win{k}', (NX + x, 4.38, 2.9), 1.0, 2.0, 'win_night', emit=0.9, ink=True)
for k in range(4):   # pews: two blocks of benches facing the altar (+y)
    for sx in (-1, 1):
        box(f'N_pew{k}{sx}', (NX + sx * 1.7, 1.4 - k * 1.1, 0.45), (2.3, 0.45, 0.08), DWOOD, bv=0.01)
        box(f'N_pewb{k}{sx}', (NX + sx * 1.7, 1.62 - k * 1.1, 0.75), (2.3, 0.08, 0.6), DWOOD, bv=0.01)
box('N_rail', (NX + 2.9, 2.4, 0.55), (1.8, 0.08, 1.1), WOOD, bv=0.01)   # choir rail, right of the altar
cyl('N_chand', (NX, 1.0, 4.2), 0.6, 0.06, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=24)
for k in range(8):
    a_ = k * math.pi / 4; candle(f'N_ch{k}', (NX + 0.55 * math.cos(a_), 1.0 + 0.55 * math.sin(a_), 4.23), h=0.12)
card('N_sign', (NX, 4.36, 4.2), 2.4, 0.45, 'sign_church', emit=0.45, ink=True)
GUIT_N = guitar('N_guitar', (NX + 0.9, 1.0, 0.55), rot=(math.radians(-14), 0, math.radians(8)))   # leaning on the front pew end in S05
T_N = DS.lamp_target(KEY_N, 'SHT_N')
# ======================= SET V: Alpine village (x=300), outdoor: lane, houses with lit windows, schoolhouse, church tower, signpost, mountains =======================
VX = 300
box('V_ground', (VX, 0, -0.05), (120, 80, 0.1), surf('frost_ground', 'frost_ground', (6, 6)), bv=0)['noink'] = 1
box('V_lane', (VX, 0.2, -0.02), (120, 3.4, 0.06), surf('cobbles_slz', 'cobbles_slz', (3, 3)), bv=0)['noink'] = 1
for i, x in enumerate([-15, -9, 9, 15, -21, 21]): building(f'V_h{i}', VX + x, 5.4, 5.6, 7.5 + (i % 2) * 1.2, f'facV{i % 5}', depth=5.0, roof=(120, 60, 50))
for i, x in enumerate([-16, -8, 2, 12]): building(f'V_n{i}', VX + x, -9.5, 5.6, 7.0, f'facV{(i + 2) % 5}', depth=5.0, roof=(110, 56, 46)).rotation_euler = (0, 0, math.pi)
# schoolhouse (left) with SCHULE sign and door; church (right) with onion-dome tower
building('V_school', VX - 3.2, 5.4, 5.0, 6.0, 'facV2', depth=5.0, roof=(130, 70, 54))
card('V_schoolsign', (VX - 3.2, 5.36, 3.1), 1.6, 0.42, 'sign_schule', emit=0.45, ink=True)
box('V_schooldoor', (VX - 3.2, 5.39, 1.1), (1.1, 0.06, 2.2), flat('door', lin((96, 60, 40)), 0.7), bv=0.01)
building('V_church', VX + 3.4, 5.4, 5.6, 7.0, 'facV0', depth=6.0, roof=(80, 70, 70))
box('V_tower', (VX + 5.0, 7.0, 6.5), (1.8, 1.8, 13.0), flat('towerwall', lin((236, 228, 210)), 0.8), bv=0.03)
sph('V_dome', (VX + 5.0, 7.0, 13.6), 1.05, flat('dome', lin((70, 110, 90)), 0.5), sc_=(1, 1, 1.25))
cyl('V_spire', (VX + 5.0, 7.0, 15.0), 0.18, 1.4, flat('dome', lin((70, 110, 90)), 0.5), v=12, r2=0.02)
card('V_clockface', (VX + 5.0, 6.09, 10.5), 1.0, 1.0, 'clock', emit=0.4, ink=True)
# signpost: ARNSDORF 3 km (sourced: Mohr walked about 3 km) and ZILLERTAL (the organ builder's valley)
cyl('V_post', (VX - 6.4, 1.9, 1.2), 0.06, 2.4, DWOOD, v=10)
card('V_sign_arn', (VX - 5.9, 1.86, 2.1), 1.3, 0.33, 'sign_arnsdorf', emit=0.4, ink=True)
card('V_sign_zil', (VX - 6.9, 1.86, 1.7), 1.3, 0.33, 'sign_ziller', emit=0.4, ink=True)   # r1: was rotated pi -> text read mirrored from the S10 camera
for i, x in enumerate([-12, -5, 5, 12]):
    cyl(f'V_lamp{i}', (VX + x, 2.4, 1.6), 0.05, 3.2, flat('iron', lin((52, 62, 58)), 0.6), v=10)
    box(f'V_lampc{i}', (VX + x, 2.4, 3.3), (0.28, 0.28, 0.36), flat('lampglassV', lin((255, 214, 140)), 0.4, emit=2.5), bv=0.02)
# Christmas market (payoff, S17): two wooden stalls with lights, a small tree, the poster on an easel
for k, x in enumerate((-2.2, 2.4)):
    box(f'V_stall{k}', (VX + x, 3.4, 1.0), (1.8, 1.0, 2.0), WOOD, bv=0.02); box(f'V_stallroof{k}', (VX + x, 3.3, 2.15), (2.1, 1.3, 0.14), flat('stallroof', lin((170, 50, 50)), 0.7), bv=0.02)
    for j in range(7): sph(f'V_bulb{k}{j}', (VX + x - 0.9 + j * 0.3, 2.66, 2.0), 0.035, flat('bulb', lin((255, 220, 140)), 0.4, emit=4.0))
cyl('V_tree', (VX + 0.2, 4.6, 1.5), 1.0, 3.0, flat('fir', lin((50, 110, 70)), 0.8), v=14, r2=0.02)
for j in range(12): sph(f'V_orn{j}', (VX + 0.2 + 0.55 * math.cos(j * 2.4) * (1 - j / 14), 4.6 - 0.55 * math.sin(j * 2.4) * (1 - j / 14) - 0.25, 0.4 + j * 0.2), 0.05, flat(f'orn{j % 3}', lin([(220, 60, 60), (240, 200, 80), (240, 240, 240)][j % 3]), 0.3, emit=1.0))
EASEL = flat('easel', lin((120, 80, 46)), 0.7)
EZX, EZY = VX + 1.4, 1.5
for sx in (-1, 1): box(f'V_easel_leg{sx}', (EZX + sx * 0.32, EZY + 0.08, 0.85), (0.05, 0.05, 1.7), EASEL, bv=0.005).rotation_euler = (math.radians(-8), math.radians(sx * 9), 0)
box('V_easel_ledge', (EZX, EZY, 0.62), (0.8, 0.1, 0.04), EASEL, bv=0.005)
POSTER_IMG = '/root/cc/tex/poster_salzburg.png' if os.path.exists('/root/cc/tex/poster_salzburg.png') else None
pw, ph = 0.70, 1.05   # 1024x1536 poster at 2:3
PST = plane('V_poster', (EZX, EZY - 0.06, 0.64 + ph / 2 + 0.02), pw, ph, card_mat('poster', POSTER_IMG or 'sky_dusk', emit=0.55), coll=L.C_NOI, face='-Y'); PST['noink'] = 1
PST.rotation_euler = (math.radians(-8), 0, 0)
box('V_poster_back', (EZX, EZY - 0.035, 0.64 + ph / 2 + 0.02), (pw + 0.04, 0.02, ph + 0.04), flat('posterback', lin((60, 50, 44)), 0.8), bv=0).rotation_euler = (math.radians(-8), 0, 0)
vis(PST, [SH['S17']]); 
for o_ in [o for o in bpy.data.objects if o.name.startswith(('V_stall', 'V_bulb', 'V_tree', 'V_orn', 'V_easel', 'V_poster'))]: vis(o_, [SH['S17']])
mt = card('V_mtn', (VX, 60, 12), 170, 42, 'mtn_dusk', emit=0.8); mt.visible_shadow = False
mtn = card('V_mtnN', (VX, 59.5, 12), 170, 42, 'mtn_night', emit=0.8); mtn.visible_shadow = False
vis(mt, [SH['S04'], SH['S10']]); vis(mtn, [SH['S13'], SH['S17']])
skv = card('V_sky', (VX, 70, 22), 220, 80, 'sky_dusk', emit=1.0); skv.visible_shadow = False; skv['fly'] = 1
skn = card('V_skyN', (VX, 69.5, 22), 220, 80, 'sky_night', emit=1.0); skn.visible_shadow = False; skn['fly'] = 1
vis(skv, [SH['S04'], SH['S10']]); vis(skn, [SH['S13'], SH['S17']])
T_SUNV = DS.sun_target(SUNV)
# ======================= SET K: palace hall (x=400): two thrones, red wallpaper, chandelier key, checker marble floor =======================
KX = 400
room(KX, 9.0, 7.0, 4.4, surf('wp_palace', 'wp_palace', (2, 2)), surf('marble', 'marble', (3, 3)), ceil_col=(236, 220, 190))
KEY_K = spot_at('K_key', (KX - 1.6, 0.6, 3.9), (KX + 0.4, 1.4, 0.4), 3200, col=(1.0, 0.86, 0.62), angle=90)
plight('K_fill', (KX + 2.0, -2.8, 3.2), 460, (0.84, 0.86, 1.0), 4.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
plight('K_bounce', (KX, -0.6, 4.2), 900, (1.0, 0.9, 0.74), 5.0, 'AREA', shadow=False)   # r1 fix: the near floor read black (key cone and fill both miss it); soft overhead chandelier bounce, no shadow
GOLD = flat('gold', lin((214, 170, 70)), 0.3, metal=0.5); RED = flat('velvet', lin((150, 30, 44)), 0.8)
for k, x in enumerate((-0.9, 0.9)):
    box(f'K_throneseat{k}', (KX + x, 2.6, 0.5), (0.8, 0.7, 0.16), RED, bv=0.03); box(f'K_throneback{k}', (KX + x, 2.95, 1.2), (0.85, 0.14, 1.5), GOLD, bv=0.04)
    box(f'K_thronebackv{k}', (KX + x, 2.87, 1.15), (0.6, 0.04, 1.1), RED, bv=0.02)
box('K_dais', (KX, 2.7, 0.08), (3.4, 1.6, 0.16), RED, bv=0.02)
cyl('K_chand', (KX - 1.6, 0.6, 3.8), 0.5, 0.08, GOLD, v=20)
for k in range(8): candle(f'K_ch{k}', (KX - 1.6 + 0.45 * math.cos(k * math.pi / 4), 0.6 + 0.45 * math.sin(k * math.pi / 4), 3.84), h=0.12)
T_K = DS.lamp_target(KEY_K, 'SHT_K')
# ======================= SET W: ocean crossing (x=500), outdoor day: sea plane, a sailing ship, NEW YORK 1839 harbour sign + low skyline =======================
WX = 500
box('W_sea', (WX, 0, -0.05), (300, 300, 0.1), surf('sea', 'sea', (12, 12)), bv=0)['noink'] = 1
SHIP = empty('W_ship', (WX - 6, 6, 0))
HULL = flat('hull', lin((110, 64, 44)), 0.7); SAIL = flat('sail', lin((246, 240, 224)), 0.8)
for nm, c_, s_ in (('hull', (0, 0, 0.6), (7.0, 1.8, 1.2)), ('deck', (0, 0, 1.25), (6.6, 1.6, 0.1)), ('stern', (-2.9, 0, 1.7), (1.2, 1.7, 0.9))):
    o = box(f'W_{nm}', c_, s_, HULL, bv=0.08); o.parent = SHIP
for k, x in enumerate((-1.4, 1.3)):
    m_ = cyl(f'W_mast{k}', (x, 0, 4.0), 0.09, 5.6, DWOOD, v=10); m_.parent = SHIP
    for j, (z, wd) in enumerate(((3.0, 2.6), (4.8, 2.0))):
        sl = box(f'W_sail{k}{j}', (x + 0.05, 0, z), (0.06, wd, 1.5), SAIL, bv=0.02); sl.parent = SHIP; sl.rotation_euler = (0, 0, math.pi / 2); sl.scale = (1, 1, 1)
fl = card('W_flag', (0, 0, 0), 0.9, 0.5, 'fx_notes', emit=0.6, ink=True); fl.parent = SHIP; fl.location = (1.3, 0, 7.2)   # the song on the masthead pennant (gag flag)
kloc(SHIP, SH['S12'][0], (WX - 7, 6, 0)); kloc(SHIP, SH['S12'][1], (WX + 3, 6, 0))
for o_ in (SHIP,):
    for fc in o_.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
for i, x in enumerate((8, 14, 20, 26)): building(f'W_ny{i}', WX + x, 16.0, 5.0, 8.0 + i % 2 * 2, f'facN{i % 3}', depth=4.0, roof=(90, 70, 60))
box('W_dock', (WX + 15, 12.4, 0.3), (24, 3.0, 0.6), WOOD, bv=0.02)
card('W_nysign', (WX + 12, 13.9, 2.6), 4.4, 0.83, 'sign_ny', emit=0.5, ink=True)
skw = card('W_sky', (WX, 90, 24), 300, 90, 'sky_sea', emit=1.0); skw.visible_shadow = False; skw['fly'] = 1
T_SUNW = DS.sun_target(SUNW)
# ======================= SET L: library / archive (x=600): bookshelves, reading desk, a white plaster bust on a plinth, archive boxes, calendar 1995 =======================
LX = 600
room(LX, 7.0, 6.0, 3.2, surf('wp_shop', 'wp_shop', (2, 2)), surf('wood_slz', 'wood_slz', (1.4, 1.4)), win=('L', 0.4, 1.6, 0.9, 2.4))
KEY_L = spot_at('L_key', (LX - 2.0, 0.4, 2.4), (LX + 0.3, 1.2, 0.5), 2400, col=(1.0, 0.84, 0.6), angle=80)
plight('L_fill', (LX + 1.6, -2.4, 2.5), 400, (0.82, 0.86, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
plight('L_bounce', (LX, -0.6, 3.0), 700, (1.0, 0.9, 0.74), 4.0, 'AREA', shadow=False)   # r1 fix: near floor read black
for k, x in enumerate((-2.4, -0.8, 0.8, 2.4)): box(f'L_shelf{k}', (LX + x, 2.75, 1.5), (1.5, 0.4, 3.0), surf('shelf', 'shelf', (1, 1)), bv=0.02)
table('L_desk', (LX + 0.3, 1.2), 1.8, 0.9)
box('L_plinth', (LX - 1.6, 1.6, 0.55), (0.45, 0.45, 1.1), flat('plinth', lin((226, 220, 206)), 0.7), bv=0.02)
BUST = sph('L_bust', (LX - 1.6, 1.6, 1.38), 0.2, flat('plaster', lin((240, 236, 226)), 0.6), sc_=(0.85, 0.85, 1.05))
sph('L_bustsh', (LX - 1.6, 1.6, 1.16), 0.24, flat('plaster', lin((240, 236, 226)), 0.6), sc_=(1.3, 0.8, 0.45))
for sx in (-1, 1): sph(f'L_bustcurl{sx}', (LX - 1.6 + sx * 0.16, 1.6, 1.42), 0.07, flat('plaster', lin((240, 236, 226)), 0.6))
card('L_bustsign', (LX - 1.6, 1.37, 0.95), 0.4, 0.1, 'sign_mozart', emit=0.4, ink=True)
SHEET_L = plane('L_sheet', (LX + 0.25, 1.0, 0.795), 0.30, 0.41, card_mat('sheet_q', 'sheet_q', emit=0.3), horiz=True); SHEET_L['noink'] = 1
MAN_L = plane('L_manuscript', (LX + 0.25, 1.0, 0.796), 0.30, 0.41, card_mat('manuscript', 'manuscript', emit=0.3), horiz=True); MAN_L['noink'] = 1
BOXES = []
for k, (x, z) in enumerate(((1.4, 0.2), (1.9, 0.2), (1.65, 0.6), (2.3, 0.2))): BOXES.append(card(f'L_box{k}', (LX + x, 1.9, z + 0.2), 0.5, 0.38, 'box_a' if k % 2 == 0 else 'box_b', emit=0.35, ink=True))
for k, (x, z) in enumerate(((1.4, 0.2), (1.9, 0.2), (1.65, 0.6), (2.3, 0.2))): BOXES.append(box(f'L_boxb{k}', (LX + x, 2.1, z + 0.2), (0.5, 0.4, 0.38), flat('cardboard', lin((186, 156, 112)), 0.9), bv=0.01))
CAL95 = frame_pic('L_cal95', (LX + 1.2, 2.53, 2.0), 0.34, 0.42, 'cal1995', frame_col=(110, 76, 44))
LAMP_L = cyl('L_desklamp', (LX + 0.95, 1.4, 0.95), 0.12, 0.2, flat('lampshadeL', lin((90, 150, 110)), 0.5, emit=2.0), v=20, r2=0.06)
T_L = DS.lamp_target(KEY_L, 'SHT_L')
# era dressing: 1830s (S14-S15) vs 1995 (S16): boxes, calendar and desk lamp only in 1995; bust only in the 1830s shot
for o_ in BOXES + [CAL95, LAMP_L, MAN_L] + [o for o in bpy.data.objects if o.name.startswith('L_cal95')]: vis(o_, [SH['S16']])
for o_ in [o for o in bpy.data.objects if o.name.startswith(('L_bust', 'L_plinth'))]: vis(o_, [SH['S15']])
vis(SHEET_L, [SH['S14']])
# =====================================================================================================================================
SPEED = {'st': 0.096 / 10, 'nm': 0.140 / 8, 'br': 0.186 / 6, 'jog': 0.06, 'sprint': 0.10}
def walk_move(ch, f, name, side, face_, dirv=None):
    WALKS.append((ch, f, name, side, face_)); combo(ch, f, name, side=side, face=face_)
    st = L.MO.COMBOS[name].get('walk_style', name); ev = [e for e in L.MO.COMBOS[name]['events'] if e['ch'] == 'legs']; a, b = f + ev[0]['at'], f + ev[-1]['at']
    r = ch['root']; p0 = tuple(r.location); d = SPEED.get(st, 0.03) * (b - a) * L.HR
    p1 = (p0[0] + dirv[0] * d, p0[1] + dirv[1] * d, p0[2]) if dirv else (p0[0] + side * d, p0[1], p0[2])
    kloc(r, a, p0); kloc(r, b, p1)
    for fc in r.animation_data.action.fcurves:
        if fc.data_path == 'location':
            for kp in fc.keyframe_points:
                if kp.co[0] in (a, b): kp.interpolation = 'LINEAR'
    r.location = p1; return f + max(e['at'] for e in L.MO.COMBOS[name]['events'])
def walk_far(ch, f0, f1, name, side, face_, dirv=None):
    f = f0
    while f < f1 - 4:
        f = walk_move(ch, f, name, side, face_, dirv) + 1
    return f
SHOT_LIGHT = {}
def light(shot, tgt): SHOT_LIGHT[shot] = tgt
import gags as G
# ---- NEW MOVE 'strum' (rule 366: inferred from Rick #08/#22 instrument-playing arms, labelled INFERRED, previewed NEW at Gate 2) ----
# the strumming arm swings 14-36 deg on a 5-6 f cycle with 1-2 f distal lag via Bezier keys (moves every frame, rule 470); the fretting arm
# holds the neck at ~62 deg with a slow 2-3 deg chord-change drift. Guitar = flat card between the torso (y 0) and the arm cards (y -0.006).
STRUMS = []
def guitar_card(ch, f0, f1, side=1):
    g = plane(ch['inst'] + '_guitar', (0, 0, 0), 0.30, 0.75, card_mat('guitar', 'guitar', emit=0.35), coll=C(ch['shot'])); g['noink'] = 1
    g.parent = ch['root']; g.location = (side * 0.04, -0.003, 0.93 * L.HR if hasattr(L, 'HR') else 0.93); g.rotation_euler = (0, math.radians(-52 * side), 0)
    g.visible_shadow = False; vis(g, [(f0, f1)]); return g
def strum(ch, f0, f1, side=1, seed=0):
    rr = random.Random(seed); f = f0; hi = True
    while f <= f1:
        arm(ch, side, f, rr.uniform(30, 36) if hi else rr.uniform(14, 19)); f += rr.choice((5, 6)); hi = not hi
    f = f0
    while f <= f1:
        arm(ch, -side, f, 60 + rr.uniform(-3, 3)); f += rr.randint(18, 30)
    STRUMS.append((ch['inst'], f0, f1))
# ---- S01 (0-100) HOOK: Christmas Eve, the study: macro on the poem by the candle, clock ticks toward midnight; whip up to the young priest ----
s = 'S01'; r = S(s)
fxcard('S01_spark', 'fx_spark', (AX - 0.35, 1.47, 1.05), 1, 14, 0.12, C(s), grow=1.3)   # opener transient: the candle flares at f1 with the hard SFX (rule 457)
pr1 = char_on('S01_priest', 'priest', s, (AX + 0.45, 2.75, 0), r, 'worried', arms=('arm', 'arm_will'))
faces(pr1, [(0, 'worried'), (46, 'nervous'), (74, 'determined')]); COMBOS += [(pr1, 52, 'think_chin', -1, 'nervous')]
path(s, [(0, (AX + 0.22, 0.5, 1.08), (AX + 0.22, 1.25, 0.9), 40), (26, (AX + 0.24, 0.42, 1.14), (AX + 0.24, 1.3, 0.94)),
         (100, (AX + 0.1, -1.9, 1.6), (AX + 0.4, 2.6, 1.35))])
light(s, T_A)
# ---- S02 (94-190) the clock reads nearly eleven; he waves the poem: no tune, no song ----
s = 'S02'; r = S(s)
pr2 = char_on('S02_priest', 'priest', s, (AX + 0.0, 1.7, 0), r, 'nervous', arms=('arm', 'arm_will'))
faces(pr2, [(94, 'nervous'), (120, 'worried'), (150, 'sigh'), (172, 'determined')])
COMBOS += [(pr2, 104, 'look_back_shrug', 1, 'worried'), (pr2, 150, 'tilt_talk', -1, 'sigh')]
look(pr2, 112, 'worried', 2)
path(s, [(94, (AX + 1.2, -1.6, 1.7), (AX + 0.4, 1.8, 1.4)), (190, (AX + 0.6, -1.3, 1.55), (AX + 0.3, 1.8, 1.35))])
light(s, T_A)
# ---- S03 (184-250) 'You see, the poem had no tune.' insert: the poem beside an empty music staff; a question mark pops (gag 1) ----
s = 'S03'; r = S(s)
SHEET3 = plane('S03_sheet', (AX + 0.2, 1.1, 0.80), 0.30, 0.41, card_mat('poem_blank3', 'poem_blank', emit=0.3), coll=C(s), horiz=True); SHEET3['noink'] = 1
pr3 = char_on('S03_priest', 'priest', s, (AX + 0.65, 2.8, 0), r, 'worried')
faces(pr3, [(184, 'worried'), (210, 'stunned'), (232, 'sigh')]); COMBOS += [(pr3, 200, 'point_out_tilt', -1, 'stunned')]
fxcard('S03_q', 'fx_q', (AX + 0.25, 1.05, 1.2), 214, 30, 0.26, C(s), grow=1.25, rise=0.06)
path(s, [(184, (AX + 0.0, 0.1, 1.6), (AX + 0.3, 1.5, 1.0)), (250, (AX + 0.1, -0.1, 1.7), (AX + 0.35, 1.6, 1.1))])
light(s, T_A)
# ---- S04 (244-380) village at dusk: he hurries past the ARNSDORF 3 km post to the schoolhouse; the teacher opens; the poem changes hands ----
s = 'S04'; r = S(s)
pr4 = char_on('S04_priest', 'priest', s, (VX - 9.0, 1.2, 0.02), r, 'determined', arms=('arm', 'arm_will'))
te4 = char_on('S04_teacher', 'teacher', s, (VX - 3.0, 4.5, 0.02), r, 'surprise')
f4 = walk_far(pr4, 250, 320, 'walk_brisk', 1, 'determined', dirv=(1, 0.45))
faces(pr4, [(320, 'open_smile'), (346, 'determined')]); faces(te4, [(244, 'surprise'), (330, 'skeptical'), (356, 'smile')])
COMBOS += [(te4, 300, 'wave_hello', -1, 'surprise'), (pr4, 326, 'lean_reach', 1, 'open_smile'), (te4, 342, 'lean_reach', -1, 'smile')]   # baton relay (rule 468): he retracts at ~338, she... he reaches at 342
path(s, [(244, (VX - 10.5, -3.8, 1.3), (VX - 8.0, 2.0, 1.8)), (300, (VX - 7.6, -3.6, 1.4), (VX - 5.6, 2.6, 1.7)), (380, (VX - 5.0, -2.6, 1.5), (VX - 3.6, 3.6, 1.6))])
light(s, T_SUNV)
# ---- S05 (374-524) church: the choir man laughs at the guitar ("A guitar? At midnight Mass? Is this a tavern?"), the priest stands by ----
s = 'S05'; r = S(s)
cm5 = char_on('S05_choirman', 'choirman', s, (NX + 0.2, 0.6, 0), r, 'laugh', arms=('arm', 'arm_songbook'))
pr5 = char_on('S05_priest', 'priest', s, (NX + 1.45, 0.75, 0), r, 'worried')
faces(cm5, [(374, 'smug'), (410, 'laugh'), (430, 'smug_grin')]); faces(pr5, [(374, 'worried'), (440, 'sigh'), (500, 'determined')])
lipsync(cm5, WT, wf(54), we(62))
COMBOS += [(cm5, 400, 'laugh_lean_back', 1, 'laugh'), (cm5, 452, 'point_out_tilt', 1, 'smug_grin'), (pr5, 470, 'cross_arms_huff', -1, 'sigh'), (cm5, 498, 'akimbo_scold', -1, 'smug')]
look(pr5, 380, 'worried', -1)
path(s, [(374, (NX + 0.4, -2.6, 1.5), (NX + 0.7, 0.8, 1.35)), (450, (NX + 0.6, -2.2, 1.45), (NX + 0.6, 0.8, 1.35)), (524, (NX + 0.9, -2.0, 1.5), (NX + 0.8, 0.8, 1.3))])
light(s, T_N)
# ---- S06 (518-600) schoolroom: the teacher writes the tune the same day; clock hands race (hours pass), notes fill the staves ----
s = 'S06'; r = S(s)
te6 = char_on('S06_teacher', 'teacher', s, (GX + 0.2, 2.05, 0), r, 'determined', arms=('arm', 'arm_quill'))
faces(te6, [(518, 'determined'), (548, 'proud'), (580, 'happy')]); COMBOS += [(te6, 560, 'eureka_point_up', -1, 'proud')]
for f_ in range(522, 556, 4): arm(te6, 1, f_, 24 + (6 if (f_ // 4) % 2 else 0))   # writing strokes, pen tip on the paper (rule 374)
gclock_at(518, 2, 0); gclock_at(560, 6, 30); gclock_at(600, 9, 40)   # same day: the hands race round the afternoon (no exact hour claimed)
vis(SHEET_G, [(518, 556)]); vis(SHEET_G2, [(557, 600)])
fxcard('S06_notes', 'fx_notes', (GX + 0.3, 1.3, 1.25), 558, 36, 0.32, C(s), grow=1.3, rise=0.15)
path(s, [(518, (GX + 1.3, -1.0, 1.85), (GX + 0.2, 1.5, 1.05)), (600, (GX + 0.8, -0.6, 1.7), (GX + 0.2, 1.5, 1.0))])
light(s, T_G)
# ---- S07 (594-700) MIDNIGHT MASS: the priest strums the guitar, the two men sing; candles glow (relight R1 at the first chord) ----
s = 'S07'; r = S(s)
pr7 = char_on('S07_priest', 'priest', s, (NX - 0.55, 2.3, 0), r, 'content')
te7 = char_on('S07_teacher', 'teacher', s, (NX + 0.55, 2.35, 0), r, 'open_smile', arms=('arm', 'arm_songbook'))
guitar_card(pr7, 594, 700, 1); strum(pr7, 612, 700, 1, seed=7)
faces(pr7, [(594, 'content'), (626, 'open_smile'), (660, 'happy'), (684, 'open_smile')]); faces(te7, [(594, 'open_smile'), (640, 'happy'), (676, 'open_smile')])
COMBOS += [(te7, 650, 'tilt_talk', 1, 'happy')]
fxcard('S07_notes', 'fx_notes', (NX, 2.0, 2.1), 630, 50, 0.4, C(s), grow=1.3, rise=0.3, dx=0.3)
path(s, [(594, (NX - 1.6, -3.4, 2.6), (NX, 2.3, 1.3)), (650, (NX - 0.6, -2.6, 2.0), (NX, 2.3, 1.3)), (700, (NX + 0.4, -2.2, 1.7), (NX, 2.3, 1.3))])
light(s, T_N)
# ---- S08 (694-790) the choir repeats the end of every verse: choir man, two villagers; congregation sways (stagger 2-6 f, rule 464) ----
s = 'S08'; r = S(s)
cm8 = char_on('S08_choirman', 'choirman', s, (NX + 2.3, 2.0, 0), r, 'skeptical', arms=('arm', 'arm_songbook'))
gw8 = char_on('S08_villW', 'guestW', s, (NX + 3.1, 1.8, 0), r, 'open_smile'); gm8 = char_on('S08_villM', 'guestM', s, (NX + 1.6, 1.85, 0), r, 'open_smile')
faces(cm8, [(694, 'skeptical'), (740, 'frown'), (770, 'sigh')]); faces(gw8, [(694, 'open_smile'), (744, 'happy')]); faces(gm8, [(694, 'open_smile'), (748, 'happy')])
COMBOS += [(gw8, 712, 'tilt_talk', -1, 'happy'), (gm8, 716, 'dip_talk', 1, 'happy'), (cm8, 730, 'cross_arms_huff', 1, 'annoyed')]
fxcard('S08_notes', 'fx_notes', (NX + 2.4, 1.6, 2.2), 706, 44, 0.36, C(s), grow=1.3, rise=0.25, dx=-0.2)
path(s, [(694, (NX + 3.6, -1.8, 1.9), (NX + 2.3, 1.9, 1.4)), (790, (NX + 3.0, -1.4, 1.8), (NX + 2.4, 1.9, 1.4))])
light(s, T_N)
# ---- S09 (784-850) 'It worked. Even the choir man sang along.' close: his scowl cracks into a grin, he sings (gag 2: noodle arms cheer) ----
s = 'S09'; r = S(s)
cm9 = char_on('S09_choirman', 'choirman', s, (NX + 2.3, 2.0, 0), r, 'frown', arms=('arm', 'arm_songbook'))
faces(cm9, [(784, 'frown'), (796, 'surprise'), (806, 'grin'), (830, 'open_smile')])
G.noodle(cm9, 788, 850, peak=1.9, deg=48)
fxcard('S09_notes', 'fx_notes', (NX + 2.6, 1.7, 2.05), 826, 24, 0.3, C(s), grow=1.4, rise=0.2)
path(s, [(784, (NX + 2.6, -0.1, 1.85), (NX + 2.3, 2.0, 1.75)), (850, (NX + 2.45, 0.25, 1.8), (NX + 2.3, 2.0, 1.75))])
light(s, T_N)
# ---- S10 (844-946) next day: the organ builder leaves with a copy under his arm, past the ZILLERTAL sign toward the mountains ----
s = 'S10'; r = S(s)
ob10 = char_on('S10_organ', 'organbuilder', s, (VX - 4.0, 0.9, 0.02), r, 'happy', arms=('arm', 'arm_will'))
pr10 = char_on('S10_priest', 'priest', s, (VX - 2.2, 3.2, 0.02), r, 'proud')
faces(pr10, [(844, 'proud'), (900, 'smile')]); COMBOS += [(pr10, 870, 'wave_hello', 1, 'smile')]
walk_far(ob10, 856, 946, 'walk', -1, 'happy', dirv=(-1, 0.18))
path(s, [(844, (VX - 2.4, -4.6, 1.4), (VX - 4.2, 2.4, 2.0)), (900, (VX - 4.6, -4.8, 1.6), (VX - 6.4, 3.0, 2.6)), (946, (VX - 6.2, -5.2, 2.0), (VX - 7.6, 8.0, 4.4))])   # crane up to the mountains
light(s, T_SUNV)
# ---- S11 (940-1076) palace: two singing families sing for an emperor and a tsar; the emperor claps ----
s = 'S11'; r = S(s)
sw11 = char_on('S11_singerW', 'singerW', s, (KX - 1.3, 0.6, 0), r, 'open_smile', arms=('arm', 'arm_songbook'))
sm11 = char_on('S11_singerM', 'singerM', s, (KX - 0.45, 0.45, 0), r, 'open_smile', arms=('arm', 'arm_songbook'))
kd11 = char_on('S11_kid', 'kidS', s, (KX - 2.0, 0.3, 0), r, 'happy', scale=0.84)
em11 = char_on('S11_emperor', 'emperor', s, (KX + 0.9, 2.45, 0.16), r, 'neutral'); ts11 = char_on('S11_tsar', 'tsar', s, (KX + 1.75, 2.4, 0.16), r, 'skeptical')
faces(sw11, [(940, 'open_smile'), (1000, 'happy')]); faces(sm11, [(940, 'open_smile'), (1010, 'happy')]); faces(kd11, [(940, 'happy'), (990, 'open_smile')])
faces(em11, [(940, 'neutral'), (1000, 'surprise'), (1036, 'happy')]); faces(ts11, [(940, 'skeptical'), (1040, 'stunned'), (1058, 'smile')])
COMBOS += [(sm11, 960, 'tilt_talk', 1, 'open_smile'), (sw11, 966, 'dip_talk', -1, 'happy'), (em11, 1040, 'clap', 1, 'happy'), (ts11, 1056, 'double_take', -1, 'stunned')]
fxcard('S11_notes', 'fx_notes', (KX - 0.9, 0.3, 2.0), 960, 60, 0.42, C(s), grow=1.3, rise=0.3, dx=1.2)
path(s, [(940, (KX - 2.4, -2.6, 1.5), (KX - 0.9, 1.0, 1.15)), (1000, (KX - 0.9, -2.8, 1.6), (KX + 0.2, 1.4, 1.2)), (1076, (KX + 0.9, -2.3, 1.6), (KX + 1.3, 2.2, 1.4))])
light(s, T_K)
# ---- S12 (1070-1150) years later: the ship crosses the ocean, the song flying on its pennant, toward NEW YORK 1839 ----
s = 'S12'
path(s, [(1070, (WX - 10, -9, 4.2), (WX - 4, 6, 3.0)), (1110, (WX - 3, -10, 3.0), (WX, 7, 2.8)), (1150, (WX + 8, -9, 2.6), (WX + 12, 13, 2.6))])
light(s, T_SUNW)
# ---- S13 (1144-1256) Christmas night, the square: everyone sings it (bubbles in other languages); at the edge, the priest and teacher, unnoticed ----
s = 'S13'; r = S(s)
crowd = [char_on('S13_c0', 'guestM', s, (VX - 1.2, 1.4, 0.02), r, 'open_smile'), char_on('S13_c1', 'guestW', s, (VX - 0.3, 1.6, 0.02), r, 'happy'),
         char_on('S13_c2', 'womanS', s, (VX + 0.6, 1.4, 0.02), r, 'open_smile'), char_on('S13_c3', 'kidS', s, (VX + 1.3, 1.1, 0.02), r, 'happy', scale=0.84)]
pr13 = char_on('S13_priest', 'priest', s, (VX + 3.0, 0.9, 0.02), r, 'smile'); te13 = char_on('S13_teacher', 'teacher', s, (VX + 3.8, 1.0, 0.02), r, 'smile')
for k, c_ in enumerate(crowd): faces(c_, [(1144 + 3 * k, 'open_smile'), (1180 + 5 * k, 'happy'), (1220 + 4 * k, 'open_smile')])
faces(pr13, [(1144, 'smile'), (1196, 'stunned'), (1222, 'sigh')]); faces(te13, [(1144, 'smile'), (1202, 'stunned'), (1230, 'sad')])
COMBOS += [(crowd[0], 1160, 'tilt_talk', 1, 'happy'), (crowd[2], 1166, 'dip_talk', -1, 'open_smile'), (pr13, 1206, 'look_back_shrug', 1, 'sigh'), (te13, 1212, 'glance_shift', -1, 'sad')]
for k in range(3): fxcard(f'S13_bub{k}', f'bub{k + 1}', (VX - 1.0 + k * 0.9, 1.2, 2.6 + 0.1 * k), 1150 + k * 14, 60, 0.6, C(s), grow=1.1, rise=0.2)
path(s, [(1144, (VX - 0.4, -4.2, 1.7), (VX + 0.3, 1.4, 1.6)), (1200, (VX + 1.4, -3.8, 1.6), (VX + 1.8, 1.2, 1.4)), (1256, (VX + 2.8, -3.0, 1.5), (VX + 3.4, 1.0, 1.35))])
light(s, T_SUNV)
# ---- S14 (1250-1320) 'nobody remembered who wrote it': macro on the printed sheet: Words: ?  Music: ? ----
s = 'S14'
fxcard('S14_q', 'fx_q', (LX + 0.38, 1.02, 0.86), 1270, 34, 0.12, C(s), grow=1.3, rise=0.05)
path(s, [(1250, (LX + 0.2, 0.55, 1.25), (LX + 0.25, 1.05, 0.8)), (1320, (LX + 0.28, 0.62, 1.12), (LX + 0.25, 1.1, 0.8))])
light(s, T_L)
# ---- S15 (1314-1460) 1830s salon: a gentleman taps the MOZART bust ("maybe even Mozart"); the other does a double take ("dead for decades") ----
s = 'S15'; r = S(s)
gn15 = char_on('S15_gent', 'gent', s, (LX - 0.9, 1.2, 0), r, 'smug', arms=('arm', 'arm_will')); gm15 = char_on('S15_gentB', 'guestM', s, (LX + 0.3, 0.9, 0), r, 'skeptical')
faces(gn15, [(1314, 'smug'), (1380, 'proud'), (1420, 'nervous')]); faces(gm15, [(1314, 'skeptical'), (1416, 'stunned'), (1440, 'side_eye')])
COMBOS += [(gn15, 1360, 'point_out_tilt', -1, 'proud'), (gm15, 1414, 'double_take', -1, 'stunned'), (gn15, 1430, 'look_back_shrug', 1, 'nervous')]
fxcard('S15_pop', 'fx_pop', (LX - 1.55, 1.5, 1.75), 1418, 18, 0.32, C(s), grow=1.35)
path(s, [(1314, (LX - 0.6, -2.6, 1.6), (LX - 0.7, 1.4, 1.35)), (1400, (LX - 1.0, -2.2, 1.6), (LX - 1.1, 1.5, 1.4)), (1460, (LX - 0.4, -2.4, 1.55), (LX - 0.6, 1.3, 1.35))])
light(s, T_L)
# ---- S16 (1454-1590) 1995: the archivist lifts an old sheet from a box: the tune in the priest's own handwriting ----
s = 'S16'; r = S(s)
ar16 = char_on('S16_archivist', 'archivist', s, (LX + 0.45, 1.85, 0), r, 'neutral', arms=('arm', 'arm_will'))
faces(ar16, [(1454, 'neutral'), (1500, 'surprise'), (1540, 'stunned'), (1566, 'happy')]); COMBOS += [(ar16, 1490, 'lean_reach', 1, 'surprise'), (ar16, 1548, 'eureka_point_up', -1, 'happy')]
fxcard('S16_spark', 'fx_spark', (LX + 0.3, 1.0, 1.05), 1556, 20, 0.2, C(s), grow=1.3)
path(s, [(1454, (LX + 1.6, -1.6, 1.6), (LX + 0.8, 1.6, 1.2)), (1520, (LX + 1.0, -1.3, 1.7), (LX + 0.45, 1.7, 1.45)), (1590, (LX + 0.32, 0.25, 1.35), (LX + 0.26, 1.02, 0.8))])   # push into the manuscript macro
light(s, T_L)
# ---- S17 (1584-1785) PAYOFF today: Christmas market, everyone sings (bubbles in many languages), a kid strums a guitar by the poster; ends on the poster ----
s = 'S17'; r = S(s)
kd17 = char_on('S17_kid', 'kidS', s, (VX + 0.45, 1.25, 0.02), r, 'happy', scale=0.84)
w17 = char_on('S17_woman', 'womanS', s, (VX - 0.6, 1.6, 0.02), r, 'open_smile'); m17 = char_on('S17_man', 'guestM', s, (VX - 1.5, 1.9, 0.02), r, 'open_smile')
guitar_card(kd17, 1584, END, 1); strum(kd17, 1600, END, 1, seed=17)
faces(kd17, [(1584, 'happy'), (1650, 'open_smile'), (1720, 'grin')]); faces(w17, [(1584, 'open_smile'), (1660, 'happy')]); faces(m17, [(1584, 'open_smile'), (1700, 'happy')])
COMBOS += [(w17, 1610, 'tilt_talk', -1, 'happy'), (m17, 1630, 'dip_talk', 1, 'open_smile')]
for k in range(5): fxcard(f'S17_bub{k}', f'bub{(k + 3) % 8}', (VX - 1.8 + k * 0.85, 1.4, 2.7 + 0.15 * (k % 2)), 1600 + k * 10, 90, 0.62, C(s), grow=1.08, rise=0.25)
card('S17_langs', (VX - 0.3, 3.0, 2.75), 2.0, 0.38, 'sign_langs', emit=0.6, ink=True, coll=C(s))
path(s, [(1584, (VX - 0.6, -4.6, 2.4), (VX - 0.2, 2.0, 2.0), 20), (1660, (VX + 0.2, -3.2, 1.6), (VX + 0.2, 1.6, 1.3)), (1720, (EZX - 0.2, -1.6, 1.35), (EZX - 0.05, EZY, 1.15)),
         (END, (EZX, EZY - 1.55, 1.2), (EZX, EZY - 0.06, 1.18))])   # ends whole-poster: >= 0.38 of frame height incl. border and bottom text
light(s, T_SUNV)
# ---- r4 kinetic pass (rule 385 floors, 432 mandate). Preview r3 read move 46 % / fast 6.1 % / p90 15.6: pushes read as ~0 px/f.
# (a) WHIP-IN: the shot opens on a fast lateral pan that settles in 12 f (pan class, aim moves W m sideways); whoosh leads it (music_sth)
# (b) ORBIT DRIFT: the camera starts D m to the side of its keyed path and orbits back onto it (last key unchanged, so end framings and probes hold)
WHIP = {'S02': 1, 'S04': -1, 'S05': 1, 'S06': -1, 'S07': 1, 'S08': -1, 'S10': 1, 'S11': -1, 'S13': 1, 'S15': -1, 'S16': 1, 'S17': -1}
NXT = {a_: b_ for a_, b_ in zip(list(SH), list(SH)[1:])}
WOUT = {n_: WHIP[NXT[n_]] for n_ in SH if n_ in NXT and NXT[n_] in WHIP and n_ not in ('S03', 'S14')}   # r4b (rule 435): the outgoing shot whips the same way in its last 10 f
DRIFT = {'S02': 0.5, 'S04': 0.6, 'S05': 0.45, 'S07': 0.6, 'S08': 0.45, 'S11': 0.6, 'S13': 0.6, 'S15': 0.5, 'S17': 0.8, 'S10': 0.4}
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
# ---- DOF (401/419, matrix row 16): two prop macros at f/1.8 (S01 poem by the candle, S14 the song sheet); one foreground-bokeh shot (S08, f/2.0, a candle stand in the near band) ----
for n_, fs_ in (('S01', 1.8), ('S14', 1.8), ('S08', 2.0), ('S03', 2.2), ('S16', 2.4)): L.CAM[n_].data.dof.aperture_fstop = fs_
fgx, fgy = NX + 3.9, -1.0   # r1: stand moved to the frame edge (it read as a grey ghost mid-frame)
cyl('S08_fg_stand', (fgx, fgy, 0.7), 0.04, 1.4, flat('brassfg', lin((176, 136, 64)), 0.35, metal=0.6), v=12, coll=C('S08'))
cyl('S08_fg_base', (fgx, fgy, 0.03), 0.2, 0.06, flat('brassfg', lin((176, 136, 64)), 0.35, metal=0.6), v=16, coll=C('S08'))
sph('S08_fg_bowl', (fgx, fgy, 1.42), 0.16, surf('coatcheckN', 'altar_cloth', (0.3, 0.3)), sc_=(1.0, 1.0, 0.5), coll=C('S08'))
candle('S08_fg_cand', (fgx, fgy, 1.46), h=0.3, coll=C('S08'))
for o_ in bpy.data.objects:
    if o_.name.startswith('S08_fg_'): o_['noink'] = 1
# ---- hero prop roughness (matrix row 15: hero materials 0.08-0.22) ----
for mn_ in ('guitartop', 'brass', 'gold', 'lampglassA', 'lampglassV', 'iron', 'dome', 'plaster'):
    m_ = bpy.data.materials.get(mn_)
    if m_ and m_.node_tree and 'Principled BSDF' in m_.node_tree.nodes: m_.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.2
# ---- easter eggs (405/423, one+ per act) ----
# Act 1 (S01-S06): the 1818 calendar on the study wall (year offloaded to a prop, rule 189)
# Act 2 (S07-S13): ORIGIN PROP - the same guitar leaning on the pew in S05 is the one strummed in S07 and back on the pew end in S08 (continuity)
g8 = guitar('S08_guitar', (NX + 0.9, 1.0, 0.55), coll=C('S08'), rot=(math.radians(-14), 0, math.radians(8)))
# Act 3 (S14-S17): the poem's empty-staff sheet from S03 is framed on the market stall wall in S17 (callback)
card('S17_poemframe', (VX + 2.4, 2.88, 1.6), 0.36, 0.48, 'poem_notes', emit=0.45, ink=True, coll=C('S17'))
vis(GUIT_N, [SH['S05']])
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
# ---- rule 470 / 461 / 466 / 467 SUBLAYER 1 (owner MUST Dec 3): every limb, head and torso moves on every frame. Two incommensurate sine
# generators + a Perlin noise modifier are added on top of the keyed arm-pivot (Y), head (X/Z) and lean/root channels: arm drift 0.015-0.025 rad,
# torso sway 1-3 deg at 0.35-0.7 Hz, hip-Y bounce 1-2 px; per-character phase seed (BL-01 noise stack). Keys stay Bezier, frame step 1.
def _addgen(fc, amp, period, phase):
    m = fc.modifiers.new('FNGENERATOR'); m.function_type = 'SIN'; m.amplitude = amp; m.phase_multiplier = 2 * math.pi / period; m.phase_offset = phase; m.use_additive = True; return m
def _addnoise(fc, strength, scale, phase):
    m = fc.modifiers.new('NOISE'); m.blend_type = 'ADD'; m.strength = strength; m.scale = scale; m.phase = phase; return m
def _fc(o, path, idx):
    if o.animation_data is None or o.animation_data.action is None:
        o.keyframe_insert(path, index=idx, frame=0)
    fc = o.animation_data.action.fcurves.find(path, index=idx)
    if fc is None: o.keyframe_insert(path, index=idx, frame=0); fc = o.animation_data.action.fcurves.find(path, index=idx)
    for kp in fc.keyframe_points:
        if kp.interpolation == 'CONSTANT': kp.interpolation = 'BEZIER'
    return fc
NOISED = 0
for i_, a_ in enumerate(ALL):
    rr = random.Random(1000 + i_); ph = rr.uniform(0, 6.28)
    for sx in (-1, 1):
        fc = _fc(a_['A'][sx]['piv'], 'rotation_euler', 1)
        _addgen(fc, rr.uniform(0.018, 0.024), rr.uniform(21, 27), ph + sx); _addgen(fc, rr.uniform(0.010, 0.014), rr.uniform(9, 12), ph * 1.7 + sx); _addnoise(fc, 0.02, 6.0, rr.uniform(0, 100))
    for idx, amp in ((0, 0.016), (2, 0.022)):
        fc = _fc(a_['hp'], 'rotation_euler', idx); _addgen(fc, amp, rr.uniform(40, 70), ph + idx); _addnoise(fc, 0.012, 9.0, rr.uniform(0, 100))
    lean = a_.get('lean')
    tor = lean if lean is not None else None
    if tor is not None:
        fc = _fc(tor, 'rotation_euler', 1); _addgen(fc, math.radians(rr.uniform(1.0, 2.2)), 30 / rr.uniform(0.35, 0.7), ph)
    fcz = _fc(a_['root'], 'location', 2); _addgen(fcz, 0.004, rr.uniform(26, 34), ph * 0.5)
    NOISED += 1
print('SUBLAYER1_NOISE characters', NOISED)
sc['strums'] = json.dumps(STRUMS)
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
    if tg is None or tw is None or a['shot'] in OUTDOOR: continue   # r29: outdoors no offset (verifier row 13: the S05 sun shadow already started too far from the feet)
    s0_ = SH[a['shot']][0]; bpy.context.scene.frame_set(s0_)
    rp = a['root'].matrix_world.translation; lp = tg.matrix_world.translation
    d_ = Vector((rp.x - lp.x, rp.y - lp.y, 0.0))
    if d_.length < 1e-4: continue
    d_.normalize()
    for c_ in tw.constraints:
        if c_.type == 'COPY_LOCATION': c_.use_offset = True
    tw.location = d_ * 0.0; _ntw += 1   # r29b: offset withdrawn (it pushed indoor shadows off the feet); the self-shadow seam is now cut by light linking below
print('TWIN_OFFSET', _ntw)
_OUT = OUTDOOR   # r25 (verifier rows 13/14/28: indoors the only visible character shadow was two detached grey dots off the shoe caps):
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
FG = {'A': 8, 'G': 8, 'N': 14, 'K': 10, 'L': 8}; BW = {'A': 600, 'G': 600, 'N': 900, 'K': 800, 'L': 600}; RX = {'A': AX, 'G': GX, 'N': NX, 'K': KX, 'L': LX}
# r3 (stills r2: bright enough but no visible character shadows; the window keys sat outside under the wall top and the fills washed
# them out): SPOT window keys move INSIDE the room under the window top, 120 deg, aimed at the floor in front of the characters;
# fills and bounce at ~0.3 of r2 (lighttune test: 0.30-0.47 mean luma with shadows on the floor / back wall)
FG = {k: v * 0.3 for k, v in FG.items()}; BW = {k: v * 0.3 for k, v in BW.items()}
for o_ in bpy.data.objects:
    if o_.type != 'LIGHT' or o_.data.type == 'SUN' or o_.name[:2] not in ('A_', 'G_', 'N_', 'K_', 'L_'): continue
    if o_.name.endswith('_key'):
        o_.data.energy *= 1.8 * (0.8 if o_.data.type == 'SPOT' else 1.0)
        if o_.data.type == 'SPOT':
            rx_ = RX[o_.name[0]]; sx_ = 1 if o_.location.x > rx_ else -1
            o_.location = (rx_ + sx_ * 2.9, o_.location.y, 2.45)
            d_ = Vector((rx_ - sx_ * 0.6, 0.9, 0.0)) - o_.location; o_.rotation_euler = d_.to_track_quat('-Z', 'Y').to_euler()
            o_.data.spot_size = math.radians(120); o_.data.spot_blend = 0.5; o_.data.shadow_soft_size = 0.08
    elif o_.name.endswith('_fill'): o_.data.energy *= FG[o_.name[0]]
for r_, x_ in RX.items():
    plight(r_ + '_bounce', (x_, 0, 2.7 if r_ not in ('N', 'K') else 4.2), BW[r_], (1.0, 0.93, 0.84), 5.0, 'AREA', shadow=False)
# ---- in-shot relights (rule 400, mandated by 432): 2, each one uncut take, hero key stays hot, ambient (fill + bounce) moves ----
# R1 S07 midnight Mass: the church ambient warms up +55 % as the first chord lands (626-644, 18 f); R2 S17 market lights pop on at 'Today' (1596-1620)
HAMB = [o_ for o_ in bpy.data.objects if o_.type == 'LIGHT' and o_.name.startswith('N_') and not o_.name.endswith('_key')]
for o_ in HAMB:
    e0 = o_.data.energy
    for f_, k_ in ((600, 0.7), (626, 0.7), (644, 1.1), (700, 1.1), (706, 1.0)):
        o_.data.energy = e0 * k_; o_.data.keyframe_insert('energy', frame=f_)
MKT = plight('S17_market', (VX + 0.2, 1.0, 3.2), 0.0, (1.0, 0.8, 0.5), 2.0, 'AREA', shadow=False); MKT.rotation_euler = (0, 0, 0)
for f_, e_ in ((1584, 60.0), (1596, 60.0), (1620, 420.0), (END, 420.0)): MKT.data.energy = e_; MKT.data.keyframe_insert('energy', frame=f_)
for o_ in [o for o in bpy.data.objects if o.name.startswith('V_bulb')]:
    m_ = o_.active_material
for f_, e_ in ((1584, 0.8), (1606, 0.8), (1614, 4.0)):
    mb_ = bpy.data.materials['bulb']; nd_ = mb_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; nd_.default_value = e_; nd_.keyframe_insert('default_value', frame=f_)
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
_RKC = {'S01': 'A', 'S02': 'A', 'S03': 'A', 'S06': 'G', 'S05': 'N', 'S07': 'N', 'S08': 'N', 'S09': 'N', 'S11': 'K', 'S14': 'L', 'S15': 'L', 'S16': 'L'}
_cm = bpy.data.materials.new('contact_sh'); _cm.use_nodes = True; _nt = _cm.node_tree; _N = _nt.nodes; _N.clear()
_tc = _N.new('ShaderNodeTexCoord'); _sg = _N.new('ShaderNodeTexGradient'); _sg.gradient_type = 'SPHERICAL'
_mp = _N.new('ShaderNodeMapping'); _mp.inputs['Scale'].default_value = (2.0, 2.0, 1.0); _mp.inputs['Location'].default_value = (0, 0, 0)
_nt.links.new(_tc.outputs['Object'], _mp.inputs['Vector']); _nt.links.new(_mp.outputs['Vector'], _sg.inputs['Vector'])
_ma = _N.new('ShaderNodeMath'); _ma.operation = 'MULTIPLY'; _ma.inputs[1].default_value = 0.62; _nt.links.new(_sg.outputs['Fac'], _ma.inputs[0])
_df = _N.new('ShaderNodeEmission'); _df.inputs['Color'].default_value = (0.0, 0.0, 0.0, 1); _df.inputs['Strength'].default_value = 0.0   # r25 (verifier: grey noisy smudges at the feet): unlit black, no lamp sampling noise
_tr = _N.new('ShaderNodeBsdfTransparent'); _mx = _N.new('ShaderNodeMixShader'); _nt.links.new(_ma.outputs[0], _mx.inputs['Fac']); _nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_df.outputs[0], _mx.inputs[2])
_ou = _N.new('ShaderNodeOutputMaterial'); _nt.links.new(_mx.outputs[0], _ou.inputs['Surface'])
for a_ in ALL:
    if a_['shot'] in OUTDOOR:
        _su = SUN_OF(a_['shot']); _d = _su.matrix_world.to_quaternion() @ Vector((0, 0, -1)); _d = Vector((_d.x, _d.y, 0)).normalized()
    else:   # r25 (verifier row 14: indoor characters cast only dots): contact shadow away from the room's key lamp
        _k = bpy.data.objects.get(_RKC.get(a_['shot'], 'A') + '_key')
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
_RK = {'S01': 'A', 'S02': 'A', 'S03': 'A', 'S06': 'G', 'S05': 'N', 'S07': 'N', 'S08': 'N', 'S09': 'N', 'S11': 'K', 'S14': 'L', 'S15': 'L', 'S16': 'L'}
FLIPC = set()
for a_ in ALL:
    n_ = a_['shot']; s0_, s1_ = SH[n_]; sc.frame_set((s0_ + s1_) // 2); cm_ = bpy.data.objects['cam_' + n_]
    tg_ = bpy.data.objects['tgt_' + n_].matrix_world.translation.copy(); hp_ = a_['root'].matrix_world.translation + Vector((0, 0, 1.3))
    def _kp(at):
        if n_ in OUTDOOR:
            su_ = SUN_OF(n_); return at - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
        k_ = bpy.data.objects.get(_RK.get(n_, 'A') + '_key'); return k_.matrix_world.translation if k_ else at + Vector((3, 0, 3))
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
ROOMK = {'S01': 'A', 'S02': 'A', 'S03': 'A', 'S06': 'G', 'S05': 'N', 'S07': 'N', 'S08': 'N', 'S09': 'N', 'S11': 'K', 'S14': 'L', 'S15': 'L', 'S16': 'L'}
INKSIDE = {}
for n_, (a_, b_) in SH.items():
    sc.frame_set((a_ + b_) // 2); cm_ = bpy.data.objects['cam_' + n_]; tg_ = bpy.data.objects['tgt_' + n_].matrix_world.translation.copy()
    if n_ in OUTDOOR:
        su_ = SUN_OF(n_); kp_ = tg_ - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
    else:
        k_ = bpy.data.objects.get(ROOMK.get(n_, 'A') + '_key'); kp_ = k_.matrix_world.translation if k_ else tg_ + Vector((3, 0, 3))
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
# r11 (row 10): the torso cards carry a baked 12 % cylinder falloff lit on the texture's right; mirror the card where the shot's key is on the other side
_flip = 0
for o_ in list(bpy.data.objects):
    if o_.type != 'MESH' or not ('_btop' in o_.name or '_body_' in o_.name) or o_.name.endswith('_SHW') or o_.get('chr_shw'): continue
    n_ = o_.name[:3]
    if n_ not in SH: continue
    a_, b_ = SH[n_]; sc.frame_set((a_ + b_) // 2); cm_ = bpy.data.objects['cam_' + n_]; c_ = o_.matrix_world.translation.copy()
    if n_ in OUTDOOR:
        su_ = SUN_OF(n_); kp_ = c_ - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
    else:
        k_ = bpy.data.objects.get(ROOMK.get(n_, 'A') + '_key'); kp_ = k_.matrix_world.translation if k_ else c_ + Vector((3, 0, 3))
    p0 = _w2c(sc, cm_, c_); pk = _w2c(sc, cm_, kp_); px_ = _w2c(sc, cm_, c_ + o_.matrix_world.to_3x3() @ Vector((1, 0, 0)))
    keyright = (pk.x > p0.x) if pk.z > 0 else (pk.x < p0.x); texright = px_.x > p0.x
    if keyright != texright: o_.scale.x *= -1; _flip += 1
print('TORSO_FLIP', _flip)
# r11 (row 19): per-head skin trim from the last look check (object colour multiplies the head emission; 1 = unchanged)
SKC = {}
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
bpy.ops.wm.save_as_mainfile(filepath=os.environ.get('OUTBLEND', '/root/cc/blend/slz.blend')); print('SCENE_OK all')
