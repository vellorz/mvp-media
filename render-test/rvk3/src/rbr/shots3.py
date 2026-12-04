# ===== rvk3 shots: 16 shots on the VO words (520/525), every join a different device (527/528), quoted line on screen whole (521) =====
WFR = {}
for i_, w_ in enumerate(WORDS): WFR.setdefault(w_[0].strip('.,?!"').lower(), []).append(int(round((w_[1] + 0.1) * 30)))
def wfe(i): return int(round((WORDS[i][2] + 0.1) * 30))
def _walkers(shot, base_x, specs, f0, f1, y0=0.0, seed=0, arms=('arm', 'arm')):
    out = []
    for i_, (k_, dx_, y_, side_, st_) in enumerate(specs):
        w_ = char_on(f'{shot}_w{i_}', k_, shot, (base_x + dx_, y_, y0), S(shot), 'neutral', arms=arms); drift_faces(w_, f0, f1, ['neutral', 'smile', 'happy', 'content', 'deadpan', 'side_eye', 'look_up'], 90 + i_ + seed, step=(10, 22))
        walk_far(w_, f0 + 3 * i_, f1, st_, side_, 'neutral'); out.append(w_)
    return out
def snowfall(tag, shot, c, f0, f1, n=40, spread=(4.0, 3.0), h=3.2, seed=1):
    """3D snowflakes falling through the shot (small spheres, keyed every 6 f, on ones between keys)"""
    rr = random.Random(seed); m = flat('flake', lin((250, 252, 255)), 0.6, emit=0.4)
    for k in range(n):
        o = sph(f'{tag}_fl{k}', (0, 0, 0), 0.018 + rr.random() * 0.012, m, coll=C(shot), seg=6); o.visible_shadow = False; o['noink'] = 1
        x0 = c[0] + rr.uniform(-spread[0], spread[0]); y0 = c[1] + rr.uniform(-spread[1], spread[1]); ph0 = rr.random(); sp = 0.012 + rr.random() * 0.01
        for f in range(f0, f1 + 1, 6):
            z = h - ((f - f0) * sp + ph0 * h) % h; o.location = (x0 + 0.15 * math.sin(f * 0.07 + k), y0, z); o.keyframe_insert('location', frame=f)
        vis(o, [(f0, f1)])
def stamp_fx(tag, shot, loc, f, img='fx_x', size=0.5):
    fxcard(tag, img, loc, f, 10, size, C(shot), grow=1.15)
SUN_OF = {'S01': 'sunL', 'S03': 'sunW', 'S04': 'sunW', 'S05': 'sunW', 'S07': 'sunD'}
SUN_OF = {'S01': 'sunL', 'S02': 'sunL', 'S04': 'sunW', 'S05': 'sunW', 'S06': 'sunW', 'S07': 'sunW', 'S08': 'sunW', 'S11': 'sunD', 'S17': 'sunL'}
# ---- S01 (0-58) HOOK aerial: the drone dives over the snowy tin roofs of Reykjavik at dusk, Esja behind, toward one lit shopfront ----
s = 'S01'; r = S(s)
_walkers('S01', LX, [('fishwife', -9.0, -2.6, 1, 'walk_stroll'), ('sailor', 8.0, -1.7, -1, 'walk'), ('guestW', -12.0, -2.0, 1, 'walk'), ('singerM', 12.0, -3.0, -1, 'walk_stroll')], 2, 64, seed=1)
snowfall('S01', s, (LX, -3.0), 0, 64, n=90, spread=(9.0, 5.0), h=9.0, seed=11)
path(s, [(0, (LX - 12.0, -26.0, 20.0), (LX - 2.0, 4.0, 5.0), 24), (20, (LX - 4.0, -13.0, 13.0), (LX + 0.5, 2.0, 2.4), 26), (34, (LX + 0.8, -5.0, 10.8), (LX + 0.3, 1.5, 2.0), 27), (48, (LX + 2.0, -4.2, 3.6), (LX + 0.2, 1.0, 1.6), 28),
         (64, (LX + 1.4, -5.2, 2.3), (LX - 0.2, 0.9, 1.45), 30)])
light(s, T_SUNL)
# ---- S02 (58-126) street level: two kids press their noses to the EMPTY toy window ("every kid"); the bookseller watches from his door ----
s = 'S02'; r = S(s)
bs1 = char_on('S02_bookseller', 'teacher', s, (LX + 1.35, 0.42, 0), r, 'worried')
kA1 = char_on('S02_girl', 'girl', s, (LX - 2.45, 0.5, 0), r, 'back'); kB1 = char_on('S02_kid', 'kidS', s, (LX - 1.6, 0.48, 0), r, 'back')
faces(bs1, [(58, 'worried'), (76, 'sigh'), (90, 'determined'), (106, 'sad'), (118, 'worried')])
faces(kA1, [(58, 'back'), (70, 'sad'), (84, 'worried'), (100, 'sad_tears'), (118, 'back')]); faces(kB1, [(58, 'back'), (72, 'sad'), (94, 'frown'), (114, 'back')])
COMBOS += [(bs1, 64, 'glance_shift', -1, 'sigh'), (bs1, 92, 'think_chin', 1, 'determined'), (kA1, 74, 'look_back_shrug', 1, 'worried'), (kB1, 80, 'swing_down', -1, 'frown')]
snowfall('S02', s, (LX - 0.5, -1.5), 58, 132, n=60, spread=(4.0, 2.5), h=4.0, seed=12)
path(s, [(58, (LX + 0.4, -3.4, 1.55), (LX + 1.2, 0.5, 1.5), 30), (84, (LX - 0.2, -3.0, 1.45), (LX - 1.0, 0.5, 1.3), 30), (106, (LX - 1.3, -2.0, 1.45), (LX - 1.95, 0.9, 1.4), 30),
         (126, (LX - 1.98, 0.35, 1.42), (LX - 2.0, 0.95, 1.4), 30), (132, (LX - 1.99, 0.55, 1.41), (LX - 2.0, 0.95, 1.4), 30)])
light(s, T_SUNL)
# ---- S03 (126-182) toy shop inside: bare shelves, a lone rubber duck, the cobweb sways; the shopkeeper shrugs; the bookseller blows the dust ----
s = 'S03'; r = S(s)
sk2 = char_on('S03_shopkeeper', 'archivist', s, (YX + 0.7, 1.35, 0), r, 'sigh'); bs2 = char_on('S03_bookseller', 'teacher', s, (YX - 0.9, 1.2, 0), r, 'worried')
faces(sk2, [(126, 'sigh'), (146, 'sad'), (156, 'deadpan'), (170, 'sigh')]); faces(bs2, [(126, 'worried'), (150, 'skeptical'), (168, 'determined'), (176, 'squeeze')])
COMBOS += [(sk2, 146, 'look_back_shrug', 1, 'deadpan'), (bs2, 160, 'lean_reach', -1, 'skeptical')]
for k_, f_ in enumerate((132, 144, 156, 168)): krot(COBWEB, f_, (0, math.radians(4 * (1 if k_ % 2 else -1)), 0))
fxcard('S03_dust', 'fx_dust', (YX - 1.25, 1.75, 1.35), 172, 12, 0.5, C(s), grow=1.8, rise=0.2, dx=-0.3)
path(s, [(126, (YX - 2.55, 0.2, 1.42), (YX + 0.5, 1.5, 1.25), 30), (146, (YX - 1.8, -0.6, 1.5), (YX + 0.4, 1.8, 1.3), 30), (164, (YX - 0.3, -1.0, 1.45), (YX - 1.1, 1.6, 1.3), 34),
         (182, (YX - 0.95, 0.85, 1.4), (YX - 1.25, 1.75, 1.35), 36), (188, (YX - 1.0, 1.0, 1.4), (YX - 1.25, 1.75, 1.35), 36)])
light(s, T_Y)
# ---- S04 (182-232) "You see, it was the 1940s": a cargo ship steams into the harbour, flag snapping; the 1943 harbour board flips up ----
s = 'S04'; r = S(s)
SHIP = bpy.data.objects['W_ship']; kloc(SHIP, 182, (WX - 14.0, 18.0, -1.6)); kloc(SHIP, 238, (WX - 6.0, 13.0, -1.6)); kloc(SHIP, 2000, (WX - 6.0, 13.0, -1.6))
_hb = char_on('S04_harbourman', 'sailor', s, (WX - 3.2, 1.6, 0), r, 'look_up'); faces(_hb, [(182, 'look_up'), (204, 'surprise'), (220, 'smile')])
COMBOS += [(_hb, 200, 'wave_hello', 1, 'surprise')]
vis(YEAR40, [(-1, 10000)]); YEAR40.location = (WX - 2.0, 1.95, 1.4); kscale(YEAR40, 196, (1, 1, 0.05)); kscale(YEAR40, 205, (1, 1, 1.1)); kscale(YEAR40, 209, (1, 1, 1.0))
path(s, [(182, (WX - 1.0, -2.0, 0.6), (WX - 9.0, 14.0, 4.0), 26), (206, (WX - 1.6, -1.2, 1.3), (WX - 2.0, 1.95, 1.4), 30), (238, (WX - 3.6, -2.6, 2.0), (WX - 8.0, 12.0, 3.0), 26)])
light(s, T_SUNW)
# ---- S05 (232-311) customs gate by day: strict money rules - the officer stamps red X's on the gift crates; the crane swings one back aboard ----
s = 'S05'; r = S(s)
of3 = char_on('S05_customs', 'gent', s, (CX_ - 0.4, -0.7, 0), r, 'stern', arms=('arm', 'arm_will'))
sa3 = char_on('S05_sailor', 'sailor', s, (CX_ + 1.9, -0.5, 0), r, 'neutral'); fw3 = char_on('S05_fishwife', 'fishwife', s, (CX_ - 3.4, -1.4, 0), r, 'surprise')
faces(of3, [(232, 'stern'), (240, 'angry_squint'), (262, 'stern'), (280, 'smug'), (300, 'deadpan')])
faces(sa3, [(232, 'neutral'), (242, 'surprise'), (262, 'sad'), (290, 'sigh')]); faces(fw3, [(232, 'surprise'), (250, 'worried'), (275, 'frown')])
COMBOS += [(of3, 236, 'swing_down', 1, 'angry_squint'), (of3, 256, 'swing_down', 1, 'stern'), (of3, 272, 'swing_down', 1, 'smug'), (sa3, 244, 'startle_recoil', -1, 'surprise'), (fw3, 284, 'cross_arms_huff', 1, 'frown'), (of3, 292, 'point_out_tilt', 1, 'deadpan')]
for k_, (f_, cr_) in enumerate(((244, 0), (262, 1), (279, 2))):
    p_ = GCR[cr_].location; stamp_fx(f'S05_x{k_}', s, (p_.x, p_.y - 0.42, 0.5), f_, 'fx_x', 0.55)
krot(JIBP, 232, (0, 0, 0)); krot(JIBP, 282, (0, 0, 0)); krot(JIBP, 311, (0, 0, math.radians(110)))
_walkers('S05', WX, [('guestM', -16.0, -3.2, 1, 'walk'), ('singerW', -1.0, -4.0, -1, 'walk_stroll')], 234, 316, seed=3)
path(s, [(232, (CX_ + 0.8, -3.6, 1.5), (CX_ + 0.5, 0.2, 0.9), 28), (262, (CX_ + 1.6, -3.2, 1.3), (CX_ + 0.8, 0.3, 0.8), 28), (286, (CX_ + 2.4, -4.4, 2.0), (CX_ + 4.2, 2.0, 2.8), 26),
         (311, (CX_ + 4.6, -2.0, 2.2), (CX_ + 6.5, 4.0, 2.4), 26), (317, (CX_ + 4.7, -1.9, 2.2), (CX_ + 6.7, 4.0, 2.4), 26)])
light(s, T_SUNW)
# ---- S06 (311-370) fish-market stall: "So he held up a stack of books" - customers stop and stare ----
s = 'S06'; r = S(s)
bs4 = char_on('S06_bookseller', 'teacher', s, (MX_ - 1.1, 0.15, 0), r, 'determined', arms=('arm_songbook', 'arm_songbook'))
cA = char_on('S06_fishwife', 'fishwife', s, (MX_ + 0.6, -0.6, 0), r, 'neutral'); cC = char_on('S06_guestW', 'guestW', s, (MX_ - 2.6, -1.0, 0), r, 'neutral')
faces(bs4, [(311, 'determined'), (330, 'proud'), (350, 'open_smile'), (364, 'surprise')])
for ch_, sd_ in ((cA, 1), (cC, 3)): faces(ch_, [(311, 'neutral'), (330 + 4 * sd_, 'look_up'), (350, 'skeptical')])
COMBOS += [(bs4, 324, 'victory_up', 1, 'proud'), (cC, 340, 'double_take', 1, 'skeptical')]
path(s, [(311, (MX_ - 3.4, -4.4, 2.0), (MX_ - 0.8, 0.6, 1.5), 28), (330, (MX_ - 1.9, -2.9, 1.4), (MX_ - 1.1, 0.2, 1.7), 32), (352, (MX_ - 0.6, -3.0, 1.55), (MX_ - 0.9, 0.2, 1.6), 30),
         (376, (MX_ - 0.2, -2.8, 1.6), (MX_ - 0.9, 0.2, 1.7), 30)])
light(s, T_SUNW)
# ---- S07 (370-495) the fisherman on the deck of his boat laughs, then says his WHOLE line on screen (521); the quay crowd laughs at "homework" ----
s = 'S07'; r = S(s)
BX7 = MX_ + 3.6
fm4 = char_on('S07_fisherman', 'choirman', s, (BX7 - 0.4, 3.9, 0.55), r, 'smug')
cB = char_on('S07_sailor', 'sailor', s, (BX7 - 2.6, 1.6, 0), r, 'neutral'); cD = char_on('S07_singerM', 'singerM', s, (BX7 + 1.3, 1.7, 0), r, 'neutral')
cE = char_on('S07_teen', 'teen', s, (BX7 - 1.6, 1.2, 0), r, 'neutral')
faces(fm4, [(370, 'smug'), (374, 'laugh'), (390, 'smug_grin')])
lipsync(fm4, WT, wf(49), wfe(57))
for ch_, sd_ in ((cB, 2), (cD, 4), (cE, 1)): faces(ch_, [(370, 'look_up'), (380 + sd_, 'smile'), (455 + sd_, 'laugh'), (476 + sd_, 'cry_laugh')])
COMBOS += [(fm4, 372, 'laugh_lean_back', -1, 'laugh'), (fm4, 418, 'tilt_talk', -1, 'smug'), (fm4, 444, 'point_out_tilt', -1, 'smug_grin'), (fm4, 470, 'dip_talk', -1, 'laugh'),
           (cB, 462, 'laugh_lean_back', 1, 'laugh'), (cD, 456, 'laugh_bob', -1, 'cry_laugh'), (cE, 466, 'clap', 1, 'laugh')]
path(s, [(370, (BX7 - 0.9, 0.2, 1.1), (BX7 - 0.4, 3.9, 2.0), 28), (400, (BX7 - 0.6, 0.6, 1.3), (BX7 - 0.4, 3.9, 2.05), 32), (430, (BX7 + 0.6, 0.8, 1.4), (BX7 - 0.4, 3.9, 2.0), 34),
         (452, (BX7 - 0.2, -0.6, 1.5), (BX7 - 0.6, 2.4, 1.6), 28), (476, (BX7 - 1.2, -0.2, 1.3), (BX7 - 0.4, 3.9, 2.0), 30), (501, (BX7 - 1.0, 0.4, 1.25), (BX7 - 0.4, 3.9, 2.05), 32)])
light(s, T_SUNW)
# ---- S08 (495-540) "But he didn't budge": close, low, snow piling on him; the market walks past ----
s = 'S08'; r = S(s)
bs5 = char_on('S08_bookseller', 'teacher', s, (MX_ - 1.1, 0.15, 0), r, 'determined', arms=('arm_songbook', 'arm'))
faces(bs5, [(495, 'determined'), (507, 'squint'), (516, 'smug'), (530, 'determined')])
COMBOS += [(bs5, 503, 'cross_arms_huff', 1, 'squint')]
_walkers('S08', MX_, [('choirman', 2.5, -1.4, -1, 'walk_stroll'), ('fishwife', 3.5, -0.9, -1, 'walk')], 497, 546, seed=5)
snowfall('S08', s, (MX_ - 1.1, -0.8), 495, 546, n=50, spread=(1.6, 1.2), h=2.6, seed=55)
path(s, [(495, (MX_ - 1.6, -1.9, 1.0), (MX_ - 1.1, 0.15, 1.65), 40), (520, (MX_ - 0.7, -1.8, 1.05), (MX_ - 1.1, 0.15, 1.7), 40), (540, (MX_ - 1.05, -1.3, 1.4), (MX_ - 1.1, 0.15, 1.35), 40),
         (546, (MX_ - 1.07, -1.1, 1.38), (MX_ - 1.1, 0.15, 1.33), 40)])
light(s, T_SUNW)
# ---- S09 (540-646) print shop by day: "Then, in 1944" the printer pulls the lever, sheets fly, the 1944 calendar ----
s = 'S09'; r = S(s)
pr6 = char_on('S09_printer', 'organbuilder', s, (PRX + 1.35, 1.0, 0), r, 'determined'); ap6 = char_on('S09_apprentice', 'teen', s, (PRX - 1.4, 0.9, 0), r, 'happy')
faces(pr6, [(540, 'determined'), (580, 'proud'), (620, 'happy')]); faces(ap6, [(540, 'surprise'), (590, 'open_smile'), (630, 'happy')])
for f_ in (556, 593, 620):
    krot(LEVP, f_ - 6, (0, 0, 0)); krot(LEVP, f_, (0, math.radians(-38), 0)); krot(LEVP, f_ + 8, (0, 0, 0))
    kloc(PLATEN, f_ - 6, (PRX, 1.4, 1.25)); kloc(PLATEN, f_, (PRX, 1.4, 0.99)); kloc(PLATEN, f_ + 8, (PRX, 1.4, 1.25))
COMBOS += [(pr6, 552, 'lean_reach', -1, 'determined'), (pr6, 589, 'lean_reach', -1, 'proud'), (ap6, 600, 'victory_up', 1, 'open_smile'), (ap6, 632, 'clap', 1, 'happy')]
_nr = random.Random(540)
for k_ in range(14):
    f0_ = 560 + k_ * 5 + _nr.randint(0, 3)
    fxcard(f'S09_sheet{k_}', 'sheet_q', (PRX + _nr.uniform(-0.5, 0.5), 1.3 + _nr.uniform(-0.3, 0.3), 1.1), f0_, 30, 0.3, C(s), grow=1.0, rise=1.4 + _nr.random(), dx=_nr.uniform(-1.0, 1.0))
path(s, [(540, (PRX - 0.2, 0.55, 1.25), (PRX - 0.2, 1.1, 0.95), 34), (562, (PRX - 1.4, -1.6, 1.7), (PRX + 0.2, 1.4, 1.3), 30), (596, (PRX + 0.2, -2.3, 1.55), (PRX + 0.6, 1.3, 1.3), 30),
         (626, (PRX + 1.8, -1.6, 1.55), (GX + 1.2, 2.98, 2.0), 30), (652, (PRX + 1.5, -1.0, 1.5), (GX + 1.2, 2.98, 2.1), 32)])
light(s, T_G)
# ---- S10 (646-690) HERO MACRO: the Journal of Books cover on the press bed, f/1.8, razor sharp; the printer's mitten lifts it and tosses it at the lens ----
s = 'S10'; r = S(s)
pr10 = char_on('S10_printer', 'organbuilder', s, (PRX + 0.75, 1.55, 0), r, 'proud'); faces(pr10, [(646, 'proud'), (672, 'grin')])
COMBOS += [(pr10, 676, 'toss', -1, 'grin')]
path(s, [(646, (PRX + 0.6, 0.5, 1.3), (PRX + 0.15, 1.15, 0.92), 50), (672, (PRX + 0.22, 0.78, 1.12), (PRX + 0.15, 1.15, 0.915), 55), (696, (PRX + 0.35, 0.5, 1.25), (PRX + 0.4, 1.2, 1.2), 50)])
L.CAM['S10'].data.dof.aperture_fstop = 1.8   # hero-prop macro (419): the Journal cover sharp, the shop falls away by true distance (487)
light(s, T_G)
# ---- S11 (690-771) snowy road: drone tracks the postman; Journals arc into every mailbox ("every home", "free" on 744) ----
s = 'S11'; r = S(s)
pm7 = char_on('S11_postman', 'postman', s, (DX - 11.5, -0.6, 0), r, 'happy', arms=('arm', 'arm_bag'))
faces(pm7, [(690, 'happy'), (712, 'grin'), (744, 'proud'), (760, 'whistle')])
walk_far(pm7, 692, 777, 'walk_brisk', 1, 'happy')
gm7 = char_on('S11_grandma', 'grandma', s, (DX - 4.3, 1.9, 0), r, 'smile'); kd7 = char_on('S11_boy', 'boyF', s, (DX - 7.6, 1.6, 0), r, 'surprise')
faces(gm7, [(690, 'smile'), (730, 'happy'), (750, 'open_smile')]); faces(kd7, [(690, 'surprise'), (720, 'open_smile'), (746, 'happy')])
COMBOS += [(gm7, 738, 'wave_hello', -1, 'happy'), (kd7, 724, 'victory_up', 1, 'happy')]
for k_ in range(4):
    x_ = DX - 9.4 + k_ * 1.9
    cyl(f'S11_mbpost{k_}', (x_, 0.5, 0.5), 0.04, 1.0, flat('postwood', lin((110, 76, 48)), 0.8), v=8, coll=C(s))
    box(f'S11_mbox{k_}', (x_, 0.5, 1.1), (0.34, 0.24, 0.26), flat('mbred', lin((190, 44, 40)), 0.35), bv=0.03, coll=C(s))
    box(f'S11_mbslot{k_}', (x_, 0.375, 1.15), (0.22, 0.01, 0.03), flat('slot', lin((20, 16, 16)), 0.6), bv=0, coll=C(s))
    j_ = plane(f'S11_j{k_}', (0, 0, 0), 0.2, 0.28, card_mat('cat1944j', 'cat1944', emit=0.35), coll=C(s)); j_['noink'] = 1
    f0_ = 700 + k_ * 17; fs_ = f0_ + 10
    for t_, f_ in enumerate(range(f0_, fs_ + 1, 2)):
        u_ = (f_ - f0_) / 10.0; j_.location = (x_ - 1.0 + u_ * 1.0, 0.5 - 0.6 * (1 - u_), 1.15 + 0.5 * math.sin(math.pi * u_)); j_.keyframe_insert('location', frame=f_)
    vis(j_, [(f0_, fs_)])
stamp_fx('S11_free', s, (DX - 5.6, -0.4, 1.9), 744, 'fx_pop', 0.8)
snowfall('S11', s, (DX - 6.5, -1.0), 690, 777, n=60, spread=(6.0, 3.0), h=4.0, seed=77)
path(s, [(690, (DX - 12.6, -3.0, 1.5), (DX - 11.3, 0.2, 1.4), 28), (712, (DX - 11.2, -3.6, 1.8), (DX - 9.0, 0.5, 1.2), 28), (736, (DX - 8.0, -4.2, 2.6), (DX - 6.0, 0.8, 1.3), 26),
         (756, (DX - 5.6, -2.6, 1.5), (DX - 3.7, 0.5, 1.1), 30), (771, (DX - 3.75, -0.1, 1.16), (DX - 3.7, 0.5, 1.15), 34), (777, (DX - 3.72, 0.1, 1.15), (DX - 3.7, 0.5, 1.15), 34)])
light(s, T_SUND)
# ---- S12 (771-835) living room, evening: "Families sat down, read every page" - grandma, dad, mum turn the Journal's pages ----
s = 'S12'; r = S(s)
gm8 = char_on('S12_grandma', 'grandma', s, (NX + 1.4, 0.9, 0), r, 'content', arms=('arm_songbook', 'arm'))
dd8 = char_on('S12_dad', 'guestM', s, (NX - 0.9, 1.55, 0), r, 'content', arms=('arm', 'arm_songbook')); mm8 = char_on('S12_mum', 'womanS', s, (NX + 0.25, 1.55, 0), r, 'smile', arms=('arm_songbook', 'arm'))
faces(gm8, [(771, 'content'), (800, 'look_down'), (826, 'smile')]); faces(dd8, [(771, 'look_down'), (805, 'skeptical'), (826, 'grin')]); faces(mm8, [(771, 'smile'), (812, 'look_down')])
COMBOS += [(gm8, 796, 'tilt_talk', 1, 'smile'), (dd8, 816, 'think_chin', -1, 'grin')]
for k_, f_ in enumerate((800, 812, 824)): krot(NJ, f_ - 4, (0, 0, 0)); krot(NJ, f_, (0, math.radians(-160), 0)); krot(NJ, f_ + 1, (0, 0, 0))
path(s, [(771, (NX - 0.6, -0.4, 1.1), (NX - 0.3, 0.88, 0.5), 30), (796, (NX - 2.0, -1.6, 1.6), (NX - 0.2, 1.4, 1.1), 30), (841, (NX + 0.6, -2.4, 1.5), (NX + 0.2, 1.5, 1.15), 32)])
light(s, T_N)
# ---- S13 (835-898) a farm kitchen: "and picked out books to give on Christmas Eve" - a farmer couple circle titles by the oil lamp ----
s = 'S13'; r = S(s)
fA = char_on('S13_farmer', 'guestM', s, (KX - 0.6, 1.75, 0), r, 'skeptical', arms=('arm', 'arm_songbook'), scale=1.02); fB = char_on('S13_farmwife', 'singerW', s, (KX + 0.6, 1.75, 0), r, 'determined')
fC = char_on('S13_son', 'boyF', s, (KX + 1.6, 0.6, 0), r, 'look_up')
faces(fA, [(835, 'skeptical'), (852, 'think_chin' if False else 'squint'), (866, 'happy'), (884, 'proud')]); faces(fB, [(835, 'determined'), (858, 'smile'), (874, 'wink')]); faces(fC, [(835, 'look_up'), (870, 'grin')])
COMBOS += [(fB, 840, 'point_out_tilt', 1, 'determined'), (fA, 860, 'think_chin', -1, 'squint'), (fC, 872, 'victory_up', 1, 'grin')]
for f_, a_ in ((835, 30), (846, 60), (858, 20), (870, 70), (884, 40)): krot(KPEN, f_, (0, math.radians(90), math.radians(a_)))
for k_, (f_, x_, y_) in enumerate(((846, -0.12, 1.0), (870, 0.05, 0.9))): stamp_fx(f'S13_circ{k_}', s, (KX + x_, y_, 0.78), f_, 'fx_q', 0.12)
path(s, [(835, (KX + 0.2, 0.3, 1.55), (KX - 0.05, 0.95, 0.76), 34), (858, (KX - 1.4, -1.0, 1.5), (KX, 1.5, 1.2), 30), (904, (KX + 1.6, -1.4, 1.45), (KX + 0.2, 1.5, 1.2), 30)])
light(s, T_K)
# ---- S14 (898-948) "That night": aerial over a snowy village at night, windows glowing, smoke from chimneys ("kids all over the land") ----
s = 'S14'; r = S(s)
for o_ in WINGLOW:
    for f_, e_ in ((0, 0.0), (898, 160.0), (955, 0.0)): o_.data.energy = e_; o_.data.keyframe_insert('energy', frame=f_)
for f_, e_ in ((0, 0.0), (898, 900.0), (955, 0.0)): DMOON.data.energy = e_; DMOON.data.keyframe_insert('energy', frame=f_)
for k_, x_ in enumerate((-12, -4, 4, 12, 20)): fxcard(f'S14_smoke{k_}', 'fx_smoke', (DX + x_ + 1.0, 4.4, 6.6), 898 + k_ * 4, 40, 0.9, C(s), grow=1.8, rise=1.6, dx=0.6)
snowfall('S14', s, (DX, -2.0), 898, 954, n=80, spread=(12.0, 5.0), h=9.0, seed=14)
path(s, [(898, (DX - 18.0, -20.0, 12.0), (DX - 4.0, 4.0, 2.0), 24), (954, (DX + 6.0, -12.0, 6.0), (DX + 8.0, 4.0, 2.0), 26)])
light(s, DS.lamp_target(DMOON, 'SHT_DN'))
# ---- S15 (948-1009) the living room at night, lit by the tree: the kids TEAR off the wrap and find books ----
s = 'S15'; r = S(s)
gi9 = char_on('S15_girl', 'girl', s, (NX + 1.4, 1.05, 0), r, 'surprise'); kd9 = char_on('S15_kid', 'kidS', s, (NX + 2.35, 1.2, 0), r, 'surprise')
tn9 = char_on('S15_teen', 'teen', s, (NX + 0.4, 1.2, 0), r, 'smile'); gm9 = char_on('S15_grandma', 'grandma', s, (NX - 1.1, 1.9, 0), r, 'happy')
faces(gi9, [(948, 'determined'), (978, 'shock'), (988, 'laugh')]); faces(kd9, [(948, 'grin'), (966, 'determined'), (982, 'surprise'), (994, 'happy')])
faces(tn9, [(948, 'grin'), (978, 'surprise'), (992, 'proud')]); faces(gm9, [(948, 'happy'), (960, 'content'), (990, 'proud')])
COMBOS += [(gi9, 950, 'lean_reach', 1, 'determined'), (kd9, 954, 'lean_reach', -1, 'determined'), (tn9, 958, 'lean_reach', 1, 'grin'), (gi9, 984, 'victory_up', 1, 'laugh'), (kd9, 990, 'victory_up', -1, 'happy'), (gm9, 988, 'clap', 1, 'proud')]
for k_, g_ in enumerate(GIFTS): vis(g_, [(-1, 962 + k_ * 3)])
_nr = random.Random(948)
for k_ in range(18):
    f0_ = 952 + k_ + _nr.randint(0, 6); x_ = NX + 1.4 + _nr.uniform(0, 1.3)
    fxcard(f'S15_wrap{k_}', 'wrap_red' if k_ % 2 else 'wrap_green', (x_, 1.5 + _nr.uniform(-0.3, 0.2), 0.5), f0_, 24, 0.16, C(s), grow=1.0, rise=0.9 + _nr.random(), dx=_nr.uniform(-0.8, 0.8))
for k_, (x_, y_) in enumerate(((1.6, 1.55), (2.4, 1.65), (2.1, 1.85))): bookstack(f'S15_found{k_}', (NX + x_, y_, 0.0), 2 + k_, seed=20 + k_, coll=C(s))
for o_ in bpy.data.objects:
    if o_.name.startswith('S15_found'): vis(o_, [(966, 1015)])
path(s, [(948, (NX + 2.8, -2.0, 0.95), (NX + 1.9, 1.6, 0.75), 26), (980, (NX + 2.0, -1.8, 1.05), (NX + 1.9, 1.2, 0.9), 28), (1015, (NX + 1.6, -2.0, 1.3), (NX + 1.6, 1.2, 1.1), 28)])
light(s, DS.lamp_target(TREEL, 'SHT_NT'))
# ---- S16 (1009-1067) the bookseller's shop, full of books: "It worked" - the register dings; "Year after year" the calendar flips 1946-1963 ----
s = 'S16'; r = S(s)
bs10 = char_on('S16_bookseller', 'teacher', s, (AX + 1.55, 1.55, 0), r, 'proud')
cu1 = char_on('S16_custA', 'singerW', s, (AX + 0.2, 0.1, 0), r, 'happy', arms=('arm_songbook', 'arm')); cu2 = char_on('S16_custB', 'singerM', s, (AX - 1.6, 0.5, 0), r, 'smile', arms=('arm', 'arm_songbook'))
faces(bs10, [(1009, 'proud'), (1016, 'grin'), (1040, 'happy'), (1060, 'proud')]); faces(cu1, [(1009, 'happy'), (1050, 'open_smile')]); faces(cu2, [(1009, 'smile'), (1050, 'look_up')])
COMBOS += [(bs10, 1014, 'victory_up', 1, 'grin'), (bs10, 1050, 'point_out_tilt', -1, 'proud')]
walk_far(cu1, 1012, 1060, 'walk', -1, 'happy')
for k_, c_ in enumerate(CALA): vis(c_, [(1009 if k_ == 0 else 1034 + 8 * k_, 1034 + 8 * (k_ + 1) - 1 if k_ < 3 else 1073)])
path(s, [(1009, (AX + 2.0, -0.2, 1.3), (AX + 1.9, 1.0, 1.15), 34), (1030, (AX + 0.6, -1.6, 1.6), (AX + 1.4, 1.6, 1.5), 32), (1048, (AX - 0.6, -0.2, 1.9), (AX - 1.55, 2.98, 2.4), 34),
         (1073, (AX - 1.1, 0.6, 2.2), (AX - 1.55, 2.98, 2.45), 36)])
light(s, T_A)
# ---- S17 (1067-1118) "books stayed the number one gift": a podium in the lane by day - a book tower on #1, toys on #2 and #3 (scale chart, 424) ----
s = 'S17'; r = S(s)
POD = []
for k_, (x_, h_) in enumerate(((0.0, 0.9), (-1.0, 0.6), (1.0, 0.4))):
    POD.append(box(f'S17_pod{k_}', (LX + 3.0 + x_, -1.6, h_ / 2), (0.9, 0.8, h_), flat('podium', lin((236, 228, 210)), 0.5), bv=0.02, coll=C(s)))
    card(f'S17_podn{k_}', (LX + 3.0 + x_, -2.01, h_ / 2), 0.36, 0.36, 'fx_pop', emit=0.4).name = f'S17_podnum{k_}'
TW = []
for k_ in range(14):
    b_ = box(f'S17_tower{k_}', (LX + 3.0, -1.6, 0.9 + 0.06 + k_ * 0.12), (0.5, 0.36, 0.11), flat('tower%d' % (k_ % 6), lin([(150, 40, 44), (40, 70, 120), (50, 110, 70), (200, 160, 60), (110, 60, 110), (180, 90, 50)][k_ % 6]), 0.55), bv=0.008, coll=C(s))
    vis(b_, [(1074 + k_ * 3, 1124)])
ph('rubber_duck_toy', 'S17_duck', (LX + 2.0, -1.6, 0.6), 160, 0.22, 'z', coll=C(s)); ph('wooden_crate_01', 'S17_toybox', (LX + 4.0, -1.6, 0.4), 10, 0.4, 'x', coll=C(s))
crowd17 = [char_on(f'S17_c{k_}', k_n, s, (LX + (0.7, 1.35, 4.65, 5.3)[k_], -2.4 - 0.35 * (k_ % 2), 0), r, 'look_up') for k_, k_n in enumerate(('girl', 'guestW', 'kidS', 'womanS'))]
for k_, ch_ in enumerate(crowd17): faces(ch_, [(1067, 'look_up'), (1090 + k_ * 3, 'stunned'), (1104, 'open_smile')])
COMBOS += [(crowd17[0], 1094, 'clap', 1, 'happy'), (crowd17[2], 1098, 'victory_up', -1, 'happy')]
path(s, [(1067, (LX + 3.0, -4.6, 0.6), (LX + 3.0, -1.6, 1.0), 26), (1100, (LX + 2.6, -5.4, 1.2), (LX + 3.0, -1.6, 2.0), 24), (1124, (LX + 3.6, -6.0, 1.6), (LX + 3.0, -1.6, 2.4), 24)])
light(s, T_SUNL)
# ---- S18 (1118-1171) the fisherman's cabin: "Even the fisherman's kids got one" - he sneaks a read and hides it ----
s = 'S18'; r = S(s)
fk1 = char_on('S18_boy', 'boyF', s, (FX - 0.6, 1.0, 0), r, 'happy', arms=('arm_songbook', 'arm')); fk2 = char_on('S18_girl', 'girlF', s, (FX + 0.2, 1.3, 0), r, 'smile', arms=('arm', 'arm_songbook'))
fm11 = char_on('S18_fisherman', 'choirman', s, (FX + 1.25, 0.7, 0), r, 'skeptical', arms=('arm', 'arm_songbook'))
faces(fk1, [(1118, 'happy'), (1140, 'laugh'), (1160, 'open_smile')]); faces(fk2, [(1118, 'smile'), (1150, 'happy')])
faces(fm11, [(1118, 'skeptical'), (1134, 'side_eye'), (1146, 'smug_grin'), (1156, 'wink_grin'), (1166, 'nervous')])
COMBOS += [(fm11, 1136, 'look_back_shrug', 1, 'side_eye'), (fm11, 1158, 'turn_away_back', 1, 'nervous'), (fk1, 1144, 'laugh_bob', 1, 'laugh')]
path(s, [(1118, (FX - 0.3, -1.4, 1.2), (FX - 0.2, 1.2, 0.9), 34), (1140, (FX + 0.4, -1.4, 1.4), (FX + 1.0, 0.9, 1.4), 34), (1160, (FX - 0.6, -0.4, 1.55), (FX - 1.2, 2.25, 1.6), 36),
         (1171, (FX - 1.2, 1.75, 1.6), (FX - 1.2, 2.3, 1.6), 36), (1177, (FX - 1.2, 1.9, 1.6), (FX - 1.2, 2.3, 1.6), 36)])
light(s, T_F)
# ---- S19 (1171-1261) TURN (437 dip): the dim shop, the bookseller leans in; he points at the framed harbour photo; the camera dives into it ----
s = 'S19'; r = S(s)
bs12 = char_on('S19_bookseller', 'teacher', s, (AX - 1.9, 0.4, 0), r, 'squint')
faces(bs12, [(1171, 'smug'), (1185, 'squint'), (1205, 'wink'), (1225, 'skeptical'), (1236, 'smug_grin'), (1248, 'determined')])
COMBOS += [(bs12, 1178, 'dip_talk', 1, 'squint'), (bs12, 1206, 'think_chin', 1, 'wink'), (bs12, 1238, 'point_out_tilt', -1, 'smug_grin')]
path(s, [(1171, (AX - 1.3, -1.3, 1.45), (AX - 1.9, 0.4, 1.55), 36), (1200, (AX - 1.6, -0.8, 1.5), (AX - 1.9, 0.4, 1.6), 40), (1232, (AX - 0.9, -0.6, 1.6), (AX - 2.6, 0.5, 1.6), 34),
         (1250, (AX - 2.3, 0.6, 1.75), (AX - 3.32, 0.6, 1.75), 34), (1261, (AX - 2.85, 0.6, 1.75), (AX - 3.32, 0.6, 1.75), 34), (1267, (AX - 2.95, 0.6, 1.75), (AX - 3.32, 0.6, 1.75), 34)])
light(s, T_A)
# ---- S20 (1261-1340) the customs gate at night in fog: "almost everything from abroad was held back" - the barrier slams down on the crates ----
s = 'S20'; r = S(s)
of13 = char_on('S20_customs', 'gent', s, (CX_ - 1.6, -1.3, 0), r, 'stern'); sa13 = char_on('S20_sailor', 'sailor', s, (CX_ + 1.0, -1.1, 0), r, 'neutral')
faces(of13, [(1261, 'stern'), (1300, 'angry'), (1324, 'smug')]); faces(sa13, [(1261, 'neutral'), (1318, 'shock'), (1330, 'sad')])
COMBOS += [(of13, 1310, 'akimbo_scold', 1, 'angry'), (sa13, 1320, 'startle_recoil', 1, 'shock')]
krot(BARP, -1, (0, math.radians(-80), 0)); krot(BARP, 1310, (0, math.radians(-80), 0)); krot(BARP, 1318, (0, 0, 0)); krot(BARP, 1420, (0, 0, 0)); krot(BARP, 1430, (0, math.radians(-80), 0))
for fg_ in FOG: kloc(fg_, 1261, tuple(fg_.location)); kloc(fg_, 1448, (fg_.location.x + 1.2, fg_.location.y, fg_.location.z))
path(s, [(1261, (CX_ - 0.4, -6.4, 3.4), (CX_ - 1.2, 0.0, 1.4), 28), (1300, (CX_ - 3.2, -4.6, 1.6), (CX_ - 1.0, -0.4, 1.2), 30), (1346, (CX_ - 2.2, -3.6, 1.3), (CX_ - 0.4, -0.5, 1.0), 30)])
light(s, T_WN)
# ---- S21 (1340-1415) the customs office at night: "but the rules for paper were looser" - the officer runs a finger down the rule book and stamps the paper form ----
s = 'S21'; r = S(s)
of21 = char_on('S21_customs', 'gent', s, (OX + 0.1, 1.75, 0), r, 'skeptical'); faces(of21, [(1340, 'skeptical'), (1360, 'look_down'), (1376, 'surprise'), (1394, 'smile'), (1406, 'happy')])
COMBOS += [(of21, 1350, 'think_chin', 1, 'skeptical'), (of21, 1392, 'swing_down', 1, 'smile')]
for f_, z_ in ((1386, 0.82), (1394, 0.775), (1398, 0.82)): kloc(STAMP, f_, (OX + 0.35 if f_ < 1390 else OX - 0.15, 0.9 if f_ < 1390 else 1.0, z_))
stamp_fx('S21_ok', s, (OX - 0.15, 1.0, 0.8), 1394, 'fx_pop', 0.22)
path(s, [(1340, (OX - 0.9, -0.6, 1.6), (OX - 0.1, 1.1, 0.8), 30), (1372, (OX - 0.55, -0.4, 1.45), (OX - 0.1, 1.2, 0.95), 32), (1421, (OX + 1.0, -1.2, 1.5), (OX + 0.1, 1.6, 1.4), 30)])
light(s, T_O)
# ---- S22 (1415-1448) the ship's ramp at night: "Paper could still get in" - giant paper rolls roll down the ramp and through the open gate ----
s = 'S22'; r = S(s)
pr13 = char_on('S22_printer', 'organbuilder', s, (CX_ + 4.0, -2.3, 0), r, 'grin'); faces(pr13, [(1415, 'grin'), (1432, 'laugh')])
COMBOS += [(pr13, 1420, 'victory_up', 1, 'laugh')]
for k_, rl_ in enumerate(ROLLS):
    x0_ = CX_ + 8.0 + k_ * 1.6; f0_ = 1415 + k_ * 6; x1_ = CX_ - 1.0 + k_ * 0.8
    kloc(rl_, -1, (x0_, -2.2, 0.55)); kloc(rl_, f0_, (x0_, -2.2, 0.55)); kloc(rl_, 1454, (x1_, -2.2, 0.55))
    krot(rl_, f0_, (0, math.radians(90), 0)); krot(rl_, 1454, ((x0_ - x1_) / 0.55, math.radians(90), 0))
path(s, [(1415, (CX_ + 2.2, -4.4, 0.45), (CX_ + 9.0, -2.2, 0.8), 28), (1454, (CX_ + 0.6, -3.6, 0.5), (CX_ - 1.0, -2.2, 0.55), 30)])
light(s, T_WN)
# ---- S23 (1448-1507) print shop at night: the roll feeds the press, books shower out onto a growing pile ----
s = 'S23'; r = S(s)
pr14 = char_on('S23_printer', 'organbuilder', s, (PRX + 1.35, 1.0, 0), r, 'grin'); ap14 = char_on('S23_apprentice', 'teen', s, (PRX - 1.5, 0.6, 0), r, 'laugh')
faces(pr14, [(1448, 'grin'), (1470, 'laugh'), (1490, 'proud')]); faces(ap14, [(1448, 'surprise'), (1466, 'laugh'), (1488, 'cry_laugh')])
COMBOS += [(pr14, 1452, 'lean_reach', -1, 'grin'), (ap14, 1470, 'victory_up', 1, 'laugh'), (pr14, 1488, 'laugh_bob', 1, 'proud')]
for f_ in (1454, 1468, 1482): krot(LEVP, f_ - 5, (0, 0, 0)); krot(LEVP, f_, (0, math.radians(-38), 0)); krot(LEVP, f_ + 6, (0, 0, 0))
ROLL14 = cyl('S23_roll', (PRX - 0.05, 2.15, 1.25), 0.4, 1.1, flat('paperroll', lin((236, 228, 210)), 0.75), v=40, rot=(0, math.radians(90), 0), coll=C(s))
krot(ROLL14, 1448, (0, math.radians(90), 0)); krot(ROLL14, 1513, (-6.0, math.radians(90), 0))
for k_ in range(10):
    bs_ = bookstack(f'S23_pile{k_}', (PRX - 0.9 + (k_ % 5) * 0.25, 0.3 + (k_ // 5) * 0.3, 0.0), 2 + k_ % 4, seed=40 + k_, coll=C(s))
    for b_ in bs_: vis(b_, [(1456 + k_ * 4, 1513)])
_nr = random.Random(1448)
for k_ in range(16):
    f0_ = 1452 + k_ * 3 + _nr.randint(0, 2)
    fxcard(f'S23_fly{k_}', f'book{k_ % 4}', (PRX + _nr.uniform(-0.3, 0.3), 1.2, 1.2), f0_, 20, 0.24, C(s), grow=1.0, rise=0.6 + _nr.random() * 0.6, dx=_nr.uniform(-1.4, -0.3))
path(s, [(1448, (PRX - 0.2, -0.4, 1.0), (PRX - 0.05, 2.0, 1.2), 30), (1470, (PRX - 1.2, -2.0, 1.4), (PRX - 0.2, 1.0, 1.0), 28), (1513, (PRX + 0.6, -2.2, 1.7), (PRX - 0.4, 0.8, 0.8), 28)])
light(s, DS.lamp_target(G_LAMP, 'SHT_GL'))
# ---- S24 (1507-1555) TODAY, a modern hallway: "the day that list lands" - the Journal drops through the slot onto the mat; a kid sprints to it ----
s = 'S24'; r = S(s)
kd24 = char_on('S24_kid', 'girl', s, (HX - 0.55, 0.75, 0), r, 'surprise'); faces(kd24, [(1507, 'look_up'), (1538, 'surprise'), (1546, 'open_smile')])
COMBOS += [(kd24, 1540, 'startle_dash', 1, 'surprise')]
for f_, p_ in ((1507, (HX, 2.36, 1.0)), (1536, (HX, 2.36, 1.0)), (1541, (HX, 2.0, 0.3)), (1544, (HX, 1.85, 0.02))): kloc(HJ, f_, p_)
vis(HJ, [(1536, 1561)]); stamp_fx('S24_thud', s, (HX, 1.8, 0.1), 1544, 'fx_dust', 0.4)
path(s, [(1507, (HX - 0.2, -1.0, 0.5), (HX, 2.4, 0.9), 28), (1561, (HX + 0.6, -0.2, 0.4), (HX, 1.85, 0.1), 30)])
light(s, T_H)
# ---- S25 (1555-1600) the modern street at night: "is the day the holidays start" - the string lights switch on along the street, the crowd looks up ----
s = 'S25'; r = S(s)
crowd25 = _walkers('S25', MX, [('womanS', -6.0, -2.4, 1, 'walk_stroll'), ('guestM', 6.5, -1.6, -1, 'walk'), ('singerW', -9.0, -0.9, 1, 'walk'), ('fishwife', 8.5, -2.8, -1, 'walk_stroll'), ('sailor', -3.5, -3.4, 1, 'walk_brisk')], 1556, 1606, seed=15, arms=('arm', 'arm_songbook'))
tn15 = char_on('S25_teen', 'teen', s, (MX - 0.2, -1.6, 0), r, 'happy', arms=('arm_songbook', 'arm_songbook')); faces(tn15, [(1555, 'happy'), (1574, 'look_up'), (1584, 'stunned'), (1594, 'grin')])
COMBOS += [(tn15, 1580, 'double_take', 1, 'stunned')]
path(s, [(1555, (MX + 0.4, -5.6, 1.2), (MX + 0.4, 0.0, 3.4), 24), (1606, (MX + 2.6, -5.2, 1.7), (MX + 1.0, -1.0, 2.0), 26)])
light(s, T_M)
# ---- S26 (1600-1666) the harbour promenade by the glass concert hall: "the Christmas book flood" - a wave of books rolls down the promenade; kids ride it ----
s = 'S26'; r = S(s)
gi15 = char_on('S26_girl', 'girlF', s, (PX + 1.2, -0.9, 0), r, 'surprise', arms=('arm_songbook', 'arm')); kd15 = char_on('S26_kid', 'kidS', s, (PX + 2.0, -0.6, 0), r, 'open_smile')
pm15 = char_on('S26_postman', 'postman', s, (PX - 1.6, -0.5, 0), r, 'grin', arms=('arm', 'arm_bag')); gw15 = char_on('S26_guestW', 'guestW', s, (PX - 2.8, -1.4, 0), r, 'smile')
faces(gi15, [(1600, 'happy'), (1640, 'shock'), (1652, 'laugh')]); faces(kd15, [(1600, 'open_smile'), (1640, 'shock'), (1650, 'manic_grin')]); faces(pm15, [(1600, 'grin'), (1642, 'stunned')])
faces(gw15, [(1600, 'smile'), (1641, 'shock'), (1655, 'laugh')])
COMBOS += [(gi15, 1640, 'startle_recoil', -1, 'shock'), (kd15, 1648, 'victory_up', 1, 'manic_grin'), (pm15, 1644, 'double_take', 1, 'stunned'), (gw15, 1612, 'tilt_talk', 1, 'smile')]
_nr = random.Random(1636)
for k_ in range(110):
    b_ = box(f'S26_flood{k_}', (0, 0, 0), (0.17 + _nr.random() * 0.05, 0.24, 0.04 + _nr.random() * 0.02),
             flat('fcloth%d' % (k_ % 6), lin([(150, 40, 44), (40, 70, 120), (50, 110, 70), (200, 160, 60), (110, 60, 110), (180, 90, 50)][k_ % 6]), 0.55), bv=0.004, coll=C(s))
    y_ = -4.2 + _nr.random() * 4.0; z_ = _nr.random() * 1.1; d_ = _nr.randint(0, 10); sp_ = 0.22 + _nr.random() * 0.06
    for f_ in range(1614 + d_, 1673, 2):
        t_ = f_ - (1614 + d_); b_.location = (PX + 9.0 - sp_ * t_, y_, z_ + 0.25 * abs(math.sin(0.3 * t_ + k_))); b_.keyframe_insert('location', frame=f_)
        b_.rotation_euler = (0.2 * t_ + k_, 0.13 * t_, 0.05 * k_); b_.keyframe_insert('rotation_euler', frame=f_)
    vis(b_, [(1614 + d_, 1672)])
path(s, [(1600, (PX - 1.2, -7.2, 2.0), (PX + 0.4, 0.0, 1.4), 26), (1630, (PX + 0.6, -6.6, 1.6), (PX + 2.2, -0.8, 0.9), 24), (1652, (PX + 0.2, -5.8, 1.45), (PX + 0.6, -1.0, 0.95), 24),
         (1672, (PX - 0.6, -5.4, 1.5), (PX - 0.6, -1.0, 1.1), 26)])
light(s, T_P)
# ---- S27 (1666-1720) PAYOFF: the bookshop window on the modern street, the poster on its easel; the old fisherman inside reads and grins (callback) ----
s = 'S27'; r = S(s)
fm16 = char_on('S27_fisherman', 'choirman', s, (MX + 0.55, 1.9, 0), r, 'look_down', arms=('arm_songbook', 'arm'), scale=0.92)
faces(fm16, [(1666, 'look_down'), (1676, 'smile'), (1684, 'wink_grin'), (1700, 'proud')])
COMBOS += [(fm16, 1680, 'glance_shift', -1, 'wink_grin')]
path(s, [(1666, (MX - 0.5, -4.2, 1.7), (MX - 0.5, 1.0, 1.6), 28), (1688, (MX - 0.45, -3.0, 1.35), (MX - 0.35, 1.6, 1.15), 30), (1720, (MX - 0.42, -2.5, 1.2), (MX - 0.4, 1.6, 1.12), 32)])
light(s, T_M)
print('SHOTS3_OK', len(ALL), 'characters')
