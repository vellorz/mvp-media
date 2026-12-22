# contacts.py OUT.json: which hand holds what, and when, in the version 2 acting of S19-S20 (hand h3-1 / h31, side as in the rig)
import json, sys
E = []
def c(shot, ch, side, prop, a, b, kind='hold', **k): E.append(dict(shot=shot, char=ch, hand='h3%d' % side, prop=prop, grab=a, release=b, kind=kind, **k))
c('S19', 'S19_shopman', -1, 'S2_bigoven2_door', 1366, 1383, 'pull', handle='S2_bigoven2_handle')
c('S19', 'S19_baker1', -1, 'S19_logs', 1357, 1398)
c('S19', 'S19_baker2', 1, 'S19_peel', 1357, 1398)
c('S20', 'S20_shopman', -1, 'recipe_S20', 1399, 1407); c('S20', 'S20_shopman', 1, 'S2_ironbox_lid', 1399, 1407)
c('S20', 'S20_shopman', 1, 'S20_key_pocket', 1462, 1468)
c('S20', 'S20_baker1', -1, 'S20_rollpin', 1455, 1508); c('S20', 'S20_baker3', -1, 'S20_tray', 1481, 1508)
OWN = [dict(hand='S20_pov_handL', prop='recipe_S20', grab=1408, release=1419), dict(hand='S20_pov_handR', prop='S2_ironbox_lid', grab=1408, release=1425), dict(hand='S20_pov_handR', prop='BOX_hasp', grab=1427, release=1429),
       dict(hand='S20_pov_handL', prop='BOX_lock_body', grab=1426, release=1461), dict(hand='S20_pov_handR', prop='BOX_lock_body', grab=1432, release=1434), dict(hand='S20_pov_handR', prop='BOX_key', grab=1436, release=1450)]
SOUND = dict(oven_grip=1366, oven_door=[1370, 1382], heat_whoosh=1382, lid_shut=1425, hasp=1429, lock_hooked=1432, lock_snap=1434, key_in=[1438, 1440], key_turn=[1440, 1444], key_out=[1444, 1447], soot_puff=1387, cord_rub=[1462, 1467], lock_drop=1451, lock_tug=[1453, 1456], lid_pat=[1457, 1460], key_under_apron=1468, baker_steps=dict(A=[1458, 1480], B=[1468, 1492], C=[1481, 1501]))
json.dump(E, open(sys.argv[1], 'w'), indent=1); json.dump(dict(own_view=OWN, sound=SOUND), open(sys.argv[1].replace('.json', '.extra.json'), 'w'), indent=1)
