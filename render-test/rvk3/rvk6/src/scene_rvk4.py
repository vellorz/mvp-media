# rvk3 Reykjavik Christmas book flood (Wed Dec 9 2026), built on the Stockholm sth8 engine. Former header: Stockholm / Nobel will short (fri-stockholm, Fri Dec 4 2026): Blender builder.   blender -b --python scene_sth.py   -> /root/cc/blend/rvk3.blend
# Built on the Barcelona bcn pipeline (lib.py rig from the d5lr4u motion library, cast cards, ink, render setup) + dshadow.py (rules 410 / 429:
# one directional silhouette shadow per character, no blob, outdoors under the sun and indoors under a visible window / lamp key).
# Sets (all new): P family parlour (x 0), O inventor's lab (x 100), Q city street + bank, sunny (x 200), T talks room (x 300),
# H prize hall (x 400), M map table (x 500), C Paris club 1895 (x 600), X Stockholm winter square, low sun (x 700).
import sys, os, math, random, json
sys.path.insert(0, '/root/cc/src')
import bpy, bmesh
from mathutils import Vector
import lib as L
if os.environ.get('FACES573'):   # owner-approved rules 573-578 (Dec 6 15:25Z): irregular clustered blinks, talk on ones (gap-audit kit, tkrtgf b736b0a)
    sys.path.insert(0, '/root/cc/src/gapkit'); import lib_faces_patch as LF; LF.apply(L); print('FACES573 on')
if os.environ.get('ARM16','0')=='1':   # rule 674 (owner 21:24Z): costume kit arm16 d9cf662 (3/4 arm roots on the facing side, far arm hidden; round-body shoulder pivot .158)
    sys.path.insert(0, '/root/cc/kits/c16b'); import arm16; print('ARM16', arm16.apply(L))
from lib import combo, box, cyl, sph, plane, flat, surf, card_mat, lin, vis, kloc, krot, kscale, empty, cam, char, face, faces, arm, bob, finish, lipsync, turn, look
import dshadow as DS
END = 1786   # v2 (owner Dec 5, rule 546): payoff 4 s+ (1666-1786)
sc = L.init(END); R = random.Random(7)
WORDS = json.load(open('/root/cc/vo/vo_final.words.json'))   # [[word, start, end], ...] on the trimmed take D
WT = [(w[0], w[1], w[2]) for w in WORDS]
def wf(i): return int(round((WORDS[i][1] + 0.1) * 30))
# shot table: overlaps are dissolves (10 f, both sides moving), touching ranges are hard cuts
# v4 (owner Dec 6 10:10Z: "scenes too quick ... the scene must be relative to what's happening in the narration"): every cut sits in the
# pause between two VO clauses (frame = (gap time + 0.1 s mix offset) x 30), one sentence or clause group per scene, no count target.
# S01 (rooftop drone over line 1, nobody on screen) and S14 (0.7 s empty aerial on "That night") are dropped: S02 now carries the whole
# first sentence with the bookseller and the kids on screen, S15 carries "That night, kids all over the land tore off the wrap".
_ST = [('S02', 0), ('S03', 122), ('S04', 174), ('S06', 306), ('S07', 360), ('S08', 489), ('S09', 534), ('S10', 582), ('S11', 690), ('S12', 771),
       ('S15', 891), ('S16', 1009), ('S17', 1067), ('S19', 1171), ('S20', 1261), ('S21', 1340), ('S23', 1448),
       ('S24', 1507), ('S25', 1555), ('S26', 1600), ('S27', 1666)]
if os.environ.get('RULE630', '1') == '1':   # rule 630 (owner approved Dec 7 17:26Z): the cut (start + 3 inside the join device) lands -3..+4 f of the next
    # sentence's first word; turn words (So/But/Then) 3-6 f BEFORE it. Was S04 -5 (You), S06 -2 (So), S15 -4 (That), S19 +3 (But).
    _ST = [(n_, {'S04': 177, 'S06': 304, 'S15': 893, 'S19': 1163}.get(n_, f_)) for n_, f_ in _ST]   # S25 'is' = mid-sentence clause cut, not a sentence join
SH = {n_: (f_, (_ST[i_ + 1][1] + 6) if i_ + 1 < len(_ST) else END) for i_, (n_, f_) in enumerate(_ST)}   # each shot runs 6 f past the next start: the cut sits inside the join device
ROOM8 = {'S03': 'Y', 'S09': 'G', 'S10': 'G', 'S12': 'N', 'S14': 'DN', 'S15': 'N', 'S16': 'A', 'S19': 'A', 'S20': 'WN', 'S21': 'O',
         'S23': 'G', 'S24': 'H', 'S25': 'MN', 'S26': 'PN', 'S27': 'MN'}
OUT8 = ('S01', 'S02', 'S04', 'S06', 'S07', 'S08', 'S11', 'S17')   # sunlit outdoor shots; night outdoor shots key on lamps like rooms
sc['shots'] = json.dumps(SH)
GHOST = {'S01': (0, 64), 'S14': (898, 954)}   # v4: dropped scenes still built (shots3 code) but never rendered or listed in sc['shots']
SH.update(GHOST)
LENS = {n_: 30 for n_ in SH}
LENS.update({'S01': 26, 'S04': 26, 'S08': 40, 'S10': 55, 'S14': 26, 'S19': 36, 'S25': 26, 'S26': 26, 'S27': 34})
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
SPEED = {'st': 0.096 / 10, 'nm': 0.140 / 8, 'br': 0.186 / 6, 'jog': 0.06, 'sprint': 0.10}   # runs: bcn jog 0.06 m/f
def walk_move(ch, f, name, side, face_, dirv=None):
    WALKS.append((ch, f, name, side, face_)); combo(ch, f, name, side=side, face=face_)
    st = L.MO.COMBOS[name].get('walk_style', name); ev = [e for e in L.MO.COMBOS[name]['events'] if e['ch'] == 'legs']; a, b = f + ev[0]['at'], f + ev[-1]['at']
    r = ch['root']; p0 = tuple(r.location); d = SPEED.get(st, 0.03) * (b - a) * L.HR * L.BSY[L.CI[ch['kind']]['body']] / 1.075   # rvk Dec 5: kid build strides shorter   # rule 412 tall legs: stride travel x HR (London note) or the feet skate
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
def seat(ch, seat_z=0.5, f_sit=None):
    """v2 (owner Dec 5, rule 535): seated pose. A second body card (<kind>_bodysit: knees + short shins, cast.bodysit drop 258 rows = 0.277 m)
    replaces the standing card from f_sit (or from the start); the root drops so the hem rests on the cushion (over 6 f when f_sit is given: the
    standing legs sink behind the floor/sofa while the bodies swap). Seated characters take no lib.combo moves (the split torso/legs rig would
    bring the standing legs back): faces + direct arm keys only."""
    r = ch['root']; b0 = bpy.data.objects[r.name + '_body']
    sb = b0.copy(); sb.data = b0.data.copy(); sb.name = r.name + '_bodysit'
    for c_ in b0.users_collection: c_.objects.link(sb)
    sb.parent = r; sb.location = b0.location; sb.data.materials.clear(); sb.data.materials.append(card_mat(ch['kind'] + '_bodysit', ch['kind'] + '_bodysit'))
    dz = (0.747 - (seat_z + 0.03)) * r.scale[2]; z0 = r.location.z
    rng = ch['rng']
    if f_sit is None:
        ch['sitvis'] = (b0, [(-10, -5)], sb, [(rng[0], rng[1])]); r.location.z = z0 - dz
    else:
        ch['sitvis'] = (b0, [(rng[0], f_sit - 1)], sb, [(f_sit, rng[1])])
        kloc(r, f_sit - 4, (r.location.x, r.location.y, z0)); kloc(r, f_sit + 1, (r.location.x, r.location.y, z0 - dz * 1.04)); kloc(r, f_sit + 4, (r.location.x, r.location.y, z0 - dz))
    ch['seated'] = True; SEATED.append(ch)
    return ch
SEATED = []
SHOT_LIGHT = {}
def light(shot, tgt): SHOT_LIGHT[shot] = tgt
exec(open('/root/cc/src/rbr/arm3_port.py').read())   # v3 (owner Dec 5 23:29Z): Rick-clone rig standard (ARM3 rubber hose + alive + armcheck)
exec(open('/root/cc/src/rbr/sets3.py').read())
# v2 (owner Dec 5 rule 542, "textures on the wall look glitched"): wallpaper was mapped in each wall box's own object space, so the window-wall
# segments (and any resized box) showed the pattern stretched into stripes and offset between segments. Wallpapers now map in world space.
for _m in bpy.data.materials:
    if not _m.use_nodes: continue
    _N = _m.node_tree.nodes; _ti = [n for n in _N if n.type == 'TEX_IMAGE' and n.image and n.image.name.startswith('wp_')]
    _tc = [n for n in _N if n.type == 'TEX_COORD']
    if _ti and _tc:
        _g = _N.new('ShaderNodeNewGeometry'); _mp = [n for n in _N if n.type == 'MAPPING']
        for _l in list(_m.node_tree.links):
            if _l.from_node == _tc[0]: _m.node_tree.links.remove(_l)
        if _mp: _m.node_tree.links.new(_g.outputs['Position'], _mp[0].inputs['Vector'])
        print('WPWORLD', _m.name)
exec(open(os.environ.get('SHOTS3', '/root/cc/src/rbr/shots3.py')).read())
exec(open('/root/cc/src/rbr/v4_frame.py').read())   # v4: narration-led framing (subject large, cards face the lens)
# ---- r4 kinetic pass (rule 385 floors, 432 mandate). Preview r3 read move 46 % / fast 6.1 % / p90 15.6: pushes read as ~0 px/f.
# (a) WHIP-IN: the shot opens on a fast lateral pan that settles in 12 f (pan class, aim moves W m sideways); whoosh leads it (music_sth)
# (b) ORBIT DRIFT: the camera starts D m to the side of its keyed path and orbits back onto it (last key unchanged, so end framings and probes hold)
WHIP = {}   # sth7: joins are devices (rb/rebuild_b.py)
NXT = {a_: b_ for a_, b_ in zip(list(SH), list(SH)[1:])}
WOUT = {n_: WHIP[NXT[n_]] for n_ in SH if n_ in NXT and NXT[n_] in WHIP and n_ not in ('S15',)}   # r4b (rule 435): the outgoing shot whips the same way in its last 10 f
DRIFT = {}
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
exec(open('/root/cc/src/rbr/devices4.py').read())
# ---- r4b DOF (401/419, matrix row 16): two prop macros at f/1.8 (S01 dynamite, S13 stamp); one foreground-bokeh shot (S08, f/2.0, coat stand in the near band) ----
# r25 (row 16, a76lkz blur measurer compares Laplacian variance: a flat black hat read 30 px whatever the blur): tweed check cap + coat, contrast 0.57 -> ~9 px
for o_ in bpy.data.objects:
    if o_.name.startswith('FG_'): o_['noink'] = 1   # r25 (a76lkz 5bd0bd6 row 16: ink hulls on a defocused occluder read as sharp edges)
# ---- r4c hero prop roughness (matrix row 15: hero materials 0.08-0.22; reflective stage 0.08 above) ----
for mn_ in ('dynred', 'folder', 'bin', 'bankdoor', 'iron', 'lampglassD', 'stonecol', 'stonecolX'):
    m_ = bpy.data.materials.get(mn_)
    if m_ and m_.node_tree and 'Principled BSDF' in m_.node_tree.nodes: m_.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.2
# ---- r4 easter eggs (405/423, one+ per act) ----
# Act 1 (S01-S05): a stencilled crate DYNAMITE 1867 (the year of Nobel's dynamite patent) in the lab corner, military-stencil type class (403)
# r29 (verifier rows 20/22: the egg crate's stencil was cut by the left frame edge and hidden by the inventor's leg; two DYNAMITE crates):
# one crate only, the centre O_crate carries the DYNAMITE 1867 stencil (its label card swapped below)
# Act 2 (S06-S13): ORIGIN PROP - the will the nephew threw in the bin (S06) is still in the parlour bin when the family gives in (S13)
# sth8: cyl('S13_bin', (PX + 0.45, 0.45, 0.28), 0.2, 0.56, flat('bin', lin((120, 120, 130)), 0.6), v=16, coll=C('S13'))
# sth8: _cw = sph('S13_binwill', (PX + 0.45, 0.45, 0.60), 0.13, flat('crumple', lin((236, 230, 214)), 0.9), coll=C('S13'), seg=14)   # r23 (verifier row 22: the 'crumpled' will read as a flat sheet): a real crumpled paper ball
# sth8: _rng = random.Random(1301)
# sth8: for v_ in _cw.data.vertices: v_.co *= 0.72 + 0.42 * _rng.random()
# sth8: for p_ in _cw.data.polygons: p_.use_smooth = False   # faceted creases read as crumpled paper   # r15: crumpled will ball, bin inside the frame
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
if os.environ.get('VERB609') == '1': VPHASE = 'drop'; exec(open('/root/cc/src/rbr/verbs609.py').read())   # rules 609/610
for c_, f_, k_, sd_, fc_ in COMBOS:
    try: combo(c_, f_, k_, side=sd_, face=fc_)
    except Exception as e: print('COMBO_FAIL', c_['inst'], k_, e)
print('COMBOS', len(COMBOS) + len(WALKS), len(set([k for _, _, k, _, _ in COMBOS] + [w_[2] for w_ in WALKS])))
if os.environ.get('VERB609') == '1': VPHASE = 'apply'; exec(open('/root/cc/src/rbr/verbs609.py').read())
if os.environ.get('HAT70') == '1': exec(open('/root/cc/src/rbr/hats70.py').read())   # G70 Rick hat cards on hp
sc['air'] = json.dumps(sorted(L.AIR))
if not os.environ.get('FACES573'): exec(open('/root/cc/src/rb8/churn8.py').read())
else:   # rule 577 retires 502's sibling flicks; rule 574: expression swaps 1/3 under a blink, 1/3 through a 1-2 f in-between, 1/3 pop
    exec(open('/root/cc/src/rb8/churn8.py').read().split('_CH = 0')[0])
    import faces_rick as FR, zlib as _zl; _sw = {'blink': 0, 'inbetween': 0, 'pop': 0}
    for ch_ in ALL:
        seq_ = sorted(ch_['faces'], key=lambda x: x[0]); add_ = []
        for i_ in range(1, len(seq_)):
            f_, k_ = seq_[i_]; pk_ = seq_[i_ - 1][1]
            if k_ == pk_ or k_.startswith(('talk', 'blink')) or pk_.startswith(('talk', 'blink')) or '~' in k_: continue
            if f_ - seq_[i_ - 1][0] < 4 or f_ <= ch_['rng'][0]: continue
            st_ = FR.swap_style((_zl.crc32(ch_['inst'].encode()) + f_ * 7) & 0xffff)
            bk_ = 'blink' + (k_[k_.index('@'):] if '@' in k_ else '')
            if bk_ not in ch_['F']: bk_ = 'blink'
            base_ = k_.split('@')[0]; sib_ = [x for x in _SIB.get(base_, []) if x in ch_['F']]
            if st_ == 'blink' and bk_ in ch_['F']: add_ += [(f_ - 1, bk_)]; _sw['blink'] += 1
            elif st_ == 'inbetween' and sib_: add_ += [(f_, sib_[0]), (f_ + 1, k_)]; _sw['inbetween'] += 1
            else: _sw['pop'] += 1
        ch_['faces'] += add_
    print('SWAP574', _sw)
alive_all(ALL)
if os.environ.get('FACES573'):   # v5 test: a turn/expression key landing inside a talk run flashed 1 f (S07 418 smug@F, 444, 470): inside talk spans only talk mouths and blinks
    import re as _re; _dropped = 0
    for ch_ in ALL:
        tf_ = sorted(set(ch_.get('_talkframes', ())))
        if not tf_: continue
        spans_ = []
        for f_ in tf_:
            if spans_ and f_ - spans_[-1][1] <= 6: spans_[-1][1] = f_
            else: spans_.append([f_, f_])
        def _in(f_): return any(a_ < f_ <= b_ for a_, b_ in spans_)
        keep_ = []
        for f_, k_ in ch_['faces']:
            b_ = k_.split('@')[0]
            if _in(f_) and '@' in k_ and not b_.startswith('blink') and not _re.match(r'.*_t\d$', b_): _dropped += 1; continue   # combo head turns inside a talk run flashed 1 f (no angled talk schedule yet)
            keep_.append((f_, k_))
        ch_['faces'] = keep_
    print('TALKSPAN_DROPPED', _dropped)
for a in ALL: finish(a)
_ac = L.armcheck(ALL, '/root/cc/blend/armcheck_rvk4.json'); print('ARMCHECK', _ac if not isinstance(_ac, (list, dict)) else len(_ac))
for a in SEATED:   # v2: finish() keys the standing body card over the whole shot; the seated swap wins
    b0_, r0_, sb_, r1_ = a['sitvis']; vis(b0_, r0_); vis(sb_, r1_); a['split'] = a.get('split', None)
    assert 'lean' not in a or a.get('lean') is None, 'seated character got a combo rig: ' + a['inst']
exec(open('/root/cc/src/rb8/prune8.py').read())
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
    if tg is None or tw is None or a['shot'] in OUT8: continue   # r29: outdoors no offset (verifier row 13: the S05 sun shadow already started too far from the feet)
    s0_ = SH[a['shot']][0]; bpy.context.scene.frame_set(s0_)
    rp = a['root'].matrix_world.translation; lp = tg.matrix_world.translation
    d_ = Vector((rp.x - lp.x, rp.y - lp.y, 0.0))
    if d_.length < 1e-4: continue
    d_.normalize()
    for c_ in tw.constraints:
        if c_.type == 'COPY_LOCATION': c_.use_offset = True
    tw.location = d_ * 0.0; _ntw += 1   # r29b: offset withdrawn (it pushed indoor shadows off the feet); the self-shadow seam is now cut by light linking below
print('TWIN_OFFSET', _ntw)
_OUT = OUT8   # r25 (verifier rows 13/14/28: indoors the only visible character shadow was two detached grey dots off the shoe caps):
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
FG = {'Y': 8, 'A': 8, 'G': 8, 'N': 6, 'F': 6, 'K': 7, 'O': 4, 'H': 8}; BW = {'Y': 600, 'A': 600, 'G': 600, 'N': 450, 'F': 350, 'K': 500, 'O': 250, 'H': 500}; RX = {'Y': YX, 'A': AX, 'G': GX, 'N': NX, 'F': FX, 'K': KX, 'O': OX, 'H': HX}
# r3 (stills r2: bright enough but no visible character shadows; the window keys sat outside under the wall top and the fills washed
# them out): SPOT window keys move INSIDE the room under the window top, 120 deg, aimed at the floor in front of the characters;
# fills and bounce at ~0.3 of r2 (lighttune test: 0.30-0.47 mean luma with shadows on the floor / back wall)
FG = {k: v * 0.3 for k, v in FG.items()}; BW = {k: v * 0.3 for k, v in BW.items()}
for o_ in bpy.data.objects:
    if o_.type != 'LIGHT' or o_.data.type == 'SUN' or o_.name[:2] not in ('Y_', 'A_', 'G_', 'N_', 'F_', 'K_', 'O_', 'H_'): continue
    if o_.name.endswith('_key'):
        o_.data.energy *= 1.8 * (0.8 if o_.data.type == 'SPOT' else 1.0)
        if o_.data.type == 'SPOT':
            rx_ = RX[o_.name[0]]; sx_ = 1 if o_.location.x > rx_ else -1
            o_.location = (rx_ + sx_ * 2.9, o_.location.y, 2.45)
            d_ = Vector((rx_ - sx_ * 0.6, 0.9, 0.0)) - o_.location; o_.rotation_euler = d_.to_track_quat('-Z', 'Y').to_euler()
            o_.data.spot_size = math.radians(120); o_.data.spot_blend = 0.5; o_.data.shadow_soft_size = 0.08
    elif o_.name.endswith('_fill'): o_.data.energy *= FG[o_.name[0]]
for r_, x_ in RX.items():
    plight(r_ + '_bounce', (x_, 0, 2.6), BW[r_], (1.0, 0.93, 0.84), 5.0, 'AREA', shadow=False)
# ---- r4 in-shot relights (rule 400, mandated by 432): 2, each one uncut take, hero key stays hot, ambient (fill + bounce) moves ----
exec(open('/root/cc/src/rbr/relight3.py').read())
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
_RKC = ROOM8
_cm = bpy.data.materials.new('contact_sh'); _cm.use_nodes = True; _nt = _cm.node_tree; _N = _nt.nodes; _N.clear()
_tc = _N.new('ShaderNodeTexCoord'); _sg = _N.new('ShaderNodeTexGradient'); _sg.gradient_type = 'SPHERICAL'
_mp = _N.new('ShaderNodeMapping'); _mp.inputs['Scale'].default_value = (2.0, 2.0, 1.0); _mp.inputs['Location'].default_value = (0, 0, 0)
_nt.links.new(_tc.outputs['Object'], _mp.inputs['Vector']); _nt.links.new(_mp.outputs['Vector'], _sg.inputs['Vector'])
_ma = _N.new('ShaderNodeMath'); _ma.operation = 'MULTIPLY'; _ma.inputs[1].default_value = 0.62; _nt.links.new(_sg.outputs['Fac'], _ma.inputs[0])
_df = _N.new('ShaderNodeEmission'); _df.inputs['Color'].default_value = (0.0, 0.0, 0.0, 1); _df.inputs['Strength'].default_value = 0.0   # r25 (verifier: grey noisy smudges at the feet): unlit black, no lamp sampling noise
_tr = _N.new('ShaderNodeBsdfTransparent'); _mx = _N.new('ShaderNodeMixShader'); _nt.links.new(_ma.outputs[0], _mx.inputs['Fac']); _nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_df.outputs[0], _mx.inputs[2])
_ou = _N.new('ShaderNodeOutputMaterial'); _nt.links.new(_mx.outputs[0], _ou.inputs['Surface'])
for a_ in ALL:
    if a_['shot'] in OUT8:
        _su = bpy.data.objects[SUN_OF[a_['shot']]]; _d = _su.matrix_world.to_quaternion() @ Vector((0, 0, -1)); _d = Vector((_d.x, _d.y, 0)).normalized()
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
_RK = ROOM8
FLIPC = set()
for a_ in ALL:
    n_ = a_['shot']; s0_, s1_ = SH[n_]; sc.frame_set((s0_ + s1_) // 2); cm_ = bpy.data.objects['cam_' + n_]
    tg_ = bpy.data.objects['tgt_' + n_].matrix_world.translation.copy(); hp_ = a_['root'].matrix_world.translation + Vector((0, 0, 1.3))
    def _kp(at):
        if n_ in OUT8:
            su_ = bpy.data.objects[SUN_OF[n_]]; return at - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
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
inkc = N_('CompositorNodeMixRGB'); inkc.name = 'ink_col'; inkc.blend_type = 'MIX'; inkc.inputs[2].default_value = (*[(lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)(int(v) / 255) for v in os.environ.get('CINK_RGB', '45,28,37').split(',')], 1.0)   # Dec 8 (costume thread: ring read violet 39-43/21-28/46-49 vs Rick 38,22,30): input 45,28,37 reads 38,22,30 after AgX Punchy (test l607/ink/inktest.py); old plum 46,28,54 = CINK_RGB=46,28,54
dl2 = N_('CompositorNodeDilateErode'); dl2.name = 'rim_dil'; dl2.mode = 'DISTANCE'; dl2.distance = 4
rsb = N_('CompositorNodeMath'); rsb.operation = 'SUBTRACT'; rsb.use_clamp = True
mu = N_('CompositorNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 0.0   # rule 479 (owner Dec 3): no white outline   # r10 (verifier row 12: no visible pale wrap at 0.24 screen): an even cream band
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
kmu = N_('CompositorNodeMath'); kmu.operation = 'MULTIPLY'; kmu.inputs[1].default_value = 0.0   # rule 479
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
    if o_.name.startswith('FG_'): o_.pass_index = 4
id4 = N_('CompositorNodeIDMask'); id4.index = 4; id4.use_antialiasing = True; lk(next(o_ for o_ in rl.outputs if o_.name in ('IndexOB', 'Object Index')), id4.inputs[0])
i4b = N_('CompositorNodeBlur'); i4b.filter_type = 'GAUSS'; i4b.size_x = 8; i4b.size_y = 8; lk(id4.outputs[0], i4b.inputs['Image'])
fgb = N_('CompositorNodeBlur'); fgb.name = 'fg_soft'; fgb.filter_type = 'GAUSS'; fgb.size_x = 6; fgb.size_y = 6   # r25 (row 16 edge measurer: f/2 + 6 + post 3 = 11 px); lk(kmx.outputs[0], fgb.inputs['Image'])
fgm = N_('CompositorNodeMixRGB'); fgm.blend_type = 'MIX'; lk(i4b.outputs[0], fgm.inputs[0]); lk(kmx.outputs[0], fgm.inputs[1]); lk(fgb.outputs[0], fgm.inputs[2])
id6 = N_('CompositorNodeIDMask'); id6.index = 6; id6.use_antialiasing = True; lk(next(o_ for o_ in rl.outputs if o_.name in ('IndexOB', 'Object Index')), id6.inputs[0])
fxd = N_('CompositorNodeDilateErode'); fxd.name = 'fx_dil'; fxd.mode = 'DISTANCE'; fxd.distance = 3; lk(id6.outputs[0], fxd.inputs[0])
fxr = N_('CompositorNodeMath'); fxr.operation = 'SUBTRACT'; fxr.use_clamp = True; lk(fxd.outputs[0], fxr.inputs[0]); lk(id6.outputs[0], fxr.inputs[1])
fxm = N_('CompositorNodeMixRGB'); fxm.name = 'ink_col_fx'; fxm.blend_type = 'MIX'; fxm.inputs[2].default_value = inkc.inputs[2].default_value[:]; lk(fxr.outputs[0], fxm.inputs[0]); lk(fgm.outputs[0], fxm.inputs[1])
lk(fxm.outputs[0], co_.inputs['Image'])   # r20 (verifier row 17: steam/POP puffs had no dark border): 3 px plum border around every FX card
fgo = N_('CompositorNodeOutputFile'); fgo.name = 'fg_mask_out'; fgo.base_path = '//fgmask/'; fgo.format.file_format = 'PNG'; fgo.format.color_mode = 'BW'
fgo.file_slots[0].path = 'fg_'; lk(i4b.outputs[0], fgo.inputs[0])   # r19b (row 16): the occluder matte per frame, so the grade can keep its delivery sharpen + grain off the defocused hat
from bpy_extras.object_utils import world_to_camera_view as _w2c
ROOMK = ROOM8
INKSIDE = {}
for n_, (a_, b_) in SH.items():
    sc.frame_set((a_ + b_) // 2); cm_ = bpy.data.objects['cam_' + n_]; tg_ = bpy.data.objects['tgt_' + n_].matrix_world.translation.copy()
    if n_ in OUT8:
        su_ = bpy.data.objects[SUN_OF[n_]]; kp_ = tg_ - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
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
    if n_ in OUT8:
        su_ = bpy.data.objects[SUN_OF[n_]]; kp_ = c_ - (su_.matrix_world.to_quaternion() @ Vector((0, 0, -1))) * 50
    else:
        k_ = bpy.data.objects.get(ROOMK.get(n_, 'A') + '_key'); kp_ = k_.matrix_world.translation if k_ else c_ + Vector((3, 0, 3))
    p0 = _w2c(sc, cm_, c_); pk = _w2c(sc, cm_, kp_); px_ = _w2c(sc, cm_, c_ + o_.matrix_world.to_3x3() @ Vector((1, 0, 0)))
    keyright = (pk.x > p0.x) if pk.z > 0 else (pk.x < p0.x); texright = px_.x > p0.x
    if keyright != texright: o_.scale.x *= -1; _flip += 1
print('TORSO_FLIP', _flip)
# r11 (row 19): per-head skin trim from the last look check (object colour multiplies the head emission; 1 = unchanged)
SKC = {a_['inst']: (0.85, 0.85, 0.85) for a_ in ALL if a_['kind'] in () and a_['shot'] not in OUT8}   # sth8: by kind (r12 trims were per instance)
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
bpy.ops.wm.save_as_mainfile(filepath=os.environ.get('OUTBLEND', '/root/cc/blend/rvk3.blend')); print('SCENE_OK all')
