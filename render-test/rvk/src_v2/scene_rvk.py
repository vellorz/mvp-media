# Reykjavik / Christmas book flood short (wed-reykjavik, Wed Dec 9 2026): Blender builder.   blender -b --python scene_rvk.py   -> /root/cc/blend/rvk.blend
# Built on the Stockholm sth pipeline (lib.py rig + motion library, cast cards, ink, dshadow one-shadow system, compositor ink/rim, kinetic pass).
# Sets: A Reykjavik bookshop (x 0), G print shop (x 100), N living room (x 200), V harbour lane outdoor (x 300), W customs quay outdoor (x 500). Salzburg set notes follow for lineage:
# Sets (all new): A parsonage study at night (x 0), G schoolroom (x 100), N St Nicholas church interior (x 200), V Alpine village outdoor (x 300,
# dusk / day / night via the per-shot sun), K palace hall (x 400), W ocean crossing (x 500, outdoor), L library-archive (x 600, 1830s and 1995).
import sys, os, math, random, json
sys.path.insert(0, '/root/cc/src')
import bpy, bmesh
from mathutils import Vector
import lib as L
from lib import combo, box, cyl, sph, plane, flat, surf, card_mat, lin, vis, kloc, krot, kscale, empty, cam, char, face, faces, arm, bob, finish, lipsync, turn, look
import dshadow as DS
END = 1710
sc = L.init(END); R = random.Random(9)
WORDS = json.load(open('/root/cc/vo/vo_final.words.json'))   # [[word, start, end], ...] on vo_final.wav (take B, tempo 1.19)
WT = [(w[0], w[1], w[2]) for w in WORDS]
def wf(i): return int(round((WORDS[i][1] + 0.1) * 30))
def we(i): return int(round((WORDS[i][2] + 0.1) * 30))
# shot table: overlaps are dissolves (6 f, rule 435 5-8 f), touching ranges are hard cuts
SH = {'S01': (0, 100), 'S02': (94, 182), 'S03': (176, 310), 'S04': (304, 416), 'S05': (410, 492), 'S06': (486, 556), 'S07': (550, 680),
      'S08': (674, 765), 'S09': (759, 892), 'S10': (886, 1004), 'S11': (998, 1030), 'S12': (1024, 1115), 'S13': (1109, 1165),
      'S14': (1159, 1255), 'S15': (1249, 1404), 'S16': (1398, 1500), 'S17': (1494, END)}
sc['shots'] = json.dumps(SH)
LENS = {'S01': 40, 'S02': 32, 'S03': 28, 'S04': 30, 'S05': 44, 'S06': 44, 'S07': 30, 'S08': 28, 'S09': 32, 'S10': 34, 'S11': 44, 'S12': 32,
        'S13': 32, 'S14': 40, 'S15': 28, 'S16': 30, 'S17': 30}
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
        along, ww, z0, z1 = cut; horiz = sx > sy; along = along + (px if horiz else 0); L0 = (cx - sx / 2) if horiz else (cy - sy / 2); L1 = (cx + sx / 2) if horiz else (cy + sy / 2)   # rvk q2: back-wall window 'along' is room-relative; v1 used it as world x and built a 204 m wall through sets A/G/N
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
# per-span sun states [INFERRED looks]: harbour midday winter sun (S04-S06, S13), dusk lane (S08), night today (S17); quay day (S03, S15)
SUNSPANS = [((304, 546), (24, 150, 4.2, (1.0, 0.9, 0.78))), ((674, 765), (14, 120, 2.4, (1.0, 0.66, 0.48))), ((1109, 1165), (24, 150, 4.2, (1.0, 0.9, 0.78))), ((1494, END), (46, -72, 2.4, (0.74, 0.82, 1.0)))]
for o_ in (SUNV, SUNW):
    o_.data.energy = 0.0; o_.data.keyframe_insert('energy', frame=0)
for (a_, b_), (el, az, en, co) in SUNSPANS:
    SUNV.rotation_euler = (math.radians(el), 0, math.radians(az)); SUNV.keyframe_insert('rotation_euler', frame=a_ - 6)
    SUNV.data.energy = en; SUNV.data.keyframe_insert('energy', frame=a_ - 6); SUNV.data.color = co; SUNV.data.keyframe_insert('color', frame=a_ - 6)
    SUNV.data.energy = 0.0; SUNV.data.keyframe_insert('energy', frame=b_ + 6)
for a_, b_ in ((176, 310), (1249, 1404)):
    SUNW.data.energy = 5.0; SUNW.data.keyframe_insert('energy', frame=a_ - 6); SUNW.data.energy = 0.0; SUNW.data.keyframe_insert('energy', frame=b_ + 6)
for o_ in (SUNV, SUNW):
    for ad in (o_.animation_data, o_.data.animation_data):
        if ad and ad.action:
            for fc in ad.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
def SUN_OF(shot): return SUNW if shot in ('S03', 'S15') else SUNV
OUTDOOR = ('S03', 'S04', 'S05', 'S06', 'S08', 'S13', 'S15', 'S17')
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
# ======================= SET A: Reykjavik bookshop (x=0), 1940s, evening: shelves, counter, the bare gift shelf (UPPSELT), window, wall calendar =======================
AX = 0
room(AX, 6.0, 6.0, 3.0, surf('wp_shop', 'wp_shop', (2, 2)), surf('wood_rvk', 'wood_rvk', (1.4, 1.4)), win=('R', 0.6, 1.6, 0.9, 2.4), ceil_col=(190, 176, 150))
KEY_A = spot_at('A_key', (AX + 1.6, 0.2, 2.2), (AX + 0.2, 1.0, 0.6), 2200, col=(1.0, 0.8, 0.52), angle=80)   # key = the shop lamp over the counter (visible)
plight('A_fill', (AX - 1.0, -2.4, 2.4), 120, (0.78, 0.84, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
for k, x in enumerate((-2.0, -0.6, 0.8)): box(f'A_shelf{k}', (AX + x, 2.75, 1.4), (1.35, 0.4, 2.8), surf('shelf', 'shelf', (1, 1)), bv=0.02)
box('A_giftshelf', (AX + 2.1, 2.7, 1.3), (1.1, 0.5, 2.6), DWOOD, bv=0.02)   # the toy/gift shelf: empty boards only
for j in range(4): box(f'A_giftboard{j}', (AX + 2.1, 2.55, 0.35 + j * 0.6), (1.0, 0.45, 0.04), WOOD, bv=0.005)
card('A_uppselt', (AX + 2.1, 2.36, 1.08), 0.9, 0.23, 'sign_uppselt', emit=0.45, ink=True)
box('A_counter', (AX + 0.3, 1.3, 0.5), (2.0, 0.7, 1.0), WOOD, bv=0.03)
cyl('A_lampbase', (AX + 1.0, 1.35, 1.02), 0.08, 0.05, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=20)
cyl('A_lampglass', (AX + 1.0, 1.35, 1.2), 0.07, 0.26, flat('lampglassA', lin((255, 214, 140)), 0.3, emit=3.5), v=20, r2=0.05)
plight('A_lamppool', (AX + 1.0, 1.35, 1.18), 45, (1.0, 0.75, 0.45), 0.05, 'POINT', shadow=False)
BSTACK = []
for j in range(5):   # the book stack on the counter (grows in S12)
    b_ = box(f'A_bk{j}', (AX - 0.3, 1.3, 1.04 + j * 0.06), (0.36, 0.26, 0.055), surf(f'bk{j % 4}', f'book{j % 4}', (1, 1)), bv=0.005); b_.rotation_euler = (0, 0, math.radians(R.uniform(-8, 8))); BSTACK.append(b_)
CALS_A = {y: frame_pic(f'A_cal{y}', (AX - 1.3, 2.52, 2.2), 0.34, 0.42, f'cal{y}', frame_col=(110, 76, 44)) for y in (1943, 1946, 1951, 1957, 1963)}
T_A = DS.lamp_target(KEY_A, 'SHT_A')
# ======================= SET G: print shop (x=100): the press (boxes + rollers), paper stacks, the catalogue on the delivery board, 1944 calendar =======================
GX = 100
room(GX, 6.5, 6.0, 3.0, surf('wp_print', 'wp_print', (2, 2)), surf('wood_dark', 'wood_dark', (1.4, 1.4)), win=('L', 0.4, 1.6, 0.9, 2.4))
KEY_G = spot_at('G_key', (GX - 2.0, 0.4, 2.3), (GX + 0.2, 1.1, 0.5), 2200, col=(1.0, 0.82, 0.58), angle=80)
plight('G_fill', (GX + 1.5, -2.4, 2.4), 110, (0.8, 0.86, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(160))
IRON = flat('pressiron', lin((60, 70, 76)), 0.45, metal=0.5)
box('G_press', (GX + 0.6, 2.0, 0.6), (1.6, 1.0, 1.2), IRON, bv=0.04); box('G_presstop', (GX + 0.6, 2.0, 1.5), (1.2, 0.8, 0.6), IRON, bv=0.04)
ROLL = []
for k, z in enumerate((1.25, 1.55)): ROLL.append(cyl(f'G_roller{k}', (GX + 0.6, 1.45, z), 0.12, 1.3, flat('roller', lin((40, 40, 46)), 0.3), v=20, rot=(0, math.pi / 2, 0)))
cyl('G_wheel', (GX + 1.5, 2.0, 1.0), 0.45, 0.08, flat('wheel', lin((150, 40, 40)), 0.4), v=24, rot=(0, math.pi / 2, 0))
box('G_board', (GX - 0.6, 1.4, 0.45), (1.2, 0.7, 0.9), WOOD, bv=0.02)
for j in range(6): box(f'G_paper{j}', (GX - 1.9, 2.3, 0.05 + j * 0.1), (0.8, 0.6, 0.09), flat('paperstack', lin((246, 242, 230)), 0.8), bv=0.005)
CAT_G = plane('G_cat', (GX - 0.55, 1.35, 0.905), 0.30, 0.41, card_mat('cat1944', 'cat1944', emit=0.3), horiz=True); CAT_G['noink'] = 1
CATS_G = [plane(f'G_cats{j}', (GX - 0.85, 1.5, 0.905 + j * 0.012), 0.30, 0.41, card_mat('cat1944', 'cat1944', emit=0.3), horiz=True) for j in range(6)]
card('G_sign', (GX, 2.92, 2.45), 2.0, 0.38, 'sign_prent', emit=0.45, ink=True)
frame_pic('G_cal', (GX + 2.2, 2.92, 1.9), 0.34, 0.42, 'cal1944', frame_col=(110, 76, 44))
PROLL = cyl('G_paperroll', (GX - 2.2, 0.8, 0.35), 0.35, 1.0, flat('paperroll', lin((246, 242, 230)), 0.7), v=24, rot=(0, math.pi / 2, 0))
plight('G_wash', (GX, 0.4, 2.7), 160, (1.0, 0.86, 0.66), 4.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, 0)   # back-wall wash: v1 wall went black
T_G = DS.lamp_target(KEY_G, 'SHT_G')
# ======================= SET N: family living room (x=200): sofa, Christmas tree with lights, wrapped gifts, rug, window to the snowy night =======================
NX = 200
room(NX, 7.0, 6.0, 3.0, surf('wp_living', 'wp_living', (2, 2)), surf('wood_rvk', 'wood_rvk', (1.4, 1.4)), win=('B', -1.6, 1.4, 0.9, 2.3), ceil_col=(220, 206, 180))
KEY_N = spot_at('N_key', (NX + 2.6, 0.6, 2.4), (NX - 0.2, 1.2, 0.4), 2400, col=(1.0, 0.8, 0.52), angle=90)   # key = the standard lamp right of the sofa (visible)
plight('N_fill', (NX - 2.0, -2.6, 2.4), 120, (0.76, 0.82, 1.0), 3.0, 'AREA', shadow=False).rotation_euler = (math.radians(70), 0, math.radians(200))
SOFA = flat('sofa', lin((70, 110, 120)), 0.85)
box('N_sofa', (NX - 0.2, 2.3, 0.25), (2.4, 0.9, 0.5), SOFA, bv=0.08); box('N_sofaback', (NX - 0.2, 2.72, 0.7), (2.4, 0.22, 0.9), SOFA, bv=0.08)
for sx in (-1, 1): box(f'N_sofaarm{sx}', (NX - 0.2 + sx * 1.2, 2.3, 0.5), (0.2, 0.9, 0.5), SOFA, bv=0.06)
cyl('N_lamp', (NX + 1.5, 2.6, 0.8), 0.03, 1.6, flat('brass', lin((176, 136, 64)), 0.35, metal=0.6), v=10)
cyl('N_lampshade', (NX + 1.5, 2.6, 1.7), 0.22, 0.3, flat('shade', lin((250, 220, 160)), 0.6, emit=2.5), v=20, r2=0.14)
plight('N_lamppool', (NX + 1.5, 2.6, 1.6), 50, (1.0, 0.75, 0.45), 0.08, 'POINT', shadow=False)
card('N_rug', (NX - 0.2, 0.9, 0.012), 3.0, 1.8, 'wrap_green', emit=0.15).rotation_euler = (math.radians(-90), 0, 0)
cyl('N_tree', (NX + 2.3, 1.8, 1.1), 0.75, 2.2, flat('fir', lin((50, 110, 70)), 0.8), v=14, r2=0.02)
TBULBS = [sph(f'N_tb{j}', (NX + 2.3 + 0.5 * math.cos(j * 2.4) * (1 - j / 16), 1.8 - 0.5 * math.sin(j * 2.4) * (1 - j / 16) - 0.2, 0.3 + j * 0.13), 0.04, flat('treebulb', lin((255, 220, 140)), 0.4, emit=3.0)) for j in range(14)]
GIFTS = []
for j, (x, y, s_, w_) in enumerate(((1.9, 1.2, 0.30, 'wrap_red'), (2.6, 1.1, 0.24, 'wrap_green'), (2.2, 0.9, 0.22, 'wrap_red'))):
    GIFTS.append(box(f'N_gift{j}', (NX + x, y, s_ / 2), (s_ * 1.3, s_, s_), surf(f'gw{j}', w_, (1, 1)), bv=0.01))
CAT_N = plane('N_cat', (NX - 0.2, 1.6, 0.52), 0.30, 0.41, card_mat('cat1944N', 'cat1944', emit=0.3), horiz=True); CAT_N['noink'] = 1
T_N = DS.lamp_target(KEY_N, 'SHT_N')
# ======================= SET V: Reykjavik harbour street (x=300), outdoor: snowy lane, corrugated-iron houses, harbour edge, fishing boat, mountain across the bay =======================
VX = 300
box('V_ground', (VX, 0, -0.05), (120, 80, 0.1), surf('snow_rvk', 'snow_rvk', (10, 10)), bv=0)['noink'] = 1
box('V_lane', (VX, 0.2, -0.02), (120, 3.4, 0.06), surf('cobbles_slz', 'cobbles_slz', (3, 3)), bv=0)['noink'] = 1
for i, x in enumerate([-13.5, -7.5, -1.5, 4.5, 10.5, 16.5, -19.5]): building(f'V_h{i}', VX + x, 5.4, 5.6, 6.6 + (i % 2) * 1.0, f'facR{i % 5}', depth=5.0, roof=(60, 60, 70) if i % 2 else (170, 50, 44))
VHN = []
for i, x in enumerate([-13.5, -7.5, -1.5, 4.5, 10.5, 16.5, -19.5]):
    o_ = card(f'V_hn{i}', (VX + x, 2.68, 3.3 + (i % 2) * 0.5), 5.6, 6.6 + (i % 2) * 1.0, f'facRN{i % 5}', emit=0.5); VHN.append(o_)
box('V_quay', (VX, -4.2, 0.2), (120, 1.6, 0.4), flat('quaystone', lin((120, 116, 112)), 0.1), bv=0.02)
box('V_sea', (VX, -40, -0.3), (160, 70, 0.1), surf('sea', 'sea', (10, 10)), bv=0)['noink'] = 1
BOAT = empty('V_boat', (VX - 4.0, -6.2, 0))
for nm, c_, s_, col in (('hull', (0, 0, 0.1), (4.2, 1.4, 0.8), (40, 90, 140)), ('cabin', (0.8, 0, 0.9), (1.2, 1.0, 0.9), (240, 238, 228)), ('stripe', (0, 0, 0.42), (4.25, 1.45, 0.12), (190, 50, 44))):
    o = box(f'V_boat_{nm}', c_, s_, flat(f'boat{nm}', lin(col), 0.6), bv=0.08); o.parent = BOAT
m_ = cyl('V_boat_mast', (0, 0, 0), 0.06, 3.0, DWOOD, v=10); m_.parent = BOAT; m_.location = (-0.6, 0, 1.9)
for i, x in enumerate([-10, -4, 4.4, 8, 14]):   # lamp 2 moved off the JBF banner (signcut)
    cyl(f'V_lamp{i}', (VX + x, 2.4, 1.6), 0.05, 3.2, flat('iron', lin((52, 62, 58)), 0.6), v=10)
    box(f'V_lampc{i}', (VX + x, 2.4, 3.3), (0.28, 0.28, 0.36), flat('lampglassV', lin((255, 214, 140)), 0.4, emit=2.5), bv=0.02)
card('V_shopsign', (VX - 1.5, 2.66, 3.9), 2.2, 0.42, 'sign_bokabud', emit=0.45, ink=True)
# today (S17): a book stall with lights and the JOLABOKAFLOD banner, a tree, the poster on an easel
box('V_stall', (VX + 2.4, 3.4, 1.0), (2.0, 1.0, 2.0), WOOD, bv=0.02); box('V_stallroof', (VX + 2.4, 3.3, 2.15), (2.3, 1.3, 0.14), flat('stallroof', lin((170, 50, 50)), 0.7), bv=0.02)
for j in range(8): sph(f'V_bulb{j}', (VX + 1.4 + j * 0.28, 2.66, 2.0), 0.035, flat('bulb', lin((255, 220, 140)), 0.4, emit=4.0))
card('V_banner', (VX + 2.4, 2.62, 2.5), 2.2, 0.42, 'sign_jbf', emit=0.5, ink=True)
for j in range(10): box(f'V_stallbk{j}', (VX + 1.6 + (j % 5) * 0.36, 2.75 + (j // 5) * 0.2, 1.02 + (j // 5) * 0.06), (0.3, 0.2, 0.05), surf(f'sbk{j % 4}', f'book{j % 4}', (1, 1)), bv=0.004)
cyl('V_tree', (VX - 0.6, 4.4, 1.5), 1.0, 3.0, flat('fir', lin((50, 110, 70)), 0.8), v=14, r2=0.02)
for j in range(12): sph(f'V_orn{j}', (VX - 0.6 + 0.55 * math.cos(j * 2.4) * (1 - j / 14), 4.4 - 0.55 * math.sin(j * 2.4) * (1 - j / 14) - 0.25, 0.4 + j * 0.2), 0.05, flat(f'orn{j % 3}', lin([(220, 60, 60), (240, 200, 80), (240, 240, 240)][j % 3]), 0.3, emit=1.0))
EASEL = flat('easel', lin((120, 80, 46)), 0.7)
EZX, EZY = VX + 0.6, 1.5
for sx in (-1, 1): box(f'V_easel_leg{sx}', (EZX + sx * 0.32, EZY + 0.08, 0.85), (0.05, 0.05, 1.7), EASEL, bv=0.005).rotation_euler = (math.radians(-8), math.radians(sx * 9), 0)
box('V_easel_ledge', (EZX, EZY, 0.62), (0.8, 0.1, 0.04), EASEL, bv=0.005)
POSTER_IMG = '/root/cc/tex/poster_reykjavik.png' if os.path.exists('/root/cc/tex/poster_reykjavik.png') else 'poster_standin'
pw, ph = 0.70, 1.05
PST = plane('V_poster', (EZX, EZY - 0.06, 0.64 + ph / 2 + 0.02), pw, ph, card_mat('poster', POSTER_IMG, emit=0.55), coll=L.C_NOI, face='-Y'); PST['noink'] = 1
PST.rotation_euler = (math.radians(-8), 0, 0)
box('V_poster_back', (EZX, EZY - 0.035, 0.64 + ph / 2 + 0.02), (pw + 0.04, 0.02, ph + 0.04), flat('posterback', lin((60, 50, 44)), 0.8), bv=0).rotation_euler = (math.radians(-8), 0, 0)
for o_ in [o for o in bpy.data.objects if o.name.startswith(('V_stall', 'V_bulb', 'V_tree', 'V_orn', 'V_easel', 'V_poster', 'V_banner'))]: vis(o_, [SH['S17']])
for o_ in VHN: vis(o_, [SH['S08'], SH['S17']])
mt = card('V_mtn', (VX, -60, 5), 170, 22, 'esja_day', emit=0.8, rotz=math.pi); mt.visible_shadow = False
mtn = card('V_mtnN', (VX, -59.5, 5), 170, 22, 'esja_night', emit=0.8, rotz=math.pi); mtn.visible_shadow = False
DAYV = [SH['S04'], SH['S05'], SH['S06'], SH['S13']]; NIGHTV = [SH['S08'], SH['S17']]
vis(mt, DAYV); vis(mtn, NIGHTV)
skv = card('V_sky', (VX, -70, 22), 220, 80, 'sky_day', emit=1.0, rotz=math.pi); skv.visible_shadow = False; skv['fly'] = 1
skn = card('V_skyN', (VX, -69.5, 22), 220, 80, 'sky_night', emit=1.0, rotz=math.pi); skn.visible_shadow = False; skn['fly'] = 1
skb = card('V_skyB', (VX, 70, 22), 220, 80, 'sky_day', emit=1.0); skb.visible_shadow = False; skb['fly'] = 1
skbn = card('V_skyBN', (VX, 69.5, 22), 220, 80, 'sky_night', emit=1.0); skbn.visible_shadow = False; skbn['fly'] = 1
vis(skv, DAYV); vis(skb, DAYV); vis(skn, NIGHTV); vis(skbn, NIGHTV)
T_SUNV = DS.sun_target(SUNV)
# ======================= SET W: customs quay (x=500), outdoor day: cargo steamer, quay, TOLLUR booth, toy crates and paper rolls =======================
WX = 500
box('W_sea', (WX, 20, -0.35), (300, 60, 0.1), surf('sea', 'sea', (12, 12)), bv=0)['noink'] = 1
box('W_quay', (WX, -4, -0.05), (60, 16, 0.1), surf('cobbles_slz', 'cobbles_slz', (4, 4)), bv=0)['noink'] = 1
SHIP = empty('W_ship', (WX - 1, 8.5, 0))
HULL = flat('hull', lin((50, 56, 70)), 0.7)
for nm, c_, s_, col in (('hull', (0, 0, 0.8), (14.0, 3.4, 2.4), (50, 56, 70)), ('deck', (0, 0, 2.05), (13.4, 3.2, 0.1), (150, 110, 80)), ('bridge', (-3.0, 0, 3.1), (2.6, 2.6, 2.0), (236, 232, 222))):
    o = box(f'W_{nm}', c_, s_, flat(f'ship{nm}', lin(col), 0.7), bv=0.1); o.parent = SHIP
fn = cyl('W_funnel', (0, 0, 0), 0.5, 2.0, flat('funnel', lin((190, 50, 44)), 0.5), v=20); fn.parent = SHIP; fn.location = (-1.0, 0, 3.1)   # planted on the deck (377): v1 floated 1.3 m above it
card('W_tollsign', (WX + 3.0, 0.9, 2.65), 1.4, 0.36, 'sign_tollur', emit=0.45, ink=True)
box('W_booth', (WX + 3.0, 1.4, 1.2), (1.6, 1.2, 2.4), flat('booth', lin((220, 214, 196)), 0.7), bv=0.04); box('W_boothroof', (WX + 3.0, 1.4, 2.45), (1.9, 1.5, 0.12), flat('boothroof', lin((60, 70, 90)), 0.6), bv=0.03)
CRATES = [box(f'W_crate{k}', (WX - 2.2 + (k % 3) * 0.75, 2.0 + (k // 3) * 0.7, 0.35), (0.7, 0.6, 0.7), surf('crate_toys', 'crate_toys', (1, 1)), bv=0.02) for k in range(5)]
PROLLS = [cyl(f'W_roll{k}', (WX + 0.6 + k * 0.9, 3.0, 0.45), 0.45, 1.1, flat('paperroll', lin((246, 242, 230)), 0.7), v=24, rot=(math.pi / 2, 0, 0)) for k in range(3)]
for k, p_ in enumerate(PROLLS): card(f'W_rolllab{k}', (WX + 0.6 + k * 0.9, 2.44, 0.45), 0.5, 0.42, 'crate_paper', emit=0.35, ink=True)
skw = card('W_sky', (WX, 90, 24), 300, 90, 'sky_day', emit=1.0); skw.visible_shadow = False; skw['fly'] = 1
mw = card('W_mtn', (WX, 60, 5), 170, 22, 'esja_day', emit=0.8); mw.visible_shadow = False
T_SUNW = DS.sun_target(SUNW)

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
# ---- S01 (0-100) HOOK: the bookshop, evening: macro on the bare gift shelf (UPPSELT) -> whip up to the bookseller at the counter ----
s = 'S01'; r = S(s)
fxcard('S01_spark', 'fx_spark', (AX + 1.0, 1.3, 1.45), 1, 14, 0.12, C(s), grow=1.3)   # opener transient: the shop lamp flares at f1 with the hard SFX (rule 457)
bs1 = char_on('S01_bookseller', 'teacher', s, (AX + 0.4, 2.0, 0), r, 'worried', arms=('arm', 'arm_songbook'))
faces(bs1, [(0, 'worried'), (40, 'sigh'), (70, 'determined')]); COMBOS += [(bs1, 30, 'look_back_shrug', 1, 'sigh'), (bs1, 72, 'tilt_talk', -1, 'determined')]
path(s, [(0, (AX + 1.9, 0.9, 1.25), (AX + 2.1, 2.5, 1.0), 40), (30, (AX + 1.7, 0.6, 1.35), (AX + 1.9, 2.5, 1.2)), (100, (AX + 0.6, -1.8, 1.55), (AX + 0.5, 2.0, 1.35))])
light(s, T_A); vis(CALS_A[1943], [S('S01'), S('S02')])
# ---- S02 (94-182) 'every kid ... a gift, but the shops were almost bare': he faces the empty boards, kid outside the window ----
s = 'S02'; r = S(s)
bs2 = char_on('S02_bookseller', 'teacher', s, (AX + 1.2, 1.9, 0), r, 'sigh', arms=('arm', 'arm_songbook'))
faces(bs2, [(94, 'sigh'), (130, 'worried'), (160, 'determined')]); COMBOS += [(bs2, 104, 'turn_and_point', 1, 'worried'), (bs2, 150, 'think_chin', -1, 'determined')]
path(s, [(94, (AX - 0.6, -1.6, 1.6), (AX + 1.4, 2.2, 1.35)), (182, (AX - 0.2, -1.3, 1.55), (AX + 1.5, 2.2, 1.35))])
light(s, T_A)
# ---- S03 (176-310) 'You see, it was the 1940s, and strict money rules kept most gifts from coming in': the customs quay: the officer stamps the toy crates back onto the ship ----
s = 'S03'; r = S(s)
cu3 = char_on('S03_customs', 'gent', s, (WX + 0.9, 1.2, 0.02), r, 'smug')
faces(cu3, [(176, 'smug'), (230, 'skeptical'), (276, 'smug')]); COMBOS += [(cu3, 200, 'point_out_tilt', -1, 'skeptical'), (cu3, 250, 'akimbo_scold', -1, 'smug'), (cu3, 286, 'cross_arms_huff', 1, 'smug')]
fxcard('S03_x', 'fx_x', (WX - 1.5, 1.7, 1.35), 210, 22, 0.5, C(s), grow=1.3)
for k, c_ in enumerate(CRATES[:3]):   # gag beat: the stamped crates hop back toward the ship one by one
    p0 = tuple(c_.location); kloc(c_, 220 + k * 24, p0); kloc(c_, 230 + k * 24, (p0[0], p0[1] + 0.6, p0[2] + 0.5)); kloc(c_, 240 + k * 24, (p0[0], p0[1] + 1.3, p0[2]))   # rvk r1: 220-288 (row 18 gag 60-120 f); vis(c_, [S('S03')])
for c_ in CRATES[3:]: vis(c_, [S('S03'), S('S15')])
path(s, [(176, (WX - 3.8, -4.2, 2.0), (WX - 1.0, 2.4, 1.3)), (240, (WX - 1.5, -4.0, 1.8), (WX + 0.3, 2.4, 1.25)), (310, (WX + 0.2, -3.6, 1.7), (WX + 1.2, 1.6, 1.3))])   # rvk r1 row 25: officer off the right chrome
light(s, T_SUNW)
# ---- S04 (304-416) the harbour: he holds up a stack of books; a fisherman by his boat turns ----
s = 'S04'; r = S(s)
bs4 = char_on('S04_bookseller', 'teacher', s, (VX - 3.2, -2.6, 0.02), r, 'proud', arms=('arm', 'arm_songbook'))
fi4 = char_on('S04_fisher', 'choirman', s, (VX - 4.6, -3.95, 0.42), r, 'skeptical')
faces(bs4, [(304, 'proud'), (360, 'open_smile')]); faces(fi4, [(304, 'skeptical'), (380, 'smug')])
COMBOS += [(bs4, 316, 'victory_up', 1, 'proud'), (fi4, 340, 'double_take', -1, 'skeptical'), (bs4, 370, 'tilt_talk', 1, 'open_smile'), (fi4, 392, 'laugh_bob', 1, 'smug')]
path(s, [(304, (VX - 1.2, 1.6, 1.9), (VX - 3.6, -3.0, 1.3)), (360, (VX - 1.8, 1.0, 1.7), (VX - 3.8, -3.0, 1.35)), (416, (VX - 2.6, 0.6, 1.6), (VX - 4.2, -3.1, 1.4))])
light(s, T_SUNV)
# ---- S05 (410-492) DOUBTER close: the fisherman laughs, "A book? For Christmas? That's homework, not a gift!" ----
s = 'S05'; r = S(s)
fi5 = char_on('S05_fisher', 'choirman', s, (VX - 4.6, -3.95, 0.42), r, 'laugh')
faces(fi5, [(410, 'smug'), (420, 'laugh'), (470, 'smug_grin')]); lipsync(fi5, WT, wf(49), we(57))
COMBOS += [(fi5, 418, 'laugh_lean_back', 1, 'laugh'), (fi5, 456, 'point_out_tilt', 1, 'smug_grin'), (fi5, 480, 'akimbo_scold', -1, 'smug')]
path(s, [(410, (VX - 4.0, -1.75, 1.95), (VX - 4.6, -3.95, 1.95)), (492, (VX - 4.15, -2.05, 1.92), (VX - 4.6, -3.95, 1.92))])   # fisherman on the quay top
light(s, T_SUNV)
# ---- S06 (486-546) 'But he didn't budge.' close: the bookseller hugs the stack (gag: noodle arms wrap round the books twice) ----
s = 'S06'; r = S(s)
bs6 = char_on('S06_bookseller', 'teacher', s, (VX - 3.2, -2.6, 0.02), r, 'determined', arms=('arm', 'arm_songbook'))
faces(bs6, [(486, 'determined'), (520, 'smug')]); G.noodle(bs6, 493, 556, peak=1.7, deg=40)   # rvk r1: 60+ f (row 18) and clear of the S05 lip-sync
path(s, [(486, (VX - 2.7, -0.6, 1.72), (VX - 3.2, -2.6, 1.7)), (546, (VX - 2.85, -0.85, 1.7), (VX - 3.2, -2.6, 1.7))])
light(s, T_SUNV)
# ---- S07 (540-680) 'Then, in 1944, a big list of the new books came out, the Journal of Books': the print shop; the printer pulls the catalogue off the press ----
s = 'S07'; r = S(s)
pt7 = char_on('S07_printer', 'organbuilder', s, (GX + 0.55, 1.05, 0), r, 'determined')
bs7 = char_on('S07_bookseller', 'teacher', s, (GX - 1.3, 1.95, 0), r, 'open_smile')
faces(pt7, [(540, 'determined'), (600, 'proud'), (640, 'happy')]); faces(bs7, [(540, 'open_smile'), (620, 'surprise'), (650, 'happy')])
COMBOS += [(pt7, 560, 'swing_down', 1, 'determined'), (pt7, 600, 'lean_reach', -1, 'proud'), (bs7, 624, 'clap', 1, 'surprise'), (pt7, 650, 'victory_up', 1, 'happy')]
for k, ro in enumerate(ROLL): krot(ro, 540, (0, 0, 0)); krot(ro, 680, (math.radians(720 * (1 if k else -1)), 0, 0))   # cyl() bakes rot into the mesh (axis now X), so the object spins on X only; q1/q2 keyed a second Y turn and stood the rollers upright
vis(CAT_G, [(600, 680)]); vis(PROLL, [S('S16')])
path(s, [(540, (GX + 1.8, -2.0, 1.9), (GX + 0.2, 1.6, 1.2)), (610, (GX + 0.4, -1.6, 1.6), (GX - 0.4, 1.5, 1.0)), (680, (GX - 0.5, 0.2, 1.4), (GX - 0.55, 1.35, 0.9))])   # push into the cover
light(s, T_G)
# ---- S08 (674-765) 'And it went to every home in the land, for free': dusk lane; he pushes catalogues through letter slots, door to door ----
s = 'S08'; r = S(s)
bs8 = char_on('S08_bookseller', 'teacher', s, (VX - 8.0, 2.0, 0.02), r, 'happy', arms=('arm', 'arm_songbook'))
faces(bs8, [(674, 'happy'), (720, 'open_smile')])
walk_far(bs8, 680, 760, 'walk_brisk', 1, 'happy', dirv=(1, 0.0))
for k, f_ in enumerate((700, 722, 744)): fxcard(f'S08_cat{k}', 'cat1944', (VX - 6.5 + k * 2.4, 2.7, 0.95), f_, 14, 0.22, C(s), grow=1.0, rise=0.05)
path(s, [(674, (VX - 9.0, -4.0, 1.6), (VX - 7.0, 2.6, 1.7)), (720, (VX - 6.0, -4.6, 2.6), (VX - 4.6, 2.8, 2.2)), (765, (VX - 3.0, -6.0, 6.5), (VX - 2.0, 4.0, 4.0))])   # crane up over the roofs
light(s, T_SUNV)
# ---- S09 (759-892) 'Families sat down, read every page, and picked out books to give on Christmas Eve': living room, the family on the sofa with the catalogue ----
s = 'S09'; r = S(s)
mo9 = char_on('S09_mom', 'womanS', s, (NX - 0.8, 2.2, 0.18), r, 'content'); da9 = char_on('S09_dad', 'guestM', s, (NX + 0.4, 2.2, 0.18), r, 'skeptical')
kd9 = char_on('S09_kid', 'kidS', s, (NX - 0.2, 1.7, 0), r, 'happy', scale=0.84)
faces(mo9, [(759, 'content'), (820, 'happy')]); faces(da9, [(759, 'skeptical'), (830, 'smile')]); faces(kd9, [(759, 'happy'), (800, 'open_smile'), (850, 'grin')])
COMBOS += [(kd9, 790, 'turn_and_point', 1, 'open_smile'), (mo9, 812, 'tilt_talk', -1, 'happy'), (da9, 836, 'think_chin', 1, 'smile'), (kd9, 860, 'victory_up', -1, 'grin')]
fxcard('S09_pagefx', 'cat1944', (NX - 0.2, 1.55, 1.05), 780, 90, 0.34, C(s), grow=1.0, rise=0.0)
path(s, [(759, (NX - 1.8, -1.8, 1.4), (NX - 0.2, 2.0, 1.0)), (892, (NX - 0.6, -1.2, 1.35), (NX - 0.2, 2.0, 1.0))])
light(s, T_N)
# ---- S10 (886-1004) 'That night, kids all over the land tore off the wrap and found books': Christmas Eve, the kid rips the paper: a book (tree lights pop on, relight R1) ----
s = 'S10'; r = S(s)
kd10 = char_on('S10_kid', 'kidS', s, (NX + 1.5, 1.0, 0), r, 'surprise', arms=('arm', 'arm_songbook'), scale=0.84)
faces(kd10, [(886, 'surprise'), (940, 'shock'), (962, 'open_smile'), (985, 'grin')])
COMBOS += [(kd10, 900, 'panic_clutch', 1, 'surprise'), (kd10, 944, 'toss', -1, 'shock'), (kd10, 970, 'victory_up', 1, 'grin')]
fxcard('S10_wrap', 'wrap_red', (NX + 1.6, 0.9, 0.9), 944, 16, 0.4, C(s), grow=1.6, rise=0.4)
# rvk r1 (row 17: 8 FX cards vs 1-4): S10 spark and S15 X cut; FX = lamp flare, S03 X, S14 ?, S15 check
path(s, [(886, (NX + 0.2, -2.2, 1.6), (NX + 1.8, 1.4, 1.2)), (1004, (NX + 1.0, -1.2, 1.3), (NX + 1.6, 1.1, 1.0))])
light(s, T_N)
# ---- S11 (998-1030) 'It worked.' close: the kid hugs the book ----
s = 'S11'; r = S(s)
kd11 = char_on('S11_kid', 'kidS', s, (NX + 1.5, 1.0, 0), r, 'grin', arms=('arm', 'arm_songbook'), scale=0.84)
faces(kd11, [(998, 'grin'), (1014, 'content')]); COMBOS += [(kd11, 1000, 'laugh_bob', 1, 'grin')]
path(s, [(998, (NX + 1.4, -0.3, 1.25), (NX + 1.5, 1.0, 1.2)), (1030, (NX + 1.45, -0.15, 1.22), (NX + 1.5, 1.0, 1.2))])
light(s, T_N)
# ---- S12 (1024-1115) 'Year after year, books stayed the number one gift': the shop; calendar pages flip 1946 -> 1963, the counter stack grows ----
s = 'S12'; r = S(s)
bs12 = char_on('S12_bookseller', 'teacher', s, (AX + 1.1, 2.0, 0), r, 'proud', arms=('arm', 'arm_songbook'))
faces(bs12, [(1024, 'proud'), (1070, 'happy')]); COMBOS += [(bs12, 1040, 'wave_hello', 1, 'happy'), (bs12, 1080, 'eureka_point_up', -1, 'proud')]
for y, (a_, b_) in zip((1946, 1951, 1957, 1963), ((1024, 1046), (1047, 1068), (1069, 1090), (1091, 1115))): vis(CALS_A[y], [(a_, b_)])
EXTRA = []
for j in range(8):
    b_ = box(f'S12_bk{j}', (AX - 0.3, 1.3, 1.34 + j * 0.06), (0.36, 0.26, 0.055), surf(f'bk{j % 4}', f'book{j % 4}', (1, 1)), bv=0.005, coll=C(s)); vis(b_, [(1030 + j * 9, 1115)]); EXTRA.append(b_)
path(s, [(1024, (AX - 1.2, -1.0, 1.55), (AX + 0.7, 1.9, 1.45)), (1115, (AX - 0.7, -0.8, 1.7), (AX + 0.8, 1.9, 1.6))])   # rvk r1 rows 21/25: closer, bookseller off the right edge
light(s, T_A)
# ---- S13 (1109-1165) 'Even the fisherman's kids got one': the quay; two kids show him their books; he deadpans, then a small smile ----
s = 'S13'; r = S(s)
fi13 = char_on('S13_fisher', 'choirman', s, (VX - 4.6, -3.95, 0.42), r, 'frown')
k1 = char_on('S13_kid1', 'kidS', s, (VX - 3.8, -2.6, 0.02), r, 'grin', arms=('arm', 'arm_songbook'), scale=0.84); k2 = char_on('S13_kid2', 'womanS', s, (VX - 5.4, -2.6, 0.02), r, 'open_smile', arms=('arm', 'arm_songbook'), scale=0.78)
faces(fi13, [(1109, 'frown'), (1140, 'stunned'), (1155, 'smile')]); faces(k1, [(1109, 'grin')]); faces(k2, [(1109, 'open_smile')])
COMBOS += [(k1, 1112, 'victory_up', 1, 'grin'), (k2, 1118, 'wave_hello', -1, 'open_smile'), (fi13, 1136, 'double_take', 1, 'stunned')]
path(s, [(1109, (VX - 3.4, -0.4, 1.6), (VX - 4.6, -3.5, 1.45)), (1165, (VX - 3.9, -0.8, 1.6), (VX - 4.6, -3.5, 1.5))])   # rvk r1 row 21: closer
light(s, T_SUNV)
# ---- S14 (1159-1255) 'But here's the thing. It was not just a love of stories.' the shop at night, he turns to us, a question mark pops ----
s = 'S14'; r = S(s)
bs14 = char_on('S14_bookseller', 'teacher', s, (AX + 0.5, 2.0, 0), r, 'smug')
faces(bs14, [(1159, 'smug'), (1190, 'side_eye'), (1222, 'skeptical')]); COMBOS += [(bs14, 1172, 'turn_and_point', -1, 'side_eye'), (bs14, 1214, 'think_chin', 1, 'skeptical')]
look(bs14, 1166, 'smug', 0)
fxcard('S14_q', 'fx_q', (AX + 1.0, 1.9, 2.05), 1200, 22, 0.32, C(s), grow=1.25, rise=0.06)
vis(CALS_A[1963], [S('S14')])
path(s, [(1159, (AX + 0.4, -1.2, 1.6), (AX + 0.5, 2.0, 1.5)), (1255, (AX + 0.45, -0.4, 1.62), (AX + 0.5, 2.0, 1.55))])
light(s, T_A)
# ---- S15 (1249-1404) REVEAL 'almost everything from abroad was held back, but the rules for paper were looser': the quay: toy crates get the red X, paper rolls get the green tick and roll ashore ----
s = 'S15'; r = S(s)
cu15 = char_on('S15_customs', 'gent', s, (WX + 1.4, 1.2, 0.02), r, 'skeptical')
faces(cu15, [(1249, 'skeptical'), (1300, 'frown'), (1346, 'smile')])
COMBOS += [(cu15, 1270, 'akimbo_scold', -1, 'frown'), (cu15, 1340, 'wave_hello', 1, 'smile'), (cu15, 1380, 'point_out_tilt', 1, 'smile')]
fxcard('S15_ok', 'fx_check', (WX + 1.5, 2.4, 1.5), 1346, 22, 0.45, C(s), grow=1.3)
for k, p_ in enumerate(PROLLS):   # the rolls roll ashore (rotation matched to travel: 1.1 m / r 0.45)
    x0 = p_.location.x; kloc(p_, 1350 + k * 6, (x0, 3.0, 0.45)); kloc(p_, 1396, (x0, -0.2, 0.45)); krot(p_, 1350 + k * 6, (math.pi / 2, 0, 0)); krot(p_, 1396, (math.pi / 2 + 3.2 / 0.45, 0, 0))
path(s, [(1249, (WX - 3.0, -3.6, 1.8), (WX - 1.2, 2.2, 1.2)), (1330, (WX - 0.4, -4.0, 1.8), (WX + 0.4, 2.4, 1.2)), (1404, (WX + 1.6, -3.4, 1.7), (WX + 1.6, 1.0, 1.0))])
light(s, T_SUNW)
# ---- S16 (1398-1500) 'Paper could still get in, so books took over Christmas': print shop, the roll feeds the press, the press spits books, dive down the stack ----
s = 'S16'; r = S(s)
pt16 = char_on('S16_printer', 'organbuilder', s, (GX + 0.55, 1.05, 0), r, 'grin'); bs16 = char_on('S16_bookseller', 'teacher', s, (GX - 1.3, 1.95, 0), r, 'happy', arms=('arm', 'arm_songbook'))
faces(pt16, [(1398, 'grin'), (1450, 'proud')]); faces(bs16, [(1398, 'happy'), (1440, 'open_smile')])
COMBOS += [(pt16, 1410, 'swing_down', 1, 'grin'), (bs16, 1430, 'victory_up', -1, 'open_smile'), (pt16, 1466, 'clap', 1, 'proud')]
for k, ro in enumerate(ROLL): krot(ro, 1398, (0, 0, 0)); krot(ro, 1500, (math.radians(900 * (1 if k else -1)), 0, 0))
for j in range(12):
    b_ = box(f'S16_bk{j}', (GX - 0.6, 1.4, 0.93 + j * 0.06), (0.36, 0.26, 0.055), surf(f'bk{j % 4}', f'book{j % 4}', (1, 1)), bv=0.005, coll=C(s)); vis(b_, [(1410 + j * 6, 1500)])
path(s, [(1398, (GX - 0.6, -1.0, 2.6), (GX - 0.6, 1.4, 1.4)), (1450, (GX - 0.2, -2.2, 1.9), (GX - 0.2, 1.6, 1.3)), (1500, (GX + 0.4, -1.5, 1.55), (GX + 0.2, 1.6, 1.25))])   # rvk r1 row 21: end closer (heads 10-12 % W)
light(s, T_G)
# ---- S17 (1494-END) PAYOFF today: night lane, lights on, the JOLABOKAFLOD book stall; a modern family reads, a kid holds a book up by the poster; ends on the poster ----
s = 'S17'; r = S(s)
kd17 = char_on('S17_kid', 'kidS', s, (VX + 1.4, 1.2, 0.02), r, 'happy', arms=('arm', 'arm_songbook'), scale=0.84)
sw17 = char_on('S17_mom', 'singerW', s, (VX + 2.4, 2.3, 0.02), r, 'content', arms=('arm', 'arm_songbook')); sm17 = char_on('S17_dad', 'singerM', s, (VX + 3.2, 2.2, 0.02), r, 'smile', arms=('arm', 'arm_songbook'))
ar17 = char_on('S17_reader', 'archivist', s, (VX - 1.6, 1.6, 0.02), r, 'content', arms=('arm', 'arm_songbook'))
faces(kd17, [(1494, 'happy'), (1560, 'open_smile'), (1650, 'grin')]); faces(sw17, [(1494, 'content'), (1600, 'happy')]); faces(sm17, [(1494, 'smile'), (1620, 'laugh')]); faces(ar17, [(1494, 'content'), (1610, 'smile')])
COMBOS += [(kd17, 1510, 'victory_up', 1, 'open_smile'), (sw17, 1530, 'tilt_talk', -1, 'happy'), (sm17, 1560, 'dip_talk', 1, 'smile'), (ar17, 1580, 'glance_shift', 1, 'smile'), (kd17, 1640, 'wave_hello', -1, 'grin'), (sm17, 1666, 'laugh_bob', 1, 'laugh')]
path(s, [(1494, (VX + 0.8, -5.0, 3.4), (VX + 1.2, 2.4, 2.0)), (1580, (VX + 0.9, -3.2, 1.8), (VX + 1.2, 1.8, 1.45)), (1640, (VX + 0.7, -2.0, 1.4), (EZX, EZY, 1.2)), (END, (EZX, EZY - 1.55, 1.2), (EZX, EZY, 1.18))])   # settles on the poster
light(s, T_SUNV)

# ---- r4 kinetic pass (rule 385 floors, 432 mandate). Preview r3 read move 46 % / fast 6.1 % / p90 15.6: pushes read as ~0 px/f.
# (a) WHIP-IN: the shot opens on a fast lateral pan that settles in 12 f (pan class, aim moves W m sideways); whoosh leads it (music_sth)
# (b) ORBIT DRIFT: the camera starts D m to the side of its keyed path and orbits back onto it (last key unchanged, so end framings and probes hold)
WHIP = {'S02': 1, 'S03': -1, 'S04': 1, 'S07': -1, 'S08': 1, 'S09': -1, 'S12': 1, 'S13': -1, 'S14': 1, 'S15': -1, 'S16': 1, 'S17': -1}
NXT = {a_: b_ for a_, b_ in zip(list(SH), list(SH)[1:])}
WOUT = {n_: WHIP[NXT[n_]] for n_ in SH if n_ in NXT and NXT[n_] in WHIP and n_ not in ('S05', 'S06', 'S11')}   # r4b (rule 435): the outgoing shot whips the same way in its last 10 f
DRIFT = {'S02': 0.5, 'S03': 0.6, 'S04': 0.5, 'S07': 0.6, 'S09': 0.5, 'S10': 0.45, 'S12': 0.5, 'S13': 0.45, 'S15': 0.6, 'S16': 0.5, 'S17': 0.8}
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
# ---- DOF (401/419, matrix row 16): prop macro S01 (the bare shelf) f/1.8, close S05/S06/S11 f/2.2-2.4; one foreground-bokeh shot (S09, f/2.0, the lamp shade in the near band) ----
for n_, fs_ in (('S07', 1.8), ('S01', 1.8), ('S05', 2.4), ('S06', 2.4), ('S11', 2.2), ('S09', 2.0), ('S14', 2.4)): L.CAM[n_].data.dof.aperture_fstop = fs_
fgx, fgy = NX - 1.17, -0.51   # rvk r1 (row 16: fg box read 0 px wide, the lamp sat off frame left): 1 m in front of the S09 camera, left third
cyl('S09_fg_stand', (fgx, fgy, 0.6), 0.03, 1.2, flat('brassfg', lin((176, 136, 64)), 0.35, metal=0.6), v=12, coll=C('S09'))
cyl('S09_fg_bowl', (fgx, fgy, 1.3), 0.2, 0.26, flat('shadefg', lin((250, 220, 160)), 0.6, emit=1.5), v=20, r2=0.13, coll=C('S09'))
for o_ in bpy.data.objects:
    if o_.name.startswith('S09_fg_'): o_['noink'] = 1
# ---- hero prop roughness (matrix row 15: hero materials 0.08-0.22) ----
for mn_ in ('brass', 'lampglassA', 'lampglassV', 'iron', 'pressiron', 'boathull', 'shiphull'):
    m_ = bpy.data.materials.get(mn_)
    if m_ and m_.node_tree and 'Principled BSDF' in m_.node_tree.nodes: m_.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.2
# ---- easter eggs (405/423, one+ per act) ----
# Act 1 (S01-S06): the UPPSELT (sold out) card on the bare gift shelf (S01/S02); the 1943 calendar (year offloaded, rule 189)
# Act 2 (S07-S13): ORIGIN PROP - the same Journal of Books cover from the press (S07) lies on the family sofa (S09)
# Act 3 (S14-S17): the 1944 catalogue cover framed on the book stall at the payoff (callback, S17)
card('S17_catframe', (VX + 3.4, 2.88, 1.6), 0.36, 0.48, 'cat1944', emit=0.45, ink=True, coll=C('S17'))
vis(CAT_N, [S('S09')])
# ======================= finish, shadows, ink, render settings =======================
# r19 (owner Nov 30 22:32Z: no one glitches through tables, chairs, sofas; blocking): any character whose footprint sits inside a piece of
# furniture at its shot's frames is moved to the near side (camera side if it was in the front half) with a 0.15 m gap; clipprobe.py must read 0
_FURN = [o_ for o_ in bpy.data.objects if o_.type == 'MESH' and any(k_ in o_.name for k_ in ('table_top', 'desk_top', 'sofa', '_bar', 'P_lamp', 'bench_top', 'pedestal', 'plinth', 'G_press', 'A_counter', 'G_board', 'W_booth', 'V_stall'))   # rvk: the press swallowed the printer in q1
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
FG = {'A': 8, 'G': 8, 'N': 10}; BW = {'A': 600, 'G': 600, 'N': 700}; RX = {'A': AX, 'G': GX, 'N': NX}
# r3 (stills r2: bright enough but no visible character shadows; the window keys sat outside under the wall top and the fills washed
# them out): SPOT window keys move INSIDE the room under the window top, 120 deg, aimed at the floor in front of the characters;
# fills and bounce at ~0.3 of r2 (lighttune test: 0.30-0.47 mean luma with shadows on the floor / back wall)
FG = {k: v * 0.3 for k, v in FG.items()}; BW = {k: v * 0.3 for k, v in BW.items()}
for o_ in bpy.data.objects:
    if o_.type != 'LIGHT' or o_.data.type == 'SUN' or o_.name[:2] not in ('A_', 'G_', 'N_'): continue
    if o_.name.endswith('_key'):
        o_.data.energy *= 1.8 * (0.8 if o_.data.type == 'SPOT' else 1.0)
        if o_.data.type == 'SPOT':
            rx_ = RX[o_.name[0]]; sx_ = 1 if o_.location.x > rx_ else -1
            o_.location = (rx_ + sx_ * 2.9, o_.location.y, 2.45)
            d_ = Vector((rx_ - sx_ * 0.6, 0.9, 0.0)) - o_.location; o_.rotation_euler = d_.to_track_quat('-Z', 'Y').to_euler()
            o_.data.spot_size = math.radians(120); o_.data.spot_blend = 0.5; o_.data.shadow_soft_size = 0.08
    elif o_.name.endswith('_fill'): o_.data.energy *= FG[o_.name[0]]
for r_, x_ in RX.items():
    plight(r_ + '_bounce', (x_, -0.6, 2.7), BW[r_], (1.0, 0.93, 0.84), 5.0, 'AREA', shadow=False)
# ---- in-shot relights (rule 400, mandated by 432): 2, each one uncut take, hero key stays hot, ambient (fill + bounce) moves ----
# R1 S10 Christmas Eve: the tree lights pop on and the room warms +55 % as the wrap comes off (944-962, 18 f); R2 S17 the stall lights pop on at 'Today' (1500-1520)
HAMB = [o_ for o_ in bpy.data.objects if o_.type == 'LIGHT' and o_.name.startswith('N_') and not o_.name.endswith('_key')]
for o_ in HAMB:
    e0 = o_.data.energy
    for f_, k_ in ((886, 0.7), (944, 0.7), (962, 1.1), (1030, 1.1), (1036, 1.0)):
        o_.data.energy = e0 * k_; o_.data.keyframe_insert('energy', frame=f_)
mtb_ = bpy.data.materials['treebulb']; nb_ = mtb_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
for f_, e_ in ((886, 0.2), (948, 0.2), (956, 4.0)): nb_.default_value = e_; nb_.keyframe_insert('default_value', frame=f_)
MKT = plight('S17_market', (VX + 1.6, 1.0, 3.2), 0.0, (1.0, 0.8, 0.5), 2.0, 'AREA', shadow=False); MKT.rotation_euler = (0, 0, 0)
for f_, e_ in ((1494, 60.0), (1500, 60.0), (1520, 420.0), (END, 420.0)): MKT.data.energy = e_; MKT.data.keyframe_insert('energy', frame=f_)
for f_, e_ in ((1494, 0.8), (1508, 0.8), (1516, 4.0)):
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
_RKC = {'S01': 'A', 'S02': 'A', 'S12': 'A', 'S14': 'A', 'S07': 'G', 'S16': 'G', 'S09': 'N', 'S10': 'N', 'S11': 'N'}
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
_RK = {'S01': 'A', 'S02': 'A', 'S12': 'A', 'S14': 'A', 'S07': 'G', 'S16': 'G', 'S09': 'N', 'S10': 'N', 'S11': 'N'}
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
ROOMK = {'S01': 'A', 'S02': 'A', 'S12': 'A', 'S14': 'A', 'S07': 'G', 'S16': 'G', 'S09': 'N', 'S10': 'N', 'S11': 'N'}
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
INKSC = {'S05': 0.0, 'S06': 0.0, 'S11': 0.0, 'S14': 0.0}   # rvk r1 (row 7: close-up shadow-side contour 21-33 px @1080 vs 8-20): no extra shadow-side push on close-ups, the card's own line is already wide there
sc['inkscale'] = json.dumps(INKSC)
for n_, (a_, b_) in SH.items():
    for k_, sgn_ in (('ink_tr', 1), ('key_tr', 1), ('ink_tr10', -1), ('key_tr10', -1)):
        nd_ = nt_.nodes.get(k_)
        if nd_ is None: continue
        nd_.inputs['X'].default_value = sgn_ * INKSIDE[n_] * _IPX[k_] * (INKSC.get(n_, 1.0) if k_ in ('ink_tr', 'ink_tr10') else 1.0); nd_.inputs['X'].keyframe_insert('default_value', frame=a_)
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
bpy.ops.wm.save_as_mainfile(filepath=os.environ.get('OUTBLEND', '/root/cc/blend/rvk.blend')); print('SCENE_OK all')
