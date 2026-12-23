import sys; from sndkit import *
import os
L = Lay(space=.44); H, C, d, k, steps = L.H, L.C, L.d, L.k, L.steps
# p01 bars, corridor
k('B/bars.mp3', 3, -7, align='start', max_s=.9); d('A/hay2.mp3', 14, -16, max_s=.4); H('big_gate_3', 30, -7, max_s=.6); d('det_rattle_2', 40, -14); k('B/bars.mp3', 47, -12, align='start', max_s=.5)
d(SW, 66, -14); d('det_wobble_1', 76, -14); d('drop_cloth_cloth_2', 88, -13); d('det_wobble_2', 100, -14); H('impact_head_wood_1', 112, -9, max_s=.35); d(CL, 121, -15)
# p02 fame, door
k('A/crowd.mp3', 134, -13, max_s=.8); d('det_coins_0', 150, -17, max_s=.35); d('pop_expression_2', 162, -14); steps(163, 186, 7, -17); d('page_1', 176, -14)
H('big_door_1', 197, -8, max_s=.45); d(CL, 206, -15); d('pop_expression_1', 218, -15); d('put_down_wood_3', 234, -12); d('det_chime_3', 246, -18, max_s=.4)
# p03 coat
d('drop_cloth_cloth_0', 262, -13); H('pop_bubbly_2', 275, -8, max_s=.25); d('det_coins_0', 292, -9, max_s=.35); d('det_coins_0', 301, -15, max_s=.25); d('det_wobble_3', 288, -15); d(SW, 303, -14); steps(305, 324, 7, -17); d('pop_expression_4', 314, -15)
# p04 tune, canal
d('det_chime_2', 333, -13, max_s=.5); d('det_chime_0', 345, -14, max_s=.5); d('lay_whip_2', 352, -13); H('pop_bubbly_2', 362, -8, max_s=.3); d('det_chime_1', 372, -15, max_s=.5)
steps(381, 474, 9, -16); k('B/ducks.mp3', 398, -13, align='start', max_s=.8); d('det_chime_3', 418, -16, max_s=.5); k('B/ducks.mp3', 440, -15, align='start', max_s=.6); d('det_chime_2', 460, -17, max_s=.5)
# p05 night town
steps(476, 492, 7, -17); k('B/growl.mp3', 503, -5, align='start', max_s=1.0, fade=.4); d('pop_expression_1', 522, -15); d(CL, 534, -16); d('put_down_wood_7', 545, -14); d('pop_expression_3', 554, -14)
# p06 windows, dinner
steps(562, 578, 6, -16); H('big_dough_1', 586, -8, max_s=.4); steps(596, 606, 5, -16); H('big_dough_1', 611, -10, max_s=.35)
d('put_down_tray_metal_2', 634, -16, max_s=.3); d('lay_bite_0', 650, -14, max_s=.25); d('A/wind.mp3', 662, -18, max_s=.35); d('lay_bite_0', 678, -15, max_s=.25); d('pop_expression_2', 696, -12); d('put_down_wood_3', 710, -12); d('drop_cloth_cloth_2', 717, -17); H('big_whoosh_3', 717, -8, max_s=.45); C('lay_iron_1', 723, -16)
# p07 grab, p08 announce
steps(731, 746, 6, -15); H('big_whoosh_2', 749, -8, max_s=.4); d('drop_cloth_cloth_2', 753, -11); d('det_run_0', 755, -15, align='start', max_s=.4)
d(CL, 768, -15); H('pop_bubbly_1', 781, -9, max_s=.3); d('det_bubble_1', 792, -15)
# p09 guard, portrait
d(CL, 806, -15); d('A/creak.mp3', 818, -17, max_s=.3); d('pop_expression_4', 832, -15); d('drop_cloth_cloth_0', 846, -13); d('drop_cloth_cloth_2', 852, -14)
d(CL, 862, -16); d(SW, 878, -13); H('put_down_wood_7', 885, -9, max_s=.35); d('pop_expression_1', 903, -14); d('drop_cloth_cloth_0', 913, -14); d('det_wobble_0', 922, -13)
# p10 jail
H('A/hay1.mp3', 937, -7, max_s=.6); H('B/gate.mp3', 940, -2, max_s=1.0, fade=.6); L.a('lay_boom_3', 939.3, -13 + L.hero, max_s=.25, lp=700, hp=90); k('B/keyturn.mp3', 951, -7, max_s=.5); d('det_lock_3', 960, -14)
for f in (976, 998, 1016, 1036): H('big_gate_3', f, -9, max_s=.4)
k('B/cat.mp3', 1000, -11, align='start', max_s=1.1, fade=.4) if os.path.exists(W + 'B/cat.mp3') else None; d('click_switch_1', 984, -13); d('click_switch_1', 1008, -14); d('A/pigeon.mp3', 1026, -17, max_s=.3)
# p11 white flag, corridor, socks
d('drop_cloth_cloth_2', 1048, -13); d('A/creak.mp3', 1060, -16, max_s=.3); H('big_whoosh_1', 1076, -10, max_s=.45); d(SW, 1086, -14)
steps(1096, 1150, 8, -14); k('A/drag.mp3', 1104, -14, align='start', max_s=.5); k('A/drag.mp3', 1132, -15, align='start', max_s=.5)
k('B/skid.mp3', 1158, -5, align='start', max_s=.8); d('pop_bubbly_3', 1180, -10)
# p12 look, p13 keys
d(CL, 1196, -16); d(SW, 1208, -15); d('det_wobble_1', 1222, -15); k('big_reveal_1', 1236, -10, max_s=.7, fade=.4)
d(CL, 1254, -16); d('det_rattle_1', 1266, -15); H('B/keys.mp3', 1286, -5, align='start', max_s=.7)
# p14 sorry, hat, coach
for f, db in ((1328, -13), (1353, -13)): d('drop_cloth_cloth_0', f, db)
d(SW, 1361, -14); H('big_dough_1', 1371, -11, max_s=.35); d('pop_bubbly_1', 1376, -11)
k('B/coach.mp3', 1384, -9, align='start', max_s=2.0, fade=.6); k('B/ducks.mp3', 1410, -14, align='start', max_s=.8); d(SW, 1436, -15)
# p15 chief
d('pop_expression_3', 1462, -13); d(CL, 1474, -16); d('paper_slide_3', 1484, -13); d('page_1', 1493, -14)
# p16 concert
d(SW, 1512, -14); d(SW, 1528, -14); d('lay_whip_1', 1546, -14); H('big_whoosh_1', 1560, -10, max_s=.5); d('lay_whip_3', 1575, -13)
k('B/violins.mp3', 1600, -8, align='start', max_s=1.1, fade=.4); d('page_1', 1622, -13); d(CL, 1634, -15); 
# p17 turned, applause
steps(1650, 1664, 6, -15); H('big_whoosh_2', 1672, -10, max_s=.35); d('pop_expression_2', 1684, -13)
H('B/applause.mp3', 1698, -5, align='start', max_s=2.2, fade=.8, hp=120); d('lay_whip_2', 1716, -14); d(SW, 1738, -14)
# p18 score, quiet
for i, f in enumerate((1789, 1796, 1803)): d('B/chalk1.mp3', f, -8 - i % 2, keep=1, max_s=.25)
d('pop_expression_4', 1816, -15)
for i, f in enumerate((1832, 1837, 1843, 1848, 1853)): d('B/chalk1.mp3', f, -8 - i % 2, keep=1, max_s=.18)
d('pop_expression_1', 1862, -14); steps(1868, 1880, 6, -14); d('put_down_wood_7', 1889, -11); k('big_reveal_3', 1897, -15, max_s=.4); H('big_bonk_2', 1925, -6, max_s=.5); d('drop_cloth_cloth_0', 1929, -13)
# p19 statue
H('big_scroll_3', 1945, -10, max_s=.5); steps(1955, 1982, 7, -17); k('A/pigeon.mp3', 1962, -13, max_s=.7); d('put_down_wood_3', 1996, -14); d('pop_expression_2', 2006, -13)
# p20 band, sign
d('det_chime_2', 2022, -14, max_s=.7); k('B/ducks.mp3', 2030, -14, align='start', max_s=.6); H('det_rattle_2', 2043, -10, max_s=.35); d('A/creak.mp3', 2050, -13, max_s=.4); H('impact_wood_1', 2079, -7, max_s=.4); d('put_down_wood_3', 2087, -15, max_s=.2); d('B/ducks.mp3', 2084, -13, max_s=.5)
if __name__ == '__main__':
    go(W + 'B/mix/' + os.environ.get('NAME', 'v10'), os.environ.get('VO', '/home/user/voB/vo.wav'), 2095 / 30, W + 'B/mus3.mp3', L, bed_eq=BX[:9] + [[4000, 1.5], [8000, 2.5], [12000, 2.5], [16000, 1]], pm=dict(ceil=-1.9, lim_trim=.2, bass_move=.1, bass_db=-1.5, sheen_db=2.5))
