# dc16f verification: SHOTS / MOTION (scene time, cuts, camera, coordinated motion)

**Verifier:** independent, slice for shots and motion.

**Inputs**
- Video: /root/dc/out/dc16f/dc16f_2k.mp4 (2087 f, 30 fps).
- Shot table: /root/dc/frozen_dc16f/shots.json, which is byte-identical to dc16.
- Motion list: /root/dc/frozen_dc16f/motion.json. Against dc16 it differs only in two places: S03 lean_reach at 190 replaces point_out_tilt, and the S04 double_take moves from 384 to 370.
- Scene diff against frozen_dc16/scene_dc.py: S03 'reach', S04 doubletake at 370, S16 townswoman moved to (SX-0.55, 4.6), S19 and S20 camera z lowered, and S20 grandma and mom moved 0.35 m left.
- Method is the same as /root/dc/verify/dc16/shots.md.

## Method
**Camera**
- Every 2K frame was decoded and scaled to 720x1280 grey.
- Points were tracked with LK (up to 1500 corners, forward-backward error under 0.3 px), then fitted with a RANSAC similarity transform at 0.5 px.
- Speed = translation + |scale-1| x 50 + rotation at the half-diagonal, in % of frame width per frame (% W/f). A frame counts as moving at 0.05 % W/f or more.
- No fit at 626, 1391 and 1439 (cuts). Under 30 inliers at 411 (cut) and 1407 (S14 whip).

**Cuts and dissolves**
- Cuts were found from the mean absolute frame difference at 90x160.
- Dissolve weights were fitted by least squares between the frames on either side of each overlap.

**Regression map**
- I took the per-frame difference of dc16f against dc16 (both small files, 90x160 grey).
- Median per shot is 0.86-1.18, so unchanged, for S01, S02, S05-S15, S17 and S21.
- Changed shots:
  - S03: max 7.1
  - S04: max 4.5
  - S16: median 1.59
  - S19: median 29
  - S20: median 39
  - S18 and S21: only inside their dissolves with S19 and S20

**Motion**
- Every frame of dc16f_small.mp4 was extracted with `-vsync 0` (2087 frames; f_0600 matches the verify/f6f sample, difference 1.4).
- I made contact sheets and crops frame by frame through every changed combo. I also extracted at 2K: 188-193, 198, 206-207, 366, 376, 384, 392, 400 and 404.
- Camera pitch for S19 and S20 was computed from the path keys in scene_dc.py, adding the TILT target drop (bridge16/tilt.json, S20 -0.35 m). No Blender is installed in this container.

## Shot lengths and scene time (unchanged edit)
**Shot lengths (s), cut to cut, with a dissolve counted at its midpoint**

| Shot | s | Shot | s | Shot | s |
|---|---|---|---|---|---|
| S01 | 2.25 | S08 | 4.53 | S15 | 1.62 |
| S02 | 3.07 | S09 | 2.80 | S16 | 3.60 |
| S03 | 4.67 | S10 | 2.87 | S17 | 1.53 |
| S04 | 3.72 | S11 | 8.73 | S18 | 2.93 |
| S05 | 2.88 | S12 | 2.47 | S19 | 5.33 |
| S06 | 4.28 | S13 | 2.65 | S20 | 2.93 |
| S07 | 1.45 | S14 | 1.60 | S21 | 3.65 |

- Under 2 s: 4/21 = 19.0 %.
- Over 4 s: 5/21 = 23.8 %.
- Median: 2.93 s (3.17 s using whole ranges).

**Hard cuts**
- At 411, 626, 1391 and 1439, with frame differences of 63.3, 61.4, 61.0 and 61.5.
- No stray cuts.

**Dissolves**
- 16 dissolves, all 7 f.
- Weights at the 13 normal joins: .04 .16 .31-.32 .49-.50 .68 .84 .95-.96 (smoothstep), the same as dc16.
- S11/S12 starts at .24 (the whip).
- S20/S21 still runs late: .04 .13 .26 .41 .58 .74 .87.

**Camera moving**

| Threshold (% W/f) | Frames moving |
|---|---|
| 0.03 | 98.9 % |
| 0.05 | 97.3 % |
| 0.08 | 92.5 % |
| 0.10 | 88.5 % |

- Per shot: S05 89 %, all others 91-100 % (S03 99, S04 97, S16 98, S19 95, S20 98).
- Longest still runs:
  - 7 f at 412 (head of S05)
  - 6 f at 2081 (end)
  - 6 f at 1729 (NEW: inside the S18/S19 dissolve, speed 0.03-0.05, under 1 s)
  - 3 f elsewhere
- Lowest 30 f window median: 0.072 % W/f, at 1862 (S19).

**Pushes on both sides of a join** (median scale rate in %/f over 10 f before and after each join)
- The only join where both sides push in is S13/S14: tail +0.11 (easing to +0.01 at 1390), head +0.17 (1392-1398 at +0.07 to +0.23). These are the same pixels as dc16 (difference against dc16 about 1.0).
- The changed joins have no double push-in:

| Join | Tail | Head |
|---|---|---|
| S02/S03 | -0.03 | +0.04 |
| S03/S04 | +0.01 | -0.19 |
| S15/S16 | +0.45 | -0.09 |
| S16/S17 | -0.22 | +0.40 |
| S18/S19 | -0.02 | +0.01 |
| S19/S20 | -0.08 | 0.00 |
| S20/S21 | -0.03 | +0.12 |

**S21 and the ending (unchanged)**
- Speed is 0.05 at 1977, 0.07 at 1978, 1.07 at 1979 and 1.22 at 1980.
- It is 0.10 or more from 1979 to 2075 (about 96 f).
- 0.48 at "writing" (2054); under 0.05 only from 2081.

## The four key FAILs from dc16
| dc16 FAIL | dc16f | Evidence |
|---|---|---|
| double_take S04: snap fell after the cut at 411 (CRITICAL) | **FIXED** | The combo now starts at 370. 370-382: the glance is a level-2 3/4 face slide (2K 376: features slid to the side), back front-on by 384. 386-398: blank/panic beat. 400: snap, with shock face, torso swung to 3/4, a hop, arms up, jolt ticks and a sweat drop (2K 400 and 404; small 400-410). The shock is held 11 f (400-410) before the hard cut at 411. Minor: the glance is subtle (level 2, not the strong 3/4 that the combo text names). |
| startle_recoil S16: townswoman off camera (CRITICAL) | **FIXED** | She stands in the left foreground of S16 for the whole shot (1490-1596, head about 6 % W). The startle starts at 1526: arms flung up, jolt ticks round the head, body jumps and leans back (1526-1532). Squash and land by 1534; hand to chest 1536-1548; faces change startle, shock, nervous, then smile. All of it is on camera. |
| S03 straight point (rule 350; visual report) | **FIXED (motion side)** | lean_reach at 190: the head turns to 3/4 at 190, the torso lean starts at 190 and is about 15-18 deg by 192-204 over planted legs (2K 192 and 198). The near arm reaches at 191, as a curved noodle going down and out (2K 198). Return: head front and lean 0 at 206, arm hangs at 207 (within 1 f). Note: the reach goes down and out to empty space at the left edge; there is no object to reach for. |
| S19/S20 high angle (requested pitch about 17/16 deg) | **FIXED, S20 about 2 deg above the stated figure** | From the path keys plus TILT: S19 7.3 deg at 1726, 12.2 deg at 1800, 16.8 deg at 1873 and 16.9 deg at 1892 (dc16 had 27.3 deg at the end). S20 18.4 deg at 1886 and 17.8 deg at 1980, because the S20 TILT of -0.35 m lowers the target (13.0/12.2 deg without it; dc16 had 25.2/24.2 deg on the same basis). Rendered frames 1740-1974 against dc16 show a clearly flatter view: more wall, the table seen less from above. |

## The other dc16 FAILs re-checked
| dc16 FAIL | dc16f | Evidence |
|---|---|---|
| 297 payoff dissolves about 12 f | NOT fixed | 1886-1892 and 1974-1980 are still 7 f |
| 306 strict, S13→S14 both push in | NOT fixed | +0.11 / +0.17 %/f (10 f medians), same pixels as dc16 |
| 306 S21 starts from rest after the dissolve | NOT fixed | 0.07 at 1978 → 1.07 at 1979 |
| 303 S21 truck move about 95 f | NOT fixed | 0.10 or more from 1979 to 2075 |
| 315 end hold | NOT fixed | 0.48 at 2054; under 0.05 only from 2081 (6 f) |
| 356 look_back_shrug head lag | NOT fixed | Torso goes 3/4 at 1798, but the head stays front with its face through 1803 and is back-of-head at 1804 (2-3 f behind 1801). Back to front at 1812, same frame. |
| 359 no visible lean of 10-30 deg | **FIXED** | lean_reach about 15-18 deg on camera (S03 192-205); startle lean back (planned -12) on camera at 1526-1532 |
| think_chin S03 280 | NOT fixed | Hand on the chin from 282 and the tap reads. Bubbles are clipped at the right edge from 288. The dissolve starts at 296, so the second and third taps and the "idea" face never play. |
| clap S06 536 | NOT fixed (unchanged pixels) | mittens at the collar line, not in front of the face |
| cross_arms_huff S11 1154 | NOT fixed (unchanged) | the second huff (1179) and the release (1196) are off screen after the pan |
| wave_hello S20 grandT 1948 | NOT fixed | crops 1946-1968: no raised hand in any frame (arm below the table and edge) |
| Characters act on camera | PARTLY fixed | The double_take and startle are now on camera. Still off: the S21 kid wave (1996-2014, scalp only from 2004) and the S20 grandT wave. The S20 kidT fist_pump at 1930 shows only a fork tip beside his head (1934-1944, same as dc16). The S20 momT offer at 1912 is hidden by the table. |
| S11 president swaps teleport | NOT fixed | frame difference 13.4-14.8 at 1047-1055 and 1083-1088, unchanged pixels |
| Popping | NOT fixed | S17 on twos: 1599/1601/1603... difference 3.2-4.6 against 12.6-36.8 on the moving frames. S11 map: 1194 (6.8) and 1196 (5.0). S11 1230 spike 47.0 against 29.7-33.0. S14 alternation 12/16 through 1402-1437 (pre-existing). |
| 309 medium heads 28-36 % W | NOT fixed | S01, S05, S13 and S18 are the same pixels as dc16 |
| Faces cut by the edge | NOT fixed | S04 mailman: whole at 364, half head at 366-372, sliver at 374-380. S21 kid: scalp only from 2004. |
| Face occlusion in two-shots S06/S09 | NOT fixed | unchanged pixels (S06 median difference 0.96, S09 0.91) |
| 347 signs cut | NOT fixed | "SGIVING DAYS" at 364-380 and "U.S. M" at 396-410 in S04; "IVE THANKS"/"ANKS" through S19 at 1734-1886 |
| A face on the turn "Then, that fall" | **FIXED (small)** | The townswoman's face is in the foreground at 1490-1520, but small: head about 6 % W. |

## Scan for regressions in the changed shots
- **S20 kid now hidden behind dad's head (NEW, minor).** dc16 showed the kid's face half or whole at 1900, 1910, 1920 and 1930. dc16f shows only a sliver at 1900 and 1920, about half at 1910, and dad's hair over his left cheek at 1928-1936. The camera move that made mom's face clear dad at 1960 (confirmed fixed: 1958-1968) now puts the kid behind dad for about 1893-1926.
- **S04→S05 cut at 411: pose snaps.** 410 shows the wide shot with arms up and a shock face. 411 is a closer shot of the clerk with arms down and a groan face, and the sweat drop carries over. As a reaction cut on the word "groan" it reads as intended, but the pose does not match. Minor.
- **S16:**
  - The two figures keep apart: mailman carry against townswoman startle, so neighbours do not share a move (354).
  - Her face angle changes during the shot: eyes and face turn toward the mailman at 1574-1592 (353a).
  - At 1592 a falling leaf crosses the mailman's mouth, cosmetic.
- **S19:**
  - look_back_shrug and the greyB wave read as in dc16 at the new angle (1794-1825).
  - The townswoman walks in at 1846-1858 and tilt_talk at 1866-1874 is whole in frame.
  - New 6 f near-still at 1729-1734 inside the dissolve, which is fine.
- **S03 and S04:** no new still runs (S03 99 % moving, S04 97 %). There is no push-in on both sides of the S03/S04 join (+0.01 / -0.19).
- **Unchanged shots:** no new problems; the differences against dc16 sit at encoding and caption level.

## Verdict table
| ID | PASS/FAIL (CRITICAL/minor) | evidence (frame numbers, numbers) |
|---|---|---|
| MH1 shots under 2 s (10-53 %) | PASS | 4/21 = 19.0 % |
| MH1 shots over 4 s (20-47 %) | PASS | 5/21 = 23.8 % |
| MH1 median (1.93-3.97 s) | PASS | 2.93 s |
| MH1 dissolves 5-12 f | PASS | 16/16 are 7 f, smoothstep .04→.96 |
| MH1 camera moving 85 % or more | PASS | 97.3 % at 0.05 % W/f; the lowest shot is S05 at 89 % |
| MH1 no still run over 1 s | PASS | longest 7 f (412); 6 f at 1729 and 2081 |
| Cut/dissolve grammar | PASS | 4 cuts (411, 626, 1391, 1439; difference 61-63) and 16 dissolves; no stray cut |
| 297 payoff dissolves about 12 f | FAIL minor | 7 f at 1886 and 1974 |
| 306 probe: no double push over 0.4 %/f | PASS | no join has both sides over 0.4 |
| 306 strict, both sides toward camera | FAIL minor | S13/S14 +0.11 / +0.17 (unchanged) |
| 306 start from rest after a dissolve | FAIL minor | S21 0.07 → 1.07 at 1978-1979 |
| 303 move durations | FAIL minor | S21 truck about 96 f (1979-2075) |
| 315 end hold | FAIL minor | 0.48 at 2054; still only from 2081 |
| double_take S04 on camera before 411 | **PASS (was CRITICAL)** | glance 370-382; snap at 400 (2K 400, 404); shock held 400-410 |
| startle_recoil S16 on camera | **PASS (was CRITICAL)** | arms, ticks, jump and lean at 1526-1532; hand to chest 1536-1548 |
| S03 lean_reach in place of the straight point | PASS | turn and lean at 190, arm at 191, lean about 15-18 deg at 192-204, curved arm (2K 198), release 206/207 |
| S19/S20 milder pitch | PASS (note) | S19 end 16.9 deg (was 27.3); S20 18.4/17.8 deg with TILT (was 25.2/24.2); the "~16" figure holds only without the TILT |
| 356 head/torso same frame | FAIL minor | look_back_shrug head 2-3 f late (1798 against 1804); lean_reach, startle and double_take are on the same frame |
| 357 arm within 3 f of the head | PASS | lean_reach arm at 191 against head at 190; startle at 1526 on the same frame; double_take snap at 400 on the same frame |
| 358 legs planted | PASS | S03 188-207 feet still while leaning; S04 legs behind the desk |
| 359 leans 10-30 deg | PASS (fixed) | S03 about 15-18 deg; S16 startle lean back |
| 353a face angle changes | PASS | S03 190/206; S04 370/384/400; S16 1574-1592; S19 1798-1812 |
| 354 arm variety, neighbours | PASS | S16 carry against startle; S20 eat/offer/fist_pump/wave all different |
| Each scripted action on camera | FAIL minor | S21 kid wave 1996-2014 off frame; S20 grandT wave (1948-1968) and momT offer (1912) hidden; kidT fist_pump at 1930 shows only a fork tip; S11 huff tail off screen after 1176 |
| think_chin S03 | FAIL minor | bubbles clipped at the right edge (288+); 18/44 f play before the dissolve |
| clap S06 | FAIL minor | hands at the collar, not in front of the face (unchanged) |
| Snaps across cuts | FAIL minor | at 410→411 the S04 shock with arms up becomes the S05 groan with arms down (reaction cut; the sweat drop carries over) |
| Walk-ins/outs plausible | FAIL minor | S11 swaps teleport at 1047-1055 and 1083-1088 (unchanged) |
| Popping / jumps between frames | FAIL minor | S17 on twos 1598-1609; S11 1194/1196 map; S11 1230 spike 47.0; S14 alternation (all unchanged) |
| 309 medium heads 28-36 % W | FAIL minor | unchanged from dc16 (about 25-28 %) |
| Faces cut by the frame edge | FAIL minor | S04 mailman 366-380; S21 kid 2004-2014 |
| Face occlusion | FAIL minor | S06 606-624 and S09 816-834 unchanged; NEW: S20 kid behind dad's head about 1893-1926 (sliver at 1900 and 1920) |
| 347 signs whole or out | FAIL minor | S04 364-410; S19 1734-1886 |
| Faces on the story beats (turn) | PASS (small) | townswoman face on "Then, that fall", 1490-1520, head about 6 % W |

**Count: 34 rows: 18 PASS, 16 FAIL (0 CRITICAL, 16 minor).**

**Criticals**
- **Render-level:** none. The two dc16 CRITICALs, the double_take cut at 411 and startle_recoil off camera, are both fixed in the re-rendered clips.
- **Post-level:** none.

**Minors**

*Render-level*
- S20 kid now hidden behind dad (new; about 1893-1926).
- Background actions not on camera: S20 grandT wave, momT offer and kidT fist_pump; S21 kid wave.
- look_back_shrug head lag of 2-3 f.
- think_chin clipped and cut short.
- Clap at the collar.
- S04 mailman and S21 kid faces cut by the frame edge.
- Signs cut.
- S11 teleport and map tear.
- S11 1230 spike.
- S17 on twos.
- Medium heads at 25-28 % W.
- Occlusion in S06 and S09.
- S21 truck: no ease-in, about 96 f, and almost no end hold.
- S13/S14 both push in.
- S20 pitch 17.8-18.4 deg against the stated "~16" (still much milder than 25 deg).

*Post-level*
- Payoff dissolves are 7 f, not about 12 f.
- S20/S21 dissolve weights run late.

VERDICT: PASS
