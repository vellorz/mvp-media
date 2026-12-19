# Trace 24: walk in video 24_aD73kaL_PtY, f732-755 (pedestrian in a purple tracksuit beside the sheriff car)

Measurer: trace_24. Source is 1080x1920 at 30 fps, using 0-based decoded frame index (I checked that index 740 matches the ffmpeg frame numbering).
Every number is labelled **MEASURED** (read off pixels: an automatic fit, or by eye on 2x gridded crops, about ±4 px) or **INFERRED** (derived from measured numbers, or an interpretation).
**HW = 136 px** (head width, MEASURED. The Hough circle diameter is 132-139 across all 24 frames. The chin sits at Hough-centre +66, which I confirmed on a 2x crop of f744. The cap hides the top of the head.)

The shot runs f731 (cut in) to about f771. The clean walk is **f732-752**. From f753 the camera tilts and pushes in on the car (the background moves -3, -10, -20 px in y), and at about f758 the walker leaves the frame at the bottom.

## Findings first
1. **Step = 10 frames, cycle = 20 frames (0.67 s, 3 steps/s).** MEASURED. Contacts: far foot at about f732.5, near foot at about f742.5, far foot again at about f752.5 (each ±1).
2. **Animated on ones.** Every frame is a new drawing, so there are 20 distinct poses per cycle. MEASURED: the body difference between consecutive frames, aligned on the head, is never close to 0. The limbs are smooth bendy curves (probably a rigged or tweened look), not boiled drawings (INFERRED).
3. **Big, asymmetric head bob: 56 px peak to peak = 0.41 HW.** MEASURED. The head is highest (y 1071-1074) at or just after the passing pose (f739-740, f750-751). It drops 56 px in **3 frames** (f740 to f743), is lowest at **contact +1 frame** (f743-744, y 1128), then rises slowly over 6-7 frames. Head, torso and hips move together as one rigid unit (torso top 1141 to 1203). Caveat: the shot starts at f732 near a far-foot contact but the head is not low there (y 1088). The only complete measured dip is the near-foot one at f743. The second dip (f754-755) is confounded by the camera tilt.
4. **Torso is upright.** Tilt is 0-2° (MEASURED, from the midline of the purple mask), with no visible lean or roll per step. It is a rigid bean shape about 75x128 px = **0.55 x 0.94 HW**. The head sits directly on top of it with no neck. Height from head top to sole is about 2.9 HW (INFERRED from head centre - HW/2 to the ground line).
5. **Legs are noodle lines with no drawn knee joint.** MEASURED. Hip to ankle is about **160 px = 1.18 HW**. The stance leg is an almost straight line with a slight bow (≤8 px). The swing leg is a soft curve bent about 50-60° at a "knee" that is a bulge, not a corner (f735: hip 855,1290, bulge 865,1350, ankle 942,1401). The only sharp corner is at the **ankle**.
6. **Feet are short straight strokes** the same thickness as the leg, always pointing in the direction of travel (screen-left). Near foot is about **35 px = 0.26 HW**, far foot about 18-25 px = 0.15 HW. On the lifted trailing foot the toe hangs down (ankle 20-27 px above the toe, as if the heel is peeling up). At contact the heel lands first with the toe slightly raised, and the foot then goes flat. MEASURED.
7. **Wide scissor stride.** At contact (f743) the ankles are **222 px = 1.63 HW** apart. The front leg is about 44° from vertical and the rear leg about 40°, so the legs are splayed about 84°. MEASURED.
8. **Foot lift.** The near swing ankle rises about **55 px = 0.40 HW** above its ground line, and the toe clears it by about 30 px = 0.22 HW. The far swing foot rises about 0.2-0.25 HW. MEASURED.
9. **Near and far limbs are coloured differently.** Near limbs are almost black; far limbs are a lighter grey-mauve. The near foot's ground line is about **20 px (0.15 HW) lower** on screen than the far foot's, and the far hip is about 0.2 HW behind the near hip. MEASURED.
10. **Speed.** On screen the walker moves **-9.0 px/f** (MEASURED from the head: 876 to 714 over f732-750). The camera pans so the background moves **+5.4 px/f** (MEASURED with a speed-sign template and phase correlation on the clouds). That puts the speed over the ground at about **14.4 px/f = 0.106 HW/f = 3.2 HW/s**, or about 1.06 HW per step (INFERRED). There is no depth travel: HW stays 132-139 (MEASURED). Contact y creeps down slightly (far foot 1435 to about 1450 by f752), so the path may angle a little toward camera (INFERRED, low confidence).
11. **Feet slide; they are not pinned.** For 1-3 frames after contact a foot stays fixed on screen (f733-734, f743-745). It then moves +9.6 px/f on screen while the background moves +5.4, so a planted foot slides backward over the ground at about 4 px/f (rates MEASURED, interpretation INFERRED). It reads as a slightly "skating" cycle laid over a translating body.
12. **Arms swing opposite to the legs** (MEASURED). The forward arm is bent at the elbow with a **ball hand raised to about chin height**, about 0.5 HW in front of the head centre and 0.4-0.6 HW below it. The back arm hangs and crosses the front of the torso (3/4 view), with the hand at hip level about 1.3-1.4 HW below the head centre. The hand dot is about 10 px (0.07 HW) and arm lines are about 6 px. The raised hand bobs relative to the head at step frequency (55 to 145 px below the head centre) and lags the body's drop (MEASURED).
13. **Facing.** Head and torso are in **3/4 front view turned toward the direction of travel** (left): face features are shifted left and the tracksuit stripes sit on the right side. The walker travels parallel to the image plane. The face is a deadpan look (heavy-lidded eyes, small "o" mouth) that does not change during the walk. MEASURED by eye.

## How ours (ours_v8_S11_f690-713.jpg) differs
I compared against a low-res thumbnail strip, so all of these are INFERRED.
- Ours walks sideways with the **body and face square to camera**. Rick turns the body and head 3/4 into the direction of travel.
- Our legs are **straight rigid sticks**. Rick's are curved noodles: the swing leg bows 50-60° and the only corner is at the ankle.
- Our **stride is short** (feet stay within about 0.5-0.8 HW). Rick's splays to **1.6 HW** between ankles, with the legs about 84° apart at contact.
- Our feet are small blobs or shoes. Rick's feet are **line strokes about 0.26 HW long**, pointing forward, with the toe hanging down when lifted and the heel landing first.
- I see **no head bob** in ours. Rick drops **0.41 HW** in 3 frames at contact and rises slowly.
- Our arms barely move. Rick's forward arm pumps up to **chin height with a bent elbow** and the back arm crosses the body to the hip.
- Our near and far limbs are the same colour. Rick draws the **far limbs lighter** and places the near foot about 0.15 HW lower.
- Ours is very small in frame. Rick's walker is about 3 HW tall at HW=136 px on a 1080-wide frame.

## Second walk in video 24: sheriff stomp, f876-~930 (coarse; LOW confidence)
- He is front-facing and angry, stomping toward camera or nearly in place, while the camera moves. HW is about 340 px (MEASURED by eye on f880).
- Legs are thick, dark, **bowed S-curves "( )"** with **no feet drawn** (rounded tips). The tips are about 265 px = 0.78 HW apart (MEASURED; x about 390-400 and 650-677 at f879-899).
- The legs lift alternately. Tip-y oscillates about 40-50 px (0.13-0.15 HW). The left tip is low at about f884 and f894, so the cycle is about 10 frames (INFERRED, ±2).
- Arms bow outward at his sides with ball hands. The body hardly translates (MEASURED by eye). This is an emotional stomp, not a travelling walk.
- I also checked the green farmer near f141-160 ("runs"). He is too small to trace usefully, so I did not trace him.

## Files
- trace_24.json: per-frame data plus the derived numbers.
- trace_24_annotated_f732-755.jpg: red = near leg and hand, blue = far leg and hand, green ring = planted foot.
- trace_24_paths.jpg: screen-space paths of head and toes drawn on f744.

## Per-frame table (screen px; limbs MEASURED by eye ±4 px; head/torso MEASURED auto)
bg_dx is the x offset of the background speed-sign relative to f740 (camera pan).

| f | head c | HW | torso y | bg_dx | near hip | near knee | near ankle | near toe | near state | far hip | far knee | far ankle | far toe | far state | near hand | far hand |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 732 | 876.5,1088.5 | 132.2 | 1163-1284 | -43 | 868,1290 | 860,1335 | 922,1419 | 887,1424 | lifted (push-off, heel up) | 870,1290 | - | 790,1430 | 775,1431 | contact | 800,1185 | - |
| 733 | 868.5,1089.5 | 132.2 | 1159-1287 | -38 | 867,1292 | 860,1350 | 932,1412 | 897,1422 | lifted | 862,1295 | - | 780,1432 | 767,1436 | planted | - | - |
| 734 | 857.5,1085.5 | 136.6 | 1156-1285 | -32 | 865,1295 | 870,1355 | 939,1407 | 906,1423 | lifted | 857,1297 | - | 780,1432 | 770,1434 | planted | 785,1150 | - |
| 735 | 849.5,1077.5 | 136.6 | 1149-1277 | -27 | 855,1290 | 865,1350 | 942,1401 | 915,1422 | lifted | 850,1290 | - | 787,1430 | 776,1435 | planted (slides back) | - | - |
| 736 | 842.5,1076.5 | 132.2 | 1146-1272 | -22 | 847,1280 | 852,1340 | 931,1399 | 905,1421 | swing | 842,1280 | - | 802,1432 | 785,1435 | planted (slides back) | 765,1150 | - |
| 737 | 838.5,1081.5 | 136.6 | 1144-1270 | -16 | 832,1285 | 830,1340 | 900,1398 | 872,1417 | swing | 830,1285 | - | 812,1432 | 795,1436 | planted (slides back) | - | - |
| 738 | 829.5,1078.5 | 138.8 | 1142-1269 | -11 | 800,1295 | 792,1330 | 852,1399 | 822,1416 | swing (passing) | 815,1285 | 807,1360 | 825,1431 | 807,1436 | planted (slides back) | 750,1150 | - |
| 739 | 813.5,1072.5 | 136.6 | 1141-1267 | -5 | 800,1280 | 764,1340 | 800,1405 | 765,1415 | swing | 812,1280 | 825,1340 | 832,1432 | 815,1435 | planted (slides back) | - | - |
| 740 | 805.5,1071.5 | 136.6 | 1141-1266 | 0 | 772,1297 | 747,1345 | 742,1417 | 707,1429 | swing (reaching) | 817,1280 | - | 842,1435 | 825,1435 | planted (slides back) | 735,1190 | - |
| 741 | 795.5,1095.5 | 138.8 | 1165-1290 | 5 | 787,1297 | - | 695,1430 | 660,1441 | swing (descending) | 802,1300 | 795,1365 | 852,1432 | 835,1435 | planted, heel rising | 745,1235 | - |
| 742 | 787.5,1121.5 | 136.6 | 1189-1315 | 9 | 772,1320 | - | 665,1442 | 629,1446 | contact (heel first) | 795,1325 | 787,1370 | 862,1432 | 845,1435 | push-off | - | 718,1237 |
| 743 | 779.5,1127.5 | 136.6 | 1200-1328 | 18 | 765,1332 | - | 650,1450 | 612,1446 | contact | 792,1335 | 790,1395 | 872,1430 | 855,1432 | push-off | 752,1308 | 705,1225 |
| 744 | 771.5,1127.5 | 134.4 | 1203-1322 | 21 | 752,1332 | - | 645,1452 | 607,1442 | planted | 785,1335 | 795,1400 | 882,1427 | 865,1432 | toe-off | 765,1315 | 695,1205 |
| 745 | 761.5,1118.5 | 136.6 | 1190-1322 | 27 | 750,1327 | - | 645,1457 | 607,1445 | planted | 777,1330 | 790,1395 | 890,1422 | 872,1432 | lifting | 770,1305 | 690,1182 |
| 746 | 752.5,1105.5 | 136.6 | 1177-1308 | 32 | 745,1312 | - | 652,1457 | 617,1446 | planted (slides back) | 775,1312 | - | - | - | lifted (out of crop, behind) | 760,1280 | 680,1160 |
| 747 | 743.5,1095.5 | 136.6 | 1172-1296 | 37 | 735,1305 | - | 662,1456 | 627,1452 | planted (slides back) | 765,1305 | - | - | - | lifted (behind) | 755,1280 | 670,1150 |
| 748 | 732.5,1086.5 | 138.8 | 1157-1286 | 43 | 725,1295 | - | 672,1455 | 637,1454 | planted (slides back) | 750,1290 | - | 845,1415 | 827,1422 | swing | 740,1270 | 660,1147 |
| 749 | 727.5,1078.5 | 132.2 | 1150-1280 | 48 | 720,1300 | - | 682,1454 | 647,1452 | planted (slides back) | 732,1295 | 725,1345 | 792,1410 | 775,1417 | swing | 715,1260 | 645,1155 |
| 750 | 714.5,1074.5 | 138.8 | 1147-1278 | 54 | 705,1295 | - | 692,1452 | 657,1452 | planted (slides back) | 717,1290 | - | 737,1417 | 720,1421 | swing (passing) | 690,1253 | 635,1175 |
| 751 | 705.5,1074.5 | 138.8 | 1147-1269 | 59 | 700,1285 | - | 702,1452 | 667,1452 | planted (slides back) | 695,1290 | 665,1350 | 677,1430 | 660,1435 | swing (reaching) | 680,1230 | 635,1200 |
| 752 | 696.5,1082.5 | 138.8 | 1154-1284 | 65 | 690,1300 | 682,1360 | 712,1454 | 677,1455 | planted, heel about to rise | 687,1305 | - | 630,1447 | 611,1450 | descending | - | 635,1230 |
| 753 | 690.5,1106.5 | 138.8 | 1174-1306 | 71 | - | - | 725,1457 | 687,1459 | heel rising (camera starts tilt) | 680,1315 | - | 600,1460 | 582,1464 | contact | - | - |
| 754 | 675.5,1116.5 | 134.4 | 1185-1322 | 79 | - | - | 735,1461 | 697,1467 | lifting (camera tilt -10px) | - | - | 585,1475 | 565,1479 | planted (camera tilt) | - | - |
| 755 | 671.5,1115.5 | 138.8 | 1191-1334 | 88 | - | - | 747,1469 | 710,1480 | lifting (camera tilt -20px) | - | - | - | 555,1492 | planted (camera tilt) | - | - |
