import os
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
SUN_OF = {'S01': 'sunL', 'S02': 'sunL', 'S04': 'sunW', 'S06': 'sunW', 'S07': 'sunW', 'S08': 'sunW', 'S11': 'sunD', 'S17': 'sunL'}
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
kA1 = char_on('S02_girl', 'girl', s, (LX - 2.45, 0.5, 0), r, 'worried@L2'); kB1 = char_on('S02_kid', 'kidS', s, (LX - 1.6, 0.48, 0), r, 'sad@R2')   # G56 (owner Dec 7): no blank back of head on a front btop torso; 3/4 faces instead (PB1 pending)
faces(bs1, [(58, 'worried'), (76, 'sigh'), (90, 'determined'), (106, 'sad'), (118, 'worried')])
faces(kA1, [(58, 'worried@L2'), (70, 'sad'), (84, 'worried'), (100, 'sad_tears'), (118, 'sad@L2')]); faces(kB1, [(58, 'sad@R2'), (72, 'sad'), (94, 'frown'), (114, 'worried@R2')])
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
# ---- S04 (182-311) v2 MERGED S04+S05 (owner Dec 5, rules 533/534): "You see, it was the 1940s, and strict money rules kept most gifts from coming in."
# One harbour shot. The drone opens on the cargo ship, whips left to the customs hut where the 1943 board is MOUNTED on the hut wall under the TOLLUR
# sign (flips up on "1940s" and stays in frame 196-290, 3.1 s); the officer stamps red X's on the gift crates beside it; the crane swings one back aboard.
s = 'S04'; r = S(s)
SHIP = bpy.data.objects['W_ship']; kloc(SHIP, 182, (WX - 14.0, 18.0, -1.6)); kloc(SHIP, 238, (WX - 6.0, 13.0, -1.6)); kloc(SHIP, 2000, (WX - 6.0, 13.0, -1.6))
_hb = char_on('S04_harbourman', 'sailor', s, (WX - 3.2, 1.6, 0), r, 'look_up'); faces(_hb, [(182, 'look_up'), (204, 'surprise'), (220, 'smile')])
COMBOS += [(_hb, 186, 'wave_hello', 1, 'surprise')]
vis(YEAR40, [(-1, 10000)]); kscale(YEAR40, 196, (1, 1, 0.05)); kscale(YEAR40, 205, (1, 1, 1.1)); kscale(YEAR40, 209, (1, 1, 1.0))   # mounted at (CX_-2.2, -0.42, 1.4) on the hut front (sets3); no floating override
of3 = char_on('S04_customs', 'gent', s, (CX_ - 0.4, -0.7, 0), r, 'stern', arms=('arm', 'arm'))
sa3 = char_on('S04_sailor', 'sailor', s, (CX_ + 1.9, -0.5, 0), r, 'neutral'); fw3 = char_on('S04_fishwife', 'fishwife', s, (CX_ - 3.5, -1.5, 0), r, 'surprise')
faces(of3, [(182, 'stern'), (240, 'angry_squint'), (262, 'stern'), (280, 'smug'), (300, 'deadpan')])
faces(sa3, [(182, 'neutral'), (242, 'surprise'), (262, 'sad'), (290, 'sigh')]); faces(fw3, [(182, 'look_up'), (206, 'surprise'), (250, 'worried'), (275, 'frown')])
COMBOS += [(of3, 238, 'swing_down', 1, 'angry_squint'), (of3, 256, 'swing_down', 1, 'stern'), (of3, 273, 'swing_down', 1, 'smug'), (sa3, 244, 'startle_recoil', -1, 'surprise'),
           (fw3, 208, 'point_out_tilt', 1, 'surprise'), (fw3, 284, 'cross_arms_huff', 1, 'frown'), (of3, 292, 'point_out_tilt', 1, 'deadpan')]
for k_, (f_, cr_) in enumerate(((244, 0), (262, 1), (279, 2))):
    p_ = GCR[cr_].location; stamp_fx(f'S04_x{k_}', s, (p_.x, p_.y - 0.42, 0.5), f_, 'fx_x', 0.55)
krot(JIBP, 182, (0, 0, 0)); krot(JIBP, 282, (0, 0, 0)); krot(JIBP, 311, (0, 0, math.radians(110)))
_walkers('S04', WX, [('guestM', -16.0, -3.2, 1, 'walk'), ('singerW', -1.0, -4.0, -1, 'walk_stroll')], 184, 316, seed=3)
path(s, [(182, (WX - 1.0, -2.0, 0.6), (WX - 9.0, 14.0, 4.0), 26), (198, (CX_ - 0.2, -6.6, 1.7), (CX_ - 1.3, 0.0, 1.5), 26), (230, (CX_ - 0.5, -6.3, 1.6), (CX_ - 0.9, -0.2, 1.3), 26),
         (280, (CX_ - 0.3, -6.0, 1.55), (CX_ - 0.7, -0.2, 1.2), 26), (298, (CX_ + 2.4, -4.4, 2.0), (CX_ + 4.2, 2.0, 2.8), 26), (311, (CX_ + 4.6, -2.0, 2.2), (CX_ + 6.5, 4.0, 2.4), 26),
         (317, (CX_ + 4.7, -1.9, 2.2), (CX_ + 6.7, 4.0, 2.4), 26)])
light(s, T_SUNW)
# ---- S06 (311-370) fish-market stall: "So he held up a stack of books" - he RAISES a tied stack of books overhead on "held up" (rule 535); customers stop and stare ----
s = 'S06'; r = S(s)
bs4 = char_on('S06_bookseller', 'teacher', s, (MX_ - 1.1, 0.15, 0), r, 'determined', arms=('arm', 'arm_books'))
cA = char_on('S06_fishwife', 'fishwife', s, (MX_ + 0.6, -0.6, 0), r, 'neutral'); cC = char_on('S06_guestW', 'guestW', s, (MX_ - 2.6, -1.0, 0), r, 'neutral')
faces(bs4, [(311, 'determined'), (326, 'proud'), (350, 'open_smile'), (364, 'surprise')])
for ch_, sd_ in ((cA, 1), (cC, 3)): faces(ch_, [(311, 'neutral'), (328 + 4 * sd_, 'look_up'), (350, 'skeptical')])
# the books arm (right, sx +1) swings up from the hang: anticipation dip, overshoot, settle, hold through "books", lower after
_R634 = os.environ.get('RULE634', '1') == '1'   # rule 634 (owner 22:10Z) R5 prop show: pre-posed at the cut, eased push lands on 'books' (349)
if _R634:
    for f_, d_ in ((300, 160), (356, 160), (364, 40), (370, -8)): arm(bs4, 1, f_, d_)
    for f_, d_ in ((300, 35), (344, 28), (360, -8)): arm(bs4, -1, f_, d_)
else:
    for f_, d_ in ((311, -8), (318, -14), (326, 172), (330, 160), (334, 164), (356, 160), (364, 40), (370, -8)): arm(bs4, 1, f_, d_)
    for f_, d_ in ((311, -8), (322, -20), (330, 35), (344, 28), (360, -8)): arm(bs4, -1, f_, d_)   # the free arm opens out (loose, not the bowed rest pose)
COMBOS += [(cC, 340, 'double_take', 1, 'skeptical'), (cA, 334, 'startle_recoil', -1, 'look_up')]
path(s, [(311, (MX_ - 3.4, -4.4, 2.0), (MX_ - 0.8, 0.6, 1.5), 28), (326, (MX_ - 1.9, -3.4, 1.4), (MX_ - 1.0, 0.2, 1.9), 30), (352, (MX_ - 0.7, -3.4, 1.55), (MX_ - 0.9, 0.2, 1.9), 30),
         (376, (MX_ - 0.3, -3.2, 1.6), (MX_ - 0.9, 0.2, 1.8), 30)])
light(s, T_SUNW)
# ---- S07 (370-495) the fisherman on the deck of his boat laughs, then says his WHOLE line on screen (521); the quay crowd laughs at "homework" ----
s = 'S07'; r = S(s)
BX7 = MX_ + 3.6
FMX = BX7 - 3.0   # v2 (owner Dec 5, 15 s: 'clipping through the sail'): he stands on the aft deck (deck z 1.02 by ray), clear of the sails (x >= 309.26)
fm4 = char_on('S07_fisherman', 'choirman', s, (FMX, 4.3, 1.02), r, 'smug')
cB = char_on('S07_sailor', 'sailor', s, (BX7 - 4.6, 1.6, 0), r, 'neutral'); cD = char_on('S07_singerM', 'singerM', s, (BX7 - 1.6, 1.7, 0), r, 'neutral')
cE = char_on('S07_teen', 'teen', s, (BX7 - 3.4, 2.3, 0), r, 'neutral')   # v3: was 0.5 m in front of the lens (a cut-off head at the frame bottom)
faces(fm4, [(370, 'smug'), (374, 'laugh'), (390, 'smug_grin')])
lipsync(fm4, WT, wf(49), wfe(57))
for ch_, sd_ in ((cB, 2), (cD, 4), (cE, 1)): faces(ch_, [(370, 'look_up'), (380 + sd_, 'smile'), (455 + sd_, 'laugh'), (476 + sd_, 'cry_laugh')])
COMBOS += [(fm4, 372, 'laugh_lean_back', -1, 'laugh'), (fm4, 418, 'tilt_talk', -1, 'smug'), (fm4, 444, 'point_out_tilt', -1, 'smug_grin'), (fm4, 470, 'dip_talk', -1, 'laugh'),
           (cB, 462, 'laugh_lean_back', 1, 'laugh'), (cD, 456, 'laugh_bob', -1, 'cry_laugh'), (cE, 466, 'clap', 1, 'laugh')]
path(s, [(370, (FMX - 0.5, 0.4, 1.4), (FMX, 4.3, 2.45), 28), (400, (FMX - 0.2, 0.8, 1.55), (FMX, 4.3, 2.5), 32), (430, (FMX + 0.9, 0.9, 1.6), (FMX, 4.3, 2.45), 34),
         (452, (FMX + 0.2, -0.6, 1.5), (FMX - 0.2, 2.4, 1.6), 28), (476, (FMX - 0.8, -0.2, 1.4), (FMX, 4.3, 2.45), 30), (501, (FMX - 0.6, 0.4, 1.45), (FMX, 4.3, 2.5), 32)])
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
# ---- S09 (540-646) print shop by day: "Then, in 1944" - v2 (rule 534): the camera opens on the 1944 calendar MOUNTED on the wall above the press and holds it
# in frame 540-626 (2.9 s) while the printer pulls the lever below it; the platen presses one sheet (no books under it, rule 536); then it pushes in on the press ----
s = 'S09'; r = S(s)
pr6 = char_on('S09_printer', 'organbuilder', s, (PRX + 1.35, 1.0, 0), r, 'determined'); ap6 = char_on('S09_apprentice', 'teen', s, (PRX - 1.4, 0.9, 0), r, 'happy')
faces(pr6, [(540, 'determined'), (580, 'proud'), (620, 'happy')]); faces(ap6, [(540, 'surprise'), (590, 'open_smile'), (630, 'happy')])
for f_ in (556, 593, 620):
    krot(LEVP, f_ - 6, (0, 0, 0)); krot(LEVP, f_, (0, math.radians(-38), 0)); krot(LEVP, f_ + 8, (0, 0, 0))
    kloc(PLATEN, f_ - 6, (PRX, 1.4, 1.25)); kloc(PLATEN, f_, (PRX, 1.4, 0.99))   # platen bottom 0.94 > Journal top 0.915: touches nothing; kloc(PLATEN, f_ + 8, (PRX, 1.4, 1.25))
COMBOS += [(pr6, 552, 'lean_reach', -1, 'determined'), (pr6, 589, 'lean_reach', -1, 'proud'), (ap6, 600, 'victory_up', 1, 'open_smile'), (ap6, 632, 'clap', 1, 'happy')]
_nr = random.Random(540)
for k_ in range(6):
    f0_ = 560 + k_ * 9 + _nr.randint(0, 3)
    fxcard(f'S09_sheet{k_}', 'sheet_q', (PRX + _nr.uniform(-0.5, 0.5), 1.3 + _nr.uniform(-0.3, 0.3), 1.1), f0_, 30, 0.3, C(s), grow=1.0, rise=1.4 + _nr.random(), dx=_nr.uniform(-1.0, 1.0))
path(s, [(540, (PRX + 0.5, -2.6, 1.95), (PRX + 0.6, 1.6, 1.85), 30), (580, (PRX + 0.35, -2.4, 1.9), (PRX + 0.6, 1.6, 1.8), 30), (622, (PRX + 0.2, -2.2, 1.85), (PRX + 0.55, 1.6, 1.7), 30),
         (646, (PRX - 0.4, -1.4, 1.6), (PRX + 0.2, 1.4, 1.1), 30), (652, (PRX - 0.45, -1.3, 1.58), (PRX + 0.2, 1.4, 1.08), 30)])
light(s, T_G)
# ---- S10 (646-690) HERO MACRO: the Journal of Books cover on the press bed, f/1.8, razor sharp; the printer's mitten lifts it and tosses it at the lens ----
s = 'S10'; r = S(s)
pr10 = char_on('S10_printer', 'organbuilder', s, (PRX + 0.75, 1.55, 0), r, 'proud'); faces(pr10, [(646, 'proud'), (672, 'grin')])
COMBOS += [(pr10, 676, 'toss', -1, 'grin')]
path(s, [(646, (PRX + 0.6, 0.5, 1.3), (PRX + 0.15, 1.15, 0.92), 50), (672, (PRX + 0.22, 0.78, 1.12), (PRX + 0.15, 1.15, 0.915), 55), (696, (PRX + 0.35, 0.5, 1.25), (PRX + 0.4, 1.2, 1.2), 50)])
L.CAM['S10'].data.dof.aperture_fstop = 1.8   # hero-prop macro (419): the Journal cover sharp, the shop falls away by true distance (487)
light(s, T_G)
# ---- S11 (690-771) snowy road: v2 (owner Dec 5, 23-24 s): the drone flies BESIDE the postman at his own walking speed, so he walks forward on screen
# (the old camera outran him and he read as walking backwards, rule 540); exactly TWO mailboxes (rule 539), each gets a Journal on the narration
# ("every home" 713, "free" 744); grandma and a boy at the second gate ----
s = 'S11'; r = S(s)
pm7 = char_on('S11_postman', 'postman', s, (DX - 11.5, -0.6, 0), r, 'happy', arms=('arm', 'arm_bag'))
faces(pm7, [(690, 'happy'), (712, 'grin'), (744, 'proud'), (760, 'whistle')])
walk_far(pm7, 692, 777, 'walk_brisk', 1, 'happy')
def _rootx(ch_, f_):
    for fc_ in ch_['root'].animation_data.action.fcurves:
        if fc_.data_path == 'location' and fc_.array_index == 0: return fc_.evaluate(f_)
    return ch_['root'].location.x
MBX = [_rootx(pm7, 712) + 0.9, _rootx(pm7, 743) + 0.9]
for k_, x_ in enumerate(MBX):
    cyl(f'S11_mbpost{k_}', (x_, 0.5, 0.5), 0.04, 1.0, flat('postwood', lin((110, 76, 48)), 0.8), v=8, coll=C(s))
    box(f'S11_mbox{k_}', (x_, 0.5, 1.1), (0.34, 0.24, 0.26), flat('mbred', lin((190, 44, 40)), 0.35), bv=0.03, coll=C(s))
    box(f'S11_mbslot{k_}', (x_, 0.375, 1.15), (0.22, 0.01, 0.03), flat('slot', lin((20, 16, 16)), 0.6), bv=0, coll=C(s))
    j_ = plane(f'S11_j{k_}', (0, 0, 0), 0.2, 0.28, card_mat('cat1944j', 'cat1944', emit=0.35), coll=C(s)); j_['noink'] = 1
    f0_ = (703, 735)[k_]; fs_ = f0_ + 10; xs_ = _rootx(pm7, f0_) + 0.25
    for t_, f_ in enumerate(range(f0_, fs_ + 1, 2)):
        u_ = (f_ - f0_) / 10.0; j_.location = (xs_ + u_ * (x_ - xs_), 0.5 - 0.6 * (1 - u_), 1.15 + 0.5 * math.sin(math.pi * u_)); j_.keyframe_insert('location', frame=f_)
    vis(j_, [(f0_, fs_)])
COMBOS += [(pm7, 701, 'toss', -1, 'grin'), (pm7, 733, 'toss', -1, 'proud')]
gm7 = char_on('S11_grandma', 'grandma', s, (MBX[1] + 0.9, 1.9, 0), r, 'smile'); kd7 = char_on('S11_boy', 'boyF', s, (MBX[1] + 1.8, 1.6, 0), r, 'surprise')
faces(gm7, [(690, 'smile'), (730, 'happy'), (750, 'open_smile')]); faces(kd7, [(690, 'surprise'), (720, 'open_smile'), (746, 'happy')])
COMBOS += [(gm7, 746, 'wave_hello', -1, 'happy'), (kd7, 750, 'victory_up', 1, 'happy')]
stamp_fx('S11_free', s, (MBX[1], 0.3, 1.7), 744, 'fx_pop', 0.6)
snowfall('S11', s, (DX - 8.0, -1.0), 690, 777, n=60, spread=(6.0, 3.0), h=4.0, seed=77)
_k = []
for f_ in (690, 706, 722, 738, 754, 771, 777):
    x_ = _rootx(pm7, f_); _k.append((f_, (x_ + 0.6, -3.4, 1.5), (x_ + 0.7, 0.5, 1.15), 28))
path(s, _k)
light(s, T_SUND)
# ---- S12 (771-898) v2 MERGED S12+S13 (owner Dec 5, 27-29 s, rules 533/535/538): the living room, evening. "Families sat down" - grandma, dad and mum
# SIT DOWN on the sofa on "sat" (776-784); "read every page" - grandma and mum read thick hardbacks and turn pages with their free hands; "and picked out
# books to give on Christmas Eve" - dad leans to the Journal lying flat on the coffee table and circles titles with his pen (two red circles).
# No single flipping sheet; nothing on the table floats or crosses (photo and candles moved apart, all at the table top z 0.37).
s = 'S12'; r = S(s)
gm8 = char_on('S12_grandma', 'grandma', s, (NX - 0.75, 1.66, 0), r, 'content', arms=('arm_readbook', 'arm'))
dd8 = char_on('S12_dad', 'guestM', s, (NX + 0.25, 1.66, 0), r, 'content', arms=('arm', 'arm_pen'))
mm8 = char_on('S12_mum', 'womanS', s, (NX + 1.15, 1.66, 0), r, 'smile', arms=('arm', 'arm_readbook'))
for ch_, fs_ in ((gm8, 781), (dd8, 784), (mm8, 779)): seat(ch_, 0.5, fs_)
faces(gm8, [(771, 'content'), (790, 'look_down'), (820, 'smile'), (850, 'look_down'), (880, 'happy')])
faces(dd8, [(771, 'look_down'), (800, 'skeptical'), (836, 'squint'), (858, 'grin'), (878, 'proud')])
faces(mm8, [(771, 'smile'), (792, 'look_down'), (826, 'open_smile'), (850, 'look_down'), (874, 'wink')])
# page turns: the free hand sweeps across the open book and back (loose arm keys, no bowed rest pose); the book hand bobs with each turn
for ch_, sx_, fl_ in ((gm8, 1, (800, 818, 846)), (mm8, -1, (806, 828, 852))):
    for f_ in fl_: arm(ch_, sx_, f_ - 4, -8); arm(ch_, sx_, f_, 58); arm(ch_, sx_, f_ + 4, 30); arm(ch_, sx_, f_ + 8, -6)
    for f_ in fl_: arm(ch_, -sx_, f_ - 2, 22); arm(ch_, -sx_, f_ + 3, 30); arm(ch_, -sx_, f_ + 8, 22)
arm(gm8, -1, 771, -8); arm(gm8, -1, 790, 22); arm(mm8, 1, 771, -8); arm(mm8, 1, 788, 22)
# dad: reaches the pen down to the Journal on the table (835), circles two titles (846, 868), taps (884)
for f_, d_ in ((771, -8), (830, -10), (838, 48), (846, 56), (852, 44), (862, 50), (868, 58), (874, 44), (884, 52), (892, 20)): arm(dd8, 1, f_, d_)
for f_, d_ in ((771, -8), (838, 18), (870, -12), (884, 24)): arm(dd8, -1, f_, d_)
for k_, (f_, x_, y_) in enumerate(((846, -0.36, 0.95), (868, -0.24, 0.80))): stamp_fx(f'S12_circ{k_}', s, (NX + x_, y_, 0.39), f_, 'fx_q', 0.10)
path(s, [(771, (NX + 0.1, -2.3, 1.25), (NX + 0.2, 1.6, 0.95), 30), (800, (NX - 0.6, -1.9, 1.3), (NX - 0.3, 1.6, 1.0), 30), (832, (NX - 0.1, -1.3, 1.25), (NX - 0.1, 1.2, 0.7), 30),
         (866, (NX - 0.35, -0.5, 1.15), (NX - 0.3, 1.0, 0.45), 32), (898, (NX + 0.4, -2.0, 1.35), (NX + 0.3, 1.5, 1.0), 30), (904, (NX + 0.45, -2.05, 1.36), (NX + 0.3, 1.5, 1.0), 30)])
light(s, T_N)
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
# ---- S17 (1067-1171) v2 MERGED S17+S18 (owner Dec 5, 35-36 s, rule 533): the lane by day. "Year after year, books stayed the number one gift" - a podium,
# a book tower grows on #1, toys on #2 and #3; then the camera slides right along the podium to the fisherman standing beside it with his two kids:
# "Even the fisherman's kids got one" - the kids hold up their books, the fisherman sneaks a read over their shoulders and hides it when caught.
s = 'S17'; r = S(s)
POD = []
for k_, (x_, h_, n_) in enumerate(((0.0, 0.9, 1), (-1.0, 0.6, 2), (1.0, 0.4, 3))):
    POD.append(box(f'S17_pod{k_}', (LX + 3.0 + x_, -1.6, h_ / 2), (0.9, 0.8, h_), flat('podium', lin((236, 228, 210)), 0.5), bv=0.02, coll=C(s)))
    card(f'S17_podnum{k_}', (LX + 3.0 + x_, -2.01, h_ / 2), 0.36, 0.36, f'podnum{n_}', emit=0.4)
TW = []
for k_ in range(14):
    b_ = box(f'S17_tower{k_}', (LX + 3.0, -1.6, 0.9 + 0.06 + k_ * 0.12), (0.5, 0.36, 0.11), flat('tower%d' % (k_ % 6), lin([(150, 40, 44), (40, 70, 120), (50, 110, 70), (200, 160, 60), (110, 60, 110), (180, 90, 50)][k_ % 6]), 0.55), bv=0.008, coll=C(s))
    pg_ = box(f'S17_towerpg{k_}', (0, 0, 0), (0.46, 0.34, 0.08), flat('pagecream', lin((240, 232, 210)), 0.8), bv=0.002, coll=C(s)); pg_.parent = b_; pg_.location = (0.03, 0, 0); pg_['noink'] = 1
    vis(b_, [(1074 + k_ * 3, 1177)]); vis(pg_, [(1074 + k_ * 3, 1177)])
ph('rubber_duck_toy', 'S17_duck', (LX + 2.0, -1.6, 0.6), 160, 0.22, 'z', coll=C(s)); ph('wooden_crate_01', 'S17_toybox', (LX + 4.0, -1.6, 0.4), 10, 0.4, 'x', coll=C(s))
crowd17 = [char_on(f'S17_c{k_}', k_n, s, (LX + (0.6, 1.25, 1.9)[k_], -2.45 - 0.3 * (k_ % 2), 0), r, 'look_up') for k_, k_n in enumerate(('girl', 'guestW', 'womanS'))]
for k_, ch_ in enumerate(crowd17): faces(ch_, [(1067, 'look_up'), (1090 + k_ * 3, 'stunned'), (1104, 'open_smile')])
COMBOS += [(crowd17[0], 1094, 'clap', 1, 'happy'), (crowd17[2], 1098, 'victory_up', -1, 'happy')]
FMX17 = LX + 5.7
fk1 = char_on('S17_boy', 'boyF', s, (FMX17 - 0.55, -2.2, 0), r, 'happy', arms=('arm_readbook', 'arm'), scale=0.8)
fk2 = char_on('S17_girl', 'girlF', s, (FMX17 + 0.35, -2.25, 0), r, 'smile', arms=('arm', 'arm_readbook'), scale=0.78)
fm11 = char_on('S17_fisherman', 'choirman', s, (FMX17 - 0.1, -1.75, 0), r, 'skeptical', arms=('arm', 'arm_readbook'), scale=1.04)
faces(fk1, [(1067, 'happy'), (1128, 'open_smile'), (1142, 'laugh'), (1160, 'open_smile')]); faces(fk2, [(1067, 'smile'), (1140, 'happy'), (1158, 'grin')])
faces(fm11, [(1067, 'skeptical'), (1128, 'side_eye'), (1140, 'smug_grin'), (1152, 'wink_grin'), (1160, 'nervous')])
for ch_, sx_ in ((fk1, -1), (fk2, 1)):   # "got one": each kid lifts the book up on "kids got one" (1142-1152)
    for f_, d_ in ((1067, -8), (1136, -10), (1142, 120), (1146, 108), (1162, 104), (1170, 60)): arm(ch_, sx_, f_, d_)
for f_, d_ in ((1067, -8), (1132, 30), (1138, 48), (1154, 44), (1158, -20), (1166, -8)): arm(fm11, 1, f_, d_)   # the fisherman's book comes up to his nose, then whips down behind him
COMBOS += [(fm11, 1156, 'look_back_shrug', -1, 'nervous')]
path(s, [(1067, (LX + 3.0, -5.3, 0.9), (LX + 3.0, -1.6, 1.1), 22), (1100, (LX + 2.7, -5.4, 1.4), (LX + 3.0, -1.6, 1.9), 22), (1116, (LX + 3.4, -5.4, 1.6), (LX + 3.4, -1.6, 2.1), 22),
         (1126, (LX + 5.4, -5.2, 1.3), (FMX17, -1.9, 1.15), 26), (1150, (LX + 5.5, -4.8, 1.25), (FMX17 - 0.05, -1.9, 1.15), 28), (1177, (LX + 5.55, -4.6, 1.25), (FMX17 - 0.05, -1.9, 1.15), 28)])
light(s, T_SUNL)
# ---- S19 (1171-1261) TURN (437 dip): the dim shop, the bookseller leans in; he points at the framed harbour photo; the camera dives into it ----
s = 'S19'; r = S(s)
bs12 = char_on('S19_bookseller', 'teacher', s, (AX - 1.9, 0.4, 0), r, 'squint')
faces(bs12, [(1171, 'smug'), (1185, 'squint'), (1205, 'wink'), (1225, 'skeptical'), (1236, 'smug_grin'), (1248, 'determined')])
COMBOS += [(bs12, 1178, 'dip_talk', 1, 'squint'), (bs12, 1206, 'think_chin', 1, 'wink'), (bs12, 1238, 'point_out_tilt', -1, 'smug_grin')]
path(s, [(1171, (AX - 1.3, -1.3, 1.2), (AX - 1.9, 0.4, 1.12), 34), (1200, (AX - 1.6, -0.85, 1.22), (AX - 1.9, 0.4, 1.12), 38), (1232, (AX - 0.9, -0.7, 1.3), (AX - 2.6, 0.5, 1.3), 34),   # v3 (rvk3d preview): the Rick body puts his head at 1.1-1.2 m, the v2 lens at 1.5 m framed the wall above him: lens at head height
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
# ---- S21 (1340-1448) v2 MERGED S21+S22 (owner Dec 5, 46-47 s, rules 537/538): the customs office at night. "but the rules for paper were looser than the
# rest" - the officer runs a finger down the rule book and stamps the paper form; "Paper could still get in" - the camera slides to three wrapped reams
# of PAPPIR on the desk and he stamps the top one OK. Every desk prop rests on the desk top (z 0.631 by bbox); no rolling barrels.
s = 'S21'; r = S(s)
of21 = char_on('S21_customs', 'gent', s, (OX + 0.1, 1.85, 0), r, 'skeptical', arms=('arm', 'arm'))
faces(of21, [(1340, 'skeptical'), (1360, 'look_down'), (1376, 'surprise'), (1394, 'smile'), (1406, 'happy'), (1424, 'grin'), (1438, 'wink')])
COMBOS += [(of21, 1350, 'think_chin', 1, 'skeptical'), (of21, 1390, 'swing_down', 1, 'smile'), (of21, 1424, 'swing_down', 1, 'grin')]
SZ = 0.676   # stamp centre resting on the desk (bottom 0.631)
for f_, p_ in ((1340, (OX + 0.35, 0.9, SZ)), (1384, (OX + 0.35, 0.9, SZ)), (1388, (OX + 0.2, 0.95, 0.80)), (1392, (OX - 0.15, 1.0, 0.84)), (1394, (OX - 0.15, 1.0, 0.772)),
               (1399, (OX - 0.15, 1.0, 0.84)), (1418, (OX + 0.45, 1.3, 1.10)), (1422, (OX + 0.55, 1.4, 1.11)), (1426, (OX + 0.55, 1.4, 1.036)), (1431, (OX + 0.55, 1.4, 1.11)),
               (1440, (OX + 0.35, 0.9, 0.80)), (1444, (OX + 0.35, 0.9, SZ))): kloc(STAMP, f_, p_)
stamp_fx('S21_ok', s, (OX - 0.15, 0.9, 0.85), 1394, 'fx_pop', 0.22); stamp_fx('S21_ok2', s, (OX + 0.55, 1.25, 1.12), 1426, 'fx_pop', 0.26)
path(s, [(1340, (OX - 0.9, -0.6, 1.5), (OX - 0.1, 1.1, 0.75), 30), (1372, (OX - 0.55, -0.4, 1.35), (OX - 0.1, 1.2, 0.85), 32), (1398, (OX - 0.2, -0.5, 1.3), (OX + 0.1, 1.3, 0.85), 30),
         (1412, (OX + 0.75, -0.3, 1.3), (OX + 0.5, 1.4, 0.9), 30), (1448, (OX + 0.85, -0.1, 1.25), (OX + 0.5, 1.4, 0.95), 32), (1454, (OX + 0.86, -0.08, 1.25), (OX + 0.5, 1.4, 0.95), 32)])
light(s, T_O)
# ---- S23 (1448-1507) v2 (owner Dec 5, 49 s: "a lot going on, doesn't make sense"): print shop at night, one clear action. "so books took over Christmas" -
# the printer pulls the lever three times; with each pull the apprentice lifts a finished book off the press and three neat stacks on the work table grow
# until they tower over him. No paper roll, no books flying across the walls, no pile on the floor; nothing passes through the press or the table.
s = 'S23'; r = S(s)
pr14 = char_on('S23_printer', 'organbuilder', s, (PRX + 1.3, 1.0, 0), r, 'grin'); ap14 = char_on('S23_apprentice', 'teen', s, (GX + 2.8, 1.8, 0), r, 'laugh', arms=('arm_readbook', 'arm'))
faces(pr14, [(1448, 'grin'), (1470, 'laugh'), (1490, 'proud')]); faces(ap14, [(1448, 'surprise'), (1466, 'laugh'), (1488, 'cry_laugh'), (1500, 'stunned')])
COMBOS += [(pr14, 1452, 'lean_reach', -1, 'grin'), (pr14, 1466, 'lean_reach', -1, 'laugh'), (pr14, 1488, 'laugh_bob', 1, 'proud')]
for f_ in (1454, 1468, 1482): krot(LEVP, f_ - 5, (0, 0, 0)); krot(LEVP, f_, (0, math.radians(-38), 0)); krot(LEVP, f_ + 6, (0, 0, 0)); kloc(PLATEN, f_ - 5, (PRX, 1.4, 1.25)); kloc(PLATEN, f_, (PRX, 1.4, 0.99)); kloc(PLATEN, f_ + 6, (PRX, 1.4, 1.25))
for f_, d_ in ((1448, -8), (1458, 70), (1462, 40), (1472, 70), (1476, 40), (1486, 74), (1490, 40), (1500, 150), (1507, 140)): arm(ap14, 1, f_, d_)   # the free hand stacks, then throws up in delight
TOPG = 1.06   # work-table top (ray)
_nb = 0
for k_ in range(3):
    st_ = bookstack(f'S23_stack{k_}', (GX + 2.45 + k_ * 0.32, 0.55 + (k_ % 2) * 0.12, TOPG), 16, seed=40 + k_, coll=C(s))
    for i_, b_ in enumerate(st_):
        f_ = 1450 + i_ * 3 + k_   # each stack grows a book every 3 f, all three end above the apprentice's head
        vis(b_, [(f_, 1513)]); _nb += 1
        for c_ in b_.children: vis(c_, [(f_, 1513)])
path(s, [(1448, (PRX + 1.0, -2.3, 1.7), (PRX + 1.2, 1.0, 1.35), 24), (1480, (PRX + 1.3, -2.45, 1.8), (PRX + 1.5, 1.0, 1.5), 24), (1513, (PRX + 1.6, -2.6, 2.0), (PRX + 1.7, 1.0, 1.7), 24)])   # v3 (rvk3c preview: the whole scene was the outside of the front wall, room G spans y -3..3): lens inside the room, wider lens keeps the framing
light(s, DS.lamp_target(G_LAMP, 'SHT_GL'))
# ---- S24 (1507-1555) TODAY, a modern hallway: "the day that list lands" - the Journal drops through the slot onto the mat; a kid sprints to it ----
s = 'S24'; r = S(s)
kd24 = char_on('S24_kid', 'girl', s, (HX - 0.55, 0.75, 0), r, 'surprise'); faces(kd24, [(1507, 'look_up'), (1538, 'surprise'), (1546, 'open_smile')])
COMBOS += [(kd24, 1540, 'startle_dash', 1, 'surprise')]
for f_, p_ in ((1507, (HX, 2.36, 1.0)), (1536, (HX, 2.36, 1.0)), (1541, (HX, 2.0, 0.3)), (1544, (HX, 1.85, 0.02))): kloc(HJ, f_, p_)
vis(HJ, [(1536, 1561)]); stamp_fx('S24_thud', s, (HX, 1.8, 0.1), 1544, 'fx_dust', 0.4)
path(s, [(1507, (HX - 0.45, -1.3, 0.6), (HX - 0.35, 2.4, 0.9), 28), (1561, (HX + 0.35, -0.5, 0.5), (HX - 0.35, 1.85, 0.1), 30)])   # v2: patch r3 framing folded in
light(s, T_H)
# ---- S25 (1555-1600) the modern street at night: "is the day the holidays start" - the string lights switch on along the street, the crowd looks up ----
s = 'S25'; r = S(s)
crowd25 = _walkers('S25', MX, [('womanS', -6.0, -2.4, 1, 'walk_stroll'), ('guestM', 6.5, -1.6, -1, 'walk'), ('singerW', -9.0, -0.9, 1, 'walk'), ('fishwife', 8.5, -2.8, -1, 'walk_stroll'), ('sailor', -3.5, -3.4, 1, 'walk_brisk')], 1556, 1606, seed=15, arms=('arm', 'arm_songbook'))
tn15 = char_on('S25_teen', 'teen', s, (MX - 0.2, -1.6, 0), r, 'happy', arms=('arm_songbook', 'arm_songbook')); faces(tn15, [(1555, 'happy'), (1574, 'look_up'), (1584, 'stunned'), (1594, 'grin')])
COMBOS += [(tn15, 1580, 'double_take', 1, 'stunned')]
path(s, [(1555, (MX + 0.4, -5.6, 1.2), (MX + 0.4, 0.0, 3.4), 24), (1606, (MX + 2.6, -5.2, 1.7), (MX + 1.0, -1.0, 2.0), 26)])
light(s, T_M)
# ---- S26 (1600-1666) v2 (owner Dec 5, 54 s: lantern floating, scene sparse, flood looked off): the harbour promenade by the glowing concert hall at night,
# busier (8 people), real pole street lamps (street_lamp_01), a soft fill. "and they call it the Christmas book flood" - a slower, readable wave of real books
# (covers + page edges) tumbles down the promenade from the right; the kids ride it, the grown-ups jump back.
s = 'S26'; r = S(s)
gi15 = char_on('S26_girl', 'girlF', s, (PX + 1.2, -0.9, 0), r, 'surprise', arms=('arm_readbook', 'arm'), scale=0.8); kd15 = char_on('S26_kid', 'kidS', s, (PX + 2.0, -0.6, 0), r, 'open_smile')
pm15 = char_on('S26_postman', 'postman', s, (PX - 1.6, -0.5, 0), r, 'grin', arms=('arm', 'arm_bag')); gw15 = char_on('S26_guestW', 'guestW', s, (PX - 2.8, -1.4, 0), r, 'smile')
gm15 = char_on('S26_grandma', 'grandma', s, (PX - 0.4, -0.2, 0), r, 'happy'); fw15 = char_on('S26_fishwife', 'fishwife', s, (PX + 3.2, -1.6, 0), r, 'surprise')
faces(gi15, [(1600, 'happy'), (1640, 'shock'), (1652, 'laugh')]); faces(kd15, [(1600, 'open_smile'), (1640, 'shock'), (1650, 'manic_grin')]); faces(pm15, [(1600, 'grin'), (1642, 'stunned')])
faces(gw15, [(1600, 'smile'), (1641, 'shock'), (1655, 'laugh')]); faces(gm15, [(1600, 'happy'), (1638, 'surprise'), (1652, 'laugh')]); faces(fw15, [(1600, 'surprise'), (1636, 'shock'), (1650, 'cry_laugh')])
COMBOS += [(gi15, 1640, 'startle_recoil', -1, 'shock'), (kd15, 1648, 'victory_up', 1, 'manic_grin'), (pm15, 1644, 'double_take', -1, 'stunned'), (gw15, 1612, 'tilt_talk', 1, 'smile'),
           (gm15, 1640, 'startle_recoil', 1, 'surprise'), (fw15, 1634, 'startle_recoil', -1, 'shock')]
_walkers('S26', PX, [('singerM', -6.0, 0.6, 1, 'walk_stroll'), ('teen', 6.0, 0.9, -1, 'walk')], 1601, 1672, seed=26)
_nr = random.Random(1636)
for k_ in range(70):
    b_ = bookstack(f'S26_flood{k_}', (0, 0, 0), 1, seed=k_, coll=C(s))[0]; b_.scale = (1.6, 1.6, 1.6)
    y_ = -3.4 + _nr.random() * 3.2; z0_ = 0.05 + _nr.random() * 0.9; d_ = _nr.randint(0, 12); sp_ = 0.10 + _nr.random() * 0.03   # v4b: the flood arrived after the words (1640+, then the J26 book covered it): starts at 1602 from PX+5
    for f_ in range(1602 + d_, 1673, 2):
        t_ = f_ - (1602 + d_); b_.location = (PX + 5.0 - sp_ * t_, y_, z0_ + 0.25 * abs(math.sin(0.22 * t_ + k_))); b_.keyframe_insert('location', frame=f_)
        b_.rotation_euler = (0.06 * t_ + k_, 0.04 * t_, 0.05 * k_); b_.keyframe_insert('rotation_euler', frame=f_)
    vis(b_, [(1602 + d_, 1672)])
    for c_ in b_.children: vis(c_, [(1602 + d_, 1672)])
_pf = plight('P_fill26', (PX + 1.5, -3.5, 6.0), 0.0, (0.75, 0.82, 1.0), 12.0, 'AREA', shadow=True)
for f_, e_ in ((0, 0.0), (1599, 0.0), (1600, 1400.0), (1673, 1400.0), (1674, 0.0)): _pf.data.energy = e_; _pf.data.keyframe_insert('energy', frame=f_)
for fc in _pf.data.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
path(s, [(1600, (PX - 1.2, -7.2, 2.0), (PX + 0.4, 0.0, 1.4), 26), (1630, (PX + 0.6, -6.6, 1.6), (PX + 2.2, -0.8, 0.9), 24), (1652, (PX + 0.2, -5.8, 1.45), (PX + 0.6, -1.0, 0.95), 24),
         (1672, (PX - 0.6, -5.4, 1.5), (PX - 0.6, -1.0, 1.1), 26)])
light(s, T_P)
# ---- S27 (1666-1786) v2 PAYOFF 4 s (owner Dec 5, rule 546): the bookshop window on the modern street; the old fisherman inside reads and grins on
# "Not bad for homework" (callback), then the camera glides in until the poster on its easel fills ~70 % of the frame height and HOLDS from 1712 to the end
# (2.5 s+ dominant, whole poster incl. border visible, nothing crossing it).
s = 'S27'; r = S(s)
fm16 = char_on('S27_fisherman', 'choirman', s, (MX + 0.55, 1.9, 0), r, 'look_down', arms=('arm_readbook', 'arm'), scale=0.92)
faces(fm16, [(1666, 'look_down'), (1676, 'smile'), (1684, 'wink_grin'), (1700, 'proud'), (1730, 'smile')])
for f_, d_ in ((1666, -8), (1680, 30), (1686, 52), (1700, 40), (1720, 20)): arm(fm16, 1, f_, d_)   # a thumbs-up-ish wave toward the poster, loose
path(s, [(1666, (MX - 0.5, -4.2, 1.7), (MX - 0.2, 1.0, 1.4), 28), (1686, (MX - 0.45, -2.6, 1.4), (MX - 0.35, 1.6, 1.2), 30), (1712, (MX - 0.4, 0.15, 1.15), (MX - 0.4, 1.6, 1.13), 34),
         (1786, (MX - 0.4, 0.22, 1.14), (MX - 0.4, 1.6, 1.13), 34)])
light(s, T_M)
print('SHOTS3_OK', len(ALL), 'characters')
