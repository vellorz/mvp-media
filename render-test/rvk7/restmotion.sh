#!/bin/bash
# Rest-shot motion drop-ins (motion thread, Dec 16, full Reykjavik video). Run on each rvk7r_*.blend AFTER the v10 stack + restcards.
#   restmotion.sh BLENDER X.blend ASSETDIR    (ASSETDIR holds held_book_open/held_book_open.blend from asset-lib/ownbuilt/ownbuilt.py)
B=$1; X=$2; A=$3; D=$(dirname "$0")
# 1) readers hold a real open book up in front of them (Rick #03/#23), both mittens on it; the flat readbook card is swapped out
HELD="S17_boy:held_book_open:-1:readbook,S17_fisherman:held_book_open:1:readbook,S17_girl:held_book_open:1:readbook,S23_apprentice:held_book_open:-1:readbook,S26_girl:held_book_open:-1:readbook,S27_fisherman:held_book_open:-1:readbook" \
ARM=read HOLD=0 "$B" -b "$X" -P "$D/heldprop.py" -- "$D/restspans.json" "$A/held_book_open/held_book_open.blend" "$X"
# 2) story beats as hold-and-snap arm poses (snap 3 f, dead hold), timed on the narration words (vo_v2_narrator690)
BEATS="S02_bookseller:34-70:-:palm_up,S15_kid:948-970:tada:tada,S15_girl:950-972:tada:tada,S15_teen:952-972:palm_up:tada,S15_kid:978-1005:chest:chest,S15_girl:980-1005:clasp:clasp,S15_teen:983-1005:chest:hip,S19_bookseller:1176-1200:-:point,S19_bookseller:1225-1255:clasp:clasp,S20_customs:1313-1335:out_hip:hip,S21_customs:1360-1392:-:point,S21_customs:1398-1440:hip:palm_up,S23_printer:1472-1505:tada:tada,S24_kid:1544-1560:tada:tada,S26_grandma:1646-1668:tada:tada,S26_kid:1648-1670:tada:palm_up" \
SNAP=3 "$B" -b "$X" -P "$D/beatpose.py" -- "$X"
# 3) QA (capture REST_QA_v10) fixes: stamp held while it moves (GRIP), long eased moves -> held poses (S03, S17 c2), standing kids'
#    body dips/leans calmed (BOB)
BEATS="S21_customs:1385-1444:-:grab=O_stamp,S03_bookseller:134-165:hip:palm_up,S03_shopkeeper:146-182:out_hip:out_hip,S17_c2:1105-1130:clasp:clasp" \
CALM="S15_girl:940-980,S15_kid:940-980,S17_boy:1130-1150,S17_girl:1130-1160,S02_girl:90-115,S26_kid:1640-1672" \
SNAP=3 "$B" -b "$X" -P "$D/beatpose.py" -- "$X"
