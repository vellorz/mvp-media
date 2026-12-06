# ===== ams4 shots: 25 scenes on the VO words (SHOTLIST_V4; rules 520/533/535 say-it-show-it, 521 quote whole on screen, 534 time-setters, 546 payoff) =====
WFR = {}
for i_, w_ in enumerate(WORDS): WFR.setdefault(w_[0].strip('.,?!"').lower(), []).append(int(round((w_[1] + 0.1) * 30)))
def wfe(i): return int(round((WORDS[i][2] + 0.1) * 30))
KUSE = {}   # rule 476: per-shot kinds (no two in one scene share a Rick id) and scene counts per kind
def CH(inst, kind, shot, loc, face0='neutral', arms=('arm', 'arm'), walker=False):
    ks = KUSE.setdefault(shot, [])
    assert kind not in ks, f'{shot}: kind {kind} twice (rule 476 / Rick ids)'
    ks.append(kind)
    _pr = L.CI[kind].get('props', []); arms = tuple(a_ if (a_ == 'arm' or a_[4:] in _pr) else ('arm_' + _pr[0] if _pr and a_[4:] in ('bag', 'basket') and _pr[0] in ('bag', 'basket') else 'arm') for a_ in arms)
    for a_ in arms: assert a_ == 'arm' or a_[4:] in _pr, (kind, a_)
    return char_on(f'{shot}_{inst}', kind, shot, loc, S(shot), face0, arms=arms, walker=walker)
POOL = ['neutral', 'smile', 'happy', 'content', 'look_up', 'side_eye', 'grin', 'eager']
def walkers(shot, specs, f0, f1, seed=0):
    out = []
    for i_, sp_ in enumerate(specs):
        k_, x_, y_, side_, st_ = sp_[:5]; arms_ = sp_[5] if len(sp_) > 5 else ('arm', 'arm'); dirv = sp_[6] if len(sp_) > 6 else None
        w_ = CH(f'w{i_}', k_, shot, (x_, y_, 0), 'neutral', arms=arms_); drift_faces(w_, f0, f1, POOL, 90 + i_ + seed * 7, step=(12, 24))
        walk_far(w_, f0 + 2 * i_, f1, st_, side_, 'neutral', dirv); out.append(w_)
    return out
def crowd(shot, specs, f0, f1, pool=None, seed=0):
    out = []
    for i_, sp_ in enumerate(specs):
        k_, x_, y_, fc_ = sp_[:4]; arms_ = sp_[4] if len(sp_) > 4 else ('arm', 'arm')
        c_ = CH(f'c{i_}', k_, shot, (x_, y_, 0), fc_, arms=arms_); drift_faces(c_, f0 + 3 * i_, f1, pool or POOL, 300 + i_ + seed * 11, step=(14, 28)); out.append(c_)
    return out
def lockcam(o, shot):
    tc = o.constraints.new('LOCKED_TRACK'); tc.target = L.CAM[shot]; tc.track_axis = 'TRACK_NEGATIVE_Y'; tc.lock_axis = 'LOCK_Z'
def snowfall(tag, shot, c, f0, f1, n=60, spread=(4.0, 3.0), h=4.0, z0=0.0, seed=1):
    rr = random.Random(seed); m = flat('flake', lin((250, 252, 255)), 0.6, emit=0.5)
    for k in range(n):
        o = sph(f'{tag}_fl{k}', (0, 0, 0), 0.018 + rr.random() * 0.014, m, coll=C(shot), seg=6); o.visible_shadow = False; o['noink'] = 1
        x0 = c[0] + rr.uniform(-spread[0], spread[0]); y0 = c[1] + rr.uniform(-spread[1], spread[1]); ph0 = rr.random(); sp = 0.012 + rr.random() * 0.01
        for f in range(f0, f1 + 1, 6):
            z = z0 + h - ((f - f0) * sp + ph0 * h) % h; o.location = (x0 + 0.15 * math.sin(f * 0.07 + k), y0, z); o.keyframe_insert('location', frame=f)
        vis(o, [(f0, f1)])
def fall(o, f0, p0, p1, dur=8, bounce=0.03, rot=None):
    """a prop with a source and a landing (rule 382): held at p0, drops (accelerating) to p1, one small bounce, rests (537)"""
    kloc(o, f0 - 1, p0)
    for j in range(1, dur + 1):
        t = j / dur; kloc(o, f0 + j, (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t, p0[2] + (p1[2] - p0[2]) * t * t))
    kloc(o, f0 + dur + 2, (p1[0], p1[1], p1[2] + bounce)); kloc(o, f0 + dur + 4, p1)
    if rot: krot(o, f0 - 1, (0, 0, 0)); krot(o, f0 + dur, rot)
TROT_N = 4
def horse_card(n, coat, shot, keys, f0, f1, step=4):
    """2D horse (ams asset): 4 trot cards swapped every `step` f while moving, a stand card when still; hooves on ground_z (keys [(f,(x,y,z))])"""
    root = empty(n, keys[0][1], coll=C(shot)); lockcam(root, shot)
    for f, p in keys: kloc(root, f, p)
    for fc in root.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    moving = [(fa, fb) for (fa, pa), (fb, pb) in zip(keys, keys[1:]) if math.dist(pa, pb) > 0.05]
    cards = {}
    for ph_ in ['stand', 0, 1, 2, 3]:
        o = plane(f'{n}_{ph_}', (0, 0, 0), 3.2, 2.4, card_mat(f'horse_{coat}_{ph_}', f'horse_{coat}_{ph_}', emit=0.25), coll=C(shot)); o.parent = root; o.location = (0, 0.02, 1.11); o['noink'] = 1; o['chr_horse'] = 1; cards[ph_] = o
    rngs = {ph_: [] for ph_ in cards}
    for f in range(f0, f1 + 1):
        mv = next(((a, b) for a, b in moving if a <= f < b), None)
        rngs[((f - mv[0]) // step) % TROT_N if mv else 'stand'].append(f)
    for ph_, fr in rngs.items():
        rs = []
        for f in fr:
            if rs and f == rs[-1][1] + 1: rs[-1][1] = f
            else: rs.append([f, f])
        vis(cards[ph_], [tuple(r_) for r_ in rs] if rs else [(-10, -9)])
    sh = plane(n + '_shadow', (0, 0, 0), 2.8, 0.9, card_mat('shadowblob', 'shadow', emit=0.0), coll=C(shot), horiz=True); sh.parent = root; sh.location = (0, 0, 0.006); sh.visible_shadow = False; vis(sh, [(f0, f1)])
    HORSES.append((root, shot)); return root
HORSES = []
def rider(ch, horse, dz=0.95, dy=-0.05):
    """the saint SITS on the horse (owner Nov 30): rider body card = robe cut at mid-thigh + one bent near leg (rider_tex_ams4.py)"""
    ch['root'].parent = horse; ch['root'].location = (-0.02, dy, dz); ch['rider'] = True; ch['seated'] = True
    o_ = bpy.data.objects.get(ch['root'].name + '_body')
    if o_: o_.data.materials[0] = card_mat('saint_ride', 'saint_ride', emit=0.3)
def onboard(ch, boat, local):
    ch['root'].parent = boat; ch['root'].location = local
def pt(f): return f
# ---------------------------------------------------------------- S01 (0-86) HOOK: drone dive over the 1850 canal; gable stone 1850; the teacher walks home with his book
s = 'S01'; r = S(s); TX = TEACH_X
te1 = CH('teacher', 'teacher', s, (TX - 4.5, 5.2, 0), 'content', arms=('arm', 'arm_readbook'))
faces(te1, [(0, 'content'), (30, 'smile'), (60, 'happy')]); walk_far(te1, 6, 86, 'walk_stroll', 1, 'smile')
walkers(s, [('womanB', TX + 6.0, 6.0, -1, 'walk', ('arm', 'arm_basket')), ('oldman', TX - 9.0, 6.4, 1, 'walk_stroll', ('arm', 'arm_cane')), ('kidC', TX + 3.0, 4.6, -1, 'jog'),
            ('official', TX - 2.0, -5.0, 1, 'walk'), ('granny', TX + 9.0, -5.6, -1, 'walk_stroll')], 2, 86, seed=1)
BARGE = bpy.data.objects.get('A_boat1')
if BARGE: kloc(BARGE, 0, (TX + 14.0, -2.0, -0.75)); kloc(BARGE, 90, (TX + 2.0, -2.0, -0.75))
path(s, [(0, (TX - 16.0, -9.0, 21.0), (TX - 2.0, 7.4, 5.5), 24), (26, (TX - 7.5, -3.5, 9.5), (TX - 1.2, 7.4, 4.2), 24), (52, (TX - 4.0, 0.6, 4.6), (TX - 1.0, 7.4, 3.2), 24),
         (72, (TX - 2.0, 2.4, 2.1), (TX + 0.4, 5.4, 1.5), 26), (86, (TX + 0.4, 3.6, 1.9), (TX + 1.6, 7.4, 2.2), 26)])
light(s, T_SUNA)
# ---------------------------------------------------------------- S02 (80-162) schoolroom at dusk: he sketches the saint on a paddle steamer; settles onto the page on "never got off"
s = 'S02'; r = S(s); DX_ = BXs + 2.4
chair('S02_chair', (DX_, -0.55), 0.0)
te2 = CH('teacher', 'teacher', s, (DX_, -0.55, 0), 'look_down', arms=('arm', 'arm_quill')); seat(te2, 0.49)
faces(te2, [(80, 'look_down'), (100, 'eager'), (118, 'grin'), (136, 'smug_grin'), (150, 'look_down')])
for k_, f_ in enumerate(range(84, 162, 6)): arm(te2, 1, f_, 18 + (8 if k_ % 2 else -4)); arm(te2, -1, f_, 6)
vis(PG, [(80, 165)]); vis(PG2, [(834, 905)])
path(s, [(80, (BXs - 3.6, -2.6, 2.1), (DX_, -0.6, 1.1), 28), (110, (BXs - 0.4, -2.8, 1.7), (DX_, -0.9, 0.95), 30), (138, (DX_ - 0.6, -2.0, 1.55), (DX_, -1.1, 0.8), 32),
         (162, (DX_ - 0.1, -1.4, 1.35), (DX_, -1.12, 0.79), 32)])
light(s, T_B)
# ---------------------------------------------------------------- S03 (156-244) 1850 harbour: the crowd on the quay points as the paddle steamer arrives; drone sweep
s = 'S03'; r = S(s)
for f_, x_ in ((156, CX + 26.0), (238, CX + 9.0), (330, CX + 2.0), (1230, CX + 2.0), (1300, CX - 7.0), (1400, CX - 7.0)): kloc(STEAM1, f_, (x_, -3.6, -0.2))
for fc in STEAM1.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
spin_wheels(150, 340); funnel_puffs('S03_smoke', STEAM1, s, 156, 244, every=9)
c3 = crowd(s, [('official', CX + 1.0, 2.2, 'surprise'), ('womanB', CX + 2.4, 2.6, 'surprise', ('arm', 'arm_basket')), ('oldman', CX + 3.6, 3.4, 'look_up', ('arm', 'arm_cane')),
               ('kidA', CX + 0.2, 1.6, 'starstruck', ('arm', 'arm_pennant')), ('kidB', CX + 4.4, 1.7, 'eager'), ('dad', CX + 5.6, 2.8, 'skeptical'), ('womanC', CX - 1.2, 2.9, 'happy'),
               ('teen', CX + 7.0, 3.6, 'look_up', ('arm', 'arm_camera'))], 156, 244, pool=['surprise', 'starstruck', 'look_up', 'open_smile', 'happy', 'eager'], seed=3)
COMBOS += [(c3[0], 172, 'point_out_tilt', 1, 'surprise'), (c3[3], 168, 'victory_up', -1, 'starstruck'), (c3[1], 186, 'double_take', 1, 'surprise'), (c3[5], 200, 'point_out_tilt', -1, 'grin'),
           (c3[4], 180, 'wave_hello', 1, 'eager'), (c3[6], 210, 'clap', 1, 'happy')]
_P3a = (CX + 14.0, -7.5, 2.4); _T3a = (CX + 9.4, -3.2, 1.2)
path(s, [(156, (CX - 6.0, -14.0, 11.0), (CX + 18.0, -2.0, 1.5), 26), (196, (CX - 1.0, -6.0, 4.5), (CX + 4.0, 2.4, 1.3), 26), (224, (CX + 9.0, -6.5, 3.0), (CX + 10.0, -3.0, 1.4), 26),
         (238, (CX + 12.0, -7.2, 2.6), (CX + 9.8, -3.2, 1.3), 30), (244, _P3a, _T3a, 32)])
light(s, T_SUNC)
# ---------------------------------------------------------------- S04 (238-324) close tracking on the paddle wheel: smoke, pistons, workers flinch at the clank
s = 'S04'; r = S(s)
st4 = CH('stoker', 'sailor', s, (0, 0, 0), 'neutral'); onboard(st4, STEAM1, (1.6, 0.7, 0.95))
of4 = CH('mate', 'waiter', s, (0, 0, 0), 'neutral'); onboard(of4, STEAM1, (-1.4, 0.8, 0.95))
faces(st4, [(238, 'neutral'), (262, 'squint'), (290, 'startle'), (300, 'wince'), (314, 'sigh')]); faces(of4, [(238, 'content'), (291, 'shock'), (306, 'annoyed')])
COMBOS += [(st4, 289, 'startle_recoil', -1, 'startle'), (of4, 291, 'startle_recoil', 1, 'shock'), (st4, 258, 'glance_shift', 1, 'squint')]
funnel_puffs('S04_smoke', STEAM1, s, 238, 324, every=7, size=1.1)
for k_, f_ in enumerate((290, 301)):
    sc.frame_set(f_); p_ = STEAM1.matrix_world @ Vector((0.4, 2.1, 1.6)); fxcard(f'S04_clank{k_}', 'fx_startle', tuple(p_), f_, 10, 0.7, C(s), grow=1.3)
def _p4(f, dx, dy, dz):
    sc.frame_set(f); return tuple(STEAM1.matrix_world @ Vector((dx, dy, dz)))
path(s, [(238, (CX + 12.0, -7.2, 2.6), (CX + 9.8, -3.2, 1.3), 30), (244, _P3a, _T3a, 32), (262, _p4(262, -0.2, 6.0, 1.6), _p4(262, 0.4, 1.8, 1.1), 38),
         (290, _p4(290, 0.6, 4.6, 1.4), _p4(290, 0.4, 1.8, 1.0), 40), (310, _p4(310, 0.4, 3.6, 1.5), _p4(310, 0.4, 1.8, 1.3), 40), (324, _p4(324, 0.4, 3.0, 1.6), _p4(324, 0.4, 1.0, 1.7), 40)])
light(s, T_SUNC)
# ---------------------------------------------------------------- S05 (318-450) cafe terrace on the quay: friendA says the WHOLE quote (349-444) with lipsync, no cut (521); slow orbit
s = 'S05'; r = S(s)
tb_ = CAFE_T[0]
te5 = CH('teacher', 'teacher', s, (CAFE - 0.9, 6.5, 0), 'content', arms=('arm', 'arm_readbook')); seat(te5, 0.47)
fB5 = CH('friendB', 'friendB', s, (CAFE - 2.3, 6.3, 0), 'smug', arms=('arm', 'arm_mug')); seat(fB5, 0.47)
fA5 = CH('friendA', 'friendA', s, (CAFE - 3.3, 5.6, 0), 'smug_grin', arms=('arm_cane', 'arm_mug'))
gr5 = CH('granny', 'granny', s, (CAFE + 0.2, 6.9, 0), 'content'); seat(gr5, 0.47)
wc5 = CH('womanC', 'womanC', s, (CAFE + 3.6, 5.5, 0), 'smile', arms=('arm', 'arm_bag')); seat(wc5, 0.47)
wt5 = CH('waiter', 'waiter', s, (CAFE + 4.5, 4.6, 0), 'neutral', arms=('arm', 'arm_mug')); walk_far(wt5, 322, 410, 'walk', -1, 'neutral')
faces(fA5, [(318, 'smug_grin'), (330, 'laugh'), (346, 'smug')]); lipsync(fA5, WT, 349, 444, shapes=('oh', 'shout', 'open_smile'), rest='smug')
faces(fB5, [(318, 'smug'), (336, 'laugh'), (360, 'smug_laugh'), (404, 'cry_laugh'), (430, 'laugh')]); faces(te5, [(318, 'content'), (338, 'sigh'), (380, 'deadpan'), (420, 'side_eye'), (440, 'determined')])
faces(gr5, [(318, 'content'), (400, 'surprise'), (425, 'smile')]); faces(wc5, [(318, 'smile'), (410, 'laugh')])
COMBOS += [(fA5, 330, 'laugh_lean_back', 1, 'laugh'), (fA5, 372, 'tilt_talk', 1, 'smug'), (fA5, 400, 'point_out_tilt', 1, 'smug_grin'), (fA5, 424, 'dip_talk', 1, 'laugh')]
for f_ in (336, 346, 404, 416): arm(fB5, 1, f_, 40 if f_ in (336, 404) else 20)
for f_ in (318, 440): arm(te5, 1, f_, 10)
path(s, [(318, (CAFE - 4.6, 1.8, 1.6), (CAFE - 2.2, 6.2, 1.2), 30), (360, (CAFE - 3.4, 1.6, 1.45), (CAFE - 2.4, 6.0, 1.25), 32), (400, (CAFE - 1.8, 1.7, 1.4), (CAFE - 2.3, 6.0, 1.25), 32),
         (436, (CAFE - 0.6, 2.2, 1.45), (CAFE - 1.6, 6.2, 1.15), 32), (450, (CAFE + 0.2, 2.8, 1.5), (CAFE - 0.6, 6.4, 1.15), 32)])
light(s, T_SUNC)
# ---------------------------------------------------------------- S06 (444-502) "But he wasn't writing for grown-ups": he walks along the canal rail, shrugs at the laughing friends; pushes open the school door
s = 'S06'; r = S(s); DOORX = SHOPX - 5 * FW + 1.6
te6 = CH('teacher', 'teacher', s, (DOORX - 4.8, 5.8, 0), 'determined', arms=('arm', 'arm_readbook'))
faces(te6, [(444, 'determined'), (462, 'side_eye'), (474, 'smug'), (488, 'eager')]); walk_far(te6, 446, 482, 'walk_brisk', 1, 'determined')
COMBOS += [(te6, 466, 'look_back_shrug', -1, 'smug')]
fA6 = CH('friendA', 'friendA', s, (DOORX - 12.0, 5.2, 0), 'laugh', arms=('arm_cane', 'arm')); fB6 = CH('friendB', 'friendB', s, (DOORX - 11.0, 5.6, 0), 'cry_laugh')
COMBOS += [(fA6, 452, 'laugh_bob', 1, 'laugh'), (fB6, 456, 'laugh_lean_back', -1, 'cry_laugh')]
walkers(s, [('womanB', DOORX + 4.0, 4.8, -1, 'walk_stroll', ('arm', 'arm_bag')), ('kidD', DOORX + 7.0, 5.6, -1, 'jog'), ('sailor', DOORX - 6.0, -5.2, 1, 'walk')], 446, 502, seed=6)
SDOOR = empty('A_schooldoor_hinge', (DOORX - 0.5, 7.43, 0)); dr_ = box('A_schooldoor', (0.5, 0, 1.07), (1.0, 0.08, 2.14), flat('doorgreen', lin((40, 90, 70)), 0.45), bv=0.02); dr_.parent = SDOOR
box('A_schooldoorframe', (DOORX, 7.46, 2.2), (1.3, 0.1, 0.12), DWOOD, bv=0.01); card('A_schoolsign', (DOORX, 7.44, 2.6), 1.5, 0.31, 'sign_school', emit=0.5, ink=True)
krot(SDOOR, 470, (0, 0, 0)); krot(SDOOR, 486, (0, 0, math.radians(100)))
path(s, [(444, (DOORX - 6.0, 1.6, 1.7), (DOORX - 4.2, 6.0, 1.3), 30), (466, (DOORX - 3.8, 1.8, 1.6), (DOORX - 2.4, 6.2, 1.3), 30), (484, (DOORX - 1.8, 3.2, 1.6), (DOORX - 0.4, 7.4, 1.5), 30),
         (502, (DOORX - 0.2, 5.8, 1.55), (DOORX, 7.6, 1.5), 30)])
light(s, T_SUNA)
# ---------------------------------------------------------------- S07 (496-601) classroom: he holds up the picture book on "picture book"; four kids crowd in; "winter visit": pan to the window, snow
s = 'S07'; r = S(s); fpb = WFR['picture'][0]
te7 = CH('teacher', 'teacher', s, (BXs - 0.6, 2.75, 0), 'eager', arms=('arm', 'arm_readbook'))
faces(te7, [(496, 'eager'), (fpb, 'proud'), (540, 'open_smile'), (566, 'wink_grin')])
COMBOS += [(te7, fpb - 4, 'victory_up', 1, 'proud'), (te7, 548, 'tilt_talk', -1, 'open_smile')]
k7 = crowd(s, [('kidA', BXs - 1.8, 2.3, 'eager'), ('kidB', BXs - 1.15, 1.95, 'starstruck'), ('kidC', BXs + 0.35, 2.05, 'surprise'), ('kidD', BXs + 1.0, 2.4, 'eager', ('arm', 'arm_readbook'))], 496, 601,
           pool=['starstruck', 'eager', 'surprise', 'open_smile', 'happy', 'laugh'], seed=7)
COMBOS += [(k7[0], 520, 'clap', 1, 'laugh'), (k7[2], 512, 'double_take', -1, 'starstruck'), (k7[1], 540, 'victory_up', 1, 'happy'), (k7[3], 530, 'lean_reach', -1, 'eager')]
snowfall('S07', s, (BXs - 6.2, 0.3), 560, 601, n=70, spread=(1.2, 2.6), h=3.4, seed=7)
fwv = WFR['winter'][0]
path(s, [(496, (BXs + 1.8, -2.8, 1.6), (BXs - 0.6, 2.6, 1.4), 28), (fpb, (BXs + 0.6, -1.6, 1.55), (BXs - 0.5, 2.6, 1.5), 30), (fwv - 6, (BXs - 0.2, -1.0, 1.5), (BXs - 0.8, 2.4, 1.35), 30),
         (fwv + 10, (BXs - 2.4, -0.2, 1.6), (BXs - 4.8, -0.95, 1.9), 30), (601, (BXs - 3.4, -0.6, 1.7), (BXs - 4.9, -0.95, 1.8), 30)])
light(s, T_B)
# ---------------------------------------------------------------- S08 (595-691) storybook sea: the steamer sails out from Spain with the saint waving on deck; flight alongside
s = 'S08'; r = S(s)
for f_, x_ in ((595, EX - 14.0), (760, EX + 34.0), (790, EX + 38.0), (900, EX + 38.0)): kloc(STEAMB, f_, (x_, 0.8, -0.2))
for fc in STEAMB.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
spin_wheels(590, 800); funnel_puffs('S08_smoke', STEAMB, s, 595, 691, every=9, img='fx_puff')
sn8 = CH('saint', 'saint', s, (0, 0, 0), 'happy', arms=('arm', 'arm_cane')); onboard(sn8, STEAMB, (-1.2, -0.7, 0.95))
sa8 = CH('sailor', 'sailor', s, (0, 0, 0), 'grin', arms=('arm', 'arm_spyglass')); onboard(sa8, STEAMB, (3.2, -0.5, 0.95))
faces(sn8, [(595, 'happy'), (630, 'grin'), (660, 'wink_grin')]); faces(sa8, [(595, 'grin'), (650, 'eager')])
COMBOS += [(sn8, 610, 'wave_hello', -1, 'grin'), (sn8, 650, 'wave_hello', -1, 'wink_grin'), (sa8, 630, 'point_out_tilt', 1, 'eager')]
def _pE(f, dx, dy, dz):
    sc.frame_set(f); return tuple(STEAMB.matrix_world @ Vector((dx, dy, dz)))
_P8a = _pE(685, -2.0, -8.0, 2.4); _T8a = _pE(685, 1.0, 0.0, 1.6); _P8b = _pE(691, -1.6, -8.2, 2.5); _T8b = _pE(691, 1.6, 0.0, 1.7)
path(s, [(595, _pE(595, -10.0, -12.0, 6.0), _pE(595, 0.0, 0.0, 2.0), 26), (630, _pE(630, -6.0, -9.0, 3.6), _pE(630, -0.6, 0.0, 1.8), 28), (660, _pE(660, -3.0, -7.5, 2.4), _pE(660, 0.0, 0.0, 1.6), 28),
         (685, _P8a, _T8a, 28), (691, _P8b, _T8b, 28)])
light(s, T_SUNE)
# ---------------------------------------------------------------- S09 (685-766) the storybook steamer puffs into the storybook harbour; crowd on the pier; the camera rises to the flags
s = 'S09'; r = S(s)
funnel_puffs('S09_smoke', STEAMB, s, 685, 766, every=8, img='fx_puff')
c9 = crowd(s, [('womanB', EPX - 4.0, 5.6, 'happy', ('arm', 'arm_bag')), ('oldman', EPX - 2.6, 6.4, 'smile', ('arm', 'arm_cane')), ('kidC', EPX - 1.5, 5.2, 'starstruck', ('arm', 'arm_pennant')),
               ('granny', EPX + 0.2, 6.6, 'happy'), ('mum', EPX + 1.4, 5.8, 'open_smile'), ('kidD', EPX + 2.4, 5.0, 'eager', ('arm', 'arm_pennant')), ('dad', EPX + 3.6, 6.3, 'grin'),
               ('singer', EPX - 5.4, 6.8, 'smile', ('arm', 'arm_songbook'))], 685, 766, pool=['happy', 'starstruck', 'open_smile', 'laugh', 'eager', 'grin'], seed=9)
COMBOS += [(c9[2], 700, 'victory_up', 1, 'starstruck'), (c9[5], 708, 'victory_up', -1, 'laugh'), (c9[0], 716, 'wave_hello', 1, 'happy'), (c9[4], 724, 'wave_hello', -1, 'open_smile'), (c9[6], 712, 'clap', 1, 'grin')]
path(s, [(685, _P8a, _T8a, 28), (691, _P8b, _T8b, 28), (720, (EPX - 9.0, -4.0, 2.2), (EPX - 1.0, 5.6, 1.5), 28), (748, (EPX - 3.0, -2.0, 3.4), (EPX, 5.2, 3.4), 28),
         (766, (EPX - 0.4, 1.4, 3.6), (EPX, 5.2, 3.6), 28)])
light(s, T_SUNE)
# ---------------------------------------------------------------- S10 (760-840) storybook pier: sailors salute and toss caps; the saint blesses them
s = 'S10'; r = S(s)
sn10 = CH('saint', 'saint', s, (EPX - 0.4, 6.4, 0), 'proud', arms=('arm', 'arm_cane'))
sa10 = CH('sailor', 'sailor', s, (EPX + 1.0, 5.0, 0), 'eager'); of10 = CH('official', 'official', s, (EPX - 1.8, 5.2, 0), 'grin'); tn10 = CH('teen', 'teen', s, (EPX + 2.2, 5.6, 0), 'happy')
faces(sn10, [(760, 'proud'), (790, 'content'), (815, 'happy')]); COMBOS += [(sn10, 786, 'eureka_point_up', -1, 'content')]
for ch_, f_ in ((sa10, 770), (of10, 774), (tn10, 778)): faces(ch_, [(760, 'eager'), (f_ + 20, 'laugh')]); COMBOS.append((ch_, f_, 'toss', 1, 'grin'))
for k_, (ch_, f_) in enumerate(((sa10, 790), (of10, 794), (tn10, 798))):
    cp = cyl(f'S10_cap{k_}', (0, 0, 0), 0.13, 0.08, flat('capnavy', lin((30, 40, 80)), 0.6), v=16, coll=C(s)); p0 = ch_['root'].location
    kloc(cp, f_, (p0.x, p0.y - 0.1, 1.55)); kloc(cp, f_ + 12, (p0.x + 0.2, p0.y - 0.3, 3.1)); kloc(cp, f_ + 28, (p0.x + 0.4, p0.y - 0.6, 0.18)); vis(cp, [(f_, 840)])
path(s, [(760, (EPX + 0.4, 1.6, 3.4), (EPX - 0.2, 5.6, 2.2), 28), (786, (EPX + 0.6, 1.2, 1.9), (EPX - 0.2, 5.8, 1.5), 30), (815, (EPX - 1.4, 1.4, 1.6), (EPX + 0.4, 5.6, 1.6), 30),
         (840, (EPX - 2.2, 1.8, 1.7), (EPX + 0.4, 5.6, 1.8), 30)])
light(s, T_SUNE)
# ---------------------------------------------------------------- S11 (834-904) hard cut "Then": back at the desk at night, he draws the grey horse; ink pot, oil lamp
s = 'S11'; r = S(s)
chair('S11_chair', (DX_, -0.55), 0.0)
te11 = CH('teacher', 'teacher', s, (DX_, -0.55, 0), 'look_down', arms=('arm', 'arm_quill')); seat(te11, 0.49)
faces(te11, [(834, 'look_down'), (856, 'squint'), (872, 'eager'), (890, 'proud')])
for k_, f_ in enumerate(range(838, 904, 5)): arm(te11, 1, f_, 16 + (10 if k_ % 2 else -2)); arm(te11, -1, f_, 8)
path(s, [(834, (DX_ + 1.6, -2.4, 1.3), (DX_, -0.7, 1.05), 32), (866, (DX_ + 0.6, -2.0, 1.4), (DX_, -1.0, 0.85), 32), (884, (DX_ - 1.2, -2.2, 1.8), (BXs - 4.6, 1.6, 2.2), 30),
         (904, (BXs - 3.0, 1.0, 2.0), (BXs - 4.8, 1.6, 2.2), 30)])
light(s, T_BN)
# ---------------------------------------------------------------- S12 (898-972) night rooftops: the saint rides the trotting grey horse along the ridges; drops a parcel into a chimney
s = 'S12'; r = S(s)
def ridge_hop(x):
    b0 = FX - 24; k = math.floor((x - b0) / 4.0); u = (x - b0) - 4.0 * k
    if abs(u - 2.0) <= 0.4: return RIDGE(x) - 0.02
    if u > 2.0: c0 = b0 + 4 * k + 2.0; c1 = c0 + 4.0
    else: c1 = b0 + 4 * k + 2.0; c0 = c1 - 4.0
    t = min(1.0, max(0.0, (x - (c0 + 0.4)) / 3.2)); z0 = RIDGE(c0) - 0.02; z1 = RIDGE(c1) - 0.02; sm = t * t * (3 - 2 * t)
    return z0 + (z1 - z0) * sm + (0.45 + abs(z1 - z0)) * math.sin(math.pi * t) ** (0.6 if t < 0.5 else 1.0)
hx = lambda f: FX - 14.0 + 15.0 * (f - 898) / 74.0
HG = horse_card('S12_horse', 'grey', s, [(f, (hx(f), 0.0, ridge_hop(hx(f)))) for f in range(898, 973)], 898, 972)
sn12 = CH('saint', 'saint', s, (0, 0, 0), 'grin', arms=('arm', 'arm_cane')); rider(sn12, HG)
for f_ in (898, 972): arm(sn12, 1, f_, -32); arm(sn12, -1, f_, -38)
arm(sn12, -1, 946, -38); arm(sn12, -1, 952, 60); arm(sn12, -1, 960, -20)
faces(sn12, [(898, 'grin'), (930, 'happy'), (950, 'wink_grin')])
CHIMX = FX - 22 + 6 * 4.0 + 0.8; CHIMZ = 9.6 + 2.4 + 0.7
pc12 = box('S12_parcel', (0, 0, 0), (0.3, 0.27, 0.3), surf('wrap2b', 'wrap2', (1, 1)), coll=C(s), bv=0.01)
sc.frame_set(952); hp_ = HG.matrix_world.translation
kloc(pc12, 951, (hp_.x - 0.3, -0.3, hp_.z + 1.7)); kloc(pc12, 958, (CHIMX - 0.4, -0.7, CHIMZ + 0.9)); kloc(pc12, 966, (CHIMX, -0.9, CHIMZ - 0.3)); kloc(pc12, 972, (CHIMX, -0.9, CHIMZ - 1.2))
vis(pc12, [(952, 972)])
path(s, [(898, (hx(898) - 1.6, -5.4, 12.6), (hx(898) + 0.5, 0, 12.4), 28), (930, (hx(930) - 0.4, -5.0, 12.4), (hx(930) + 0.7, 0, 12.4), 28), (954, (hx(954) + 0.5, -4.6, 13.0), (CHIMX, -0.9, CHIMZ), 28),
         (972, (CHIMX, -1.2, CHIMZ + 1.6), (CHIMX, -0.9, CHIMZ - 1.0), 28)])
light(s, T_F)
# ---------------------------------------------------------------- S13 (966-1047) the flue opens into the hearth: three parcels land one by one (source + landing), short soot puffs; a cat startles
s = 'S13'; r = S(s)
for i_, (f0, x, img, s_) in enumerate([(986, -0.25, 'wrap1', 0.34), (1000, 0.22, 'wrap3', 0.3), (1016, 0.0, 'wrap0', 0.36)]):
    g_ = box(f'S13_gift{i_}', (0, 0, 0), (s_, s_ * 0.9, s_), surf(f'wrap{i_}b', img, (1, 1)), coll=C(s), bv=0.01)
    land = 0.06 + s_ / 2 + (0.3 if i_ == 2 else 0.0)
    fall(g_, f0, (HX + x, 2.25, 1.4), (HX + x, 1.75 if i_ != 2 else 1.78, land), dur=8, bounce=0.04); vis(g_, [(f0 - 1, 1047)])
    fxcard(f'S13_soot{i_}', 'fx_soot', (HX + x, 1.7, land + 0.1), f0 + 7, 12, 0.55, C(s), grow=1.8, rise=0.2)
CAT = empty('S13_cat', (HX + 1.0, 0.9, 0), coll=C(s)); _cm = flat('catblack', lin((34, 30, 40)), 0.6)
for nm_, c__, r__, sc__ in (('body', (0, 0, 0.18), 0.16, (1.4, 0.8, 0.9)), ('head', (-0.2, -0.02, 0.34), 0.1, (1, 1, 1))):
    o_ = sph(f'S13_cat_{nm_}', c__, r__, _cm, sc_=sc__, coll=C(s)); o_.parent = CAT
for sx in (-1, 1): o_ = cyl(f'S13_cat_ear{sx}', (-0.22, sx * 0.05, 0.44), 0.035, 0.08, _cm, v=8, r2=0.002, coll=C(s)); o_.parent = CAT
o_ = cyl('S13_cat_tail', (0.24, 0, 0.32), 0.02, 0.36, _cm, v=8, rot=(0, math.radians(-30), 0), coll=C(s)); o_.parent = CAT
for sx in (-1, 1):
    o_ = sph(f'S13_cat_eye{sx}', (-0.29, -0.06 + 0.0, 0.37 + 0.0), 0.018, flat('cateye', lin((240, 220, 60)), 0.3, emit=2.0), coll=C(s)); o_.location.y = sx * 0.04 - 0.07; o_.parent = CAT
kloc(CAT, 966, (HX + 1.0, 0.9, 0)); kloc(CAT, 1001, (HX + 1.0, 0.9, 0)); kloc(CAT, 1006, (HX + 1.5, 0.6, 0.5)); kloc(CAT, 1012, (HX + 2.2, 0.3, 0)); kloc(CAT, 1047, (HX + 2.2, 0.3, 0))
kscale(CAT, 1000, (1, 1, 1)); kscale(CAT, 1003, (0.9, 0.9, 1.35)); kscale(CAT, 1010, (1, 1, 1))
fxcard('S13_catstartle', 'fx_startle', (HX + 1.3, 0.6, 0.9), 1002, 10, 0.5, C(s), grow=1.3)
path(s, [(966, (HX, 2.15, 4.2), (HX, 2.2, 0.8), 26), (984, (HX, 1.6, 1.6), (HX, 2.2, 0.6), 26), (1006, (HX - 0.4, 0.2, 1.1), (HX + 0.2, 1.8, 0.5), 26), (1030, (HX - 0.9, -1.4, 1.4), (HX + 0.4, 1.6, 0.6), 26),
         (1047, (HX - 1.2, -2.2, 1.6), (HX + 0.2, 1.4, 0.8), 26)])
light(s, T_H)
# ---------------------------------------------------------------- S14 (1041-1123) "That winter, his little book finally hit the shops": snowy bookshop, a queue, the bookseller hands the book over the counter
s = 'S14'; r = S(s); fhit = WFR['hit'][0]
bs14 = CH('bookseller', 'bookseller', s, (SHOPX + 0.4, 7.25, 0), 'proud', arms=('arm', 'arm_readbook'))
faces(bs14, [(1041, 'proud'), (fhit - 6, 'open_smile'), (1110, 'happy')]); COMBOS += [(bs14, fhit - 8, 'lean_reach', -1, 'open_smile')]
q14 = crowd(s, [('granny', SHOPX - 0.9, 6.2, 'eager'), ('oldman', SHOPX - 2.0, 6.0, 'look_up', ('arm', 'arm_cane')), ('womanB', SHOPX - 3.1, 5.9, 'happy', ('arm', 'arm_bag')),
                ('kidB', SHOPX - 3.9, 5.6, 'starstruck'), ('dad', SHOPX - 4.9, 5.9, 'smile'), ('teen', SHOPX - 5.9, 6.0, 'eager'), ('kidA', SHOPX - 0.2, 5.6, 'starstruck', ('arm', 'arm_readbook'))],
            1041, 1123, pool=['eager', 'happy', 'starstruck', 'open_smile', 'look_up', 'smile'], seed=14)
COMBOS += [(q14[6], fhit + 4, 'victory_up', 1, 'starstruck'), (q14[3], 1080, 'clap', 1, 'laugh'), (q14[0], 1090, 'glance_shift', 1, 'eager')]
snowfall('S14', s, (SHOPX - 2.0, 5.0), 1041, 1123, n=120, spread=(6.0, 3.0), h=5.0, seed=14)
path(s, [(1041, (SHOPX - 9.0, -1.0, 5.5), (SHOPX - 2.0, 6.4, 1.6), 28), (1070, (SHOPX - 4.6, 1.4, 2.4), (SHOPX - 1.0, 6.6, 1.4), 30), (fhit, (SHOPX - 1.4, 3.2, 1.6), (SHOPX + 0.1, 6.9, 1.3), 30),
         (1123, (SHOPX - 1.0, 5.4, 1.5), (SHOPX - 1.4, 7.5, 1.4), 30)])
light(s, T_SUNA)
# ---------------------------------------------------------------- S15 (1117-1189) the song: he conducts, the class sings, music notes rise and float out of the window
s = 'S15'; r = S(s)
te15 = CH('teacher', 'teacher', s, (BXs + 0.9, 2.7, 0), 'beam_open', arms=('arm', 'arm_chalk'))
faces(te15, [(1117, 'beam_open'), (1140, 'happy'), (1165, 'proud')])
for k_, f_ in enumerate(range(1120, 1189, 8)): arm(te15, 1, f_, 70 if k_ % 2 else 110); arm(te15, -1, f_, 30 if k_ % 2 else 55)
k15 = crowd(s, [('kidA', BXs - 2.6, 0.95, 'oh', ('arm', 'arm_songbook')), ('kidB', BXs - 0.9, 0.95, 'open_smile', ('arm', 'arm_songbook')), ('kidC', BXs + 0.8, 0.95, 'oh', ('arm', 'arm_songbook')),
                ('kidD', BXs - 1.75, -0.3, 'happy', ('arm', 'arm_songbook'))], 1117, 1189, pool=['oh', 'open_smile', 'happy', 'beam_open', 'laugh'], seed=15)
for i_, f_ in enumerate(range(1126, 1186, 7)):
    fxcard(f'S15_note{i_}', 'fx_notes', (BXs - 2.6 + (i_ % 4) * 1.1, 0.8, 1.5), f_, 22, 0.35, C(s), grow=1.2, rise=1.0, dx=-1.2)
path(s, [(1117, (BXs + 0.2, -2.9, 1.5), (BXs - 0.2, 1.6, 1.4), 28), (1150, (BXs - 1.2, -2.4, 1.6), (BXs - 0.8, 1.2, 1.6), 28), (1172, (BXs - 2.6, -1.6, 1.9), (BXs - 4.6, 1.6, 2.1), 28),
         (1189, (BXs - 3.6, 0.6, 2.0), (BXs - 4.9, 1.6, 2.1), 28)])
light(s, T_B)
# ---------------------------------------------------------------- S16 (1183-1240) "that people still sing today": a modern square by the canal, a family and kids sing under the street lights
s = 'S16'; r = S(s); QX = AX2 - 22.0
c16 = crowd(s, [('singer', QX, 5.6, 'oh', ('arm', 'arm_songbook')), ('mum', QX - 1.1, 6.0, 'open_smile'), ('dad', QX + 1.2, 6.1, 'happy', ('arm', 'arm_camera')), ('kidA', QX - 0.5, 5.2, 'oh', ('arm', 'arm_pennant')),
                ('kidC', QX + 0.6, 5.0, 'beam_open'), ('womanC', QX + 2.4, 6.4, 'smile', ('arm', 'arm_bag')), ('teen', QX - 2.4, 6.5, 'happy', ('arm', 'arm_camera'))], 1183, 1240,
            pool=['oh', 'open_smile', 'happy', 'beam_open', 'laugh'], seed=16)
COMBOS += [(c16[3], 1196, 'victory_up', 1, 'laugh'), (c16[0], 1200, 'tilt_talk', 1, 'oh'), (c16[4], 1210, 'clap', -1, 'beam_open')]
for i_, f_ in enumerate(range(1183, 1236, 6)): fxcard(f'S16_note{i_}', 'fx_notes', (QX - 1.0 + (i_ % 3) * 1.0, 5.0, 1.6), f_, 20, 0.32, C(s), grow=1.2, rise=0.9)
path(s, [(1183, (QX - 3.0, -0.6, 3.6), (QX, 5.6, 1.6), 28), (1212, (QX - 1.2, 1.4, 2.0), (QX, 5.6, 1.3), 30), (1240, (QX + 0.6, 2.8, 1.5), (QX + 0.2, 5.6, 1.3), 32)])
light(s, T_A2N)
# ---------------------------------------------------------------- S17 (1234-1301) 1850 snowy quay at dusk: the two friends on a bench, still waiting for the boat to sink; it chugs past, fine
s = 'S17'; r = S(s); BCX = CX - 2.0
fA17 = CH('friendA', 'friendA', s, (BCX - 0.45, 4.75, 0), 'deadpan', arms=('arm_cane', 'arm')); seat(fA17, 0.46)
fB17 = CH('friendB', 'friendB', s, (BCX + 0.45, 4.75, 0), 'skeptical'); seat(fB17, 0.46)
faces(fA17, [(1234, 'deadpan'), (1262, 'squint'), (1284, 'annoyed')]); faces(fB17, [(1234, 'skeptical'), (1270, 'side_eye'), (1290, 'sigh')])
funnel_puffs('S17_smoke', STEAM1, s, 1234, 1301, every=9)
walkers(s, [('womanB', BCX + 7.0, 7.4, -1, 'walk', ('arm', 'arm_bag')), ('kidD', BCX - 6.0, 7.0, 1, 'jog')], 1236, 1301, seed=17)
snowfall('S17', s, (BCX, 3.0), 1234, 1301, n=110, spread=(5.0, 3.0), h=4.5, seed=17)
_P17 = (BCX - 0.1, 1.9, 1.15); _T17 = (BCX - 0.3, 4.8, 1.0)
path(s, [(1234, (BCX + 4.0, -3.4, 2.8), (BCX - 2.0, 2.0, 1.2), 28), (1265, (BCX + 1.6, 0.0, 1.6), (BCX - 3.0, -2.4, 1.4), 30), (1290, (BCX + 0.6, 1.2, 1.3), (BCX, 4.8, 1.0), 34),
         (1295, (BCX + 0.2, 1.6, 1.2), (BCX - 0.2, 4.8, 1.0), 40), (1301, _P17, _T17, 45)])
light(s, T_CN)
# ---------------------------------------------------------------- S18 (1295-1368) "any day now.": close, friendA checks his pocket watch, friendB taps the bench (earned 0.9 s hold before "Now")
s = 'S18'; r = S(s)
fA18 = CH('friendA', 'friendA', s, (BCX - 0.45, 4.75, 0), 'squint', arms=('arm_cane', 'arm')); seat(fA18, 0.46)
fB18 = CH('friendB', 'friendB', s, (BCX + 0.45, 4.75, 0), 'annoyed'); seat(fB18, 0.46)
faces(fA18, [(1295, 'squint'), (1322, 'deadpan'), (1340, 'sleepy')]); faces(fB18, [(1295, 'annoyed'), (1330, 'sigh'), (1350, 'closed_annoyed')])
for f_ in (1300, 1310): arm(fA18, 1, f_, 70)
for k_, f_ in enumerate(range(1312, 1368, 6)): arm(fB18, 1, f_, 30 if k_ % 2 else 14)
WATCH = ph('vintage_pocket_watch', 'S18_watch', (BCX - 0.32, 4.6, 0.92), 0, 0.12, 'x', coll=C(s))
if WATCH: WATCH.rotation_euler = (math.radians(80), 0, 0); vis(WATCH, [(1306, 1368)])
path(s, [(1295, (BCX + 0.2, 1.6, 1.2), (BCX - 0.2, 4.8, 1.0), 40), (1301, _P17, _T17, 45), (1330, (BCX - 0.25, 2.6, 1.05), (BCX - 0.32, 4.6, 0.95), 45),
         (1368, (BCX - 0.3, 3.4, 0.98), (BCX - 0.32, 4.6, 0.93), 45)])
light(s, T_CN)
# ---------------------------------------------------------------- S19 (1362-1442) "Now, most hot new gadgets get old fast": the steam contraption coughs and falls apart in the junk shed
s = 'S19'; r = S(s); GCx = GX - 0.4
GM = flat('gbrass', lin((190, 150, 70)), 0.25, metal=0.7); GR = flat('gred', lin((150, 40, 40)), 0.5)
boil = cyl('S19_boiler', (GCx, 0.4, 0.45), 0.32, 0.7, GR, v=24, coll=C(s)); fun = cyl('S19_funnel', (GCx + 0.1, 0.4, 1.05), 0.08, 0.6, GM, v=14, coll=C(s))
gear = cyl('S19_gear', (GCx + 0.42, 0.25, 0.5), 0.2, 0.06, GM, v=12, rot=(math.radians(90), 0, 0), coll=C(s)); pis = box('S19_piston', (GCx - 0.42, 0.4, 0.6), (0.12, 0.12, 0.4), GM, bv=0.01, coll=C(s))
for f_ in range(1380, 1410, 4): kloc(boil, f_, (GCx + (0.02 if (f_ // 4) % 2 else -0.02), 0.4, 0.45))
for k_, f_ in enumerate((1384, 1396, 1406)): fxcard(f'S19_cough{k_}', 'fx_steam', (GCx + 0.1, 0.3, 1.45), f_, 12, 0.6, C(s), grow=1.6, rise=0.3)
fall(fun, 1414, (GCx + 0.1, 0.4, 1.05), (GCx + 0.7, 0.2, 0.08), dur=9, rot=(0, math.radians(90), 0))
kloc(gear, 1418, (GCx + 0.42, 0.25, 0.5)); kloc(gear, 1424, (GCx + 0.7, 0.2, 0.2)); kloc(gear, 1440, (GCx + 1.6, 0.1, 0.2)); krot(gear, 1418, (math.radians(90), 0, 0)); krot(gear, 1440, (math.radians(90), math.radians(-400), 0))
fall(pis, 1420, (GCx - 0.42, 0.4, 0.6), (GCx - 0.7, 0.3, 0.06), dur=8, rot=(0, math.radians(-90), 0))
kloc(boil, 1424, (GCx, 0.4, 0.45)); krot(boil, 1424, (0, 0, 0)); kloc(boil, 1432, (GCx, 0.4, 0.32)); krot(boil, 1432, (math.radians(84), 0, 0))
fxcard('S19_crash', 'fx_dust', (GCx, 0.1, 0.4), 1430, 12, 0.9, C(s), grow=1.6, rise=0.2)
om19 = CH('inventor', 'oldman', s, (GCx + 1.4, 1.2, 0), 'proud', arms=('arm', 'arm_cane')); kb19 = CH('kid', 'kidB', s, (GCx - 1.6, 1.3, 0), 'eager')
faces(om19, [(1362, 'proud'), (1400, 'nervous'), (1416, 'shock'), (1432, 'sad')]); faces(kb19, [(1362, 'eager'), (1418, 'startle'), (1430, 'cry_laugh')])
COMBOS += [(om19, 1414, 'startle_recoil', 1, 'shock'), (kb19, 1420, 'double_take', -1, 'startle'), (om19, 1432, 'panic_clutch', 1, 'sad')]
path(s, [(1362, (GCx + 1.8, -2.4, 1.5), (GCx, 0.6, 0.8), 28), (1400, (GCx + 0.6, -1.8, 1.2), (GCx, 0.5, 0.75), 30), (1430, (GCx - 0.4, -1.5, 1.0), (GCx + 0.1, 0.4, 0.45), 32),
         (1442, (GCx - 0.2, -0.9, 0.7), (GCx, 0.3, 0.4), 32)])
light(s, T_G)
# ---------------------------------------------------------------- S20 (1436-1494) "but this steamboat stuck.": the modern steamer blasts its whistle, steam wipes the frame
s = 'S20'; r = S(s)
for f_, x_ in ((1436, C2X + 22.0), (1560, C2X + 5.0), (1600, C2X + 1.5), (1940, C2X + 1.5)): kloc(STEAM2, f_, (x_, -3.6, -0.2))
for fc in STEAM2.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
spin_wheels(1430, 1600); funnel_puffs('S20_smoke', STEAM2, s, 1436, 1494, every=8)
fwh = WFR['stuck'][0]
for k_, f_ in enumerate((fwh - 4, fwh + 4)):
    sc.frame_set(f_); p_ = STEAM2.matrix_world @ Vector(STEAM2['funnel']); fxcard(f'S20_whistle{k_}', 'fx_steam', tuple(p_), f_, 14, 1.4, C(s), grow=1.8, rise=0.8)
c20 = crowd(s, [('kidD', C2X + 6.0, 1.8, 'starstruck', ('arm', 'arm_pennant')), ('granny', C2X + 7.2, 2.6, 'happy')], 1436, 1494, seed=20)
COMBOS += [(c20[0], fwh, 'startle_recoil', 1, 'starstruck')]
def _p20(f, dx, dy, dz):
    sc.frame_set(f); return tuple(STEAM2.matrix_world @ Vector((dx, dy, dz)))
path(s, [(1436, (C2X + 4.0, 4.0, 1.6), _p20(1436, 0.6, 0.0, 3.4), 26), (1470, (C2X + 6.0, 3.2, 1.4), _p20(1470, 0.6, 0.0, 4.2), 26), (1494, (C2X + 7.0, 2.6, 1.6), _p20(1494, 0.6, 0.0, 4.8), 26)])
light(s, T_SUNC2)
# ---------------------------------------------------------------- S21 (1488-1566) "every November, Sinterklaas still arrives": arrival day crowd with flags, a kid on dad's shoulders; drone sweep
s = 'S21'; r = S(s)
c21 = crowd(s, [('kidA', C2X - 6.0, 1.6, 'starstruck', ('arm', 'arm_pennant')), ('kidB', C2X - 4.6, 1.9, 'eager', ('arm', 'arm_pennant')), ('mum', C2X - 3.4, 2.6, 'open_smile'),
                ('dad', C2X - 2.2, 2.8, 'grin'), ('granny', C2X - 1.0, 3.4, 'happy'), ('singer', C2X + 0.2, 2.2, 'beam_open', ('arm', 'arm_songbook')), ('kidD', C2X + 1.2, 1.6, 'eager', ('arm', 'arm_pennant')),
                ('womanB', C2X + 2.4, 3.0, 'happy', ('arm', 'arm_bag')), ('womanC', C2X + 3.6, 2.4, 'open_smile', ('arm', 'arm_pennant')), ('teen', C2X + 4.8, 3.2, 'grin', ('arm', 'arm_camera')),
                ('oldman', C2X + 6.0, 3.6, 'smile', ('arm', 'arm_cane')), ('official', C2X + 7.0, 2.0, 'content'), ('waiter', C2X - 7.4, 3.4, 'happy'), ('bookseller', C2X - 8.6, 2.6, 'smile'),
                ('sailor', C2X + 8.4, 1.4, 'grin')], 1488, 1566, pool=['starstruck', 'eager', 'open_smile', 'happy', 'laugh', 'beam_open'], seed=21)
kc21 = CH('kidC', 'kidC', s, (0, 0, 0), 'laugh', arms=('arm_pennant', 'arm')); kc21['root'].parent = c21[3]['root']; kc21['root'].location = (0.0, 0.03, 1.28)   # on dad's shoulders
for i_, ch_ in enumerate(c21[:11]): COMBOS.append((ch_, 1500 + (i_ * 5) % 40, ['victory_up', 'wave_hello', 'clap'][i_ % 3], 1 if i_ % 2 else -1, 'laugh'))
path(s, [(1488, (C2X + 4.0, -6.0, 9.0), (C2X - 1.0, 2.6, 1.0), 22), (1520, (C2X - 2.0, -3.0, 5.2), (C2X - 1.0, 2.6, 1.2), 22), (1554, (C2X + 3.0, -2.0, 3.0), (C2X + 2.0, 2.4, 1.3), 24),
         (1560, (C2X + 3.4, -2.2, 2.6), (C2X + 2.4, 1.6, 1.3), 24), (1566, (C2X + 3.6, -2.4, 2.4), (C2X + 2.6, 1.0, 1.3), 24)])
light(s, T_SUNC2)
# ---------------------------------------------------------------- S22 (1560-1651) the steamer docks; the saint rides the white horse down the gangway on "riding a white horse"; kids cheer
s = 'S22'; r = S(s); fride = WFR['riding'][0]
GY0, GY1 = -2.2, 1.0
hw = horse_card('S22_horse', 'white', s, [(1560, (C2X + 1.5, GY0 - 0.6, 0.78)), (fride - 2, (C2X + 1.5, GY0 - 0.6, 0.78)), (fride + 18, (C2X + 1.5, GY0 + 1.6, 0.42)), (1636, (C2X + 1.5, GY1 + 1.2, 0.0)),
                                              (1651, (C2X + 1.5, GY1 + 1.6, 0.0))], 1560, 1651)
sn22 = CH('saint', 'saint', s, (0, 0, 0), 'proud', arms=('arm', 'arm_cane')); rider(sn22, hw)
for f_ in (1560, 1651): arm(sn22, 1, f_, -32); arm(sn22, -1, f_, -38)
arm(sn22, -1, 1620, 120); arm(sn22, -1, 1636, -30)
faces(sn22, [(1560, 'proud'), (1610, 'happy'), (1630, 'wink_grin')])
c22 = crowd(s, [('kidA', C2X - 1.4, 2.6, 'starstruck', ('arm', 'arm_pennant')), ('kidB', C2X + 3.6, 2.4, 'laugh', ('arm', 'arm_pennant')), ('mum', C2X - 2.6, 3.2, 'happy'),
                ('kidD', C2X + 4.6, 3.0, 'eager'), ('granny', C2X + 5.8, 3.6, 'beam_open'), ('teen', C2X - 3.8, 3.4, 'grin', ('arm', 'arm_camera'))], 1560, 1651,
            pool=['starstruck', 'laugh', 'open_smile', 'beam_open', 'eager'], seed=22)
COMBOS += [(c22[0], fride + 4, 'victory_up', 1, 'laugh'), (c22[1], fride + 10, 'victory_up', -1, 'laugh'), (c22[3], 1626, 'clap', 1, 'laugh'), (c22[2], 1600, 'wave_hello', 1, 'happy')]
path(s, [(1560, (C2X + 3.4, -2.2, 2.6), (C2X + 2.4, 1.6, 1.3), 24), (1566, (C2X + 3.6, 4.0, 2.6), (C2X + 1.5, -2.2, 1.9), 26), (fride, (C2X + 2.6, 5.4, 1.9), (C2X + 1.5, -1.6, 1.8), 28),
         (1636, (C2X + 2.2, 6.2, 1.8), (C2X + 1.5, 1.6, 1.7), 30), (1651, (C2X + 2.0, 6.4, 1.8), (C2X + 1.4, 2.4, 1.7), 30)])
light(s, T_SUNC2)
# ---------------------------------------------------------------- S23 (1645-1720) "and he visits for weeks until December 5th": the calendar pages flip; "5 December" legible 1690-1714
s = 'S23'; r = S(s); CALX = JX - 1.6
for k_, f_ in enumerate((1652, 1664, 1676)):
    pg = card(f'S23_page{k_}', (CALX, 2.88 - 0.002 * k_, 1.7), 0.6, 0.76, 'cal4', emit=0.35, ink=True, coll=C(s))
    kloc(pg, f_ - 1, (CALX, 2.88 - 0.002 * k_, 1.7)); krot(pg, f_ - 1, (0, 0, 0)); kloc(pg, f_ + 5, (CALX + 0.1, 2.6, 1.6)); krot(pg, f_ + 5, (math.radians(-70), 0, math.radians(20)))
    kloc(pg, f_ + 14, (CALX + 0.25, 2.5, 0.03)); krot(pg, f_ + 14, (math.radians(-90), 0, math.radians(35))); vis(pg, [(1645, 1720)])
vis(CAL4, [(0, 1685)]); kloc(CAL4, 1684, (CALX, 2.886, 1.7)); kloc(CAL4, 1690, (CALX + 0.1, 2.6, 1.55)); kloc(CAL4, 1700, (CALX + 0.3, 2.4, 0.03))
path(s, [(1645, (CALX + 0.05, 1.7, 1.72), (CALX, 2.89, 1.7), 50), (1690, (CALX + 0.02, 1.85, 1.71), (CALX, 2.89, 1.7), 50), (1714, (CALX, 1.8, 1.7), (CALX, 2.89, 1.7), 50),
         (1720, (CALX + 0.1, 1.5, 1.68), (CALX + 0.2, 2.6, 1.4), 46)])
light(s, T_J)
# ---------------------------------------------------------------- S24 (1714-1804) families open their presents; paper flies; the drone pulls out of the window to a street of lit windows
s = 'S24'; r = S(s)
for g_ in GIFTS: vis(g_, [(0, 1730)])
f24 = crowd(s, [('mum', JX + 0.9, 0.9, 'happy'), ('dad', JX - 1.3, 1.6, 'grin', ('arm', 'arm_camera')), ('kidA', JX - 0.4, 0.8, 'manic_grin', ('arm', 'arm_box')),
                ('kidC', JX + 0.3, 1.0, 'starstruck', ('arm', 'arm_box')), ('granny', JX + 2.0, 1.4, 'beam_open')], 1714, 1804, pool=['laugh', 'starstruck', 'happy', 'open_smile', 'beam_open'], seed=24)
COMBOS += [(f24[2], 1734, 'victory_up', 1, 'laugh'), (f24[3], 1740, 'victory_up', -1, 'laugh'), (f24[0], 1750, 'clap', 1, 'laugh'), (f24[1], 1726, 'double_take', 1, 'grin')]
for i_, f_ in enumerate(range(1730, 1770, 5)): fxcard(f'S24_paper{i_}', 'wrap%d' % (i_ % 5), (JX - 0.6 + (i_ % 4) * 0.4, 0.6, 1.1), f_, 18, 0.2, C(s), grow=1.0, rise=0.9, dx=0.3 * (1 if i_ % 2 else -1))
path(s, [(1714, (CALX + 0.1, 1.5, 1.68), (CALX + 0.2, 2.6, 1.4), 46), (1720, (CALX + 0.3, 0.8, 1.62), (CALX + 0.6, 2.2, 1.2), 40), (1750, (JX + 0.6, -2.6, 1.7), (JX, 1.0, 1.0), 28),
         (1772, (JX - 2.6, -0.6, 1.75), (JX + 0.2, 1.0, 1.0), 28), (1790, (JX - 5.6, -0.1, 1.9), (JX - 1.0, 0.6, 1.3), 28), (1804, (JX - 9.0, 0.6, 2.4), (JX - 13.5, 4.0, 3.0), 28)])
light(s, T_J)
# ---------------------------------------------------------------- S25 (1798-1940) PAYOFF, held 4.7 s: the canal at night, the bookshop window; poster 0200 whole beside the teacher's old book; a kid points; the window lights up on "steamboat"
s = 'S25'; r = S(s); fsb = WFR['steamboat'][-1]
k25 = CH('kid', 'kidB', s, (SH2 + 1.35, 6.5, 0), 'starstruck'); m25 = CH('mum', 'mum', s, (SH2 + 2.2, 6.2, 0), 'smile', arms=('arm', 'arm_bag'))
faces(k25, [(1798, 'starstruck'), (1870, 'oh'), (fsb, 'beam_open')]); faces(m25, [(1798, 'smile'), (1880, 'happy')])
walk_far(k25, 1798, 1840, 'walk_stroll', -1, 'starstruck'); walk_far(m25, 1798, 1846, 'walk_stroll', -1, 'smile')
COMBOS += [(k25, 1872, 'point_out_tilt', -1, 'oh'), (m25, 1890, 'glance_shift', -1, 'happy')]
walkers(s, [('teen', SH2 - 9.0, 5.0, 1, 'walk', ('arm', 'arm_camera')), ('womanC', SH2 + 9.0, 5.4, -1, 'walk_stroll', ('arm', 'arm_bag')), ('oldman', SH2 - 13.0, -5.2, 1, 'walk_stroll', ('arm', 'arm_cane'))],
        1798, 1880, seed=25)
path(s, [(1798, (SH2 - 14.0, 0.4, 3.4), (SH2 - 2.0, 6.4, 1.8), 28), (1840, (SH2 - 4.0, 2.4, 2.0), (SH2, 7.0, 1.6), 30), (1880, (SH2 + 0.2, 4.0, 1.5), (SH2 + 0.2, 7.4, 1.5), 32),
         (fsb, (SH2 + 0.25, 4.35, 1.5), (SH2 + 0.25, 7.4, 1.5), 32), (END, (SH2 + 0.25, 4.4, 1.5), (SH2 + 0.25, 7.4, 1.5), 32)])
light(s, T_A2S)
# ---------------------------------------------------------------- report (rule 476 counts)
_kc = {}
for s_, ks_ in KUSE.items():
    for k_ in ks_: _kc[k_] = _kc.get(k_, 0) + 1
print('CASTCOUNT kinds', len(_kc), 'scenes', len(KUSE), json.dumps(dict(sorted(_kc.items(), key=lambda kv: -kv[1]))))
print('SHOTS_AMS4_OK')
