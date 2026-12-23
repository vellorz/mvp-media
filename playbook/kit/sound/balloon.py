import sys; from sndkit import *
import os
L = Lay(space=.42); H, C, d, k, steps = L.H, L.C, L.d, L.k, L.steps; T = [L.d]
# p01 basket and jump
d('det_wobble_1', 8, -15); d(CL, 20, -16); d(SW, 52, -12); H('A/creak.mp3', 65, -5, max_s=.8, fade=.4); C('lay_debris_0', 66, -16); d('put_down_wood_3', 67, -12); k('det_wobble_0', 80, -14, max_s=.5); d('page_1', 98, -14); d('det_wobble_2', 108, -16)
# p02 rifles
for i, f in enumerate((127, 131, 135, 139, 143, 147)): d(['grab_1', 'det_lock_1', 'click_switch_1', 'door_latch_2', 'grab_2', 'det_lock_3'][i], f, -12 - (i % 3), pan=(-.4 + .16 * i), max_s=.25)
H('big_bonk_2', 168, -4, max_s=.7); C('lay_clatter_1', 169, -14); d('det_rattle_2', 173, -14)
# p03 model city, carrot
k('A/train.mp3', 200, -10, max_s=.7); d('lay_fire_1', 190, -18, max_s=.5); d('A/train.mp3', 216, -14, max_s=.4); d('det_wobble_1', 218, -13); d('lay_fire_2', 246, -18, max_s=.5); d(CL, 258, -17)
d('det_chime_3', 270, -17, max_s=.6); d('pop_expression_2', 286, -14); d('lay_bite_0', 301, -13, max_s=.25)
# p04 calendar, thought
d('page_1', 311, -14); d('paper_slide_3', 319, -14); H('thud_book_1', 329, -7, max_s=.35); C('lay_whip_1', 329, -15); d('pop_bubbly_1', 338, -10); k('big_reveal_1', 368, -17, align='start', max_s=1.1, fade=.7); d('det_chime_0', 392, -17, max_s=.7); d('put_down_wood_7', 428, -13); d('det_chime_2', 438, -18, max_s=.5)
# p05 general: stamp picked up, inked, pressed, put down, pass slid off
steps(445, 466, 6); d(CL, 462, -14); d('det_wobble_3', 480, -15); d(CL, 495, -16); d('pop_expression_1', 511, -15); d('put_down_wood_3', 524, -9, keep=1, max_s=.25); d(SW, 531, -14); H('impact_wood_1', 537, -5, max_s=.4); C('lay_iron_1', 537, -17); d('put_down_wood_7', 549, -11, keep=1, max_s=.25); d('paper_slide_3', 566, -11, keep=1); d(SW, 573, -14); k('big_whoosh_2', 582, -14, max_s=.4); H('impact_head_wood_1', 589, -7, max_s=.35)
# p06 telescope box, rope
d(CL, 608, -16); H('big_door_1', 625, -9, max_s=.4); d('put_down_wood_3', 632, -13); d('det_wobble_0', 640, -13); d('press_whisk_metal_3', 648, -17); k('A/drag.mp3', 664, -13, max_s=.4); d('drop_cloth_cloth_2', 676, -13); steps(691, 714, 6, -15); d('page_1', 719, -12); d('pop_expression_3', 728, -15)
# p07 never flown, lift, volleys, hat
d('pop_expression_1', 757, -16); d('page_1', 771, -12); d('paper_slide_3', 781, -13); d('pop_expression_4', 792, -15); d('lay_whip_2', 824, -13); d('lay_whip_1', 829, -10); d('lay_whip_3', 833, -12); H('big_whoosh_1', 838, -8, max_s=.6, fade=.4); d('A/creak.mp3', 842, -12); d('A/wind.mp3', 846, -14, max_s=.6)
for f, n, db in ((866, 'A/musket1.mp3', -4), (885, 'A/musket2.mp3', -6), (906, 'A/musket3.mp3', -3)): H(n, f, db, max_s=.9, fade=.6); L.a('lay_boom_3', f - .8, -15 + L.hero, max_s=.25, lp=700, hp=90)
for f in (869, 889, 910): d('lay_clatter_%d' % (f % 3), f + 2, -17)
d(SW, 929, -14); d(CL, 937, -14); d('pop_bubbly_2', 952, -7)
# p08 ocean, crash
H('A/wind.mp3', 966, -11, max_s=.9, fade=.4); d('A/creak.mp3', 980, -14); d(SW, 1006, -12); d('paper_slide_3', 1012, -15); d('A/wind.mp3', 1018, -14, max_s=.6)
H('big_gate_3', 1043, -3, max_s=.9, fade=.6); C('lay_debris_0', 1043, -12); d(SW, 1045, -13); H('A/hay1.mp3', 1051, -4, max_s=1.0, fade=.6); d('drop_cloth_cloth_0', 1065, -11)
# p09 farmers, chicken
k('det_run_0', 1080, -12, align='start', max_s=1.05); d('A/hay2.mp3', 1100, -18, max_s=.4); d('det_rattle_1', 1113, -13); d('pop_expression_2', 1127, -14); steps(1132, 1150, 6, -16); H('put_down_tray_metal_2', 1152, -8, max_s=.5); d('det_chime_1', 1156, -15, max_s=.7); d(SW, 1153, -14); d('lay_fire_1', 1166, -18, max_s=.4); d(CL, 1172, -13)
# p10 train, ship, hill
k('A/train.mp3', 1190, -9, max_s=.7); H('big_bite_1', 1196, -9, max_s=.4); k('A/ship.mp3', 1212, -8, max_s=.7); d('A/drag.mp3', 1220, -13, max_s=.4); d('put_down_wood_7', 1229, -12)
for i, f in enumerate((1241, 1264, 1287)): k('A/drag.mp3', f, -13 - i, align='start', max_s=.5)
steps(1232, 1311, 8, -16); k('A/pigeon.mp3', 1311, -13, max_s=.8); d('put_down_wood_3', 1326, -12); d(CL, 1332, -14)
# p11 eclipse and cloud
for f in (1339, 1345, 1351, 1357): d('click_switch_1', f, -16, max_s=.12)
d(SW, 1353, -14); k('big_reveal_2', 1366, -15, align='start', max_s=1.0, fade=.7); d('det_chime_3', 1384, -18, max_s=.6); H('big_whoosh_3', 1414, -11, max_s=.5); H('big_dough_1', 1430, -5, max_s=.5); d('det_wobble_3', 1434, -12, max_s=.5); d('det_bubble_1', 1448, -13)
d('pop_bubbly_3', 1465, -11); d('pop_expression_4', 1479, -14); d('A/pigeon.mp3', 1487, -17, max_s=.4)
# p12 2027
d('click_switch_1', 1504, -15); d(CL, 1520, -16); d('det_coins_0', 1534, -19, max_s=.3); d(CL, 1548, -15); H('big_reveal_3', 1562, -7, max_s=1.1, fade=.7); k('A/crowd.mp3', 1574, -13, max_s=.8); d('big_whoosh_2', 1597, -14, max_s=.3); d('pop_bubbly_1', 1605, -11)
# p13 station
d('lay_bite_0', 1624, -14, max_s=.25); d(SW, 1639, -14); d('pop_expression_1', 1652, -14); d('det_wobble_2', 1668, -16); d(SW, 1690, -14); d('det_rattle_2', 1700, -15); k('A/pigeon.mp3', 1707, -10, max_s=.9); H('big_door_2', 1710, -10, max_s=.4)
# p14 writer
for i, f in enumerate((1728, 1736, 1745, 1754)): d(['paper_slide_3', 'page_1'][i % 2], f, -14)
H('big_scroll_3', 1766, -9, max_s=.5); d('det_chime_1', 1768, -14, max_s=.8); d('page_1', 1782, -15); d('paper_slide_3', 1797, -15); d(CL, 1812, -16)
d('det_wobble_1', 1832, -14); d('A/creak.mp3', 1846, -16, max_s=.4); d('big_whoosh_1', 1869, -12, max_s=.3)
H('thud_book_1', 1896, -4, max_s=.45); C('impact_wood_1', 1896, -14); L.a('lay_boom_3', 1895.3, -14 + L.hero, max_s=.25, lp=700, hp=90); d(CL, 1912, -15); k('A/crowd.mp3', 1932, -11, max_s=.9); steps(1930, 1950, 5, -16, WOOD); d('page_1', 1958, -14); d('paper_slide_3', 1968, -14); d('page_1', 1976, -15); H('A/flash.mp3', 1990, -7, max_s=.7); d('A/crowd.mp3', 2001, -15, max_s=.5)
# p15 poster and cloud
d(SW, 2016, -15); d('det_chime_2', 2026, -14, max_s=.8); d('pop_bubbly_2', 2046, -10); k('A/rain.mp3', 2055, -10, align='start', max_s=1.0, fade=.4); d('pop_expression_3', 2064, -14); d('det_bubble_2', 2076, -13)
if __name__ == '__main__':
    go(W + 'A/mix/' + os.environ.get('NAME', 'v3'), os.environ.get('VO', '/home/user/vo/vo.wav'), 2094 / 30, W + 'A/mus1.mp3', L, bed_eq=[[40, 2]] + BX[1:], pm=dict(ceil=-1.9, lim_trim=.2, bass_move=.1, bass_db=-1.5, sheen_db=3.5))
