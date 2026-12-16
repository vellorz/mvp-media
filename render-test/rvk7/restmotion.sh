#!/bin/bash
# Rest-shot motion drop-ins (motion thread, Dec 16, full Reykjavik video). Run on each rvk7r_*.blend AFTER the v10 stack + restcards.
#   restmotion.sh BLENDER X.blend ASSETDIR    (ASSETDIR holds held_book_open/held_book_open.blend from asset-lib/ownbuilt/ownbuilt.py)
# v2 (capture re-probe 2): leanguard default first, S21 stamp hold-and-snap, CALM before beats (one run), beat snap corners
# registered for clipgate JUMP, CALM holds the head pivot too, S03 shopkeeper arm above the counter.
B=$1; X=$2; A=$3; D=$(dirname "$0")
# 0) DEFAULT for every character: soft lean cap 15 deg + body-drop cap .10 HW (no bent floating heads). Idempotent.
"$B" -b "$X" -P "$D/leanguard.py" -- "$X"
# 1) S21 stamp: snap up, hold, snap down (stamp), hold, snap to doc 2, stamp, back OVER the desk then down (no pass through it)
PROPSNAP="O_stamp|1384:1000.35,0.9,0.676|1387:999.85,1.0,0.84|1391:999.85,1.0,0.84|1393:999.85,1.0,0.772|1396:999.85,1.0,0.772|1398:999.85,1.0,0.84|1414:999.85,1.0,0.84|1418:1000.55,1.4,1.11|1423:1000.55,1.4,1.11|1425:1000.55,1.4,1.036|1428:1000.55,1.4,1.036|1430:1000.55,1.4,1.11|1437:1000.55,1.4,1.11|1441:1000.35,0.9,1.11|1444:1000.35,0.9,0.676" \
"$B" -b "$X" -P "$D/propsnap.py" -- "$X"
# 2) readers hold a real open book up in front of them (Rick #03/#23), both mittens on it; the flat readbook card is swapped out
HELD="S17_boy:held_book_open:-1:readbook,S17_fisherman:held_book_open:1:readbook,S17_girl:held_book_open:1:readbook,S23_apprentice:held_book_open:-1:readbook,S26_girl:held_book_open:-1:readbook,S27_fisherman:held_book_open:-1:readbook" \
ARM=read HOLD=0 "$B" -b "$X" -P "$D/heldprop.py" -- "$D/restspans.json" "$A/held_book_open/held_book_open.blend" "$X"
# 3) CALM (standing bodies + heads hold still, runs first inside beatpose) + story beats as hold-and-snap arm poses (snap 3 f,
#    dead hold) timed on the narration words (vo_v2_narrator690); grab = hand rides the stamp
CALM="S03_bookseller:125-183,S03_shopkeeper:125-183,S15_girl:940-1005,S15_kid:940-1005,S15_teen:940-1005,S16_bookseller:1005-1045,S17_fisherman:1105-1135,S20_customs:1305-1340,S24_kid:1510-1561,S17_boy:1130-1150,S17_girl:1130-1160,S17_c2:1095-1140,S02_girl:4-124,S26_kid:1604-1668" \
BEATS="S02_bookseller:34-70:-:palm_up,S03_bookseller:134-165:hip:palm_up,S15_kid:948-970:tada:tada,S15_girl:950-972:tada:tada,S15_teen:952-972:palm_up:tada,S15_kid:978-1005:chest:chest,S15_girl:980-1005:clasp:clasp,S15_teen:983-1005:chest:hip,S17_c2:1105-1130:clasp:clasp,S19_bookseller:1176-1200:-:point,S19_bookseller:1225-1255:clasp:clasp,S20_customs:1313-1335:out_hip:hip,S21_customs:1360-1378:-:point,S21_customs:1385-1444:hip:grab=O_stamp,S23_printer:1472-1505:tada:tada,S24_kid:1544-1560:tada:tada,S26_grandma:1646-1668:tada:tada,S26_kid:1648-1670:tada:palm_up" \
NOD="S27_fisherman:1670-1786:14:4,S02_kid:10-124:16:4" \
SNAP=3 "$B" -b "$X" -P "$D/beatpose.py" -- "$X"
# 4) S03 shopkeeper stands behind the counter (top z 1.0): his arm snaps up in ONE frame (Rick T187 1-f body snaps) so no
#    in-between frame passes through the counter (gate CLIP 144-145 with a 3 f snap)
BEATS="S03_shopkeeper:146-182:-:tada" SNAP=1 "$B" -b "$X" -P "$D/beatpose.py" -- "$X"
