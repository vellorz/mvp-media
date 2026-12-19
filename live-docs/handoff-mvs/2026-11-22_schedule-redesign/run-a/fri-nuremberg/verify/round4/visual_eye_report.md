# Round 4 visual + owner's-eye check, Nuremberg (nb_r4_2k.mp4)

Verifier: independent non-builder. Video /root/nb/out/nb_r4_2k.mp4 (ffprobe: h264 1440x2560, 30/1, 1906 frames). Compared against /root/nb/out/nb_r3b_2k.mp4.
Inputs read: COMMON_nb_r3.md, round3/prompt_visual.txt, round2/visual_report.md, rules 308, 372-378 (RULES_CONSOLIDATED_idjjf0.md), /root/nb/verify/r3/eyepass_report.md and shots_text_report.md (round 3 S08 critical).
Evidence: 2K frames pulled with ffmpeg select into /tmp/claude-verify4/f/ (r4: 0 250 400 450 800 813-816 830 845 852 860 865 871 875 879 881-885 888 892 900 920 933 951-953 960 1500 1640 1780 1830; r3b: 0 400 450 800 813-816 852 865 875 951-953 960 1500 1830). Downscaled sheets and crops: /tmp/claude-verify4/s08_sheet.jpg, s08_hand.jpg, s08_hand_zoom.jpg, s08_feet.jpg, s08_rest.jpg, arm.jpg, drop.jpg, drop2.jpg, ink.jpg, misc_sheet.jpg. Flash detector and camera tracker (phase correlation) on nb_r4_small.mp4 f800-956.

## 1. S08 owner's-eye check (rule 374 / 378), frames 815-934

Flash detector (cream star pixels in the lens window, small video): fires f860-868 and f871-879, zero in 852-859, 869-870, 880-934. Matches the stated windows.

| Question | Answer | Evidence |
|---|---|---|
| Photographer's hand on the tripod camera at every flash frame | **YES** | 2K crops f852, 860, 865, 871, 875, 879 (s08_hand.jpg, s08_hand_zoom.jpg): the camera-side arm runs level from his shoulder and the mitten rests on the top-left (back) corner of the camera body in every frame; the mitten's lower edge meets the body's top edge, no gap, no sink. Hand is on the camera from before f852 until f882 (drop2.jpg), so it covers both flashes with margin. |
| Camera body visible, not behind his head | **YES** | Camera box (dark body, blue lens barrel) sits on the tripod at about x 560-760, y 1480-1640 (2K), clear of both heads in all frames 815-933; his head is at about x 0-340. |
| Flash comes from the lens | **YES** | The star is centred on the front of the blue lens barrel in f860, 865, 871, 875, 879 and grows from frame to frame within each burst (detector 1120 to 1862 px). |
| Arm through camera | NO pass-through at the flash frames. Minor: during the hand drop f883-884 the arm end goes behind the left face of the camera body and the mitten is hidden for 2-3 frames (reads as an occlusion, since he stands at the camera's back); the drop from on-camera (f882) to below the camera (f885) takes only 3 frames. | drop.jpg, drop2.jpg |
| Tripod legs through table or feet | NO | Tripod legs stand clear of the table (table leg behind, separate) and of both characters' feet (s08_feet.jpg f852/865/879/900). |
| Tripod feet on the floor | YES | Leg tips end on the planks with a dark contact (s08_feet.jpg lower row). |
| One steady shadow | YES | Each figure has one soft floor blob; tripod shadow stays the same through 852-900 (s08_feet.jpg). No flicker during the flashes: whole-frame mean RGB moves by under 0.5 across 852-880. |
| Camera move smooth | YES | Background-band tracker, f816-934: speed 0-0.77 px/f (720 wide), median 0.32; eases in (816-817) and out (932-934), only 4 frames under 0.05 px/f (no still run). Largest second difference 0.32 px at f835 (about 0.6 px at 2K), others 0.18-0.30 at f869/872/873: sub-pixel, not visible. |

S08 as a whole, the 8 rule 378 questions:

| # | Question | Answer | Note |
|---|---|---|---|
| 1 | Nothing passes through anything | YES (minor at f883-884) | arm end hidden behind camera body for 2-3 frames during the drop |
| 2 | Feet on a surface | YES | both characters and the tripod on the plank floor, blobs under feet (f815, 845, 900, 933) |
| 3 | Travellers step | YES (n/a) | nobody travels; the push-in moves the camera, not the figures |
| 4 | Objects named at a glance | YES, one minor | tripod box camera, chest camera on strap, blue backdrop on stand, pendant lamp, framed blot photos read. The round tan object on the table (the subject being photographed) reads as a cheese wheel/cake at this size - minor |
| 5 | Tools used correctly | **YES** | hand on camera through both flashes, flash from lens; he faces the viewer rather than the camera while shooting (cartoon license, minor) |
| 6 | Structures planted | YES | tripod, table, backdrop stand on the floor. Carried minor from round 3: plant and white panel cut by the left frame edge (f815-933) |
| 7 | Camera smooth | YES | see tracker numbers above |
| 8 | One steady shadow | YES | |

Other S08 minors: the photographer's hanging arm and mitten turn magenta-pink when lowered (f815, 830, 845, 900, 920, 933; e.g. f900 arm) while the raised arm is dark plum (arm.jpg): the arm colour changes as it moves. A small cream curl hangs under the lens in the flash frames (f860-879), reads as a spark tail or cable; harmless.

**S08 verdict: the round 3 critical (rule 374, flash with no hand on the camera, camera behind head) is FIXED. No new critical in S08.**

| R3 item | before (r3/r3b) | after (r4) | status |
|---|---|---|---|
| S08 flash with no hand on the camera [C] | both mittens at waist, f860/865/875 | mitten on camera body f852-882, both flash bursts | **FIXED** |
| S08 camera body behind head | half hidden behind head | fully visible, clear of heads | FIXED |
| S08 plant/panel cut at left edge | f815+ | same | NOT FIXED (minor) |
| S08 arm crosses tripod leg f858-876 | yes | no; arm is level above the tripod at the camera top | FIXED |

## 2. Visual check (round 3 prompt, applied to r4)

| ID | Result | Evidence |
|---|---|---|
| 355/335a skin, whole video | PASS (22/22 per builder file; my spot-check agrees) | Spot-check on 2K r4 frames, median skin pixels: S04B partyA f450 B/R 0.839 G/R 0.895 (file 0.839/0.895); S08 photog f900 0.846/0.896 (file 0.840/0.890); S08 arch f900 0.830/0.897 (file 0.830/0.897); S18 partyA f1830 0.877/0.925 (file 0.877/0.925). All within 0.006 of /root/nb/chk/SKIN_VIDEO_r4_raw.txt and inside 0.86+-0.04 / 0.92+-0.04. |
| 308 ink, S18 | **FAIL [C]** (carried, not changed in r4) | Darkest 2 % of head-ring pixels, partyA f1830: RGB (102,35,55), sat 0.66; darkest 6 %: (123,44,62). Rule 308 band (40-75, 20-55, 40-65), sat <= 0.5. Crop ink.jpg: outline, eyes and brow read red-maroon. f1830 is pixel-identical to r3b (MAD 0.00), so this is the round 2 S18 ink FAIL unchanged (r2: 91,47,44). Shot-level fix (post ink key on S18 or S18 re-post). |
| 308 ink, S08 (new render) | PASS-ish (minor) | f865/f900 darkest 2 %: photog (27-29,14-15,30-32) sat 0.53, arch (29,15,30) sat 0.50. Dark plum; R a little under 40 and sat 0.03 over; reads plum, not red. |
| Outline/ink S04 B | minor | f450 partyA darkest 2 % (62,22,31), sat 0.65: maroon, B under band. Visible blocky/dithered texture in the eyes, brow bars and hair outline at 2K (ink.jpg); same in r3b (head-crop MAD 1.08), not new. |
| P3/R21 frontal rows (changed shot S08) | PASS (minor) | S08: two figures, staggered (photographer nearer left, archivist right), both facing camera; not a row of 3+. S13/S17 frontal rows from round 2 are in unchanged frames (f1500 MAD 0.00 vs r3b), not re-judged. |
| C3/R07 head width % W (known exception, numbers only) | report | Skin width (outline excluded) on r4: S08 f900 photog 19.0 %, arch 19.1 %; S04B f450 partyA 43.4 %; S18 f1830 partyA 18.9 %. All other shots are pixel-identical (within encode noise) to r3b, so round 3 numbers stand. |

## 3. Seams and identity with round 3b

Mean absolute pixel difference r4 vs r3b (0-255, full 2K frame):

| frame | MAD | max | p99 | mean RGB r4 vs r3b |
|---|---|---|---|---|
| 0 | 0.575 | 51 | 4 | identical (152.9,101.1,114.6) |
| 400 | 1.430 | 58 | 7 | identical |
| 800 | 1.386 | 47 | 7 | identical |
| 960 | 0.000 | 0 | 0 | identical |
| 1500 | 0.000 | 0 | 0 | identical |
| 813 / 814 | 1.415 / 1.428 | 42 | 7 | identical |
| 815 / 816 (S08, re-rendered) | 3.79 / 3.80 | 255 | 73 | r4 (119.3,93.7,77.3) vs (119.2,94.1,78.0) |
| 951 / 952 | 1.62 / 1.68 | 61 / 47 | 8 | identical |
| 953 | 0.000 | 0 | 0 | identical |

In 0-814 and 935-952 only 0.5-0.9 % of pixels differ by more than 10 and 0.002-0.007 % by more than 25, scattered (re-encode noise from the re-post); mean colour is equal to 0.1. Visually identical.

Join check (frame-to-frame within r4, same numbers in r3b): 813->814 MAD 0.56, mean shift under 0.1; 951->952 MAD 7.26, 952->953 MAD 7.79 (camera push in S09), mean shift under 0.4 per channel at the a2/b1 join (952->953), identical to r3b. 814->815 is the planned hard cut S07->S08 (mean 139->119, the set change, same as r3b). No flash or colour jump at any join; flash detector is 0 at f815-859 and f880-934.

## Issues

1. **[C] S18 ink red, f1800-1905 (f1830 measured): rule 308.** Carried from round 2, untouched by r4.
2. S08 f883-884: arm end hidden behind the camera body during a 3-frame hand drop (minor).
3. S08 lowered arm and mitten turn magenta-pink (f815-845, f900-933) vs dark plum when raised (minor).
4. S08 round tan object on the table reads as cheese/cake (minor).
5. S08 plant and white panel cut at the left edge (minor, carried).
6. S08 ink slightly darker/more saturated than band (sat 0.53) (minor).
7. S04B partyA ink maroon (sat 0.65) with blocky texture in eyes/brows/hair (minor, carried, unchanged).

S08 verdict: PASS. Round 3 S08 critical FIXED; seams clean.

Critical count: 1
