# ===== sth8 shots: 20 shots, every join on a narration word (owner Dec 4 items 5/8), every scene a new place or a new light =====
WFR = {}
for i_, w_ in enumerate(WORDS): WFR.setdefault(w_[0].strip('.,?!').lower(), []).append(int(round((w_[1] + 0.1) * 30)))
def _walkers(shot, base_x, specs, f0, f1, y0=0.02):
    for i_, (k_, dx_, y_, side_, st_) in enumerate(specs):
        w_ = char_on(f'{shot}_w{i_}', k_, shot, (base_x + dx_, y_, y0), S(shot), 'neutral'); drift_faces(w_, f0, f1, ['neutral', 'smile', 'happy', 'surprise', 'deadpan', 'side_eye'], 90 + i_ + len(shot), step=(10, 22))
        walk_far(w_, f0 + 3 * i_, f1, st_, side_, 'neutral')
# ---- S01 (0-50) HOOK, lab at night: macro on the fuse burning down into the stick beside the DYNAMITE crate; BOOM on "died" (f43) ----
s = 'S01'; r = S(s)
DYN1 = cyl('S01_dyn', (OX + 0.25, 1.62, 0.975), 0.035, 0.26, flat('dynred', lin((196, 44, 40)), 0.6), v=16, rot=(0, math.radians(90), math.radians(-15)), coll=C(s))
card('S01_dynlabel', (OX + 0.25, 1.584, 0.98), 0.16, 0.05, 'dyn_label', rotz=math.radians(-15), emit=0.4)
FUSE1 = cyl('S01_fuse', (OX + 0.39, 1.58, 1.0), 0.006, 0.12, flat('fuse', lin((240, 236, 226)), 0.8), v=8, rot=(math.radians(60), 0, math.radians(-15)), coll=C(s))
for f_, sz in ((0, 1.0), (43, 0.15)): kscale(FUSE1, f_, (1, 1, sz))
for k_, f_ in enumerate(range(2, 44, 10)):
    fxcard(f'S01_spark{k_}', 'fx_fuse', (OX + 0.44 - 0.0024 * (f_ - 2), 1.545, 1.035 - 0.0012 * (f_ - 2)), f_, 10, 0.08, C(s), grow=1.25)
ph('ArmChair_01', 'O_armchair', (OX - 1.7, 1.3, 0), 25, 1.0, 'z', tag='sofa_')
path(s, [(0, (OX + 0.52, 1.05, 1.08), (OX + 0.38, 1.6, 1.0), 40), (22, (OX + 0.2, 0.7, 1.2), (OX + 0.3, 1.6, 1.0), 34), (36, (OX - 0.6, -1.4, 1.55), (OX - 0.9, 1.4, 1.0), 28), (50, (OX + 0.15, 0.85, 1.12), (OX + 0.27, 1.6, 0.98), 36)])
light(s, T_O)
# ---- S02 (44-138) parlour, day: out of the smoke the lawyer holds up the will ("will" f72); the family on the sofa, smug -> stunned ("to total") ----
s = 'S02'; r = S(s)
law2 = char_on('S02_lawyer', 'lawyer', s, (PX + 0.1, 2.05, 0), r, 'neutral', arms=('arm', 'arm_will'))
au2 = char_on('S02_aunt', 'aunt', s, (PX - 1.95, 1.4, 0), r, 'smug'); ne2 = char_on('S02_nephew', 'nephew', s, (PX - 3.0, 2.0, 0), r, 'smug_grin')
un2 = char_on('S02_uncle', 'uncle', s, (PX - 2.5, 2.4, 0), r, 'smug'); ni2 = char_on('S02_niece', 'niece', s, (PX - 1.3, 2.3, 0), r, 'smile')
faces(law2, [(44, 'deadpan'), (72, 'stern'), (100, 'skeptical'), (126, 'sigh')]); faces(au2, [(44, 'smug'), (98, 'smug_grin'), (128, 'shock')]); faces(ne2, [(44, 'smug_grin'), (130, 'stunned')])
faces(un2, [(44, 'smug'), (110, 'grin'), (130, 'shock')]); faces(ni2, [(44, 'smile'), (100, 'open_smile'), (132, 'surprise')])
COMBOS += [(law2, 66, 'tilt_talk', 1, 'stern'), (ne2, 126, 'double_take', 1, 'stunned'), (au2, 128, 'startle_recoil', -1, 'shock'), (un2, 98, 'laugh_bob', 1, 'grin')]
path(s, [(44, (PX + 1.0, -0.6, 1.7), (PX + 0.6, 1.9, 1.55), 34), (80, (PX + 0.9, -1.4, 1.75), (PX + 0.5, 1.9, 1.5)), (100, (PX - 0.6, -2.3, 1.8), (PX - 1.9, 1.7, 1.35), 32),
         (126, (PX - 1.2, -1.6, 1.7), (PX - 2.1, 1.6, 1.35)), (138, (PX - 1.0, -1.2, 1.65), (PX - 1.9, 1.6, 1.35))])
light(s, T_P)
# ---- S03 (132-178) harbour quay, sunny: banknotes rain on total strangers ("strangers" f143); a ship behind ----
s = 'S03'; r = S(s)
SA = char_on('S03_sailor', 'exA', s, (NX - 1.9, 0.9, 0), r, 'deadpan'); SB = char_on('S03_womanS', 'womanS', s, (NX - 0.8, 1.35, 0), r, 'neutral')
SK = char_on('S03_kid', 'kidS', s, (NX + 0.3, 0.6, 0), r, 'neutral'); SC = char_on('S03_porter', 'exC', s, (NX + 1.4, 1.5, 0), r, 'deadpan'); SE = char_on('S03_fisher', 'exE', s, (NX + 2.5, 0.8, 0), r, 'neutral')
for ch_, sd_ in ((SA, 11), (SB, 12), (SK, 13), (SC, 14), (SE, 15)):
    faces(ch_, [(132, 'neutral'), (138, 'look_up'), (143, 'surprise'), (150, 'open_smile'), (160, 'happy'), (170, 'grin')])
COMBOS += [(SK, 146, 'victory_up', 1, 'happy'), (SA, 150, 'lean_reach', 1, 'grin'), (SC, 144, 'double_take', -1, 'surprise'), (SE, 152, 'wave_hello', 1, 'happy'), (SB, 148, 'clap', -1, 'open_smile')]
_nr = random.Random(143)
for k_ in range(16):
    f0_ = 133 + k_ * 2 + _nr.randint(0, 3); x_ = NX - 2.8 + _nr.random() * 6.0
    fxcard(f'S03_note{k_}', 'fx_note' if k_ % 2 else 'fx_note_L', (x_, 0.4 + _nr.random() * 1.4, 3.2), f0_, 44, 0.26, C(s), grow=1.0, rise=-2.6 - _nr.random(), dx=_nr.uniform(-0.6, 0.6))
path(s, [(132, (NX - 1.5, -4.2, 4.6), (NX + 1.0, 6.0, 3.0), 26), (146, (NX - 0.6, -3.4, 1.4), (NX + 0.2, 1.0, 1.7), 30), (166, (NX + 0.4, -2.6, 1.15), (NX + 0.4, 1.0, 1.6)), (178, (NX + 0.4, -1.5, 1.25), (NX + 0.4, 1.0, 1.6), 32)])
light(s, T_SUNN)
# ---- S04 (172-318) lab, day: out of the banknote's portrait into the portrait on the wall, then the real old man ("Alfred Nobel" f190-196):
#      no wife (f223: the empty frame), no kids (f246: shrug), he hands the red folder to his young helper ("helper" f286, "in charge" f304) ----
s = 'S04'; r = S(s)
frame_pic('O_portrait', (OX - 1.2, 2.88, 1.9), 0.6, 0.6, 'inventor_h_content', frame_col=(150, 110, 60))
inv4 = char_on('S04_inventor', 'inventor', s, (OX - 0.05, 1.0, 0), r, 'content')
hel4 = char_on('S04_helper', 'helper', s, (OX + 1.05, 0.55, 0), r, 'surprise')
faces(inv4, [(172, 'content'), (205, 'smile'), (223, 'sigh'), (238, 'look_down'), (250, 'deadpan'), (262, 'smile'), (290, 'proud')])
faces(hel4, [(172, 'neutral'), (268, 'surprise'), (286, 'stunned'), (298, 'open_smile'), (306, 'determined')])
COMBOS += [(inv4, 218, 'glance_shift', 1, 'sigh'), (inv4, 244, 'tilt_talk', 1, 'deadpan'), (inv4, 268, 'lean_reach', 1, 'smile'), (hel4, 296, 'eureka_point_up', -1, 'determined')]
look(hel4, 172, 'neutral', -1)
kloc(FOLDER, 172, (OX + 0.4, 1.55, 0.95)); kloc(FOLDER, 270, (OX + 0.4, 1.55, 0.95)); kloc(FOLDER, 286, (OX + 0.85, 0.85, 1.05)); kloc(FOLDER, 318, (OX + 0.85, 0.85, 1.05))
path(s, [(172, (OX - 1.2, 2.45, 1.9), (OX - 1.2, 3.0, 1.9), 40), (186, (OX - 1.0, 1.6, 1.85), (OX - 1.1, 3.0, 1.8), 36), (198, (OX + 0.2, -1.6, 1.7), (OX + 0.0, 1.0, 1.55), 34),
         (226, (OX + 1.3, -1.3, 1.6), (OX + 1.6, 2.9, 1.7), 32), (252, (OX - 0.3, -1.8, 1.6), (OX - 0.05, 1.0, 1.5)), (290, (OX + 1.0, -1.9, 1.55), (OX + 0.8, 0.7, 1.35), 32),
         (310, (OX + 0.9, 0.3, 1.1), (OX + 0.85, 0.85, 1.05), 36), (318, (OX + 0.87, 0.6, 1.07), (OX + 0.85, 0.85, 1.05), 40)])
light(s, T_O)
# ---- S05 (312-462) Sanremo villa terrace (new set): the family reads it and laughs ("laughed" f352); the aunt: "Prizes for strangers? That's an old man's dream!" ----
s = 'S05'; r = S(s)
bpy.data.objects['V_set'].location = (VX - 3.4, 2.8, 0)
au5 = char_on('S05_aunt', 'aunt', s, (VX - 0.55, 0.45, 0), r, 'smug'); un5 = char_on('S05_uncle', 'uncle', s, (VX + 1.15, 0.55, 0), r, 'laugh')
ne5 = char_on('S05_nephew', 'nephew', s, (VX - 1.3, 2.05, 0), r, 'laugh'); ni5 = char_on('S05_niece', 'niece', s, (VX + 0.6, 2.1, 0), r, 'cry_laugh')
faces(au5, [(312, 'skeptical'), (340, 'smug'), (352, 'laugh'), (370, 'smug_grin')]); faces(un5, [(312, 'deadpan'), (348, 'laugh'), (380, 'cry_laugh'), (410, 'laugh')])
faces(ne5, [(312, 'side_eye'), (352, 'laugh'), (396, 'cry_laugh')]); faces(ni5, [(312, 'surprise'), (352, 'cry_laugh'), (400, 'laugh')])
lipsync(au5, WT, wf(41), int(round((WORDS[48][2] + 0.1) * 30)))
COMBOS += [(un5, 350, 'laugh_lean_back', 1, 'laugh'), (ne5, 354, 'laugh_bob', -1, 'laugh'), (ni5, 358, 'laugh_bob', 1, 'cry_laugh'), (au5, 418, 'akimbo_scold', -1, 'smug'), (un5, 430, 'laugh_bob', -1, 'cry_laugh')]
path(s, [(312, (VX + 0.2, 1.3, 1.6), (VX + 0.2, 1.3, 2.4), 24), (330, (VX + 0.8, -2.6, 1.7), (VX + 0.1, 1.6, 1.5), 26), (352, (VX + 0.3, -3.0, 1.5), (VX + 0.1, 1.5, 1.35), 28),
         (380, (VX - 0.2, -1.3, 1.6), (VX - 0.55, 0.45, 1.5), 34), (412, (VX - 0.3, -1.4, 1.65), (VX - 0.55, 0.45, 1.5)), (436, (VX + 1.6, -1.6, 1.6), (VX + 0.9, 1.4, 1.45), 30),
         (454, (VX + 1.9, -1.5, 1.6), (VX + 3.0, 1.6, 1.45)), (462, (VX + 2.2, -1.4, 1.6), (VX + 6.5, 0.4, 1.45))])
light(s, T_SUNV)
# ---- S06 (456-562) city street, sunny: whip in; the helper squares up: "one job" (finger up on "one" f487), "make that dream come true" (f515-545) ----
s = 'S06'; r = S(s)
hel6 = char_on('S06_helper', 'helper', s, (QX - 0.25, 1.2, 0.02), r, 'determined', arms=('arm', 'arm_will'))
faces(hel6, [(456, 'deadpan'), (472, 'determined'), (500, 'smug'), (515, 'determined'), (536, 'proud'), (548, 'grin')])
COMBOS += [(hel6, 482, 'eureka_point_up', -1, 'determined'), (hel6, 522, 'tilt_talk', 1, 'smug'), (hel6, 538, 'victory_up', -1, 'proud')]
turn(hel6, 462, 'determined', 0, 1)
_walkers('S06', QX, [('exA', -4.0, 3.6, 1, 'walk'), ('exC', 3.5, 4.2, -1, 'walk_stroll'), ('exD', -2.5, 4.8, 1, 'walk'), ('exF', 5.0, 3.2, -1, 'walk')], 458, 562)
path(s, [(456, (QX - 5.0, -3.0, 1.3), (QX - 9.0, 1.2, 1.5), 30), (464, (QX - 1.8, -3.2, 1.25), (QX - 0.2, 1.2, 1.5)), (500, (QX - 0.9, -2.4, 0.8), (QX + 0.1, 1.2, 1.5)),
         (530, (QX + 0.4, -2.0, 0.9), (QX, 1.2, 1.45)), (562, (QX + 0.9, -1.4, 1.3), (QX + 1.6, 1.6, 1.4))])
light(s, T_SUNQ)
# ---- S07 (556-650) court steps (new set), cool morning: the family "fought hard" (f571): a real two-hand tug-of-war over the will (aunt vs helper),
#      the uncle cheers, the judge watches from the steps; on "thrown out" (f625-634) the aunt yanks, the will flies off over the camera ----
s = 'S07'; r = S(s)
au7 = char_on('S07_aunt', 'aunt', s, (KX - 0.40, 0.1, 0), r, 'angry'); he7 = char_on('S07_helper', 'helper', s, (KX + 0.40, 0.1, 0), r, 'determined')
un7 = char_on('S07_uncle', 'uncle', s, (KX - 1.55, 0.7, 0), r, 'angry'); jd7 = char_on('S07_judge', 'stateman', s, (KX + 1.9, 2.2, 0.72), r, 'stern'); lw7 = char_on('S07_lawyer', 'lawyer', s, (KX + 1.6, 0.6, 0), r, 'worried')
faces(au7, [(556, 'angry'), (570, 'angry_squint'), (590, 'shout'), (608, 'angry_squint'), (621, 'manic_grin'), (628, 'shock')])
faces(he7, [(556, 'determined'), (580, 'wince'), (600, 'squint'), (615, 'wince'), (626, 'shock')])
faces(un7, [(556, 'angry'), (585, 'shout'), (626, 'surprise')]); faces(jd7, [(556, 'stern'), (600, 'skeptical'), (628, 'shock')]); faces(lw7, [(556, 'worried'), (626, 'panic')])
for f_, da, dh in ((556, 70, 70), (562, 82, 80), (590, 84, 78), (620, 86, 82), (624, 120, 60), (632, 150, 30)):   # arms reach straight at the paper (no combos on the tuggers: their mittens are measured below)
    arm(au7, 1, f_, -da); arm(he7, -1, f_, -dh)   # outward = negative (lib default pose is -8*sx)
COMBOS += [(un7, 580, 'akimbo_scold', 1, 'shout'), (jd7, 604, 'cross_arms_huff', -1, 'skeptical'), (lw7, 626, 'startle_recoil', 1, 'panic')]
for f_, dx in ((556, 0.0), (562, -0.12), (566, -0.12), (574, 0.10), (578, 0.10), (586, -0.14), (590, -0.14), (598, 0.12), (602, 0.12), (610, -0.16), (614, -0.16), (620, 0.0)):   # tug (Antigravity T005 rule 507, inferred): 24-f cycles, +-0.12-0.16 m with 4-f taut holds, then the yank
    kloc(au7['root'], f_, (KX - 0.40 + dx, 0.1, 0)); kloc(he7['root'], f_, (KX + 0.40 + dx, 0.1, 0))
kloc(au7['root'], 628, (KX - 0.62, 0.0, 0)); kloc(he7['root'], 628, (KX + 0.58, 0.05, 0))
WT7 = plane('S07_will', (KX, 0.12, 1.0), 0.30, 0.41, card_mat('will0k', 'will0', emit=0.3), coll=C(s), face='-Y'); WT7['noink'] = 1; vis(WT7, [(556, 650)])
TUG7 = dict(will=WT7, a=au7, b=he7, f0=556, f1=622, shot=s)   # keyed onto the measured mitten tips after the camera paths exist (devices8)
path(s, [(556, (KX - 1.2, -2.6, 1.3), (KX - 0.2, 0.4, 1.25), 30), (580, (KX + 0.1, -2.2, 1.0), (KX, 0.3, 1.3), 32), (600, (KX + 0.0, -1.5, 1.1), (KX, 0.2, 1.05), 36),
         (618, (KX - 0.3, -2.9, 2.2), (KX + 0.3, 1.6, 1.6), 26), (636, (KX - 0.6, -3.3, 1.3), (KX + 0.2, 2.0, 2.6), 24), (650, (KX - 0.5, -3.0, 1.2), (KX + 0.0, 1.0, 3.2), 24)])
light(s, T_SUNK)
# ---- S08 (644-728) city street, sunny: he got the stocks and bonds out of their reach, "fast" (f720): sprint with the bond case, the nephew jogs after, too late ----
s = 'S08'; r = S(s)
hel8 = char_on('S08_helper', 'helper', s, (QX - 10.5, 2.0, 0.02), r, 'determined', arms=('arm', 'arm_bondcase'))
ne8 = char_on('S08_nephew', 'nephew', s, (QX - 14.0, 1.6, 0.02), r, 'angry')
walk_far(hel8, 650, 718, 'sprint', 1, 'determined'); walk_far(ne8, 664, 728, 'jog', 1, 'angry')
faces(ne8, [(700, 'panic'), (716, 'shout')]); faces(hel8, [(718, 'smug')])
bk8 = char_on('S08_banker', 'banker', s, (QX + 1.3, 5.7, 0.02), r, 'surprise'); faces(bk8, [(644, 'neutral'), (706, 'surprise'), (716, 'startle')])
_walkers('S08', QX, [('exB', -7.0, 4.4, -1, 'walk'), ('exE', -3.5, 4.9, -1, 'walk'), ('exF', -9.0, 3.4, 1, 'walk'), ('exD', 2.0, 4.2, -1, 'walk_stroll')], 646, 728)
path(s, [(644, (QX - 11.8, -1.6, 0.6), (QX - 10.2, 2.0, 1.4), 28), (680, (QX - 7.5, -1.8, 0.7), (QX - 6.0, 2.0, 1.5)), (708, (QX - 3.0, -2.2, 1.0), (QX - 1.5, 2.2, 2.0)),
         (720, (QX - 0.4, 3.0, 1.4), (QX, 6.4, 1.3), 30), (728, (QX, 5.6, 1.25), (QX, 6.5, 1.2), 30)])
light(s, T_SUNQ)
# ---- S09 (722-780) bank vault (new set): the bonds go in, the round door swings shut on "lock" (f758), bolts spin on "up" (f769); the nephew arrives to a shut door ----
s = 'S09'; r = S(s)
hel9 = char_on('S09_helper', 'helper', s, (BX + 0.3, 0.6, 0), r, 'determined', arms=('arm', 'arm_bondcase'))
ne9 = char_on('S09_nephew', 'nephew', s, (BX - 2.6, 0.2, 0), r, 'angry')
faces(hel9, [(722, 'determined'), (746, 'smug'), (760, 'wink'), (770, 'grin')]); faces(ne9, [(722, 'angry'), (760, 'panic'), (768, 'shock'), (774, 'sad')])
walk_far(ne9, 740, 762, 'jog', 1, 'angry'); COMBOS += [(hel9, 762, 'wave_hello', -1, 'wink'), (ne9, 766, 'startle_recoil', -1, 'shock')]
VDHINGE.location = (BX + 1.4 - 1.35, 3.0, 1.5); bpy.data.objects['B_doorring'].location = (BX + 1.4, 3.22, 1.5); bpy.data.objects['B_doorring'].scale = (1, 1, 1)
VOID = plane('B_void', (BX + 1.4, 3.2, 1.5), 2.5, 2.5, flat('voidblack', lin((8, 8, 10)), 1.0), face='-Y'); VOID['noink'] = 1
for f_, a_ in ((722, -100), (748, -100), (758, 0)): krot(VDHINGE, f_, (0, 0, math.radians(a_)))
hubp = bpy.data.objects['B_hub']
for f_, a_ in ((758, 0), (769, 540)): krot(hubp, f_, (0, 0, math.radians(a_)))
path(s, [(722, (BX - 0.5, -2.8, 1.5), (BX + 0.6, 2.0, 1.4), 26), (746, (BX - 0.2, -2.6, 1.4), (BX + 0.9, 2.0, 1.4)), (758, (BX + 0.6, -1.0, 1.55), (BX + 1.3, 3.0, 1.5), 30),
         (769, (BX + 1.2, 1.2, 1.55), (BX + 1.4, 3.0, 1.5), 34), (780, (BX + 1.38, 2.25, 1.5), (BX + 1.4, 3.0, 1.5), 34)])
light(s, T_B)
# ---- S10 (774-906) talks room, warm lamp switched on out of the dark: "years" (f799) the calendar flips 1897-1900; "lawyers" f844, "family" f864, "state" f890 ----
s = 'S10'; r = S(s)
law10 = char_on('S10_lawyer', 'lawyer', s, (TX - 0.55, 1.85, 0), r, 'stern'); au10 = char_on('S10_aunt', 'aunt', s, (TX - 0.15, 1.8, 0), r, 'annoyed')
sm10 = char_on('S10_state', 'stateman', s, (TX + 0.8, 1.75, 0), r, 'stern'); hel10 = char_on('S10_helper', 'helper', s, (TX + 1.4, -0.2, 0), r, 'determined')
lb10 = char_on('S10_lawyerB', 'lawyerB', s, (TX - 1.3, 1.9, 0), r, 'stern')
drift_faces(law10, 774, 906, ['stern', 'annoyed', 'skeptical', 'sigh', 'deadpan', 'squint'], 81, step=(8, 16)); drift_faces(au10, 774, 906, ['annoyed', 'angry', 'frown', 'sigh', 'side_eye', 'shout'], 82, step=(8, 16))
drift_faces(sm10, 774, 906, ['stern', 'skeptical', 'sigh', 'annoyed', 'deadpan'], 83, step=(8, 16)); drift_faces(lb10, 774, 906, ['stern', 'skeptical', 'sigh', 'squint'], 84, step=(8, 16))
faces(hel10, [(774, 'determined'), (840, 'sigh'), (880, 'determined')])
COMBOS += [(law10, 840, 'tilt_talk', 1, 'stern'), (au10, 860, 'cross_arms_huff', -1, 'annoyed'), (sm10, 886, 'dip_talk', -1, 'stern'), (hel10, 812, 'think_chin', -1, 'determined'), (lb10, 846, 'point_out_tilt', 1, 'skeptical')]
for k, (a_, b_) in enumerate(((774, 798), (799, 814), (815, 834), (835, 906))): vis(CAL[k], [(a_, b_)])
path(s, [(774, (TX, 0.9, 1.95), (TX, 0.9, 2.45), 30), (790, (TX + 0.4, -1.6, 2.2), (TX + 0.5, 3.2, 2.5), 32), (826, (TX + 0.6, -1.0, 2.0), (TX + 0.5, 3.3, 2.4), 38),
         (844, (TX - 0.3, -2.0, 1.85), (TX - 0.9, 1.85, 1.4), 32), (864, (TX + 0.3, -1.9, 1.85), (TX - 0.15, 1.8, 1.4)), (890, (TX + 1.0, -1.8, 1.85), (TX + 0.8, 1.75, 1.4)),
         (906, (TX + 0.5, 1.2, 2.3), (TX + 0.5, 3.3, 2.5), 36)])
light(s, T_T)
# ---- S11 (900-986) ministry office (new set, green, cool window light): "Each time, the same fight" - the aunt slams the desk, rage face; "Who gets the cash?" all lean in ----
s = 'S11'; r = S(s)
au11 = char_on('S11_aunt', 'aunt', s, (GX - 0.3, 1.85, 0), r, 'shout'); sm11 = char_on('S11_state', 'stateman', s, (GX + 0.6, 1.95, 0), r, 'annoyed')
lb11 = char_on('S11_lawyerB', 'lawyerB', s, (GX - 1.3, 2.0, 0), r, 'shock'); ne11 = char_on('S11_nephew', 'nephew', s, (GX + 1.5, 1.9, 0), r, 'angry')
faces(sm11, [(900, 'annoyed'), (930, 'sigh'), (954, 'side_eye')]); faces(lb11, [(900, 'skeptical'), (918, 'shock'), (954, 'grin')]); faces(ne11, [(900, 'angry'), (954, 'manic_grin')])
COMBOS += [(au11, 908, 'swing_down', 1, 'shout'), (sm11, 936, 'glance_shift', -1, 'sigh'), (lb11, 952, 'lean_reach', 1, 'grin'), (ne11, 956, 'lean_reach', -1, 'manic_grin')]
_sf = au11['F']['shout']; _rg = _sf.copy(); _rg.name = 'S11_aunt_d_rage'; _rg.animation_data_clear()
for c__ in _sf.users_collection: c__.objects.link(_rg)
_rg.parent = _sf.parent; _rg.matrix_parent_inverse = _sf.matrix_parent_inverse.copy(); _rg.material_slots[0].link = 'OBJECT'; _rg.material_slots[0].material = card_mat('aunt_h_rage', 'aunt_h_rage', emit=1.0, base=0.12, tint=False)
au11['F']['rage'] = _rg; faces(au11, [(900, 'angry'), (914, 'shout'), (918, 'rage'), (960, 'angry_squint'), (972, 'manic_grin')])
fxcard('S11_steam', 'fx_steam', (GX - 0.25, 1.5, 1.8), 920, 18, 0.36, C(s), grow=1.3, rise=0.10)
MBAG2 = plane('G_moneybag', (GX + 0.2, 0.9, 1.0), 0.42, 0.42, card_mat('moneybag', 'moneybag', emit=0.3), face='-Y', coll=C(s)); MBAG2['noink'] = 1
for f_, z in ((900, 1.0), (914, 1.0), (918, 1.22), (924, 1.0), (986, 1.0)): kloc(MBAG2, f_, (GX + 0.2, 0.85, z))
path(s, [(900, (GX + 0.1, -0.6, 1.25), (GX + 0.2, 1.0, 1.0), 30), (916, (GX - 0.2, -1.4, 1.6), (GX - 0.3, 1.8, 1.45), 32), (940, (GX + 0.6, -1.8, 1.7), (GX + 0.4, 1.9, 1.4), 30),
         (966, (GX + 1.0, -2.3, 1.9), (GX + 0.1, 1.2, 1.2), 28), (986, (GX + 0.3, -0.5, 1.2), (GX + 0.2, 0.85, 1.0), 32)])
light(s, T_G)
# ---- S12 (980-1090) talks room at NIGHT (candles + moonlight): "he just read the will out, line by line": the scroll unrolls to the floor, the others nod off ----
s = 'S12'; r = S(s)
hel12 = char_on('S12_helper', 'helper', s, (TX + 0.6, -0.1, 0), r, 'determined')
law12 = char_on('S12_lawyer', 'lawyer', s, (TX + 0.8, 1.75, 0), r, 'neutral'); au12 = char_on('S12_aunt', 'aunt', s, (TX - 0.6, 1.8, 0), r, 'annoyed')
faces(hel12, [(980, 'determined'), (1012, 'smug'), (1028, 'squint'), (1058, 'determined'), (1073, 'proud')]); faces(law12, [(980, 'neutral'), (1010, 'sigh'), (1030, 'sleepy'), (1050, 'asleep')])
faces(au12, [(980, 'annoyed'), (1020, 'frown'), (1040, 'sleepy'), (1060, 'asleep')])
SCR = plane('S12_scroll', (TX + 0.85, 0.06, 0.4), 0.30, 0.74, card_mat('scroll', 'scroll', emit=0.3), coll=C(s), face='-Y'); SCR['noink'] = 1
ROLL = cyl('S12_roll', (TX + 0.85, 0.06, 0.4), 0.035, 0.33, flat('scrollroll', lin((236, 222, 184)), 0.7), v=20, coll=C(s), rot=(0, math.pi / 2, 0))
for f_, sz in ((980, 0.12), (1028, 0.3), (1058, 0.65), (1073, 1.0)):
    kscale(SCR, f_, (1, 1, sz)); kloc(SCR, f_, (TX + 0.85, 0.06, 0.775 - 0.37 * sz)); kloc(ROLL, f_, (TX + 0.85, 0.06, max(0.035, 0.775 - 0.74 * sz)))
vis(ROLL, [SH['S12']])
COMBOS += [(law12, 1036, 'dip_talk', 1, 'sleepy'), (au12, 1004, 'cross_arms_huff', 1, 'annoyed')]
path(s, [(980, (TX + 1.6, -2.6, 1.6), (TX + 0.6, -0.1, 1.45), 32), (1020, (TX + 1.8, -2.4, 2.0), (TX + 0.7, 0.0, 1.2)), (1050, (TX + 1.2, -2.6, 2.3), (TX + 0.0, 1.7, 1.15)),
         (1090, (TX + 0.6, -0.7, 1.4), (TX + 0.6, 0.1, 0.05), 34)])
light(s, T_T)
# ---- S13 (1084-1208) prize hall, day: "five prizes" (f1115): track along the five pedestals; the medals pop on "science" (3 at f1150-1160), "writing" f1175, "peace" f1194 ----
s = 'S13'; r = S(s)
lb13 = char_on('S13_laureateB', 'laureateB', s, (PED[1] + 0.2, 0.3, 0), r, 'surprise'); faces(lb13, [(1084, 'neutral'), (1150, 'surprise'), (1170, 'happy'), (1194, 'grin')])
for k, m in enumerate(MED):
    f0 = (1150, 1155, 1160, 1175, 1194)[k]
    kscale(m, 1084, (0.01, 0.01, 0.01)); kscale(m, f0 - 1, (0.01, 0.01, 0.01)); kscale(m, f0 + 3, (1.15, 1.15, 1.15)); kscale(m, f0 + 7, (1, 1, 1))
path(s, [(1084, (PED[0] - 0.6, -0.4, 1.4), (PED[0], 1.8, 2.3), 30), (1115, (PED[0] - 0.4, -0.9, 2.1), (PED[1], 1.8, 1.6), 26), (1150, (PED[1], -0.7, 2.05), (PED[1], 1.8, 1.7), 30),
         (1175, (PED[3] - 0.2, -0.7, 2.0), (PED[3], 1.8, 1.75)), (1202, (PED[4] - 0.5, -0.5, 1.9), (PED[4], 1.8, 1.8)), (1208, (PED[4] - 0.45, -0.48, 1.9), (PED[4], 1.8, 1.81))])
light(s, T_H)
# ---- S14 (1202-1296) the PEACE pedestal: "paid for by the dynamite guy": a stick fizzes (f1244), POP on "dynamite" (f1268), a dove; it looks at us on "guy" (f1282) ----
s = 'S14'; r = S(s)
DYN2 = cyl('S14_dyn', (PED[4], 1.75, 1.88), 0.05, 0.36, flat('dynred', lin((196, 44, 40)), 0.6), v=16, coll=C(s)); vis(DYN2, [(1202, 1268)])
fxcard('S14_fizz', 'fx_fuse', (PED[4], 1.5, 2.1), 1244, 24, 0.12, C(s), grow=1.3)
fxcard('S14_puff', 'fx_pop', (PED[4], 1.35, 1.9), 1268, 12, 0.3, C(s), grow=2.2)
DOVE = fxcard('S14_dove', 'fx_dove', (PED[4], 1.28, 1.95), 1270, 26, 0.32, C(s), grow=1.0, rise=0.3, dx=0.0)
path(s, [(1202, (PED[4] - 0.5, -0.5, 1.9), (PED[4], 1.8, 1.8)), (1208, (PED[4] - 0.45, -0.48, 1.9), (PED[4], 1.8, 1.81)), (1244, (PED[4] - 0.25, -0.3, 2.0), (PED[4], 1.8, 1.95), 32),
         (1268, (PED[4] - 0.1, 0.4, 2.05), (PED[4], 1.8, 2.0), 32), (1296, (PED[4] - 0.05, 0.85, 2.15), (PED[4], 1.4, 2.2), 32)])
light(s, T_H)
# ---- S15 (1290-1346) parlour at EVENING (low orange sun through the blinds): "At last, the family gave in" (f1321): slumps, shrugs, the aunt sighs into the sofa ----
s = 'S15'; r = S(s)
au15 = char_on('S15_aunt', 'aunt', s, (PX - 1.9, 2.1, 0), r, 'sigh'); ne15 = char_on('S15_nephew', 'nephew', s, (PX - 1.2, 2.3, 0), r, 'sad')
un15 = char_on('S15_uncle', 'uncle', s, (PX - 2.7, 2.2, 0), r, 'frown'); law15 = char_on('S15_lawyer', 'lawyer', s, (PX + 0.9, 1.95, 0), r, 'smug', arms=('arm', 'arm_will'))
faces(au15, [(1290, 'frown'), (1312, 'sigh'), (1324, 'sad'), (1338, 'closed_annoyed')]); faces(ne15, [(1290, 'sad'), (1316, 'frown'), (1330, 'sigh')]); faces(un15, [(1290, 'frown'), (1321, 'sigh')])
faces(law15, [(1290, 'deadpan'), (1324, 'smug'), (1336, 'grin')])
COMBOS += [(au15, 1318, 'look_back_shrug', 1, 'sigh'), (ne15, 1306, 'dip_talk', -1, 'sad'), (un15, 1324, 'cross_arms_huff', 1, 'sigh'), (law15, 1330, 'tilt_talk', -1, 'smug')]
path(s, [(1290, (PX - 1.0, -1.2, 1.6), (PX - 1.9, 2.0, 1.4), 32), (1318, (PX - 0.4, -2.3, 1.75), (PX - 1.6, 2.1, 1.35), 30), (1346, (PX + 0.4, -2.0, 1.7), (PX + 0.6, 1.9, 1.45), 30)])
light(s, T_P)
# ---- S16 (1340-1404) royal study (new set): the curtains part; "the king signed off" (quill on f1355), the crowned APPROVED stamp slams on "rules" (f1381) ----
s = 'S16'; r = S(s)
kg16 = char_on('S16_king', 'king', s, (RRX - 0.15, 1.85, 0), r, 'proud', arms=('arm', 'arm_quill'))
lw16 = char_on('S16_lawyer', 'lawyer', s, (RRX - 1.35, 0.75, 0), r, 'smile')
faces(kg16, [(1340, 'proud'), (1349, 'determined'), (1355, 'squint'), (1366, 'smug'), (1381, 'happy')]); faces(lw16, [(1340, 'smile'), (1360, 'nervous'), (1381, 'open_smile')])
COMBOS += [(lw16, 1372, 'clap', 1, 'open_smile')]
RULES_R = plane('R_rules', (RRX + 0.1, 1.05, 0.815), 0.30, 0.41, card_mat('rules0r', 'rules0', emit=0.3), horiz=True, coll=C(s)); RULES_R['noink'] = 1
STAMP = plane('S16_stampmark', (RRX + 0.1, 1.05, 0.818), 0.18, 0.18, card_mat('stamp', 'stamp', emit=0.4), coll=C(s), horiz=True); STAMP['noink'] = 1; vis(STAMP, [(1381, 1404)])
_sb = cyl('S16_stampblock', (RRX + 0.1, 1.05, 0.85), 0.09, 0.06, flat('stampred', lin((170, 40, 40)), 0.6), v=20, coll=C(s))
_sh = cyl('S16_stamphandle', (RRX + 0.1, 1.05, 0.95), 0.03, 0.14, flat('stampwood', lin((120, 78, 44)), 0.6), v=12, coll=C(s))
_sk = sph('S16_stampknob', (RRX + 0.1, 1.05, 1.04), 0.05, flat('stampwood', lin((120, 78, 44)), 0.6), coll=C(s))
for o_ in (_sh, _sk): o_.parent = _sb; o_.matrix_parent_inverse = _sb.matrix_world.inverted()
for f_, z in ((1366, 1.7), (1376, 1.2), (1381, 0.848), (1385, 0.848), (1394, 1.5)): kloc(_sb, f_, (RRX + 0.1, 1.05, z))
for o_ in (_sb, _sh, _sk): vis(o_, [(1366, 1396)])
path(s, [(1340, (RRX + 0.0, -1.8, 1.75), (RRX - 0.1, 1.8, 1.55), 30), (1352, (RRX + 0.5, -0.4, 1.5), (RRX + 0.0, 1.2, 0.95), 34), (1366, (RRX + 0.35, 0.1, 1.45), (RRX + 0.1, 1.05, 0.85), 36),
         (1384, (RRX + 0.2, 0.45, 1.5), (RRX + 0.1, 1.05, 0.82), 38), (1404, (RRX + 0.15, 0.7, 1.35), (RRX + 0.1, 1.05, 0.82), 38)])
light(s, T_R)
# ---- S17 (1398-1568) prize hall at NIGHT, "in 1901" banner, "December 10th": medal box handed, guests clap under magnesium flashes;
#      "the same day he died" (f1541-1553): the camera finds his portrait with a black ribbon and a candle ----
s = 'S17'; r = S(s)
pr17 = char_on('S17_presenter', 'presenter', s, (HX - 0.75, 1.15, 0.6), r, 'proud', arms=('arm', 'arm_box')); la17 = char_on('S17_laureate', 'laureate', s, (HX + 0.35, 1.2, 0.6), r, 'stunned')
hel17 = char_on('S17_helper', 'helper', s, (HX + 2.2, 0.2, 0), r, 'proud')
g1 = char_on('S17_gW', 'guestW', s, (HX + 0.45, -0.7, 0), r, 'happy'); g2 = char_on('S17_gM', 'guestM', s, (HX + 1.25, 0.5, 0), r, 'grin')
lb17 = char_on('S17_laureateB', 'laureateB', s, (HX - 1.6, 0.9, 0.6), r, 'happy'); lc17 = char_on('S17_laureateC', 'laureateC', s, (HX + 1.3, 1.0, 0.6), r, 'proud')
faces(pr17, [(1398, 'proud'), (1460, 'smile')]); faces(la17, [(1398, 'stunned'), (1470, 'open_smile'), (1510, 'laugh')]); faces(hel17, [(1398, 'proud'), (1500, 'content'), (1541, 'sigh'), (1553, 'sad')])
faces(lb17, [(1398, 'happy'), (1480, 'grin')]); faces(lc17, [(1398, 'proud'), (1500, 'open_smile')])
COMBOS += [(la17, 1470, 'victory_up', 1, 'laugh'), (g1, 1480, 'clap', 1, 'laugh'), (g2, 1486, 'clap', -1, 'happy'), (hel17, 1520, 'dip_talk', -1, 'content')]
for i_, (k_, p_) in enumerate((('exB', (HX - 1.0, -1.2)), ('exD', (HX + 2.6, -0.6)), ('exE', (HX - 2.4, -0.4)))):
    g_ = char_on(f'S17_g{i_}', k_, s, (p_[0], p_[1], 0), r, 'happy'); COMBOS += [(g_, 1420 + 7 * i_, 'clap', 1 if i_ % 2 else -1, 'grin')]
look(g1, 1398, 'happy', 2); look(g2, 1398, 'grin', 2)
frame_pic('H_nobel', (HX + 3.6, 4.88, 2.3), 1.0, 1.0, 'inventor_h_content', frame_col=(40, 34, 30))
for sx_ in (-1, 1): box(f'H_ribbon{sx_}', (HX + 3.6 + sx_ * 0.3, 4.83, 2.95 - 0.0), (0.12, 0.02, 0.7), flat('ribbon', lin((14, 12, 14)), 0.6), bv=0.0).rotation_euler = (0, math.radians(sx_ * 40), 0)
ph('wooden_candlestick', 'H_candle', (HX + 3.6, 4.6, 1.2), 0, 0.3, 'z'); box('H_shelf', (HX + 3.6, 4.65, 1.15), (0.9, 0.3, 0.06), DWOOD, bv=0.01)
path(s, [(1398, (HX, -4.6, 4.2), (HX, 3.0, 3.6), 20), (1430, (HX + 1.2, -3.2, 2.6), (HX + 0.4, 2.5, 2.0), 24), (1470, (HX - 0.6, -3.0, 1.9), (HX - 1.4, 0.6, 1.5), 28),
         (1505, (HX + 1.7, -2.4, 2.1), (HX + 0.7, 2.2, 1.6)), (1541, (HX + 2.4, 0.4, 2.1), (HX + 3.6, 4.9, 2.2), 28), (1568, (HX + 3.55, 3.2, 2.2), (HX + 3.6, 4.9, 2.25), 32)])
light(s, T_H)
# ---- S18 (1562-1714) the map table: the STOCKHOLM pin on "Sweden" (f1604), it "wasn't signed in Sweden at all" (pin shrugs off), then the dive along the dots
#      lands on the PARIS pin exactly on "Paris" (f1709) ----
s = 'S18'; r = S(s)
pS = (MX - 2.3 + 4.6 * 1380 / 2048, 2.3 - 4.6 * 820 / 2048); pP = (MX - 2.3 + 4.6 * 640 / 2048, 2.3 - 4.6 * 1560 / 2048)
fxcard('S18_cross', 'fx_startle', (pS[0], pS[1] - 0.05, 0.98), 1646, 20, 0.18, C(s), grow=1.3)
path(s, [(1562, (pS[0] + 0.2, pS[1] - 1.2, 2.7), (pS[0], pS[1] + 0.1, 0.75)), (1604, (pS[0] - 0.05, pS[1] - 1.05, 2.3), (pS[0], pS[1] + 0.22, 0.75)),
         (1646, (pS[0] - 0.02, pS[1] - 0.6, 1.6), (pS[0], pS[1], 0.85), 34), (1664, (pS[0] - 0.1, pS[1] - 0.7, 1.7), (pS[0] - 0.2, pS[1] - 0.1, 0.8)),
         (1690, (pP[0] + 0.25, pP[1] - 0.9, 1.5), (pP[0], pP[1], 0.8)), (1702, (pP[0], pP[1] - 0.45, 1.1), (pP[0], pP[1], 0.88)), (1714, (pP[0], pP[1] - 0.12, 0.99), (pP[0], pP[1], 0.95), 36)])
light(s, None)
# ---- S19 (1708-1780) Paris club, 1895: the old man writes; on "grabbed" (f1729) he jumps up and grabs his "witnesses" (f1742), "right there" (f1751) ----
s = 'S19'; r = S(s)
inv19 = char_on('S19_inventor', 'inventor', s, (CX + 0.15, 1.55, 0), r, 'determined', arms=('arm', 'arm_quill'))
wa = char_on('S19_witA', 'witA', s, (CX - 2.4, 0.4, 0), r, 'surprise'); wb = char_on('S19_witB', 'witB', s, (CX + 2.2, 0.6, 0), r, 'nervous')
faces(inv19, [(1708, 'determined'), (1720, 'squint'), (1729, 'manic_grin'), (1742, 'smug'), (1760, 'proud')]); COMBOS += [(inv19, 1726, 'turn_and_point', 1, 'manic_grin')]
walk_far(wa, 1712, 1736, 'walk_brisk', 1, 'surprise', dirv=(1, 0.25)); walk_far(wb, 1716, 1740, 'walk_brisk', -1, 'nervous', dirv=(-1, 0.25))
faces(wa, [(1738, 'stunned'), (1750, 'nervous')]); faces(wb, [(1742, 'surprise'), (1754, 'worried')])
for i_, (k_, p_) in enumerate((('exA', (CX + 2.4, 1.8)), ('exE', (CX - 2.8, -0.6)), ('exB', (CX + 1.4, 2.6)))):
    b_ = char_on(f'S19_bar{i_}', k_, s, (p_[0], p_[1], 0), r, 'laugh' if i_ != 1 else 'smile'); drift_faces(b_, 1708, 1780, ['smile', 'laugh', 'happy', 'grin', 'side_eye'], 70 + i_, step=(8, 16))
bpy.data.objects['S19_bar0'].location = (CX + 2.0, 0.9, 0); bpy.data.objects['S19_bar1'].location = (CX - 1.8, -1.2, 0); bpy.data.objects['S19_bar2'].location = (CX + 1.0, 2.0, 0)   # r50b: clear of the bar and armchairs (unclip moved them 0.5 m)
path(s, [(1708, (CX - 0.05, 0.55, 1.15), (CX - 0.05, 0.95, 0.8), 30), (1726, (CX + 1.2, -2.2, 2.1), (CX, 1.2, 1.1), 28), (1742, (CX - 1.6, -2.0, 1.8), (CX - 0.1, 0.6, 1.4)),
         (1762, (CX + 2.3, -0.3, 1.8), (CX + 3.5, 0.2, 1.8), 30), (1780, (CX + 2.95, 0.2, 1.8), (CX + 3.6, 0.2, 1.8), 30)])
light(s, T_C)
# ---- S20 (1774-1941) PAYOFF: out of a snow flurry, Stockholm in December ("Stockholm" f1811), people head into PRIZE DAY, the poster on its easel, a dove crosses ----
s = 'S20'; r = S(s)
k20 = char_on('S20_kid', 'kidS', s, (XX - 3.1, 0.2, 0), r, 'happy'); w20 = char_on('S20_woman', 'womanS', s, (XX - 4.3, 0.6, 0), r, 'smile')
hel20 = char_on('S20_helper', 'helper', s, (XX + 1.8, 1.55, 0), r, 'proud')
walk_far(k20, 1780, 1860, 'walk', 1, 'happy'); walk_far(w20, 1780, 1866, 'walk_stroll', 1, 'smile')
faces(hel20, [(1774, 'proud'), (1860, 'content'), (1900, 'smile'), (1919, 'wink')]); COMBOS += [(hel20, 1880, 'wave_hello', -1, 'smile')]
faces(k20, [(1870, 'open_smile')]); look(k20, 1870, 'open_smile', 2)
_walkers('S20', XX, [('exC', -6.0, 2.4, 1, 'walk_stroll'), ('exF', 3.8, 3.0, -1, 'walk'), ('exB', -1.0, 3.8, 1, 'walk'), ('exD', 5.5, 2.2, -1, 'walk_stroll')], 1776, 1941)
DOVE2 = fxcard('S20_dove', 'fx_dove', (XX - 4.0, 1.0, 3.4), 1800, 100, 0.9, C(s), grow=1.0, rise=-0.4, dx=7.0)
path(s, [(1774, (XX - 2.0, -6.0, 4.6), (XX, 4.0, 3.4), 20), (1811, (XX - 3.0, -3.2, 1.9), (XX - 3.8, 0.8, 1.3), 30),
         (1856, (XX + 0.4, -3.4, 1.9), (XX + 1.8, 1.55, 1.4)), (1890, (XX + 2.2, -0.6, 1.4), (XX + 2.78, 2.06, 1.15), 26), (1941, (XX + 2.6, 0.2, 1.22), (XX + 2.78, 2.06, 1.08))])
light(s, T_SUNX)
for _o in ('P_will', 'P_rules', 'P_dyn', 'P_dynlabel', 'P_fuse'):
    if bpy.data.objects.get(_o): vis(bpy.data.objects[_o], [(44, 138)] if _o == 'P_will' else [])
print('SHOTS8_OK', len(ALL))
