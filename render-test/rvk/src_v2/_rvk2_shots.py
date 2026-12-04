# ===================================================================================================================================
# v2 SHOTS (owner Dec 3 21:53Z Lyon review, applied to every video): 28 short scenes (about 2 s), most joins are DRONE flights (the next
# scene's camera starts on the last pose of the one before and keeps flying through the town's doors and windows; hard cut on a matched
# pose, no dissolve), tracking moves on walking characters, quick pivots, more distinct people and props. Whip joins only where time
# or place jumps (quay <-> town, 1940s <-> today handled by flying out of the 1944 print shop into today's night market).
# ===================================================================================================================================
def walkseg(ch, f0, f1, style, dirv, face_):
    side = 1 if dirv[0] >= 0 else -1
    return walk_far(ch, f0, f1, style, side, face_, dirv=dirv)
LANE_Y = -5.95; QUAY_TOP = 0.42; QY = -10.1
# ---- R01 (0-60) HOOK macro: the bare gift shelf with the UPPSELT card, 1943 shop lamp flare; the drone lifts off the shelf ----
s = 'R01'; r = S(s)
fxcard('R01_spark', 'fx_spark', (AX + 1.0, 1.3, 1.45), 1, 14, 0.12, C(s), grow=1.3)   # opener transient on the shop lamp (rule 457)
bs = char_on('R01_bookseller', 'teacher', s, (AX + 0.4, 2.0, 0), r, 'worried', arms=('arm', 'arm_songbook'))
faces(bs, [(0, 'worried'), (34, 'sigh')]); COMBOS += [(bs, 24, 'look_back_shrug', 1, 'sigh')]
path(s, [(0, (AX + 2.0, 1.55, 1.15), (AX + 2.1, 2.5, 1.05)), (36, (AX + 1.7, 0.9, 1.4), (AX + 1.8, 2.5, 1.2)), (60, (AX + 0.9, -0.6, 1.6), (AX + 0.6, 2.0, 1.35))])
light(s, T_A); vis(CALS_A[1943], [S('R01'), S('R02')])
# ---- R02 (61-128) 'wanted every kid in Iceland to get a gift on Christmas Eve': TRACK - he walks from the counter toward the door ----
s = 'R02'; r = S(s)
bs = char_on('R02_bookseller', 'teacher', s, (AX - 1.0, 1.9, 0.02), r, 'determined', arms=('arm', 'arm_songbook'))
faces(bs, [(61, 'determined'), (100, 'worried')]); COMBOS += [(bs, 64, 'turn_and_point', -1, 'determined')]
walkseg(bs, 76, 126, 'walk_brisk', (-0.15, -1.0), 'worried')
path(s, [(90, (AX + 0.1, -1.7, 1.55), (AX - 1.1, 1.0, 1.3)), (128, (AX - 0.7, -2.55, 1.5), (AX - 1.35, -0.3, 1.25))])
light(s, T_A)
# ---- R03 (129-180) 'but the shops were almost bare': the drone backs out through the shop door into the dusk lane and pivots to two
#      kids at the toy shop window next door (UPPSELT in the empty window) ----
s = 'R03'; r = S(s)
bs = char_on('R03_bookseller', 'teacher', s, (AX - 1.4, -0.6, 0.02), r, 'worried', arms=('arm', 'arm_songbook'))
faces(bs, [(129, 'worried'), (160, 'sigh')]); walkseg(bs, 129, 160, 'walk', (-0.1, -1.0), 'worried')
k1 = char_on('R03_girl', 'girl', s, (VX + 3.8, LANE_Y + 2.0, 0.02), r, 'neutral', scale=0.84); k2 = char_on('R03_boy', 'kidS', s, (VX + 5.0, LANE_Y + 2.1, 0.02), r, 'skeptical', arms=('arm', 'arm'), scale=0.84)
faces(k1, [(129, 'neutral'), (158, 'skeptical')]); faces(k2, [(129, 'skeptical'), (166, 'neutral')])
COMBOS += [(k1, 150, 'look_back_shrug', 1, 'skeptical'), (k2, 140, 'think_chin', -1, 'skeptical')]
path(s, [(140, (AX - 1.7, -3.2, 1.45), (AX - 1.6, -0.5, 1.3)), (155, (AX - 1.4, -5.6, 1.7), (AX - 1.6, -2.8, 1.3)), (180, (VX + 1.6, LANE_Y - 0.9, 1.6), (VX + 4.4, LANE_Y + 2.3, 1.05))])
light(s, T_SUNV)
# ---- R04 (175-240) WHIP to the customs quay, 'You see, it was the 1940s': officer by the booth, 1943 calendar on the booth ----
s = 'R04'; r = S(s)
cu = char_on('R04_customs', 'gent', s, (WX + 0.9, 1.2, 0.02), r, 'smug')
faces(cu, [(175, 'smug'), (210, 'skeptical')]); COMBOS += [(cu, 190, 'cross_arms_huff', 1, 'skeptical')]
sa = char_on('R04_sailor', 'sailor', s, (WX - 3.4, 2.6, 0.02), r, 'neutral'); faces(sa, [(175, 'neutral'), (215, 'content')]); COMBOS += [(sa, 200, 'swing_down', -1, 'content')]
path(s, [(175, (WX - 3.5, -4.0, 2.2), (WX - 0.5, 2.4, 1.4)), (240, (WX - 1.8, -2.6, 1.7), (WX + 0.6, 1.8, 1.3))])
light(s, T_SUNW)
# ---- R05 (241-306) 'strict money rules kept most gifts from coming in': red X stamp, the toy crates hop back to the ship (gag 246-306) ----
s = 'R05'; r = S(s)
cu = char_on('R05_customs', 'gent', s, (WX + 0.9, 1.2, 0.02), r, 'determined')
faces(cu, [(241, 'determined'), (262, 'smug')]); COMBOS += [(cu, 244, 'swing_down', -1, 'determined'), (cu, 280, 'akimbo_scold', 1, 'smug')]
fxcard('R05_x', 'fx_x', (WX - 1.5, 1.7, 1.35), 250, 22, 0.5, C(s), grow=1.3)
for k, c_ in enumerate(CRATES[:3]):   # gag beat: the stamped toy crates hop back toward the ship one by one (60 f, row 18)
    p0 = tuple(c_.location); kloc(c_, 246 + k * 20, p0); kloc(c_, 256 + k * 20, (p0[0], p0[1] + 0.6, p0[2] + 0.5)); kloc(c_, 266 + k * 20, (p0[0], p0[1] + 1.3, p0[2])); vis(c_, [S('R04'), S('R05')])
for c_ in CRATES[3:]: vis(c_, [S('R04'), S('R05'), S('R23'), S('R24')])
path(s, [(270, (WX - 1.5, -1.8, 1.6), (WX - 0.9, 2.4, 1.1)), (306, (WX - 1.2, -1.2, 1.5), (WX - 1.4, 2.8, 1.0))])
light(s, T_SUNW)
# ---- R06 (300-358) WHIP to the harbour lane, 'So he held up a stack of books' ----
s = 'R06'; r = S(s)
bs = char_on('R06_bookseller', 'teacher', s, (VX - 3.2, QY + 1.35, 0.02), r, 'proud', arms=('arm', 'arm_songbook'))
faces(bs, [(300, 'proud'), (340, 'open_smile')]); COMBOS += [(bs, 312, 'victory_up', 1, 'proud'), (bs, 342, 'tilt_talk', 1, 'open_smile')]
fw = char_on('R06_fishwife', 'fishwife', s, (VX - 0.6, LANE_Y - 0.4, 0.02), r, 'neutral'); faces(fw, [(300, 'neutral'), (330, 'surprise')])
walkseg(fw, 304, 356, 'walk_stroll', (1.0, 0.0), 'surprise')
path(s, [(300, (VX - 1.2, -4.55, 1.9), (VX - 3.6, QY + 0.95, 1.3)), (340, (VX - 1.8, -5.15, 1.7), (VX - 3.6, QY + 1.0, 1.35)), (358, (VX - 2.4, -5.6, 1.7), (VX - 4.2, QY + 0.4, 1.45))])
light(s, T_SUNV)
# ---- R07 (359-410) 'and a fisherman laughed, "A book?"': PIVOT onto the quay - the fisherman by his boat, a sailor coiling rope ----
s = 'R07'; r = S(s)
fi = char_on('R07_fisher', 'choirman', s, (VX - 4.6, QY, QUAY_TOP), r, 'skeptical')
faces(fi, [(359, 'skeptical'), (372, 'laugh')]); COMBOS += [(fi, 362, 'double_take', -1, 'skeptical'), (fi, 380, 'laugh_lean_back', 1, 'laugh')]
lipsync(fi, WT, wf(49), min(we(50), 410))
sa = char_on('R07_sailor', 'sailor', s, (VX - 6.6, QY - 0.2, QUAY_TOP), r, 'grin'); faces(sa, [(359, 'grin'), (390, 'laugh')]); COMBOS += [(sa, 372, 'laugh_bob', 1, 'laugh')]
path(s, [(410, (VX - 4.1, QY + 2.4, 1.85), (VX - 4.7, QY, 1.85))])
light(s, T_SUNV)
# ---- R08 (411-486) DOUBTER close: "For Christmas? That's homework, not a gift!" (lip-sync) ----
s = 'R08'; r = S(s)
fi = char_on('R08_fisher', 'choirman', s, (VX - 4.6, QY, QUAY_TOP), r, 'laugh')
faces(fi, [(411, 'laugh'), (446, 'smug_grin'), (472, 'smug')]); lipsync(fi, WT, wf(51), we(57))
COMBOS += [(fi, 418, 'laugh_bob', 1, 'laugh'), (fi, 448, 'point_out_tilt', 1, 'smug_grin'), (fi, 470, 'akimbo_scold', -1, 'smug')]
path(s, [(486, (VX - 4.3, QY + 1.3, 1.95), (VX - 4.6, QY, 1.92))])
light(s, T_SUNV)
# ---- R09 (487-548) 'But he didn't budge.' QUICK PIVOT to the bookseller close: noodle arms wrap twice round the stack (gag 488-548) ----
s = 'R09'; r = S(s)
bs = char_on('R09_bookseller', 'teacher', s, (VX - 3.2, QY + 1.35, 0.02), r, 'determined', arms=('arm', 'arm_songbook'))
faces(bs, [(487, 'determined'), (520, 'smug')]); G.noodle(bs, 488, 548, peak=1.7, deg=40)
path(s, [(497, (VX - 3.4, QY + 2.5, 1.6), (VX - 3.2, QY + 1.35, 1.5)), (548, (VX - 3.3, QY + 2.6, 1.55), (VX - 3.2, QY + 1.35, 1.45))])
light(s, T_SUNV)
# ---- R10 (542-612) WHIP into the 1944 print shop, 'Then, in 1944': the press slams, 1944 calendar ----
s = 'R10'; r = S(s)
pt = char_on('R10_printer', 'organbuilder', s, (GX + 0.55, 1.05, 0), r, 'determined')
bs = char_on('R10_bookseller', 'teacher', s, (GX - 1.3, 1.95, 0), r, 'open_smile')
faces(pt, [(542, 'determined'), (590, 'proud')]); faces(bs, [(542, 'open_smile'), (600, 'surprise')])
COMBOS += [(pt, 556, 'swing_down', 1, 'determined'), (pt, 590, 'lean_reach', -1, 'proud'), (bs, 600, 'clap', 1, 'surprise')]
for k, ro in enumerate(ROLL): krot(ro, 542, (0, 0, 0)); krot(ro, 676, (math.radians(720 * (1 if k else -1)), 0, 0))   # cyl() bakes rot: spin on object X only
path(s, [(542, (GX + 1.8, -2.0, 1.9), (GX + 0.2, 1.6, 1.2)), (612, (GX + 0.6, -1.4, 1.6), (GX - 0.3, 1.5, 1.0))])
light(s, T_G)
# ---- R11 (613-676) 'a big list of the new books came out, the Journal of Books': the drone dives onto the cover (prop macro f/1.8) ----
s = 'R11'; r = S(s)
pt = char_on('R11_printer', 'organbuilder', s, (GX + 0.55, 1.05, 0), r, 'proud'); faces(pt, [(613, 'proud'), (640, 'happy')]); COMBOS += [(pt, 630, 'victory_up', 1, 'happy')]
bs = char_on('R11_bookseller', 'teacher', s, (GX - 1.3, 1.95, 0), r, 'surprise'); faces(bs, [(613, 'surprise'), (640, 'happy')])
vis(CAT_G, [(600, 700)])
path(s, [(650, (GX - 0.3, -0.2, 1.4), (GX - 0.55, 1.35, 0.95)), (676, (GX - 0.5, 0.45, 1.45), (GX - 0.55, 1.35, 0.9))])
light(s, T_G)
# ---- R12 (677-740) 'And it went to every home in the land': the drone pulls back out of the print-shop door into the dusk lane and
#      TRACKS the postman with his catalogue bag ----
s = 'R12'; r = S(s)
po = char_on('R12_postman', 'postman', s, (GX - 2.0, LANE_Y + 1.3, 0.02), r, 'happy', arms=('arm', 'arm_bag'))
faces(po, [(677, 'happy'), (720, 'open_smile')]); walkseg(po, 690, 740, 'walk_brisk', (-1.0, 0.0), 'happy')
path(s, [(700, (GX - 1.9, -3.2, 1.45), (GX - 1.2, 0.6, 1.1)), (712, (GX - 1.9, -5.6, 1.8), (GX - 2.4, -3.0, 1.3)), (740, (GX - 3.6, -8.2, 1.7), (GX - 4.2, LANE_Y + 1.3, 1.2))])
light(s, T_SUNV)
# ---- R13 (741-780) 'for free.': catalogues flap through the letter slots, the drone climbs and flies along the lane to the family's window ----
s = 'R13'; r = S(s)
po = char_on('R13_postman', 'postman', s, (GX - 4.15, LANE_Y + 1.3, 0.02), r, 'grin', arms=('arm', 'arm_bag'))
faces(po, [(741, 'grin')]); walkseg(po, 741, 778, 'walk_brisk', (-1.0, 0.0), 'grin')
for k, x_ in enumerate((VX + 4.7, VX - 7.2)): fxcard(f'R13_cat{k}', 'cat1944', (x_, -3.30, 0.95), 746 + k * 12, 14, 0.22, C(s), grow=1.0, rise=0.05)
path(s, [(760, (VX + 1.5, -9.0, 3.6), (VX - 4.0, -3.5, 2.0)), (780, (NX, -6.4, 2.0), (NX, -3.2, 1.6))])
light(s, T_SUNV)
# ---- R14 (781-835) 'Families sat down, read every page': the drone flies in through the living-room window; the family on the sofa
#      reads the catalogue (grandma holds it) ----
s = 'R14'; r = S(s)
FAM = {}
for nm, kd, pos, fc0, sc_ in (('mom', 'womanS', (NX - 1.1, 1.55, 0), 'content', 1.0), ('dad', 'guestM', (NX + 0.7, 1.55, 0), 'smile', 1.0), ('gran', 'grandma', (NX - 0.2, 1.6, 0), 'happy', 1.0),
                              ('kid', 'kidS', (NX - 0.7, 0.85, 0), 'grin', 0.84), ('girl', 'girl', (NX + 0.3, 0.8, 0), 'open_smile', 0.84)):
    FAM[nm] = char_on(f'R14_{nm}', kd, s, pos, r, fc0, scale=sc_, arms=('arm', 'arm_songbook') if nm in ('gran', 'kid') else ('arm', 'arm'))
faces(FAM['gran'], [(781, 'happy'), (810, 'proud')]); faces(FAM['kid'], [(781, 'grin'), (815, 'surprise')]); faces(FAM['dad'], [(781, 'smile'), (820, 'laugh')])
COMBOS += [(FAM['gran'], 790, 'tilt_talk', 1, 'proud'), (FAM['kid'], 806, 'turn_and_point', 1, 'surprise'), (FAM['dad'], 818, 'laugh_bob', -1, 'laugh'), (FAM['mom'], 800, 'dip_talk', -1, 'content')]
path(s, [(792, (NX, -3.2, 1.6), (NX, 0.0, 1.2)), (835, (NX - 0.2, -1.2, 1.45), (NX - 0.2, 2.0, 1.0))])
light(s, T_N); vis(CAT_N, [S('R14'), S('R15')])
# ---- R15 (836-896) 'and picked out books to give on Christmas Eve': grandma circles a title, the drone orbits right ----
s = 'R15'; r = S(s)
gr = char_on('R15_gran', 'grandma', s, (NX - 0.2, 1.6, 0), r, 'proud', arms=('arm', 'arm_songbook')); faces(gr, [(836, 'proud'), (870, 'happy')]); COMBOS += [(gr, 846, 'think_chin', 1, 'proud'), (gr, 872, 'eureka_point_up', -1, 'happy')]
dd = char_on('R15_dad', 'guestM', s, (NX + 0.7, 1.55, 0), r, 'smile'); faces(dd, [(836, 'smile'), (880, 'grin')]); COMBOS += [(dd, 876, 'clap', 1, 'grin')]
mm = char_on('R15_mom', 'womanS', s, (NX - 1.1, 1.55, 0), r, 'content'); faces(mm, [(836, 'content'), (860, 'happy')])
path(s, [(896, (NX + 1.0, -0.6, 1.4), (NX - 0.3, 1.6, 1.1))])
light(s, T_N)
# ---- R16 (897-960) 'That night, kids all over the land tore off the wrap': tree lights pop (relight), kids dash to the gifts ----
s = 'R16'; r = S(s)
kd = char_on('R16_kid', 'kidS', s, (NX - 0.7, 0.85, 0.02), r, 'surprise', scale=0.84); gl = char_on('R16_girl', 'girl', s, (NX + 0.2, 0.7, 0.02), r, 'shock', scale=0.84)
faces(kd, [(897, 'surprise'), (920, 'grin')]); faces(gl, [(897, 'shock'), (925, 'laugh')])
walkseg(kd, 914, 950, 'jog', (1.0, 0.1), 'grin'); walkseg(gl, 918, 952, 'jog', (1.0, 0.15), 'laugh')
path(s, [(960, (NX + 1.4, -0.9, 1.3), (NX + 2.2, 1.3, 0.9))])
light(s, T_N)
# ---- R17 (961-1004) '...and found books.': the kid tears the wrap off and holds up a book ----
s = 'R17'; r = S(s)
kd = char_on('R17_kid', 'kidS', s, (NX + 1.5, 1.0, 0.02), r, 'surprise', arms=('arm', 'arm_songbook'), scale=0.84)
faces(kd, [(961, 'surprise'), (985, 'happy')]); COMBOS += [(kd, 980, 'victory_up', 1, 'happy')]
fxcard('R17_wrap', 'wrap_red', (NX + 1.6, 0.9, 0.9), 966, 16, 0.4, C(s), grow=1.6, rise=0.4)
gl = char_on('R17_girl', 'girl', s, (NX + 2.3, 0.85, 0.02), r, 'laugh', arms=('arm', 'arm_songbook'), scale=0.84); faces(gl, [(961, 'laugh'), (990, 'grin')]); COMBOS += [(gl, 972, 'clap', -1, 'grin')]
path(s, [(1004, (NX + 1.4, 0.0, 1.2), (NX + 1.5, 1.0, 1.05))])
light(s, T_N)
# ---- R18 (1005-1034) CUT 'It worked.': the kid close, beaming ----
s = 'R18'; r = S(s)
kd = char_on('R18_kid', 'kidS', s, (NX + 1.5, 1.0, 0.02), r, 'happy', arms=('arm', 'arm_songbook'), scale=0.84)
faces(kd, [(1005, 'happy'), (1018, 'laugh')]); COMBOS += [(kd, 1010, 'laugh_bob', 1, 'laugh')]
path(s, [(1005, (NX + 1.45, -0.35, 1.12), (NX + 1.5, 1.0, 1.08)), (1034, (NX + 1.47, -0.2, 1.12), (NX + 1.5, 1.0, 1.08))])
light(s, T_N)
# ---- R19 (1028-1112) WHIP 'Year after year, books stayed the number one gift': the shop, calendars flip 1946-1963, the counter stack
#      grows, customers come and go; the drone backs toward the door ----
s = 'R19'; r = S(s)
bs = char_on('R19_bookseller', 'teacher', s, (AX + 0.4, 2.0, 0), r, 'proud', arms=('arm', 'arm_songbook')); faces(bs, [(1028, 'proud'), (1070, 'happy')]); COMBOS += [(bs, 1040, 'wave_hello', 1, 'happy'), (bs, 1080, 'tilt_talk', -1, 'proud')]
c1 = char_on('R19_fishwife', 'fishwife', s, (AX - 0.8, 0.6, 0.02), r, 'happy', arms=('arm', 'arm_songbook')); faces(c1, [(1028, 'happy')]); walkseg(c1, 1040, 1100, 'walk', (-0.2, -1.0), 'happy')
c2 = char_on('R19_sailor', 'sailor', s, (AX + 1.6, 0.2, 0.02), r, 'grin', arms=('arm', 'arm_songbook')); faces(c2, [(1028, 'grin')]); COMBOS += [(c2, 1060, 'laugh_bob', 1, 'grin')]
for j, y_ in enumerate((1946, 1951, 1957, 1963)): vis(CALS_A[y_], [(1028 + j * 21, 1028 + j * 21 + 20)])
for j, b_ in enumerate(BSTACK): kscale(b_, 1028, (1.0, 1.0, 1.0))
path(s, [(1028, (AX - 1.6, -1.4, 1.6), (AX + 0.2, 2.0, 1.45)), (1112, (AX - 1.7, -2.6, 1.5), (AX - 0.9, 0.5, 1.3))])
light(s, T_A)
# ---- R20 (1113-1168) 'Even the fisherman's kids got one.': out through the door into the day lane; his two kids run out with books
#      past the frowning fisherman (TRACK) ----
s = 'R20'; r = S(s)
fk1 = char_on('R20_girl', 'girl', s, (AX - 1.75, -2.2, 0.02), r, 'laugh', arms=('arm', 'arm_songbook'), scale=0.84); fk2 = char_on('R20_boy', 'kidS', s, (AX - 1.55, -1.6, 0.02), r, 'grin', arms=('arm', 'arm_songbook'), scale=0.84)
faces(fk1, [(1113, 'laugh')]); faces(fk2, [(1113, 'grin')])
f_ = walkseg(fk1, 1116, 1136, 'jog', (0.0, -1.0), 'laugh'); walkseg(fk1, f_, 1166, 'jog', (-1.0, -0.2), 'laugh')
f_ = walkseg(fk2, 1120, 1140, 'jog', (0.0, -1.0), 'grin'); walkseg(fk2, f_, 1166, 'jog', (-1.0, -0.2), 'grin')
fi = char_on('R20_fisher', 'choirman', s, (AX - 5.2, LANE_Y - 0.2, 0.02), r, 'frown'); faces(fi, [(1113, 'frown'), (1150, 'stunned')]); COMBOS += [(fi, 1146, 'double_take', 1, 'stunned')]
path(s, [(1125, (AX - 1.7, -3.2, 1.45), (AX - 1.6, -0.6, 1.25)), (1140, (AX - 1.5, -6.2, 1.7), (AX - 1.9, -3.4, 1.2)), (1168, (AX - 0.4, -8.6, 1.6), (AX - 3.4, LANE_Y + 0.4, 1.2))])
light(s, T_SUNV)
# ---- R21 (1169-1200) 'But here's the thing.': QUICK PIVOT to the bookseller in his doorway, close; he turns to camera ----
s = 'R21'; r = S(s)
bs = char_on('R21_bookseller', 'teacher', s, (AX - 1.7, -2.95, 0.02), r, 'smug'); faces(bs, [(1169, 'neutral'), (1176, 'smug')]); look(bs, 1172, 'smug', 0)
path(s, [(1180, (AX - 1.45, -4.6, 1.62), (AX - 1.7, -2.95, 1.55)), (1200, (AX - 1.5, -4.45, 1.6), (AX - 1.7, -2.95, 1.55))])
light(s, T_SUNV)
# ---- R22 (1201-1258) 'It was not just a love of stories.': he shrugs in the doorway, a question mark pops; the drone eases in ----
s = 'R22'; r = S(s)
bs = char_on('R22_bookseller', 'teacher', s, (AX - 1.7, -2.95, 0.02), r, 'skeptical'); faces(bs, [(1201, 'skeptical'), (1236, 'smug')]); COMBOS += [(bs, 1206, 'look_back_shrug', 1, 'skeptical')]
fxcard('R22_q', 'fx_q', (AX - 1.05, -3.55, 2.15), 1210, 22, 0.32, C(s), grow=1.25, rise=0.06)
path(s, [(1258, (AX - 1.55, -4.15, 1.6), (AX - 1.7, -2.95, 1.55))])
light(s, T_SUNV)
# ---- R23 (1252-1336) WHIP back to the quay, 'Back then, almost everything from abroad was held back': the officer blocks the toy crates ----
s = 'R23'; r = S(s)
cu = char_on('R23_customs', 'gent', s, (WX + 0.9, 1.2, 0.02), r, 'smug'); faces(cu, [(1252, 'smug'), (1300, 'skeptical')]); COMBOS += [(cu, 1270, 'cross_arms_huff', -1, 'skeptical'), (cu, 1310, 'akimbo_scold', 1, 'smug')]
sa = char_on('R23_sailor', 'sailor', s, (WX - 2.6, 1.0, 0.02), r, 'sigh'); faces(sa, [(1252, 'neutral'), (1290, 'shock')]); walkseg(sa, 1290, 1334, 'walk_stroll', (-1.0, 0.3), 'shock')
path(s, [(1252, (WX - 3.6, -4.4, 2.1), (WX - 0.6, 2.2, 1.4)), (1336, (WX - 0.8, -3.0, 1.8), (WX + 0.9, 1.8, 1.3))])
light(s, T_SUNW)
# ---- R24 (1337-1400) 'but the rules for paper were looser than the rest': he waves the paper rolls through (green check), one rolls off ----
s = 'R24'; r = S(s)
cu = char_on('R24_customs', 'gent', s, (WX + 0.9, 1.2, 0.02), r, 'content'); faces(cu, [(1337, 'content'), (1360, 'happy')]); COMBOS += [(cu, 1350, 'wave_hello', 1, 'happy'), (cu, 1378, 'turn_and_point', 1, 'happy')]
fxcard('R24_ok', 'fx_check', (WX + 1.5, 2.4, 1.5), 1356, 22, 0.45, C(s), grow=1.3)
p0 = tuple(PROLLS[0].location); kloc(PROLLS[0], 1366, p0); kloc(PROLLS[0], 1400, (p0[0], p0[1] - 2.4, p0[2])); krot(PROLLS[0], 1366, (0, 0, 0)); krot(PROLLS[0], 1400, (math.radians(-300), 0, 0))
path(s, [(1400, (WX + 1.6, -1.6, 1.4), (WX + 1.0, 2.2, 0.9))])
light(s, T_SUNW)
# ---- R25 (1394-1450) WHIP to the print shop, 'Paper could still get in': the paper roll rolls in through the door to the press ----
s = 'R25'; r = S(s)
pt = char_on('R25_printer', 'organbuilder', s, (GX + 0.55, 1.05, 0), r, 'surprise'); faces(pt, [(1394, 'surprise'), (1428, 'grin')]); COMBOS += [(pt, 1426, 'lean_reach', -1, 'grin')]
p0 = (GX - 1.9, -3.6, 0.35); kloc(PROLL, 1394, p0); kloc(PROLL, 1428, (GX - 0.9, 0.3, 0.35)); krot(PROLL, 1394, (0, 0, 0)); krot(PROLL, 1428, (math.radians(-420), 0, 0))
PROLL.rotation_euler = (0, 0, math.radians(-14)); vis(PROLL, [S('R25'), S('R26')])
path(s, [(1394, (GX + 1.5, -2.2, 1.7), (GX - 1.6, -1.0, 0.5)), (1450, (GX + 0.8, -1.6, 1.6), (GX + 0.2, 1.6, 1.1))])
light(s, T_G)
# ---- R26 (1451-1505) 'so books took over Christmas': the press spits books, the drone dives over the stack and flies backward out the
#      door - into today ----
s = 'R26'; r = S(s)
pt = char_on('R26_printer', 'organbuilder', s, (GX + 0.55, 1.05, 0), r, 'happy'); faces(pt, [(1451, 'happy'), (1480, 'proud')]); COMBOS += [(pt, 1456, 'victory_up', 1, 'happy')]
for j, o_ in enumerate(CATS_G): vis(o_, [(1451 + j * 5, 1505)])
for k, ro in enumerate(ROLL): krot(ro, 1451, (0, 0, 0)); krot(ro, 1505, (math.radians(900 * (1 if k else -1)), 0, 0))
path(s, [(1470, (GX - 0.6, 0.25, 1.55), (GX - 0.8, 1.45, 0.9)), (1490, (GX - 1.9, -2.4, 1.5), (GX - 1.0, 1.0, 1.0)), (1505, (GX - 1.9, -4.2, 1.6), (GX - 1.7, -1.0, 1.2))])
light(s, T_G)
# ---- R27 (1506-1600) 'Today, the day that list lands is the day the holidays start': night market today, lights pop on (relight),
#      the drone TRACKS a crowd carrying books along the stall ----
s = 'R27'; r = S(s)
CROWD = []
for nm, kd_, x_, dy_, fc0, st_ in (('w1', 'singerW', VX + 5.2, 0.4, 'happy', 'walk_stroll'), ('m1', 'singerM', VX + 6.4, -0.2, 'open_smile', 'walk'), ('a1', 'archivist', VX + 7.6, 0.5, 'content', 'walk_stroll'),
                                  ('t1', 'teen', VX + 4.0, -0.4, 'grin', 'walk'), ('p1', 'postman', VX + 8.8, 0.1, 'smile', 'walk_stroll')):
    ch_ = char_on(f'R27_{nm}', kd_, s, (x_, LANE_Y + dy_, 0.02), r, fc0, arms=('arm', 'arm_songbook')); faces(ch_, [(1506, fc0)]); walkseg(ch_, 1512, 1598, st_, (-1.0, 0.0), fc0); CROWD.append(ch_)
path(s, [(1530, (GX - 3.0, -7.4, 2.2), (VX + 4.6, -4.2, 1.4)), (1600, (VX + 2.6, -8.4, 1.8), (VX + 1.6, -4.4, 1.3))])
light(s, T_SUNV)
# ---- R28 (1601-1710) PAYOFF 'and they call it the Christmas book flood. Not bad for homework.': the stall, the 1944 cover framed, a kid
#      holds a book up by the poster; the drone settles on the poster ----
s = 'R28'; r = S(s)
gl = char_on('R28_girl', 'girl', s, (EZX - 0.75, EZY - 0.15, 0.02), r, 'happy', arms=('arm', 'arm_songbook'), scale=0.84); faces(gl, [(1601, 'happy'), (1640, 'laugh')]); COMBOS += [(gl, 1612, 'victory_up', 1, 'laugh')]
tn = char_on('R28_teen', 'teen', s, (EZX + 0.95, EZY - 0.05, 0.02), r, 'grin', arms=('arm', 'arm_songbook')); faces(tn, [(1601, 'grin'), (1650, 'laugh')]); COMBOS += [(tn, 1630, 'laugh_bob', -1, 'laugh')]
path(s, [(1640, (EZX + 0.1, EZY - 1.95, 1.4), (EZX, EZY, 1.2)), (END, (EZX, EZY - 1.55, 1.2), (EZX, EZY, 1.18))])
light(s, T_SUNV)
