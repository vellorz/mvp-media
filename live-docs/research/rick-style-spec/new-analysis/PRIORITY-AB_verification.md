# PRIORITY A/B verification (independent re-measurement)

Verifier run, 2026-11-19. Own code and own frames; the analyst's folder /root/work/zoom/ab/ was not opened. Scratch, scripts, crops and raw JSON: /root/work/zoom/abverify/ (scripts c1b.py, c1run_rick.py, c1run_bf.py, c2.py, c5c.py; frames f/, sequences seq/; tile sheets s2r*.jpg, s2b*.jpg; overlays ovsheet_rick.jpg, ovsheet_bf.jpg, c2ov_rick.jpg, c2ov_bf.jpg; strips strip_*.jpg; raw c1_*_lsd.json, c2_*.json, c5c.json).
Conventions: Rick frame n at (n)/30 s as given in the brief; BF 0-based, 1440x2560 scaled to 1080x1920 with lanczos. Tolerance used for "confirmed": my value within a factor of 2 of the study's number, or inside the study's stated range, or same direction for yes/no claims.

## Verdict summary

| claim | study | mine | verdict |
|---|---|---|---|
| C1 Rick #21-#25 set-edge ink rare | 2/24 crops | 8/20 frames, 9-11/40 edges have a visible dark line (width median 2 px, 1-9); #22 4/4 frames, #25 2/4, #21 1/4, #23 1/4, #24 0/4 | REFUTE as "rare" (about 40 % of frames; thin 2 px lines; castle masonry and wood account for the strong ones) |
| C1 BF hulls on set edges | 10/10 | 8/10 frames, 10/20 edges (f85 and f972 sky/building silhouettes had none) | CONFIRM (within 1.25x) |
| C1 widths | BF 4-8 px, Rick 2-6 | BF median 7 px (4-15), Rick median 2 px (1-9) | CONFIRM (BF about 3x thicker) |
| C2 Laplacian variance | Rick 142, BF 11, ratio 13x | Rick 74.6, BF 11.05, ratio 6.8x (non-blank patches only: 114.6 vs 23.3, 4.9x) | PARTLY CONFIRM: BF value exact, Rick about half, ratio 1.9x lower, direction firm |
| C2 Canny share | Rick 3.6 %, BF 1.3 %, 2.7x | Rick 2.04 %, BF 0.45 %, 4.6x | PARTLY: Rick within 1.8x, BF 2.9x lower than study, ratio higher |
| C2 downscale not the cause | (study E.7 says it flatters BF) | BF native 133 px patches: Lap median 9.6, Canny 0.0 %; the 1080 version is 1.15x sharper | CONFIRM: downscale is not the cause |
| C2 BF low detail is DOF | study blames f/5.6 DOF | near-focus-plane BF patches Lap 23.3 (n=9), far patches 31.0 (n=4) | NOT SUPPORTED: near-plane surfaces are as flat as far ones, so the cause is texture content, not blur |
| C3 Rick torso 0.8-1.0 H, legs 0.7-1.5 H | | torso 0.72-1.05 (median 0.89), legs 0.93-1.31 (median 1.17); all 6 widest at mid (bean) | CONFIRM |
| C3 BF torso 1.13-1.35 H, legs 0.16-0.36 H, trapezoid | | torso 1.19-1.69 (median 1.23), legs 0.11-0.17, widest at hem in 4 of 5 (mild: hem/top 1.1-1.5; one near-rectangle) | CONFIRM, with corrections (torso can reach 1.7 for the long cop coat; legs are at the low end, below the 0.16 floor) |
| C4 BF elbows 180, torso never leans | | min elbow about 175 deg (+-8) in all 5; torso lean 0-3 deg, one case about 8 deg (f586 right cop) [uncertain: may be card shear/perspective] | CONFIRM within error |
| C4 Rick bends elbows, tilts torsos | | min elbow 50-95 deg (+-15); max torso tilt only about 4-10 deg (+-5) in these standing frames | PARTLY: bends confirmed; large tilts (15-45 deg) not seen in my frames (action poses not sampled) |
| C5 timing | holds 10+, changes 1-3 f; BF eases | Rick still share 77 / 28 / 70 %, longest hold 45 / 11 / 25 f, jumps of 3 to 25 levels in one frame; BF still share 13 / 13 / 0 %, longest hold 6 / 5 / 0 f | CONFIRM (2 of 3 Rick characters; the #22 guard moves continuously but still has 11-frame holds) |

Agreement count: 23 quantitative claims/sub-claims tested; 19 confirmed within the stated tolerance (including those flagged as with-correction); 4 not confirmed: Rick set ink "rare" (2/24 vs my 8/20 frames), BF Canny share 1.3 % (mine 0.45 %), "DOF is the cause of BF flatness" (not supported), Rick large torso tilts (not seen, only <=10 deg).

## What I believe is wrong or overstated in the study
1. "Set-edge ink is rare in #21-#25 (2/24)". In my own frames 8 of 20 show a distinct dark line on a set edge (castle wall top and masonry joints in #22 in 4/4 frames; thin 2 px lines on a bar groove #23, a bench and cloth edge #25, a window frame and sign rim #21). They are thin (2 px median) and dark-brown/navy rather than black, so the study's conclusion (BF's hull is thicker, about 3x) holds, but "rare, so remove hulls" is too strong; "thin (<=3 px), mid-dark, only on some edges" is accurate. The study's crops were centred on the busiest spots, mine on the longest straight edges, so the two samplings differ; neither is unbiased.
2. Rick Laplacian median 142 looks high; my edge-free patches give 75 (115 without blank sky/tent patches). The BF 11 is right. The gap is real but about 5-7x, not 13x.
3. DOF f/5.6 as the main cause: far-background BF patches are not blurrier than near ones (31 vs 23). The surfaces are simply low in content (wallpaper, sidewalks). The study's C8 (reduce DOF) will not fix it alone.
4. BF torso height: the long cop coat measured 1.64-1.69 H (f85, f972), not 1.31; shorter characters (f586, f1088) 1.19-1.23. Visible legs measure 0.11-0.17 H, shorter than the study's 0.16-0.36 (the 0.33 source value is not what renders).
5. BF "0 deg always": the f586 right cop appears to lean up to about 8 deg in frames 3-6 [uncertain, could be perspective on a Z-locked card]; arms are straight in all frames.
6. Rick body tilts of 15-45 deg are not visible in standing frames; they belong to action poses and were not re-tested.

## C1 details: set-edge ink
Method: for each frame I looked at it, drew a hand set-only box (sky-free, character and caption band y 1285-1425 excluded, see overlays), ran cv2 LSD inside the box, took the two longest high-contrast straight segments (positions >=60 px apart; with two boxes, one per box), then sampled a luma profile perpendicular to the segment averaged over 40 px along it (+-26 px). "Literal trough" = min within +-8 px of the strongest gradient at least 15 % below the darker of the side means (windows 9-20 px away) with higher values on both sides. Because shadows, grooves, dark objects and H.264 ringing also satisfy the literal test (Rick 28/40, BF 14/20), the last column is my LOOK decision on a 6x tile (s2r*.jpg, s2b*.jpg): Y = a continuous thin dark stroke following the edge, n = step edge, shadow band or object. Y? = uncertain. Frames: Rick (1-based) #21 150, 600, 750, 1000; #22 150, 420, 780, 1500; #23 250, 500, 800, 1700; #24 120, 400, 650, 1000; #25 100, 420, 700, 1300. BF (0-based) 85, 230, 360, 586, 712, 972, 1088, 1166, 1420, 1650 (S01, S02, S03, S05, S06, S09, S11, S12, S14, S16).

### Rick edges (40)
| edge | midpoint (1080x1920) / segment length px | side levels L/R | min in +-8 px | depth vs darker side | FWHM width px | literal trough (>=15% & local maxima both sides) | LOOK: real dark ink line on the edge? |
|---|---|---|---|---|---|---|---|
| R21_150 #0 | (924,838) len 255 | 244/161 | 59 | 63% | 11 | T | n |
| R21_150 #1 | (650,790) len 211 | 243/58 | 34 | 42% | 1 | T | n |
| R21_600 #0 | (867,1060) len 421 | 74/41 | 8 | 81% | 12 | T | n |
| R21_600 #1 | (871,1253) len 412 | 56/7 | 3 | 64% | 6 | T | n |
| R21_750 #0 | (694,939) len 204 | 122/36 | 6 | 85% | 9 | T | n |
| R21_750 #1 | (476,655) len 151 | 218/112 | 98 | 12% | 5 | - | n |
| R21_1000 #0 | (424,446) len 763 | 96/179 | 37 | 61% | 1 | T | Y |
| R21_1000 #1 | (426,1051) len 283 | 156/62 | 22 | 65% | 2 | T | Y? |
| R22_150 #0 | (955,498) len 80 | 67/235 | 52 | 21% | 13 | T | n |
| R22_150 #1 | (981,247) len 157 | 184/130 | 15 | 88% | 2 | T | Y |
| R22_420 #0 | (766,592) len 331 | 60/109 | 21 | 64% | 9 | T | Y |
| R22_420 #1 | (1027,1556) len 212 | 161/66 | 68 | -4% | - | - | n |
| R22_780 #0 | (379,399) len 100 | 62/104 | 13 | 80% | 2 | T | Y |
| R22_780 #1 | (870,656) len 100 | 69/76 | 12 | 83% | 3 | T | Y |
| R22_1500 #0 | (815,1845) len 360 | 100/163 | 47 | 54% | 1 | T | Y |
| R22_1500 #1 | (955,1188) len 246 | 88/56 | 56 | 1% | 7 | - | n |
| R23_250 #0 | (180,339) len 372 | 125/43 | 35 | 20% | 1 | T | n |
| R23_250 #1 | (184,1683) len 377 | 74/90 | 34 | 54% | 2 | T | n |
| R23_500 #0 | (669,517) len 550 | 122/104 | 2 | 98% | 9 | T | n |
| R23_500 #1 | (117,1647) len 426 | 48/51 | 10 | 78% | 2 | T | Y |
| R23_800 #0 | (943,480) len 269 | 118/58 | 52 | 11% | 1 | - | n |
| R23_800 #1 | (161,1475) len 102 | 169/124 | 110 | 11% | 1 | - | n |
| R23_1700 #0 | (644,1523) len 80 | 192/134 | 124 | 8% | 2 | - | n |
| R23_1700 #1 | (533,1071) len 51 | 184/92 | 56 | 39% | 4 | T | n |
| R24_120 #0 | (821,733) len 196 | 204/93 | 85 | 9% | 2 | - | n |
| R24_120 #1 | (665,807) len 108 | 209/63 | 64 | -2% | - | - | n |
| R24_400 #0 | (328,1664) len 618 | 220/124 | 124 | 0% | 7 | - | n |
| R24_400 #1 | (874,444) len 110 | 223/86 | 44 | 49% | 3 | T | n |
| R24_650 #0 | (397,709) len 321 | 207/169 | 94 | 44% | 4 | T | n |
| R24_650 #1 | (908,708) len 58 | 190/46 | 39 | 16% | 1 | T | n |
| R24_1000 #0 | (134,1184) len 107 | 211/124 | 111 | 10% | 9 | - | n |
| R24_1000 #1 | (340,1117) len 50 | 220/122 | 125 | -2% | - | - | n |
| R25_100 #0 | (661,787) len 206 | 83/29 | 32 | -8% | - | - | n |
| R25_100 #1 | (783,1803) len 100 | 52/30 | 20 | 35% | 13 | T | n |
| R25_420 #0 | (205,1724) len 456 | 86/30 | 24 | 21% | 1 | T | n |
| R25_420 #1 | (160,467) len 117 | 128/70 | 36 | 48% | 12 | T | n |
| R25_700 #0 | (325,524) len 347 | 113/92 | 2 | 98% | 5 | T | Y |
| R25_700 #1 | (265,680) len 55 | 237/94 | 5 | 94% | 8 | T | Y? |
| R25_1300 #0 | (364,260) len 263 | 100/52 | 21 | 59% | 2 | T | Y |
| R25_1300 #1 | (1053,617) len 96 | 65/57 | 24 | 59% | 11 | T | n |

Per video, frames with at least one Y: #21 1/4 (f1000), #22 4/4, #23 1/4 (f500), #24 0/4, #25 2/4 (f700, f1300). Total 8/20 frames, 11/40 edges (9 without the two Y?). Y widths (FWHM) 1,1,2,2,2,2,2,3,5,8,9, median 2 px.

### BF edges (20)
| edge | midpoint (1080x1920) / segment length px | side levels L/R | min in +-8 px | depth vs darker side | FWHM width px | literal trough (>=15% & local maxima both sides) | LOOK: real dark ink line on the edge? |
|---|---|---|---|---|---|---|---|
| B085 #0 | (833,525) len 267 | 190/50 | 38 | 23% | 9 | T | n |
| B085 #1 | (113,1566) len 181 | 127/40 | 33 | 16% | 5 | T | n |
| B230 #0 | (349,433) len 325 | 195/47 | 13 | 73% | 15 | T | Y? |
| B230 #1 | (551,881) len 217 | 245/110 | 108 | 2% | 4 | - | n |
| B360 #0 | (654,842) len 811 | 109/96 | 43 | 55% | 9 | T | n |
| B360 #1 | (477,860) len 775 | 77/54 | 13 | 76% | 9 | T | Y |
| B586 #0 | (855,470) len 504 | 162/62 | 21 | 67% | 5 | T | Y |
| B586 #1 | (450,312) len 672 | 121/114 | 94 | 17% | 13 | T | n |
| B712 #0 | (506,213) len 1021 | 124/59 | 39 | 35% | 4 | T | Y |
| B712 #1 | (744,1677) len 733 | 100/54 | 20 | 62% | 11 | T | Y |
| B972 #0 | (509,578) len 586 | 182/52 | 63 | -21% | - | - | n |
| B972 #1 | (246,1689) len 223 | 118/13 | 14 | -10% | - | - | n |
| B1088 #0 | (752,435) len 341 | 111/47 | 33 | 29% | 2 | T | n |
| B1088 #1 | (760,854) len 107 | 178/13 | 15 | -20% | - | - | Y |
| B1166 #0 | (568,1498) len 511 | 182/64 | 18 | 72% | 9 | T | Y |
| B1166 #1 | (539,309) len 1077 | 102/42 | 28 | 34% | 5 | T | Y |
| B1420 #0 | (539,204) len 1078 | 90/31 | 8 | 74% | 9 | T | Y |
| B1420 #1 | (421,1605) len 603 | 197/88 | 82 | 6% | 7 | - | n |
| B1650 #0 | (538,145) len 951 | 176/66 | 25 | 61% | 4 | T | Y |
| B1650 #1 | (451,1733) len 580 | 164/94 | 94 | 0% | 8 | - | n |

Frames with at least one Y: 8/10 (f85 and f972 none). Y widths 4,4,5,5,9,9,9,11,15 (one profile not measurable), median 7 px. The hull bands are soft because of DOF, so FWHM overstates the pure line width slightly [uncertain].

## C2 details: flat surface detail
Method: 100x100 px candidate patches on a 25 px grid inside the same set boxes, excluding character and caption boxes, a simple sky test (blue-dominant and bright), and any patch whose blurred (sigma 1.5) gradient exceeds 20 levels/px anywhere (no object edges). Two patches per frame, picked with a fixed pseudo-random seed, at least 250 px apart (overlays c2ov_*.jpg). cv2.Laplacian on 8-bit gray, Canny(50,150). BF also at native 1440x2560 with 133x133 patches at x4/3 positions. Dark night sky or blank tent fabric slipped through in a few patches on both sides (Lap < 2); I report with and without them. The edge-free rule biases both sides toward smooth areas, so absolute numbers are lower than for the study's hand-placed 256 px patches.

Rick (37 patches; f1000 of #21 had no edge-free patch, f150 of #22 only one)
| frame | patch x,y | Lap var | Canny % |
|---|---|---|---|
| R21_150 | 125,630 | 58.3 | 1.83 |
| R21_150 | 975,655 | 89.4 | 2.04 |
| R21_600 | 775,1065 | 1.9 | 0.0 |
| R21_600 | 0,1140 | 67.2 | 3.48 |
| R21_750 | 900,1130 | 1.9 | 0.0 |
| R21_750 | 50,855 | 42.9 | 1.6 |
| R21_1000 | no edge-free candidate | - | - |
| R22_150 | 970,375 | 1355.8 | 19.56 |
| R22_420 | 705,605 | 181.6 | 5.16 |
| R22_420 | 405,655 | 1.9 | 0.0 |
| R22_780 | 375,175 | 10.5 | 0.62 |
| R22_780 | 750,620 | 886.3 | 14.33 |
| R22_1500 | 175,1475 | 3.4 | 0.0 |
| R22_1500 | 425,1450 | 41.3 | 1.32 |
| R23_250 | 125,200 | 58.0 | 1.0 |
| R23_250 | 350,275 | 114.6 | 7.37 |
| R23_500 | 125,125 | 435.4 | 17.16 |
| R23_500 | 275,1725 | 45.4 | 2.24 |
| R23_800 | 400,300 | 301.5 | 21.33 |
| R23_800 | 0,1700 | 240.3 | 15.72 |
| R23_1700 | 700,900 | 86.7 | 4.66 |
| R23_1700 | 825,350 | 811.9 | 24.52 |
| R24_120 | 970,400 | 74.6 | 0.65 |
| R24_120 | 720,725 | 196.4 | 3.13 |
| R24_400 | 925,1575 | 179.2 | 7.62 |
| R24_400 | 50,1750 | 0.6 | 0.0 |
| R24_650 | 0,900 | 124.2 | 4.44 |
| R24_650 | 375,875 | 252.2 | 5.51 |
| R24_1000 | 925,1025 | 4.2 | 0.0 |
| R24_1000 | 100,1050 | 107.0 | 0.64 |
| R25_100 | 600,1625 | 0.8 | 0.0 |
| R25_100 | 620,375 | 0.7 | 0.0 |
| R25_420 | 450,175 | 114.4 | 6.54 |
| R25_420 | 775,350 | 0.8 | 0.0 |
| R25_700 | 375,450 | 3.4 | 0.0 |
| R25_700 | 0,600 | 158.9 | 8.0 |
| R25_1300 | 975,450 | 1.5 | 0.0 |
| R25_1300 | 25,575 | 114.5 | 6.82 |

BF (20 patches)
| frame | patch x,y @1080 | Lap var | Canny % | Lap var native 133 px | Canny % native |
|---|---|---|---|---|---|
| B085 | 750,1100 | 86.8 | 5.29 | 112.6 | 3.83 |
| B085 | 875,950 | 50.8 | 3.96 | 47.6 | 2.47 |
| B230 | 675,50 | 71.4 | 2.79 | 43.7 | 2.0 |
| B230 | 125,500 | 7.0 | 0.0 | 5.8 | 0.0 |
| B360 | 465,675 | 10.8 | 0.0 | 8.4 | 0.0 |
| B360 | 715,375 | 15.4 | 1.82 | 13.0 | 0.99 |
| B586 | 750,300 | 35.9 | 2.42 | 21.6 | 1.85 |
| B586 | 75,150 | 4.2 | 0.0 | 2.8 | 0.0 |
| B712 | 575,1800 | 4.0 | 0.0 | 3.8 | 0.0 |
| B712 | 150,325 | 62.4 | 4.07 | 61.2 | 2.62 |
| B972 | 225,1575 | 2.1 | 0.0 | 1.6 | 0.0 |
| B972 | 200,525 | 10.0 | 0.57 | 8.6 | 0.0 |
| B1088 | 625,100 | 11.3 | 0.47 | 10.6 | 0.0 |
| B1088 | 750,1150 | 6.5 | 0.0 | 5.3 | 0.0 |
| B1166 | 400,600 | 2.9 | 0.0 | 2.6 | 0.0 |
| B1166 | 975,450 | 4.7 | 0.0 | 3.7 | 0.0 |
| B1420 | 650,550 | 41.2 | 3.1 | 33.6 | 2.22 |
| B1420 | 400,1480 | 8.1 | 0.0 | 7.9 | 0.0 |
| B1650 | 475,1525 | 23.3 | 0.42 | 12.8 | 0.36 |
| B1650 | 775,1575 | 58.6 | 5.3 | 31.1 | 2.66 |

Medians: Lap Rick 74.6, BF 11.05 (ratio 6.8x); BF native 9.6. Canny Rick 2.04, BF 0.445 (4.6x); native 0.0. Non-blank patches only (Lap >= 5 or Canny > 0): Rick 26 patches Lap 114.6, Canny 4.91; BF 15 patches Lap 23.3, Canny 1.82 (4.9x, 2.7x). Rick without #22: Lap 80.7, Canny 2.14. Share of patches with Lap >= 100: Rick 43 %, BF 0 %. Native/1080 Lap ratio median 0.82: the 1080 downscale makes BF slightly sharper, so it does not create the gap.
DOF check (hand split by whether the surface is at or near the character plane): near n=9 (f360 x2, f586 board, f712 wall, f1166 x2, f1420, f1650 x2): Lap median 23.3, Canny 1.82. Far n=4 (f85 x2, f972 building, f1088 building): Lap 31.0, Canny 2.27. Small n, hand classification [uncertain], but no sign that far surfaces are blurrier.

## C3 details: bodies
Read by eye off 1.2x crops with a 50 px grid (bd1-bd11.jpg); error about +-10 px on a 1080 frame, so +-0.05 H for large heads and up to +-0.15 H for small ones (24_400, f1650). H = outer head width incl. outline. Torso = chin line to hem; widths include outline and exclude arms where visible.
| character | H px | torso h / H | width top / mid / bottom (x H) | widest | legs hem to shoe / H |
|---|---|---|---|---|---|
| Rick #25 f1300 (hat man) | 245 | 1.04 | 0.51 / 0.63 / 0.53 | mid | 1.04 |
| Rick #25 f420 (purple robe) | 375 | 0.72 | 0.80 / 0.91 / 0.75 | mid | 0.93 |
| Rick #23 f1700 (grey shirt) | 255 | 0.75 | 0.43 / 0.61 / 0.51 | mid | 1.31 |
| Rick #22 f1500 left guard | 215 | 0.95 | 0.79 / 1.14 / 0.93 | mid | 1.30 |
| Rick #22 f1500 right, white tunic [left edge cropped, uncertain] | 210 | 1.05 | 0.75 / 0.95 / 0.76 | mid | 1.20 |
| Rick #24 f400 hi-vis worker | 128 | 0.82 | 0.86 / 1.05 / 0.98 | mid | 1.05 |
| BF f85 cop (S01) | 355 | 1.69 | 0.58 / 0.73 / 0.87 | hem | 0.17 |
| BF f586 left cop (S05) | 437 | 1.19 | 0.65 / 0.64 / 0.68 | about rectangle | 0.11 |
| BF f586 right cop (S05) | 347 | 1.21 | 0.66 / 0.74 / 0.75 | hem (mild) | 0.12 |
| BF f1088 orange coat (S11) | 179 | 1.23 | 0.68 / 0.76 / 0.78 | hem (mild) | 0.17 |
| BF f1650 blue coat (S16) | 104 | 1.44 | 0.62 / 0.79 / 0.80 | hem (mild) | 0.17 |
(BF f972 cop is the same character as f85: torso 1.64, legs 0.16, 0.65/0.79/0.87.) Rick torso is shorter than the head is wide in 4/6 and about equal in the other 2; legs are at least as long as the torso in 6/6. BF torso is 1.2-1.7x the head width with legs 0.11-0.17 H. Rick videos covered: #22, #23, #24, #25 (no suitable full-body in #21).

## C4 details: limbs (30 frames around each chosen frame, every 3rd frame viewed with a vertical reference line, strip_*.jpg)
Angles read by eye, error about +-15 deg for elbows and +-5 deg for tilt.
| character | min elbow seen | max torso tilt from vertical | note |
|---|---|---|---|
| Rick #25 f1300 | about 75 | about 8 | forearm raised across chest with cane |
| Rick #25 f420 | about 95 | about 6 | hands on hips, then arms raised away at +12/+15 |
| Rick #23 f1700 | about 50 | about 10 | hand to chin at -6/-3, then different pose, arms 140-150; shot changes at about -9 |
| Rick #22 f1500 guard | about 70 | about 8 | torch arm bent; partner's rope arm about 170 |
| Rick #24 f400 | about 95 | about 6 | hand on belly/hip |
| BF f85 cop | about 175 | 0-2 | arms are straight cards rotating at the shoulder |
| BF f586 left cop | about 175 | 0-3 | |
| BF f586 right cop | about 175 | about 8 [uncertain] | leans in frames +3/+6, may be perspective/shear |
| BF f1088 | about 175 | 0-3 | walking: swing of straight arms, feet alternate |
| BF f1650 | about 175 | 0-2 | arms raised straight |

## C5 details: motion signal (60 frame differences, centre frame +-30, cv2.findTransformECC affine inside the character box after Gaussian blur, with plain difference as fallback; caption rows removed; shrunk 15 %/10 % margins). A first version that compensated with phase correlation on the background (c5.py, c5b.py) was dominated by parallax in Rick's moving camera and was discarded; the ECC version removes the box-wide camera motion but still includes some background pixels and head/face motion [uncertain]. "Still" = signal < 15 % of the character's own peak.
| character | peak (mean abs diff) | still share | n bursts | median burst (f) | longest still run (f) |
|---|---|---|---|---|---|
| Rick #25 f1300 | 38.3 | 77 % | 2 | 7 | 45 |
| Rick #22 f1500 left guard | 14.1 | 28 % | 5 | 9 | 11 |
| Rick #24 f400 | 33.0 | 70 % | 3 | 7 | 25 |
| BF f85 cop | 5.8 | 13 % | 3 | 7 | 6 |
| BF f586 left cop | 18.0 | 13 % | 3 | 14 | 5 |
| BF f1088 walker | 6.9 | 0 % | 1 | 60 (continuous) | 0 |
Rick snaps are visible as 1-frame jumps (R24_400: 3.0 to 25.1 between consecutive frames, back to 2.6 after 10 frames; R25_1300: 1.7 to 26.8). BF f1088 and f85 never settle (continuous easing; the f85 cop's quiet stretch is still above zero). BF f586 has one 1-frame stop (signal 14.0 to 2.7 then 14.8, a dropped/duplicate frame) and a hard stop at +15 [uncertain whether it is a cut]. The #25 peak is inflated by a pose change in the last 15 frames; the ratio of still frames is therefore partly a function of the 60-frame window. Three characters per side is a small sample.

## Limits
Hand-read coordinates, small samples (20+10 frames, 6+5 characters, 3+3 clips), LSD edge selection favours long high-contrast edges, DOF near/far split by eye, torso widths include outlines. Nothing was done on #10/#14.
