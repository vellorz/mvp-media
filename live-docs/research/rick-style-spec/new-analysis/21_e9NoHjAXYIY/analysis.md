# Video 21_e9NoHjAXYIY - "Why Drivers Started Filming The Road" (Ricks Clips, 4,761,450 views, 2026-11-08) - thorough analysis

Analysis only; no footage, characters, lines or music are copied. Every number below comes from a tool run in this session (tool and frame/time cited). Frame n = time (n-1)/30 s; 1080x1920, 30 fps, 1867 frames, 62.233 s. Output folder: `new-analysis/21_e9NoHjAXYIY/`.

## 0. Headline numbers

| item | value | tool |
|---|---|---|
| verified joins | 19 (11 non-hard: 10 dissolves 5-12 f + 1 wipe behind a wiper 6 f; 8 hard cuts of 0 f) | joins.verified.csv (every-frame jpgs + blend fit) |
| auto candidates | 19: 16 confirmed (all re-timed), 3 rejected (1291, 1649, 1825), 3 added (38, 1308, 1658) | auto.csv vs frames |
| shots | 20; ASL 3.11 s, median 2.68 s, mode bin 2.0 s, min 1.13 s, max 9.15 s (f560-834) | pacing.py |
| BPM | 99.4 (beat tracker; first 30 s read 123/117.5/136 = unstable, [uncertain]) | audio.py |
| key | E minor (score 0.79; A minor 0.58) [uncertain: chroma also strong on B, C] | audio.py |
| mix | -14.1 LUFS, LRA 2.2 LU, TP -1.9 dBTP; VO stem -14.21; music stem -32.18; SFX stem -33.91 | audio.py / ebur128 |
| music-to-VO gap | mean 18.5 dB, median 18.2, min 14.3 (30.5 s), max 22.2 (40.5 s) | audio.py |
| narration | 237 words, 3.83 words/s, 17 sentences, 2 quoted lines, last word `invented.` starts 61.5 s, video ends 0.73 s later | pacing.py + transcript + caption frame 1846 |
| reveal | `It's a camera` at 55.12 s = 88.6 % of runtime | words.tsv |

Key surprises (details in sections 6): 42 % of joins are 0-frame hard cuts; the guide's ~85 % cross-dissolve share is 53 % here (10/19); the music bed is not constant (7.75 dB swing, loudest in the escalation); the last 5.4 s are an almost camera-static dashcam hold; the picture is lit, glossy, game-engine-style CG (not painted/inked sets); the reveal is late (88.6 %).

## 1. Verified joins

Method: auto candidate list + the every-frame jpgs (`f/NNNN.jpg`), montage strips and a per-frame blend-fit (incoming weight alpha = projection of frame F onto A->B, residual) for each dissolve; a second detector (`ffmpeg select=gt(scene,0.25)`) and a frame-difference series (mean abs diff at 135x240, all 1866 pairs; median 6.1 because the camera never stops; hard cuts stand out at 55-89, ratio to neighbours 7-62x). All 0-frame cuts were pinned by the single frame where the picture jumps (diff at that frame = first frame of the new shot).

| # | start_f (first blended frame / first frame of new shot) | end_f | len_f | start_s | type | bridge object | source |
|---|---|---|---|---|---|---|---|
| 1 | 38 | n/a (cut) | 0 | 1.23 | hard cut hidden in a fast camera sweep (interior seat view jumps to exterior through the windscreen) | driver head stays near the same screen area (right of centre) before and after | added |
| 2 | 100 | n/a (cut) | 0 | 3.30 | hard cut (punch-in on the impact: wide to tight on white SUV + red car) | white SUV and red car bumper contact stays at the same spot | auto |
| 3 | 143 | 149 | 7 | 4.73 | dissolve (SUV front to SUV-cockpit POV looking at the red car ahead) | red car ahead sits at right of centre where the red car side was; dash gauges ghost over the SUV grille | auto |
| 4 | 210 | n/a (cut) | 0 | 6.97 | hard cut (cockpit POV to ground-level cartoon two-shot) | red car at right edge in both | auto |
| 5 | 306 | 315 | 10 | 10.17 | dissolve with a bottom-up soft wipe (grey road to lawn enters from the bottom first) | red car body to red car body at same screen area; yellow-shirt character to yellow-shirt character | auto |
| 6 | 388 | n/a (cut) | 0 | 12.90 | hard cut (lawn/insurance-agent shot to house and hospital-bed shot) | red car stays at the right edge | auto |
| 7 | 480 | 485 | 6 | 15.97 | dissolve with a diagonal wipe edge (money confetti to red car side) | red car door sweeps in over the money pile from the right | auto |
| 8 | 557 | 562 | 6 | 18.53 | mood/time dissolve (teal car day to red car head-on dusk; blue to purple palette flip) | teal car to red car front at the same centre-lower position | auto |
| 9 | 830 | 838 | 9 | 27.63 | dissolve (dusk highway to garage interior; palette flip purple to grey-violet) | standing yellow-shirt character fades in at lower-centre above the car pair | auto |
| 10 | 885 | n/a (cut) | 0 | 29.47 | hard cut (money pile day-lit garage to night driveway) | money pile bottom-left to money pile bottom-left | auto |
| 11 | 965 | 972 | 8 | 32.13 | dissolve (night crash to office) | yellow-shirt crash character at left to framed portrait column at left | auto |
| 12 | 1102 | n/a (cut) | 0 | 36.70 | hard cut (office to pool at night) | speaker head at the same height near centre | auto |
| 13 | 1162 | n/a (cut) | 0 | 38.70 | hard cut (pool to night driveway with cop) | yellow-shirt character at left in both | auto |
| 14 | 1308 | 1313 | 6 | 43.57 | wipe behind a foreground object (windscreen wiper sweeps right to left over the old scene and uncovers the new one) | wiper blade is the bridge | added |
| 15 | 1399 | 1406 | 8 | 46.60 | dissolve (side of wagon to POV through windscreen; exposure settles over 1405-1409) | window glass plane to windscreen glass plane; dash gauges ghost in the door | auto |
| 16 | 1498 | 1506 | 9 | 49.90 | dissolve (windscreen POV to inside the quiet guy's cabin) | yellow-shirt character at left of red car to the yellow-shirt character at the passenger side | auto |
| 17 | 1658 | n/a (cut) | 0 | 55.23 | hard cut (character on windshield to dashcam POV with HUD) | character head near same height; HUD appears | ffmpeg |
| 18 | 1686 | 1697 | 12 | 56.17 | dissolve (character fades out to an empty dashcam road; HUD timestamp and MPH keep running) | dash-top shape and HUD stay | auto |
| 19 | 1803 | 1807 | 5 | 60.07 | dissolve (dashcam road to inside the car close-up) | dash-top reflection to windscreen with dashcam mount | auto |

Blend weights measured (incoming share, f: alpha): 143-151: .10 .22 .40 .58 .74 .87 .93 .96 .98; 306-316: .08 .16 .23 .33 .43 .54 .65 .76 .86 .93 1.0; 557-563: .14 .32 .53 .74 .86 .95 .97; 830-839: .08 .19 .30 .42 .53 .64 .75 .83 .91 .97; 965-973: .08 .16 .29 .41 .55 .68 .80 .90 .96; 1498-1507: .07 .17 .27 .40 .53 .66 .78 .87 .94 .99; 1686-1698: .05 .09 .17 .24 .32 .42 .51 .61 .74 .82 .88 .94 .98; 1803-1807: .15 .35 .58 .79 .95 (tool: blend-fit script on every-frame jpgs). The curves are near-linear in the core with soft shoulders, as in the guide; 1399-1409 and 480-485 do not fit a clean blend (in-shot exposure ramp and moving confetti), so their lengths are +/-2 f [uncertain].

### 1.1 Reconciliation of the auto candidates (all 19 listed)

| auto start/len | verdict | what it really is |
|---|---|---|
| 97 / 4 | real, mis-timed | 0-frame hard cut at f100 (punch-in on the crash); detector 3 f early |
| 145 / 2 | real, mis-timed | 7-frame dissolve f143-149 (detector saw only the peak) |
| 207 / 4 | real, mis-timed | 0-frame hard cut at f210; detector 3 f early |
| 298 / 16 | real, mis-timed | 10-frame dissolve + bottom-up soft wipe f306-315; the first 8 detector frames are a static two-shot |
| 387 / 2 | real, mis-timed | hard cut at f388 (1 f early) |
| 480 / 20 | real, wrong length | 6-frame diagonal-edge dissolve f480-485; the rest of the 20 f is falling confetti motion |
| 557 / 10 | real, wrong length | 6-frame mood dissolve f557-562 |
| 831 / 6 | real, mis-timed | 9-frame dissolve f830-838 |
| 884 / 2 | real, mis-timed | hard cut at f885 (1 f early) |
| 967 / 4 | real, mis-timed | 8-frame dissolve f965-972 |
| 1099 / 4 | real, mis-timed | hard cut at f1102 (3 f early) |
| 1161 / 8 | real, mis-timed | hard cut at f1162 (1 f early); 8 f is the pool-light flicker before it |
| 1291 / 20 | REJECTED false alarm | static night two-shot with steam and light flicker, no scene change (frames 1286-1306 montage); the real event 17 f later is the wiper wipe f1308 |
| 1399 / 8 | real | 8-frame dissolve; exposure keeps settling to f1409 |
| 1494 / 16 | real, mis-timed | 9-frame dissolve f1498-1506 (first 4 detector frames are a static two-shot) |
| 1649 / 10 | REJECTED false alarm | the character on the windscreen only tilts and swaps face (f1649-1657); the real event is a hard cut at f1658 |
| 1684 / 16 | real, mis-timed | 12-frame dissolve f1686-1697 |
| 1799 / 8 | real, mis-timed | 5-frame dissolve f1803-1807 |
| 1825 / 20 | REJECTED false alarm | in-shot relight: seat fabric warms from grey-green to tan over f1819-1846 plus a slow push; same scene, no join (blend residual never reaches 0) |

Added (not in auto): f38 (0-frame cut hidden in a fast camera sweep through the door frame; diff 68 at f38), f1308 (6-frame wiper wipe; auto saw only 1291), f1658 (0-frame cut; second detector found it at 55.23 s). ffmpeg scene>0.25 reported 7 times: 3.30 s, 6.97, 12.90, 29.47, 36.70, 38.70, 55.23 = f100, 210, 388, 885, 1102, 1162, 1658; it missed f38 (inside a fast sweep) and all 11 dissolves/wipes. Reconciled: all 7 ffmpeg hits are in the verified list (6 as `auto` re-timed, 1 as `ffmpeg`).

Not joins (checked): face swaps and push-ins at f24-25 and f35-44 (diff peaks 28-68 but the same scene continues), the wiper sweeps across the dashcam at f1711-1716 and f1763-1768 (foreground object only), the 9.15 s traffic take f560-834 (flat diff series, no blend signature), the exposure ramp 1405-1409.

Join statistics: 19 joins in 62.233 s = 3.05 per 10 s (guide 2-4.5); 8 hard (42 %), 10 dissolves (53 %, median 8 f, range 5-12), 1 wipe (5 %). About 7 of 11 non-hard joins carry a bridge (shape/position): red car to red car (306), car front to car front (557), left-hand column (965), yellow-shirt character to yellow-shirt character (306, 1498), wiper blade (1308), glass plane (1399), HUD and dash top (1686) [judged by eye].

## 2. Pacing (pacing.py on joins.verified.csv)

| stat | value |
|---|---|
| shots | 20 |
| ASL (s) | 3.112 |
| median (s) | 2.683 |
| mode (0.5 s bin, s) | 2.0 |
| min (s) | 1.133 |
| max (s) | 9.15 |
| P10 (s) | 1.518 |
| P90 (s) | 4.989 |
| share < 1 s | 0.0 |
| share < 2 s | 0.2 |
| share > 4 s | 0.2 |
| shots per min | 19.28 |

Shares by count: shots <1 s = 0/20, <2 s = 4/20 (20 %: #1, #3, #10, #18), >4 s = 4/20 (20 %: #9 9.15 s, #12 4.43 s, #14 4.97 s, #17 5.18 s).

### 2.1 Per section

| section | window (s) | joins | cuts/min | s/cut | shots starting | ASL | median | min | max | <1 s | <2 s | >4 s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hook_0-3s | 0-3.0 | 1 | 20.0 | 3.0 | 2 | 1.65 | 1.65 | 1.233 | 2.067 | 0.0 | 0.5 | 0.0 |
| 3-15s | 3.0-15.0 | 5 | 25.0 | 2.4 | 5 | 2.554 | 2.567 | 1.55 | 3.367 | 0.0 | 0.2 | 0.0 |
| body | 15.0-59.96 | 12 | 16.01 | 3.747 | 12 | 3.674 | 3.192 | 1.133 | 9.15 | 0.0 | 0.167 | 0.333 |
| payoff | 59.96-61.81 | 1 | 32.43 | 1.85 | 1 | 2.083 | 2.083 | 2.083 | 2.083 | 0.0 | 0.0 | 0.0 |
| outro | 61.81-62.23 | 0 | 0.0 | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a |

The outro window (61.81-62.23 s, the 0.42 s after the payoff start) has no cut; payoff = 59.96 s (`And`) to the end window. Hook (0-3 s) has 1 join (f38) plus the f100 cut at 3.30 s just outside.

### 2.2 Captions, cut rate vs visual-change rate

| measure | value |
|---|---|
| caption swaps | 182 in 62.2 s = 2.92 per s; on-screen share 100 % (no gaps) |
| caption dwell (s) | mean 0.34, median 0.3, P10 0.133, P90 0.533, max 2.067 (mean 10 f, median 9 f) |
| captions per word | 182 swaps / 237 words = 0.77 swaps per word (1-3 words per caption) |
| cut rate | 19 joins / 62.233 s = 18.3 joins per min (3.05 per 10 s) |
| visual-change rate | camera events 66, object events 97, joins 19, caption swaps 182; changes per min without captions 175.5, with captions 350.9; mean gap between changes (no captions) 0.342 s |
| camera | moving share 0.469, speed median 0.096 px/f @135 w (P90 1.014), object motion median 0.541; still frame share 0.025, longest still run 15 f, still runs > 15 f: 0 |

### 2.3 Cuts vs the narration

| measure | value |
|---|---|
| words/s | 3.83 (237 words, 17 sentences, 37 phrases) |
| cuts per sentence / per phrase | 1.12 / 0.51 |
| seconds per sentence / phrase | 3.64 / 1.67 |
| sentences with 0 cuts | 4 of 17; max 2 cuts in one sentence |
| cuts per sentence list | 2, 2, 2, 1, 1, 0, 0, 2, 1, 1, 1, 0, 2, 1, 0, 2, 1 |
| join midpoint within 3 f of a word onset | 79 % (15 of 19) |
| within 3 f / 6 f of a phrase onset | 32 % / 58 % |
| within 6 f of a sentence onset | 37 % |

Join-to-word offsets (frames, mid of join minus nearest word onset; + = join after word): 38:-1.0, 100:+0.6, 143:-6.3, 210:+3.4, 306:-1.6, 388:-0.6, 480:+1.6, 557:+1.4, 830:-0.7, 885:+2.8, 965:+6.4, 1102:+3.0, 1162:+0.6, 1308:+5.2, 1399:+0.8, 1498:-2.7, 1658:+1.4, 1686:+1.0, 1803:-0.9. Offsets to the phrase onset: 38:+13.4, 100:+37.8, 143:-8.7, 210:-72.2, 306:-1.6, 388:-6.6, 480:+1.6, 557:-2.2, 830:-3.1, 885:-53.6, 965:+6.4, 1102:+3.0, 1162:+0.6, 1308:+5.2, 1399:+0.8, 1498:-5.1, 1658:-3.4, 1686:-13.4, 1803:-5.7. Hard cuts sit -1.0 to +3.4 f from a word onset (median +1.0 f; f38 -1.0, f100 +0.6, f210 +3.4, f388 -0.6, f885 +2.8, f1102 +3.0, f1162 +0.6, f1658 +1.4); dissolve midpoints sit -6.3 to +6.4 f from one (median +0.8 f).

### 2.4 Pacing curve

5-second bins (joins, cuts/min, camera events, object events, caption swaps, changes/s without captions, changes/s all, camera speed, object motion):

| bin (s) | joins | cuts/min | cam ev | obj ev | caps | chg/s (no caps) | chg/s (all) | cam speed | obj motion |
|---|---|---|---|---|---|---|---|---|---|
| 0.0-5.0 | 3 | 36.0 | 9 | 10 | 16 | 4.4 | 7.6 | 0.582 | 1.197 |
| 5.0-10.0 | 1 | 12.0 | 7 | 6 | 16 | 2.8 | 6.0 | 0.421 | 0.47 |
| 10.0-15.0 | 2 | 24.0 | 4 | 6 | 16 | 2.4 | 5.6 | 0.273 | 0.546 |
| 15.0-20.0 | 2 | 24.0 | 8 | 12 | 16 | 4.4 | 7.6 | 0.379 | 1.327 |
| 20.0-25.0 | 0 | 0.0 | 5 | 7 | 13 | 2.4 | 5.0 | 0.194 | 1.076 |
| 25.0-30.0 | 2 | 24.0 | 5 | 8 | 13 | 3.0 | 5.6 | 0.212 | 0.747 |
| 30.0-35.0 | 1 | 12.0 | 8 | 10 | 14 | 3.8 | 6.6 | 0.573 | 0.689 |
| 35.0-40.0 | 2 | 24.0 | 7 | 6 | 15 | 3.0 | 6.0 | 0.414 | 0.324 |
| 40.0-45.0 | 1 | 12.0 | 3 | 10 | 17 | 2.8 | 6.2 | 0.252 | 0.72 |
| 45.0-50.0 | 1 | 12.0 | 5 | 7 | 14 | 2.6 | 5.4 | 0.666 | 0.885 |
| 50.0-55.0 | 1 | 12.0 | 2 | 5 | 15 | 1.6 | 4.6 | 0.333 | 0.26 |
| 55.0-60.0 | 2 | 24.0 | 1 | 8 | 12 | 2.2 | 4.6 | 0.034 | 0.72 |
| 60.0-62.23 | 1 | 26.9 | 2 | 2 | 5 | 2.24 | 4.48 | 0.126 | 0.243 |

Deciles (6.22 s): cuts/min 28.9, 19.3, 28.9, 0.0, 19.3, 19.3, 9.6, 19.3, 19.3, 19.3; camera speed 0.557, 0.355, 0.404, 0.168, 0.401, 0.294, 0.403, 0.602, 0.283, 0.07. The curve is front-loaded (0-5 s: 36 cuts/min, 4.4 non-caption changes/s), has a gap at 18.6-27.8 s (the single 9.15 s take, 0 joins), then rises again at 27-39 s (7 joins in 12 s) and calms into the rain act (cam speed 0.33 at 50-55 s, 0.03 at 55-60 s). Camera speed is lowest where the dashcam is static.

### 2.5 Full shot list

| # | start_f-end_f | start_s-end_s | dur (s) | join in (len, type) | camera speed med | obj motion med | still frames (cam<0.12) |
|---|---|---|---|---|---|---|---|
| 1 | 1-37 | 0.00-1.23 | 1.23 | - | 1.00 | 0.79 | 2 |
| 2 | 38-99 | 1.23-3.30 | 2.07 | 0 f, hard cut hidden in a fast camera sweep | 0.17 | 0.69 | 23 |
| 3 | 100-146 | 3.30-4.85 | 1.55 | 0 f, hard cut | 0.11 | 1.10 | 25 |
| 4 | 147-209 | 4.85-6.97 | 2.12 | 7 f, dissolve | 0.37 | 0.28 | 19 |
| 5 | 210-310 | 6.97-10.33 | 3.37 | 0 f, hard cut | 0.29 | 0.41 | 40 |
| 6 | 311-387 | 10.33-12.90 | 2.57 | 10 f, dissolve with a bottom-up soft wipe | 0.23 | 0.49 | 29 |
| 7 | 388-482 | 12.90-16.07 | 3.17 | 0 f, hard cut | 0.09 | 0.48 | 50 |
| 8 | 483-559 | 16.07-18.63 | 2.57 | 6 f, dissolve with a diagonal wipe edge | 0.10 | 1.52 | 44 |
| 9 | 560-834 | 18.63-27.78 | 9.15 | 6 f, mood/time dissolve | 0.07 | 0.74 | 191 |
| 10 | 835-884 | 27.78-29.47 | 1.68 | 9 f, dissolve | 0.15 | 0.47 | 21 |
| 11 | 885-968 | 29.47-32.27 | 2.80 | 0 f, hard cut | 0.40 | 0.63 | 26 |
| 12 | 969-1101 | 32.27-36.70 | 4.43 | 8 f, dissolve | 0.06 | 0.16 | 76 |
| 13 | 1102-1161 | 36.70-38.70 | 2.00 | 0 f, hard cut | 0.15 | 0.37 | 27 |
| 14 | 1162-1310 | 38.70-43.67 | 4.97 | 0 f, hard cut | 0.07 | 0.26 | 114 |
| 15 | 1311-1402 | 43.67-46.73 | 3.07 | 6 f, wipe behind a foreground object | 0.24 | 1.45 | 25 |
| 16 | 1403-1502 | 46.73-50.05 | 3.32 | 8 f, dissolve | 0.32 | 0.57 | 26 |
| 17 | 1503-1657 | 50.05-55.23 | 5.18 | 9 f, dissolve | 0.05 | 0.13 | 89 |
| 18 | 1658-1691 | 55.23-56.37 | 1.13 | 0 f, hard cut | 0.01 | 0.09 | 34 |
| 19 | 1692-1804 | 56.37-60.15 | 3.78 | 12 f, dissolve | 0.02 | 0.20 | 108 |
| 20 | 1805-1867 | 60.15-62.23 | 2.08 | 5 f, dissolve | 0.05 | 0.20 | 38 |

Note: pacing.py cuts shots at the midpoint of each join, so a shot's start_f for a dissolve is the join midpoint + 0.5 f (e.g. shot 4 starts f147 for the 143-149 dissolve); durations are therefore the visible hold between join midpoints.
## 3. Audio (audio.py on rea-video stems; effects.wav passed as --sfx)

Stems: `original.wav` (mix), `vocals.wav`, `music.wav` (music + ambience + SFX, cannot be separated), `effects.wav` (rea-video's SFX guess, 29 ding/pop hits). Music is described by attributes only.

### 3.1 Loudness and level

| measure | value |
|---|---|
| mix integrated | -14.1 LUFS, LRA 2.2 LU, true peak -1.9 dBTP (ebur128) |
| VO stem | -14.21 LUFS |
| music stem (music + ambience + SFX) | -32.18 LUFS; 3 s level range 7.75 dB, std 1.99 dB, max step 2.81 dB per 0.5 s |
| SFX stem (effects.wav) | -33.91 LUFS, active 34 % of the time; effects.wav LRA 15.4 LU, peak -9.8 dBFS (ffmpeg ebur128). Reliability: it is rea-video's separation of ding/pop UI-type hits, bleed from VO is likely; use as candidates [uncertain] |
| music-to-VO gap | mean 18.48 dB, median 18.16, min 14.33, max 22.21, std 1.89, by integrated 17.97 (guide: ~20 dB) |
| gap over time (3 s windows, dB) | 1.5s:15.1, 4.5s:20.6, 7.5s:21.7, 10.5s:19.9, 13.5s:17.2, 16.5s:18.6, 19.5s:16.2, 22.5s:17.4, 25.5s:18.2, 28.5s:16.7, 31.5s:15.4, 34.5s:20.0, 37.5s:18.6, 40.5s:22.2, 43.5s:20.0, 46.5s:18.3, 49.5s:16.6, 52.5s:16.4, 55.5s:19.5, 58.5s:20.4 |
| music level over time (LUFS, 3 s) | 1.5s:-28.5, 4.5s:-34.3, 7.5s:-35.8, 10.5s:-34.7, 13.5s:-32.2, 16.5s:-32.9, 19.5s:-31.1, 22.5s:-31.1, 25.5s:-31.6, 28.5s:-29.5, 31.5s:-30.0, 34.5s:-35.2, 37.5s:-34.7, 40.5s:-35.9, 43.5s:-33.7, 46.5s:-33.3, 49.5s:-32.3, 52.5s:-31.0, 55.5s:-33.6, 58.5s:-33.3 |
| ducking | VO active 96.1 % of the time; music while VO -36.8 dB vs in VO gaps -36.7 dB; depth 0.1 dB; envelope correlation -0.013 = no sidechain ducking, no pumping (bleed bias +/-2 dB) |

The music level is not constant: the bed is loudest at the open (-28.5 LUFS at 1.5 s), falls 6.5 dB by 5.5 s, sits near -32 to -31 through 11-27 s, rises to -28.6 at 30.5 s (the money/crash escalation), drops 7.6 dB at 32.5 s (the insurance dialogue, -36.2 at 33.5 s, the quietest stretch) and climbs again to -30.9 at 51-53 s (the twist) before settling at -33 to -34 for the reveal and payoff. This looks like hand-made level moves per section, not a sidechain.

### 3.2 Music attributes

| measure | value |
|---|---|
| genre / sub-genre | [uncertain] low-register, low-mid-heavy pulse bed with a steady grid (attributes only: energy share sub<60 Hz 12.7 %, bass 60-250 Hz 44.3 %, low-mid 250-1k 38.2 %, mid 1-4k 4.2 %, >4k 0.6 %; centroid 1164 Hz; percussive/harmonic energy 0.80; flatness 0.0022). Reads as a dark, muffled underscore (cinematic/ambient pulse family), not a bright plucked bed. Rea-video found 'no sustained music bed' because it is ~18 dB under the VO and the stem also carries ambience and SFX; the bed itself is real (beat tracker locks on 102 beats) |
| BPM | 99.4 (tempogram 99.4; half 49.7, double 198.8); per 10 s: 0s:123.0, 10s:117.5, 20s:136.0, 30s:99.4, 40s:99.4, 50s:99.4, 60s:99.4; inter-beat std 34.5 ms. Beats are ~0.60 s apart throughout (beats at 0.09, 0.60, 1.14, 1.67, 2.28 ...), so the early 117-136 readings are octave/estimator noise: no real BPM change [uncertain] |
| key / mode | E minor (score 0.79, ok); second A minor (0.577); strongest pitch classes B 1.00, E 0.95, C 0.89, A 0.73 -> E-minor / C-major pitch set, [uncertain] |
| instrumentation | [uncertain]: not measurable from these numbers; low-register content dominates, high band almost empty |
| structure / sections (agglomerative) | 0.09-0.6 s (-32.0 dB, 5.9 onsets/s, the opening hit); 0.6-4.04 s (-34.1); 4.04-12.1 s (-39.1, quietest, 4.6 onsets/s); 12.1-27.91 s (-35.4, 4.3/s); 27.91-32.3 s (-33.3, 5.2/s, densest); 32.3-62.3 s (-37.5, 3.8/s) |
| energy curve (music dB per s) | -33.3 -32.9 -32.5 | -38.7 -38.1 -38.4 -41.0 -39.9 -40.0 -40.0 -37.5 -38.3 | ... peak -30.8 at 30-31 s | trough -42.2 at 33-34 s | -34 to -36 in 44-60 s |
| loop | most likely loop 16 beats = 9.66 s [heuristic]; lags 32 and 24 beats also correlate |
| drops / impacts | none detected (low impacts 0) [heuristic] |
| risers | 2 rise candidates ending at 27.68 s (exactly the word `The money`, f831 is the dissolve 0.1 s later) and 58.4 s (before `absolutely nothing`) [heuristic] |
| whooshes / noise bursts | 0 detected [heuristic] |
| silences / breaks | none; music below -12 dB relative 1.2 % of the time [heuristic] |
| section changes | audible level step at 4.0 s, 12.1 s, 27.9 s (rise), 32.3 s (drop) |
| strong onsets off the 16th grid (SFX candidates, music+SFX stem) | 0.30, 4.11, 10.19, 19.18, 28.28, 29.54, 31.83, 36.99, 38.75, 54.03, 54.59 s = 11 in 62 s [heuristic] |

### 3.3 How the track opens

Music first onset at 0.093 s, VO first sound at 0.11 s (word `He` at 0.00); music level 0-0.25 s -45.6 dB, then -27.1 dB at 0.25-0.5 s (an accent), -30.3 at 0.5-1 s, -32.9 at 1-2 s, -32.5 at 2-3 s (whole-video median -36.5 dB): the bed starts on frame 0 and is 4-6 dB above its median for the first 3 s, then settles. No intro, no fade; the track runs to the last frame (no outro).

### 3.4 Sync of hits to cuts and text pops (tolerance +/-2 f, lift = hit share / chance share over 200 random shifts)

| pair | n | within 2 f | chance | lift | median abs offset (f) |
|---|---|---|---|---|---|
| join_mid_to_beat | 19 | 0.158 | 0.215 | 0.73 | 6.2 |
| join_start_to_beat | 19 | 0.0 | 0.229 | 0.0 | 5.5 |
| join_mid_to_strong_onset | 19 | 0.158 | 0.106 | 1.5 | 10.8 |
| join_start_to_strong_onset | 19 | 0.105 | 0.108 | 0.97 | 11.5 |
| join_mid_to_any_onset | 19 | 0.421 | 0.518 | 0.81 | 2.4 |
| camera_event_to_strong_onset | 66 | 0.121 | 0.105 | 1.16 | 10.7 |
| camera_event_to_beat | 66 | 0.212 | 0.217 | 0.98 | 4.3 |
| object_event_to_strong_onset | 97 | 0.103 | 0.109 | 0.95 | 10.7 |
| caption_swap_to_beat | 182 | 0.192 | 0.22 | 0.87 | 5.1 |
| caption_swap_to_strong_onset | 182 | 0.093 | 0.106 | 0.88 | 12.9 |
| join_mid_to_sfx_candidate | 19 | 0.053 | 0.025 | 2.13 | 24.3 |
| SFX hits (29, rea-video dings/pops) to nearest caption swap | 29 | 0.45 (<=2 f), 0.52 (<=3 f) | 0.38 | 1.2 | 3.0 |
| SFX hits (29) to nearest join (<=3 f) | 29 | 0.03 | 0.06 | 0.6 | 19.0 |

Reading: joins are not beat-locked (lift 0.7-0.8 to beats, 1.5 to strong onsets, n=19, within noise); caption swaps are not beat-locked (lift 0.87); the 29 dings/pops sit near caption swaps only slightly above chance (lift 1.2) and almost never on joins. The edit follows the words (79 % of joins within 3 f of a word onset), not the bed. The only strong coincidences: the f1658 cut (the `It's` reveal) has no hit; the riser candidate ends exactly on `The money` (27.68 s).

### 3.5 SFX

29 hits of 12 distinct sounds (rea-video sound.md): 5 dings at 0.3, 1.5, 17.4, 22.5, 27.2 s; pops at 9.7, 10.2, 14.9, 16.4, 33.9, 38.4, 54.0 s; dings at 11.7, 12.4, 13.5, 14.1, 20.4, 23.7, 26.1, 29.8, 36.8, 46.1, 47.0, 49.9, 51.4, 52.3, 53.2, 54.6, 57.0 s. Density 4.7 hits per 10 s, clustered at 9.7-17.4 s (9 hits, the insurance/money list), 20.4-27.2 s (5), 46.1-54.6 s (8, the twist) and 0 hits during the 38.7-46.1 s cop scene, 55-57 s reveal (only 57.0) and the last 5 s. No whoosh, no impact, no payoff hit; hits never stack (closest pair 9.7/10.2 s = 0.5 s; most are 0.6-1.5 s apart). The ding/pop type sound is a UI/word-pop effect placed on caption swaps (rea-video: 19-20 land on text pops).

### 3.6 Per-shot audio line

| # | frames | s | VO words in the shot | music level (3 s LUFS min..max around the shot) | SFX hits (rea-video) | music-stem strong onsets |
|---|---|---|---|---|---|---|
| 1 | 1-37 | 0.00-1.23 | He slammed the brakes on the highway, | -29.8..-28.5 | 0.3 | 3 |
| 2 | 38-99 | 1.23-3.30 | and the car behind him smashes | -34.3..-28.5 | 1.5 | 1 |
| 3 | 100-146 | 3.30-4.85 | right into his bumper. He climbs | -35.0..-29.8 | none | 2 |
| 4 | 147-209 | 4.85-6.97 | out holding his neck and limping because | -35.8..-31.2 | none | 0 |
| 5 | 210-310 | 6.97-10.33 | he figures whoever hits you from behind always gets the blame. And | -35.8..-32.4 | 9.7, 10.2 | 2 |
| 6 | 311-387 | 10.33-12.90 | sure enough, their insurance pays for his car, his doctor, | -34.7..-32.2 | 11.7, 12.4 | 4 |
| 7 | 388-482 | 12.90-16.07 | and a nice fat check for all that pain he's in. So, | -32.9..-31.4 | 13.5, 14.1, 14.9 | 3 |
| 8 | 483-559 | 16.07-18.63 | the next week he does it again with a different car. He | -32.9..-30.9 | 16.4, 17.4 | 2 |
| 9 | 560-834 | 18.63-27.78 | picks them carefully. A guy on his phone, a kid who just got his license, anyone driving a little too close. Then, he brings a buddy who drives right beside you so you can't swerve. The money | -31.6..-29.5 | 20.4, 22.5, 23.7, 26.1, 27.2 | 6 |
| 10 | 835-884 | 27.78-29.47 | comes in so fast he buys | -31.2..-28.6 | none | 3 |
| 11 | 885-968 | 29.47-32.27 | a nicer car just to crash that one, too. Eventually, | -36.2..-28.6 | 29.8 | 5 |
| 12 | 969-1101 | 32.27-36.70 | the insurance company starts calling. "Sir, this is your fifth neck injury this year." | -36.2..-30.0 | 33.9 | 3 |
| 13 | 1102-1161 | 36.70-38.70 | "Yeah, I've got a really weak neck." | -35.7..-34.7 | 36.8, 38.4 | 2 |
| 14 | 1162-1310 | 38.70-43.67 | But, it's his word against the guy who hit him, and he's counting on everyone blaming the guy in the back. Then, | -35.9..-33.7 | none | 5 |
| 15 | 1311-1402 | 43.67-46.73 | one rainy morning he picks a quiet guy in an old car, | -34.6..-32.4 | 46.1 | 0 |
| 16 | 1403-1502 | 46.73-50.05 | slams on his brakes, and out he comes clutching his neck. But, the quiet | -34.6..-31.0 | 47.0, 49.9 | 3 |
| 17 | 1503-1657 | 50.05-55.23 | guy doesn't yell, and he doesn't even get out. He just points at a little box taped to his windshield. It's | -34.5..-30.9 | 51.4, 52.3, 53.2, 54.0, 54.6 | 5 |
| 18 | 1658-1691 | 55.23-56.37 | a camera, and it filmed | -34.5..-31.9 | none | 0 |
| 19 | 1692-1804 | 56.37-60.15 | an empty road and a man braking for absolutely nothing. And that's | -34.5..-33.2 | 57.0 | 2 |
| 20 | 1805-1867 | 60.15-62.23 | how the dashcam was invented. | -33.6..-33.2 | none | 1 |

### 3.7 Voice

VO is continuous (active 96 % of the time), 3.83 words/s, one narrator voice for all lines (quoted lines read in a character voice by the same narrator); rea-video's final source guess is TTS voice-over (64 %), pitch ~195 Hz. Max gap between consecutive word starts 0.68 s (`absolutely`, 58.64 s), median 0.24 s, P90 0.48 s; 0 gaps > 0.8 s (guide: <= 3 gaps > 0.8 s). The last word `invented.` is not in the YouTube caption text; the on-screen caption proves it at f1846 (61.5 s).

## 4. Transcript and script

Source: YouTube auto captions (`words.tsv`); fixed only where the on-screen caption proves the word: (a) the final word `invented.` is missing in the file but the burned-in caption shows `how the / dashcam / was / invented.` (f1819-1867; its caption starts f1846 = 61.5 s, so I place the word at ~61.5 s), (b) `[music]` at 3.93 s is an artefact and is dropped. rea-video's ASR line `man breaking` is a mis-hearing: caption and words.tsv say `braking`.

| sentence | start (s) | words | text | story-template slot |
|---|---|---|---|---|
| 1 | 0.00 | 17 | He slammed the brakes on the highway, and the car behind him smashes right into his bumper. | HOOK: he + strange act + odd consequence (spoken from frame 1) |
| 2 | 4.56 | 20 | He climbs out holding his neck and limping because he figures whoever hits you from behind always gets the blame. | WORLD RULE (folded into a `because` clause at 6.84 s; no `You see,`) |
| 3 | 10.28 | 22 | And sure enough, their insurance pays for his car, his doctor, and a nice fat check for all that pain he's in. | ESCALATION 0 / proof the trick works (3 listed payouts) |
| 4 | 15.84 | 12 | So, the next week he does it again with a different car. | ESCALATION 1 time marker (`the next week`) |
| 5 | 18.56 | 4 | He picks them carefully. | ESCALATION 1 (a 4-word punch) |
| 6 | 19.72 | 18 | A guy on his phone, a kid who just got his license, anyone driving a little too close. | ESCALATION 1 list of 3 victims |
| 7 | 24.08 | 14 | Then, he brings a buddy who drives right beside you so you can't swerve. | ESCALATION 2 (`Then,`) |
| 8 | 27.68 | 17 | The money comes in so fast he buys a nicer car just to crash that one, too. | ESCALATION 3 / peak of success |
| 9 | 31.84 | 6 | Eventually, the insurance company starts calling. | DOUBTER enters (time marker `Eventually`) |
| 10 | 34.24 | 9 | "Sir, this is your fifth neck injury this year." | DOUBTER quoted line 1 (the only number) |
| 11 | 36.80 | 7 | "Yeah, I've got a really weak neck." | Hero reply, quoted line 2 (joke) |
| 12 | 38.72 | 21 | But, it's his word against the guy who hit him, and he's counting on everyone blaming the guy in the back. | STAKES / hubris (`But,`) |
| 13 | 43.44 | 24 | Then, one rainy morning he picks a quiet guy in an old car, slams on his brakes, and out he comes clutching his neck. | TURN (`Then, one rainy morning`, 69.8 %) |
| 14 | 49.76 | 12 | But, the quiet guy doesn't yell, and he doesn't even get out. | TURN 2 / reversal of expectation |
| 15 | 52.48 | 11 | He just points at a little box taped to his windshield. | REVEAL set-up |
| 16 | 55.12 | 16 | It's a camera, and it filmed an empty road and a man braking for absolutely nothing. | REVEAL (88.6 %) |
| 17 | 59.96 | 7 | And that's how the dashcam was invented. | PAYOFF (origin claim), last word at 61.5 s |

| measure | value |
|---|---|
| word count | 237 (236 in the caption file + `invented.`); pacing.py: 237 words, 3.83 words/s |
| sentences | 17 (mean 13.9 words per sentence; 15 of 17 are one sentence each, `He picks them carefully.` is 4 words) |
| hook wording type | `He` + strange act (slammed the brakes on the highway) + consequence (the car behind smashes into his bumper); oddity stated in the first 3 words, 17-word hook (guide: 9-21 ✓) |
| first word | t = 0.00 s (`He`) |
| reveal position | `It's a camera` 55.12 s = 88.6 % of 62.23 s (guide window 50-85 % - this one is late); the twist starts at `Then, one rainy morning` 43.44 s = 69.8 %, `the quiet guy doesn't yell` 49.76 s = 80 % |
| payoff | `invented.` at 61.5 s, video ends 62.233 s = 0.73 s after the last word start (guide <= 1.2 s ✓); no end card/logo/CTA |
| longest pause | 0.68 s between the start of `absolutely` and `nothing.` (stretched word); no pause > 0.8 s; 16 word gaps > 0.5 s |
| quoted lines | 2 (both in 34.2-38.7 s) |
| numbers used | 1 word-number: `fifth` (plus `this year`); 0 digits spoken; on screen: in-world `2` and `0` days-since flips, dashcam HUD `0 MPH` to `54 MPH` and a timestamp |
| `You see,` rule line | absent; the rule is the `because he figures whoever hits you from behind always gets the blame` clause (6.84-9.8 s) |
| doubter | an insurance agent on the phone (quoted, 34.2 s), not a crowd mocking the hero; the final `doubter` is the dashcam |
| time markers | `the next week` (16.1), `Then,` (24.1), `Eventually,` (31.8), `Then, one rainy morning` (43.4): 4 |
| joke lines | `really weak neck` (36.8 s) and `a man braking for absolutely nothing` (57.9 s); about one every 21 s (guide 10-15 s) |
## 5. Sampled-frame design analysis

Method: one full-res frame (`ffmpeg -ss (n-1)/30`, 1080x1920 PNG) per verified shot, mid-shot, more for long shots (28 frames). Caption: white-fill + dark-outline mask in the band 60-80 % H (cap21 script). Palette: PIL median-cut, 6 colours at 270x480 with area share. Luma/sat/p2/p98 at 270x480 (BT.709 luma, HSV sat); edge = Canny share. Head widths are measured on the white blob where it separated cleanly (f19 357 px, f1130 342, f1675 628) and otherwise read from a 10x10 grid overlay (+/-3 % W) - marked `g`. Outline px are dark runs measured on pixel scans (chin/limb) at 1080 w.

### 5.1 Caption typography (all 28 frames)

Measured: baseline (bottom of white fill) = y 1376 px = **71.7 % H** in 25 of 28 frames (72.3 % in the 3 frames with a descender: f1085 `injury`, f1200 `the guy`, f1130 `really weak`); centred x = 49.6-51.2 % W (median 50.0); fill ascender height 39-55 px, median 41 px (2.1 % H); adding the ~6.5 px outline on both sides gives ~54 px outer, which is the guide's 54 px figure; stroke (dark run beside the white fill) median 7 px (6.5-9; outline plus drop shadow merged); width 76-599 px (7-55 % W) for 1-3 words; heavy rounded geometric sans, white #FFFFFF fill, black outline, soft black shadow below-right (crop at 1:1: `the`, `behind`, `little`, `really weak`). Captions: one level only, sentence case with punctuation kept (`into his bumper.`), no emphasis colour; hard swap (caption swap = 0 f from the word onset in 111 of 182 swaps (61 %), -1 f in 29, +1 f in 21, -2 f in 9, +2 f in 7; within +/-3 f 98 %); in-world texts (radio screen, plates `WHPLSH`, `COBBLERIDGE CASUALTY`, days-since sign, dashcam HUD) are separate set dressing.

| frame | caption | fill h px | baseline %H | width px (%W) |
|---|---|---|---|---|
| 19 | the | 43 | 71.7 | 121 (11 %) |
| 68 | behind | 49 | 71.7 | 250 (23 %) |
| 123 | into his bumper. | 40 | 71.7 | 599 (55 %) |
| 178 | his neck | 40 | 71.7 | 303 (28 %) |
| 260 | behind | 55 | 71.7 | 250 (23 %) |
| 300 | the blame. | 45 | 71.7 | 385 (36 %) |
| 349 | insurance | 41 | 71.7 | 342 (32 %) |
| 435 | check | 41 | 71.7 | 221 (20 %) |
| 470 | in. | 40 | 71.6 | 82 (8 %) |
| 521 | again | 44 | 71.8 | 203 (19 %) |
| 600 | on his | 53 | 71.7 | 214 (20 %) |
| 700 | little | 53 | 71.7 | 169 (16 %) |
| 800 | so | 41 | 71.7 | 76 (7 %) |
| 860 | in so | 39 | 71.7 | 172 (16 %) |
| 925 | crash | 41 | 71.7 | 192 (18 %) |
| 950 | too. | 40 | 71.7 | 140 (13 %) |
| 1030 | Sir, | 39 | 71.7 | 115 (11 %) |
| 1085 | injury | 52 | 72.3 | 197 (18 %) |
| 1130 | really weak | 53 | 71.7 | 417 (39 %) |
| 1200 | the guy | 66 | 72.3 | 274 (25 %) |
| 1270 | blaming | 55 | 71.7 | 296 (27 %) |
| 1350 | picks a | 40 | 71.7 | 246 (23 %) |
| 1450 | out he | 40 | 71.7 | 232 (21 %) |
| 1540 | yell | 49 | 71.7 | 123 (11 %) |
| 1620 | box | 41 | 71.7 | 124 (11 %) |
| 1675 | a camera | 40 | 71.7 | 339 (31 %) |
| 1740 | braking | 43 | 71.7 | 280 (26 %) |
| 1840 | dashcam | 49 | 71.7 | 331 (31 %) |

### 5.2 Frame table (shot-by-shot)

Columns: composition (focal point, thirds, depth layers FG/MG/BG, props, headroom); character (head width % W, outline); lighting/DOF/haze/vignette; camera across the shot (sheets + motion_per_frame: speed median px/f @135 w); overlays; asset type; palette; grade (luma, sat, p2, p98, edge).

| shot / frame | composition | character | lighting / DOF / haze | camera in the shot | overlays | asset | palette (hex area %) | grade |
|---|---|---|---|---|---|---|---|---|
| 1 f19 | Hero head upper-left third (centre x 27 %, y 29 %); strong diagonal of the seat; FG blurred phone (10:24 lock screen) lower-left, MG driver, BG sky and clouds through the windows; ~12 props (visor with a stuck dollar bill, mirror, wheel, pedals, gauges, phone); tight headroom (head 1 % from the visor) | head 33 % W (357 px); torso (yellow) 200-256 px = 56-72 % of head; outline ~12 px; gritted-teeth face (swaps to a smirk at f24) | sun key from frame right through windscreen, warm interior vs cool sky; rim on the roof edge; FG DOF blur on the phone; no haze, no vignette | fast push + roll, speed 1.00 (P90 2.36 = fastest shot), ends in a sweep through the door frame (f35-44) | caption only (+ in-world phone UI) | 2D character on 3D CG render | #1a1824 22, #678cb6 18, #392c32 18, #5c5e79 16, #5a3134 16, #b8c6c0 11 | luma .33 sat .44 p2 .00 p98 .97 edge .086 |
| 2 f68 | Red car lower-right third, white SUV far left (BG), road diagonal leading to the car; sky 55 % of the frame; 5 props (car, SUV, lane lines, power pole, trees); lots of headroom | two tiny heads in car windows ~8 % W (g); face drawn round in the window, outline too small to read | hard sun, specular on the bonnet, soft sky fill; motion haze behind the SUV (smoke); no vignette | slow pull back after the f35-44 sweep, speed 0.17 (23 still frames) | caption only | 3D CG + tiny 2D face | #1183e8 31, #a5a3ad 25, #625382 16, #ced8e5 12, #7487a2 12, #5ca1d4 3 | luma .54 sat .43 p2 .20 p98 .96 edge .082 |
| 3 f123 | Red car fills the right third, white SUV the left two thirds; tiny face in SUV windscreen upper centre; 3 layers (FG car edge, MG SUV, BG road/grass); 6 props + debris flakes | head ~10 % W (g), round-eye shock face | sun from frame right, bloom on SUV headlights, bonnet gloss; soft DOF behind | drift along the car after a 0-frame punch-in (f100), speed 0.11 (P90 2.17) | caption only | 3D CG + 2D face | #334369 23, #9b9dae 22, #b5bdb9 15, #94132f 15, #ecebee 13, #8c6685 12 | luma .50 sat .35 p2 .02 p98 .97 edge .086 |
| 4 f178 | Red car right of centre, hero tiny at left third; dash and wheel fill the lower 45 % (a symmetric centred wheel); 4 layers (bonnet, dash, road, sky); ~15 props (gauges, radio screen `Morning Drive`, vents, wheel) | hero ~8 % W (g), head:body ~1:3.2, stick limbs; no face legible | soft overcast-white bonnet, gauges glow (blue/orange), top 12 % dark headliner = natural vignette; haze on the far road | slow push toward the red car, speed 0.37 | caption + in-world dash UI | 3D CG + tiny 2D figure | #191220 26, #9ba7ab 22, #c2beba 17, #5d5f73 12, #26344e 12, #e8ebe9 11 | luma .46 sat .30 p2 .02 p98 .97 edge .103 |
| 5 f260 | Two characters at the lower-left/lower-right thirds (green-shirt victim holding a broken tail light, hero slumped on the road), road diagonal, white SUV BG centre; 3 layers; ~8 props | green head 18 % W, yellow head 22 % W (g); outline ~13 px (chin scan 13 px); hero face >< with open mouth and a sweat drop; limbs 15 px | hard sun frame left, cast shadow of the figures on the road (soft, 1:1.3), bloom on SUV, BG sky haze | push in then settle, speed 0.29 (40 still frames); the figures wobble | caption only | 2D characters on 3D CG | #1381df 26, #a8a5ae 22, #7c8597 19, #5c3a54 17, #d0dde4 12, #5da1d3 4 | luma .53 sat .43 p2 .05 p98 .96 edge .099 |
| 5 f300 | Victim left-centre, hero slumped lower right, blue car behind-left, white SUV BG; 4 layers | heads 14-16 % W (g) | same sun key; cars give blue/white reflections | slow drift | caption only | 2D on 3D | #5b83ab 28, #adb2b9 22, #423352 18, #dce6ee 15, #7097b9 9, #7aafd5 8 | luma .54 sat .37 p2 .01 p98 .97 edge .097 |
| 6 f349 | Hero left of centre next to the red car, agent with a PAID stamp right third, house and tree BG; lawn takes the lower 45 % (grass blades); 4 layers, ~7 props | hero head ~8 % W (g), agent ~10 % W (g); hero wears sunglasses | hard sun frame left, long soft cast shadows on the lawn; hazy blue sky; no vignette | slow low push-in, speed 0.23 | caption + in-world `PAID` stamp (red type-on) | 2D on 3D | #554d2e 29, #0f85f3 25, #0565d4 16, #78ab6a 15, #dedddd 13, #4e8c77 2 | luma .47 sat .69 p2 .12 p98 .94 edge .157 |
| 7 f435 | Gurney hero centre-left, doctor off-left, agent right third beside the red car, house facade and garage BG; 3 layers, ~12 props (gurney with clipboard, hose-reel, siding, porch pole) | hero head ~14 % W (g), agent ~15 % (g); wide smile with arms up | sun key frame right, bluish shadow side of the white siding; soft contact shadows under the gurney | slow push with a lateral drift, speed 0.09 (50 still frames) | caption only | 2D on 3D | #453a33 27, #90aca6 16, #fefdfd 15, #e6e2dd 15, #58796f 14, #1e6b95 14 | luma .56 sat .43 p2 .08 p98 1.00 edge .161 |
| 7 f470 | Dollar-bill confetti over the whole frame, hero centre-top third, cash pile lower-left, agent lower right, sky strip top; 4 layers; 200+ bill particles | hero ~17 % W (g), agent ~15 % (g) | same sun; bill particles are a flat green/white particle mass with no outline | confetti falls; slow push | caption only | particle sim on 3D + 2D figures | #699995 22, #3c4a5f 21, #c9d7c5 17, #f8fdf5 15, #91d298 13, #e8eae0 11 | luma .65 sat .35 p2 .16 p98 1.00 edge .225 |
| 8 f521 | Red car left, driver's smirking face in its window, teal car right; trees BG; lane stripe diagonal bottom; 3 layers | head ~14 % W (g), tiny; no readable outline | hard sun frame right, bonnet specular; slight DOF on the trees; no vignette | slow tracking, speed 0.10 | caption only | 3D CG + 2D face | #7d7787 27, #47545f 24, #60acd4 23, #e3172c 11, #acc7d9 9, #5991a8 7 | luma .48 sat .43 p2 .18 p98 .85 edge .121 |
| 9 f600 | Red car front centred in the lower half (symmetric, centre axis), neighbour car left, dense traffic receding to a vanishing point; purple dusk sky top third; 5 layers, 12+ cars | heads in the windscreens ~8 % W (g); tiny round faces with expressions | low warm sun behind the camera; headlight bloom (left lamp 40 px halo); rim light on the red bonnet; vignette-ish dark road bottom | camera tracks backwards ahead of the car for 9.15 s, speed 0.07; the parallax of lane lines and cars drives it (191 'still' frames) | caption only | 3D CG + 2D faces | #3a213c 27, #7b66c3 24, #563a68 15, #e4c4d5 14, #b492ba 11, #bf265a 9 | luma .40 sat .48 p2 .05 p98 .93 edge .078 |
| 9 f700 | Teal car right, red car lower-left, black pickup BG; houses and trees on the horizon, orange lane line diagonal; 4 layers | faces ~8 % W (g) | dusk key from frame left, green body specular, shadows purple | same take | caption only | 3D CG + 2D faces | #0d0631 26, #6e5b99 24, #261835 16, #8d8484 13, #a1b5a8 12, #ac172d 9 | luma .31 sat .64 p2 .02 p98 .82 edge .097 |
| 9 f800 | Black pickup left, teal car right, red car bottom-left; houses BG | faces ~7 % W (g) | headlights bloom; dusk sky gradient purple to orange | same take | caption only | 3D CG + 2D faces | #0a052b 26, #62515c 22, #797c5b 15, #281833 15, #8fb496 13, #b20c24 9 | luma .28 sat .65 p2 .00 p98 .83 edge .116 |
| 10 f860 | Hero centred upper third, arms up, on a huge cash pile (lower half), garage gable and vent circle behind; 3 layers, thousands of bills | hero ~16.7 % W (g), head:body ~1:3, stick limbs 15 px, sunglasses | lilac overcast key, soft shadows, bills have specular glints; no haze | slow push, speed 0.15 | caption only | 2D on 3D (bill pile is heavy particle/mesh CG) | #4b615e 20, #323243 19, #78667f 17, #93a097 16, #798381 15, #bbc5b7 13 | luma .45 sat .34 p2 .05 p98 .85 edge .195 |
| 11 f925 | Night driveway: hero left of centre, cash pile lower-left, green sports car with a red ribbon centre, white SUV right; sky top 25 %; 4 layers | hero ~11 % W (g) | blue moon key, white headlight bloom on the SUV, red ribbon accent; vignette from the dark sky | pan right, speed 0.40 | caption only | 2D on 3D | #001179 30, #131930 25, #82888c 16, #324659 11, #b9c2b2 10, #00084a 7 | luma .27 sat .64 p2 .02 p98 .88 edge .085 |
| 11 f950 | Hero left third, smoke plume centre, crashed SUV right; cash pile lower-left; 4 layers | hero ~14 % W (g) | night blue, smoke is a soft grey volume, headlights bloom | pan | caption only | 2D on 3D | #000e6a 28, #878a8f 23, #091541 15, #686a76 13, #b8bcae 10, #2f2948 10 | luma .31 sat .55 p2 .00 p98 .85 edge .081 |
| 12 f1030 | Agent centred-lower, chair back behind, framed portraits in the left column, skyscraper right third, desk bottom; symmetric office axis; 4 layers, ~15 props (days-since sign, nameplate, phone, lamp, 3 framed pictures showing the characters) | head 35 % W (381 px blob), black bob hair, outline ~14 px (g); half-lid eyes | window key frame right (cool sky), warm wood bounce; no haze; light vignette (corner luma lower) | slow push, speed 0.06 (76 still frames) | caption + in-world `2` / `0` flip sign | 2D on 3D | #a35c45 21, #7ca6b2 21, #532f2a 19, #abc3cf 14, #f1ebd6 13, #5c7692 12 | luma .53 sat .41 p2 .07 p98 .98 edge .103 |
| 12 f1085 | same as f1030, mouth open, sign now `0` | head 35 % W | same | same | caption + in-world sign | 2D on 3D | #a35c47 21, #7ca6b1 20, #522f2b 19, #abc3cf 14, #f1ebd6 14, #5c7692 12 | luma .53 sat .40 p2 .07 p98 .99 edge .106 |
| 13 f1130 | Hero centred in the left two thirds standing in a pool, duck lower right, house with a lit door right, string lights arcing upper left; 4 layers, ~12 props | head 31.7 % W (342 px blob), outline 16 px (chin scan), sunglasses on the hair, eyes-closed smile | warm string-light bulbs with bloom (halo ~40 px), cool blue night, pool glow; strong vignette (p2 0.00) | slow push, speed 0.15 | caption only | 2D on 3D | #557876 22, #04144a 18, #413139 18, #222031 16, #fbf2cb 14, #96c09c 12 | luma .38 sat .56 p2 .00 p98 .99 edge .093 |
| 14 f1200 | Cop centred, hero left, lime car right; house gable with round vent top, wall of cash behind; 4 layers; 15+ props (bills on the ground, shrubs, porch light) | cop head 14.9 % W (161 px), hero ~11 % (g); cop wears a wide-brim hat, V brows | porch light key from above-left, headlight rim on the car, blue night ambient; cast shadows of figures on the driveway | slow push, speed 0.07 (114 still frames) | caption only | 2D on 3D | #040b34 23, #434458 20, #616468 17, #362c42 16, #211f37 14, #afb592 10 | luma .26 sat .49 p2 .00 p98 .85 edge .099 |
| 14 f1270 | Cop centre, victim right, hero far left third, lime car behind; house and vent top-left; 4 layers | cop 12 % W, victim 14.3 % W (154 px), heads round with 12-14 px outline; legs long thin 15 px | porch light cone on the pavement (soft hot spot), blue sky vignette, steam plume | slow pull, speed 0.07 | caption only | 2D on 3D | #1e2961 34, #0d1654 20, #020c44 17, #3e435e 12, #979a8c 10, #1b1e4c 7 | luma .20 sat .67 p2 .01 p98 .83 edge .066 |
| 15 f1350 | Wagon side window fills the lower 60 %, quiet driver head centre-left, red car passing BG-left, trees top; 4 layers; rain streaks | head ~25 % W (g), drawn through glass with a reflection overlay | overcast cool key, wet-road reflection of red tail lights, glass sheen; haze in the trees | drift forward, speed 0.24 | caption only | 2D on 3D | #22323b 25, #3e5354 19, #5a7276 19, #08151e 18, #19131d 10, #96adb4 9 | luma .27 sat .49 p2 .01 p98 .86 edge .105 |
| 16 f1450 | POV: red car centre, hero left third stepping out, dash and cluster in the lower 35 %, headliner dark top; symmetric wheel at the bottom; 4 layers; ~15 props (gauges with needle, vents, plate `WHPLSH`) | hero ~7 % W (g), hunched with a hand at the neck | overcast sky, red light-bar glow on the wet road, dash dark; headliner vignette | slow push, speed 0.32; wipers sweep | caption + in-world gauges and plate | 2D on 3D | #212326 26, #13171d 18, #4a545d 17, #7aa0b0 14, #bdd3d6 13, #392a2c 12 | luma .32 sat .27 p2 .03 p98 .90 edge .063 |
| 17 f1540 | Quiet driver left third, hero head behind the glass right of centre, dashcam box with a red LED upper right, diagonal pillar slicing the frame top-right; 5 layers; ~20 props (seat dots, mirror, shift stick, belt) | quiet head 29.7 % W (321 px), hair a dark mass, deadpan half-lids; hero head ~12 % | overcast sky key from upper right, light shaft through the glass, dark cabin bottom; slight vignette | slow dolly toward the windscreen, speed 0.05 (89 still frames) | caption only | 2D on 3D | #4e5757 24, #0f131a 24, #4b3e40 15, #64767c 14, #2a2d31 13, #8eacbd 10 | luma .30 sat .31 p2 .00 p98 .88 edge .060 |
| 17 f1620 | Hero (goggles, yellow shirt) walking on the dash right of centre, quiet guy cut off at the left edge, dashcam box in the centre, wheel low-left; 4 layers | hero head ~21 % W (227 px), limbs 15 px, standing figure head:body ~1:3 | blue sky through the glass, light shafts (God rays) crossing diagonally, dark dash | dolly, speed 0.05 | caption only | 2D on 3D | #12151b 22, #4c5a60 21, #658798 18, #423b3d 16, #2a2b30 15, #9db6b9 8 | luma .31 sat .30 p2 .01 p98 .84 edge .067 |
| 18 f1675 | Hero head dead centre top-half, torso and claw hands bottom, dash bottom 25 %; rain sky and highway BG; HUD top corners; 3 layers | head ~58 % W (628 px blob; ~61 % incl. outline), outline 15 px (chin scan), goggles on the hair, sweat drop, ring eyes then a wavy frown; torso 364-370 px | cool overcast, light rim top of the head, dash gloss, rain streaks (1-2 px lines); no vignette | static dashcam, speed 0.01 | caption + in-world HUD text (REC, MPH, timestamp) | 2D on 3D with HUD | #7da7c7 23, #0f1e2e 23, #384752 19, #63899f 14, #e9e5cc 11, #24313e 10 | luma .41 sat .47 p2 .02 p98 .98 edge .063 |
| 19 f1740 | Dark sedan centred on the road ahead (symmetric one-point perspective), bonnet reflection 28 % bottom; HUD top; 4 layers; rain; wipers pass | no character | overcast, dark tail lights with glow, wet road reflections, haze at the vanishing point | static dashcam (speed 0.02 median); car and wipers move | caption + in-world HUD | 3D CG | #152e3f 21, #436376 19, #94b8ce 17, #698ea5 16, #323d43 14, #d5e8ed 13 | luma .45 sat .38 p2 .01 p98 .97 edge .054 |
| 20 f1840 | Driver head right third, dashcam on the windscreen upper centre with a lit lens and a red LED, seats left, blue ring knob bottom; 5 layers; ~15 props | head ~42 % W (g), dark messy fringe, half-lids with a smirk later; outline ~14 px | overcast key through the glass; seats warm tan after the in-shot relight; lens specular glint | slow push, speed 0.05 | caption only | 2D on 3D | #62788b 24, #40424f 23, #b3aea5 15, #71a3ca 13, #b3cce1 13, #dee6ea 12 | luma .55 sat .26 p2 .09 p98 .98 edge .061 |

Chosen frames and their palettes confirm the palette flips: day blue/cyan (f68, f260, f349), dusk magenta-purple (f600, f700), night ultramarine (#001179, #000e6a, #1e2961, f925-f1270), office warm wood vs cool sky (f1030), rain grey-green/teal (#22323b, #212326, f1350-f1540) and dashcam blue-teal (f1675-f1740). Grade across the 28 frames: luma 0.20-0.65 (median 0.45), sat 0.26-0.69, p2 0.00-0.20 (blacks are lifted only in the day frames; night/rain frames crush to p2 0.00-0.03), p98 0.82-1.00; edge density 0.054-0.225 (guide 0.21-0.34: only the confetti frame reaches it).

### 5.3 Priority A - how the SET surfaces are made to look inked/painted instead of clean CG

Finding: **the sets are not inked**. No outline is drawn around any 3D object (cars, houses, road, furniture): every set edge is an anti-aliased lit edge. What reads as `painted` is limited to: sky and clouds, hand-drawn-looking surface texture lines, particle/prop detailing, painterly hair on the characters. Measured/seen examples:

- Ink lines on set edges: none at 1:1 in any of the 28 frames (cars at f68, f123, f260, f521, f600, f700; houses at f435, f860, f1200). The only dark lines on set objects are lit panel gaps (1-2 px) and the thin black hairlines painted into textures (below). Colour of set edges is the object colour against the neighbour, not a dark ink.
- Painted texture: **clapboard siding at f435** is drawn as sparse near-black hairline dashes, 2-3 px thick, 20-40 px long, irregular spacing (a drawn texture, not geometry; crop (300,200)-(900,700)); the **sky at f68/f260** is an airbrushed vertical gradient (#1183e8 to #5ca1d4) with painted cloud shapes in 2-3 tonal steps with feathered 3-6 px edges and a lighter rim (anime-style clouds), no outline; grass at f349/f435 is a dense blade texture; road asphalt is a fine noise grain with white painted lane lines; dollar bills (f470, f860) are 1-2 px dark-edged paper rectangles in a particle mass.
- Hatching/brush: **hair** on every character carries directional brush streaks (2-3 px radial strokes in the hair, mid-brown over dark brown plus a soft highlight band) - f19 and f1675 crops; this is the only hatch-like marking found. No stippling, no cross-hatching on set surfaces.
- Shading: **lit, not painted**: soft shadows, specular gloss on cars (f68 bonnet, f123 SUV, f600 red bonnet), headlight/string-light bloom (halo 40 px at f600, f1130), volumetric light shafts (f1620), rain streaks (1-2 px lines at f1350-f1740), wet-road reflections (f1350, f1450, f1740), DOF blur on the foreground (f19). Characters receive cast and contact shadows (f260, f1200, f1270) and scene tint.
- Geometry: **perfect** (straight edges, true perspective, accurate car/house models, 12+ cars in one frame at f600); the only `wonky` things are the drawn characters and props that are drawn in 2D: the hero's head circle, and in-world signs.
- Backdrops: true 3D with camera parallax (the 9.15 s take f560-834 has parallax of lane lines and cars; 191 low-camera-speed frames but strong depth flow); no flat painted backdrops found.
- Gloss: strong and deliberate on cars/glass/wet road; none on the 2D characters (flat fill).

### 5.4 Priority B - how the BODIES are built

- Silhouette: round-to-slightly-oval white head (circle, width/height ~1.0-1.2; hair as a separate mass), small rounded-rectangle `bean` torso, stick limbs; readable at 8 % W only through colour blocking (yellow shirt, green shirt, maroon hoodie, grey suit).
- Shoulder/hip/hem width vs head: at f19 the yellow torso is 200-256 px wide at chest/hip vs head 357 px = 56-72 % of head width (no distinct shoulders - the torso is a tapered bean, widest at the belly); f1620 torso 175-184 px vs head 270 = 65-68 %; f1130 196-240 vs ~340 = 58-70 %; f1675 (CU) shirt 364-370 vs head 628 = 58-59 %. Hem: flat bottom with rounded corners (radius ~10-15 px at f19, f1620); no hip.
- Corner roundness: head fully round; torso corners rounded ~10-15 px; shirt collar has two small button circles (f19, f1620, f1675).
- Limbs: arms and legs are single monoline tubes 15-21 px thick at 1080 w (f19 forearm ~21 px; f1620 leg/arm 15-16 px; f1675 claw hands ~25 px dark mittens) = 5.5-6.5 % of head width in MS, same dark brown-black as the head outline (#2a1a1c range). Limbs do not taper; legs are 2-3 head-heights long (standing figures: head:body ~1:3 at f860, f1620; ~1:3.2 at f178).
- Elbows/knees: they bend with a simple angle (f19 arm bent holding the wheel, leg bent on the pedal; f1620 knees bent while walking on the dash; f260 hero slumped with an S-curve spine). No squash/stretch.
- Line of action/lean: strong diagonal lean for emphasis (f260 slumped against the car, f860 arms up and back-arch, f1620 forward stride), vertical rigid sitting for the deadpan driver (f1350, f1540, f1840).
- Hands/feet: hands are small dark mitten/ball shapes with a hint of knuckles (f19 hand on the wheel; f1675 claw hands), feet are tiny bent hooks or just the limb end (f19 foot on pedal); no fingers.
- Outline: head outline 12-16 px at 1080 w on large heads (chin scans: f1675 15 px, f1130 16 px, f1540 15 px, f260 13 px; f19 ~12 px by eye) = 2.4-3.7 % of head width (guide: 2-2.5 % MS, 14-22 px CU ✓), slight thickness variation along the contour, colour near-black brown; set lines none.
- Faces: ring/dot eyes, half-lid bars, V/flat brows, wavy mouth, sweat drops; swap cadence: face change every 0.3-2 s in the long shots (f1-37: gritted teeth f19 -> smirk f24 -> grin f36); hard swaps with no in-betweens.

### 5.5 Character head size per shot type

MS (f19 33 %, f1030 35 %, f1130 32 %, f1350 25 %, f1540 30 %), CU (f1675 58-61 %, f1840 42 %), wides (f68, f123, f178, f349, f600, f700, f800, f1450: 7-14 %). Guide: MS 30-39 %, CU 45-85 %, wide 8-23 %: matches (f1840 is a bit below the CU band).

## 6. NEW vs master guide

Each item: finding, evidence (tool + frame/time), how it differs from or adds to the guide.

| # | Finding | Evidence | vs guide |
|---|---|---|---|
| 1 | 8 of 19 verified joins (42 %) are 0-frame hard cuts (f38, 100, 210, 388, 885, 1102, 1162, 1658); 10 dissolves (53 %) of 5-12 f; 1 wipe | joins.verified.csv, every-frame jpgs, blend-fit per frame | Guide: nearly all joins are dissolves, 0-2 hard cuts. Here hard cuts are a main join type. |
| 2 | A wiper-blade wipe join of 6 f at f1308 (hidden behind a foreground object); also the hard cut at f38 is hidden inside a camera sweep | every-frame jpgs f1305-1315, f35-41 | Not in the guide. Neither was in the auto list; both added by hand. |
| 3 | Auto detector: 16 of 19 candidates re-timed, 3 false alarms (f1291 steam/flicker, f1649 character tilting on windscreen, f1825 in-shot relight) | reconciliation table in section 1 | Detector is unreliable for hard cuts and relights; ffmpeg scene>0.25 caught 7 hard cuts, missed f38 and all 11 dissolves/wipes. |
| 4 | Pacing: ASL 3.11 s, median 2.68 s, max 9.15 s single take (f558-831 stretch), min 1.13 s; 19.3 shots/min | pacing.py | Slower and with a much longer hold than the guide's typical range; the 9.15 s take is a long tracking move with a new gag every ~2 s inside it. |
| 5 | Visual-change rate far above cut rate: 3.05 joins per 10 s but 182 caption swaps (2.92/s) | pacing.json, caption dwell mean 0.34 s | The caption stream, not the cuts, carries the tempo. |
| 6 | Captions: 61 % swap on the exact word frame, 98 % within +/-3 f; baseline 71.7 % H; 1-3 words; heavy sans white, black outline ~7 px | caption table section 5 | Confirms and quantifies the guide. |
| 7 | Hook is a plain declarative action line ("He slammed the brakes on the highway...") with no "You see," opener | words.tsv 0.00 s | Guide's "You see," hook marker is absent. |
| 8 | Doubter is an insurance agent in a quoted exchange (2 quoted lines, 34.2-38.3 s); no separate "world rule" voice | transcript | Doubter delivered as dialogue rather than narration. |
| 9 | Reveal "It's a camera" at 55.12 s = 88.6 % of runtime; last word at 61.5 s, 0.73 s before video end | words.tsv, section 4 | Late reveal, very short tail. |
| 10 | Music: steady 99.4 BPM bed, E minor, at -32.2 LUFS, 14-22 dB (mean 18.5) below VO; no ducking (0.1 dB); bed swells 7.75 dB (loud at 30 s, quiet 33-40 s); risers heuristically end at 27.68 s and 58.4 s | audio.py / audio.json | Guide: constant bed, ~20 dB under. Here level moves with the story and gap varies 14-22 dB. Joins are not beat-locked. |
| 11 | SFX bed is separate at -33.9 LUFS (29 hits, 12 sounds per rea-video); only 45 % land within 2 f of a caption swap (chance 38 %, lift 1.2); within 3 f of a join 3 % vs chance 6 % | audio.json | SFX are weakly sync'd to text and not to cuts. |
| 12 | Mix is -14.1 LUFS, LRA 2.2, true peak -1.9 dB | audio.py | Loud, narrow-range mix. |
| 13 | Camera-static dashcam hold of 3.8 s (shots f1658-1804, median flow speed 0.01-0.02) | motion_per_frame.csv | Guide's constant gliding camera has a deliberate exception for the reveal. |
| 14 | Sets are lit, glossy game-engine-style CG with bloom, rain and light shafts, no ink lines on set edges; "painted" cues are limited to sky/clouds, 2-3 px hairline dashes on clapboards and hair brush streaks | section 5 priority A | Guide describes painted/inked sets; this video's sets are not inked. |
| 15 | Characters are flat bean figures: head outline 12-16 px, limbs 15-21 px (5.5-6.5 % of head width), torso 56-72 % of head width; head width ~33 % W (MS), ~60 % (CU), 7-14 % (wides); they receive cast shadows on the 3D set | section 5 priority B | Adds measured proportions and the cast-shadow integration. |
| 16 | Palette flips per time/mood beat: blue day, purple dusk, deep-blue night, office wood, pool string lights, grey-green rain (S1-S7) | palette table | Matches the guide's "palette per beat" idea; here 7 scenes in 62 s. |
| 17 | In-world HUD text (dashcam date 11/07/2026, one day before the publish date 2026-11-08), phone clock, plate, sign "DAYS SINCE ... LAST NECK INJURY" 2 then 0 | zoomed frames | In-world text is a recurring gag/prop device, not caption. |
| 18 | Auto captions: "breaking" in the ASR text is "braking" (on-screen caption and picture prove it) | transcript | Mis-hearing fixed. |

## 7. rea-video fields

Source: /root/work/out/21_e9NoHjAXYIY/ (copied to OUT/rea-video/). Review applied with `--by sonnet-agent`; summary re-run afterwards (OUT/rea-video/summary.txt). Rea frame numbers are 0-based, mine 1-based (rea @n = my frame n+1).

### VIDEO.md front matter
| Field | Value | Agree? |
|---|---|---|
| videomd / name | 1 / 21-e9nohjaxyiy | n/a |
| description | "Made with (inferred): 3D render 90 %, 2D animation 10 %" | Partly. The frames are 2D flat characters on 3D CG sets, so a 90/10 split by duration is a fair proxy; it is not live action (its first pass said 92 % live-action; corrected in review). |
| source | 21_e9NoHjAXYIY.mp4, sha256 046ea1e7..., 62.233 s, 1080x1920, 30 fps, 9:16 | Agree (matches ffprobe; 1867 frames). |
| shots | 19 | Agree with the count, not the cut set: my 19 joins give 20 shots. Rea misses the join at f480 (inside its shot 7); its shot 7 is split at 16.07 s in the review. So rea 19 shots = my 20 minus that one. |
| lang | en | Agree. |
| made_mix | cg_3d 0.902, anim_2d 0.098 | Agree as proxy. |
| confidence | 0.748 | [uncertain]; I have no independent measure. |
| readers | tools, agent | n/a |
| open_questions | 5 | See below. |
| generator | rea-video 0.1.0 | n/a |

### VIDEO.md body
| Heading | Value | Agree? |
|---|---|---|
| Verdict | Mixed: 3D render 90 % + 2D animation 10 %; overlays text labels, static sticker, subtitles, title; real material UI screenshot 2.1 s; audio voice + 29 SFX; packaging 56 subtitle lines, text labels x91, stickers x1, 20 SFX on pops | Disagree on three points: (1) "real material: UI screenshot 2.1 s" is wrong, the phone and dashcam HUD are CG set dressing; (2) the 91 text labels and the "title/sticker" are in-world text plus OCR noise, the true captions are the 1-3 word white swaps at 71.7 % H; (3) 29 SFX across 12 sounds is plausible (I count candidates in effects.wav, see audio.json). |
| Narrative | #01-03 grab, #04 set scene, #05-06 info, #07 evidence, #08 info, #09-10 evidence, #11-12 turn, #13 set scene, #14 turn, #15 evidence, #16 turn, #17 conclusion, #18 evidence, #19 conclusion | Agree broadly. My mapping: hook 0-4.8 s, world rule ~9.8 s, escalations 12.9-32 s, doubter 32-38.7 s, turn 43.6 s, reveal 55.1 s, payoff 56-62 s (section 4). |
| Made with | 3D render 90 %, 2D animation 10 % | Agree as proxy. |
| Remake | 16 3D + 3 2D shots -> 5 generation units, 5 Seedance 2.0 calls | n/a (planning output; I do not copy or remake). |
| Real material to collect | 1 shot (3 %) | Disagree: none; no real material present. |
| Next steps | remake / remake-plan commands | n/a |
| Open questions (5) | #4 55 % 3D vs 2D; #5, #9, #17 2D rests on one image reader; no AI listened to the soundtrack | Agree they are open. Shots 5, 9, 17 are flat characters over 3D set, consistent with a mixed look. Soundtrack: I measured a music bed (below). |
| Map | 8 files with token counts | Agree. |

### video/timeline.md
One line per shot (19), keys story/seen/act/camera/overlay/made~/material~/remake/flag. Values after review match the shot table in section 1 within one frame (0-based numbering). Disagree with: "material~ rendered by the creator" (fine) but the "transition zoom" on #02 (it is a hard cut at f38 hidden in a camera sweep, not a zoom transition); overlay "static sticker" on #01-#02 (not a sticker; in-world text); no entry for the f480 join.

### video/content.md
| Field | Value | Agree? |
|---|---|---|
| Narrative line table | 14 rows 0.0-62.2 s with jobs | Agree on jobs. Row 1 hook 0-4.8 s: agree. Row "#17 55.2-56.3 s reveal": agree (my word start 55.12 s). |
| Script | 13 lines, local speech recognition, delivery "measured, 3.8 words/s" | Agree on rate (3.83 words/s measured). ASR error "breaking" should be "braking". The 13 lines vs my 17 sentences: it merges at pauses; mine split on sentence punctuation. |

### video/cast.md
| Field | Value | Agree? |
|---|---|---|
| Characters A-E | Hero scammer (yellow shirt), green-shirt victim, insurance agent (suit, red tie), cop (wide-brim hat), quiet driver (maroon hoodie) | Agree. |
| Scenes S1-S7 | highway day, suburb, dusk traffic, night driveway, office, pool night, rainy highway | Agree; matches my palette flips. |
| Props | red hatchback, cash piles, days-since sign (2 then 0), dashcam with red LED | Agree. |

### video/sound.md
| Field | Value | Agree? |
|---|---|---|
| Loudness | -17.0 dBFS, peak -2.3 dBFS | Different metric (dBFS RMS) from my LUFS: mix -14.1 LUFS, TP -1.9. Not contradictory. |
| Sources | TTS voice-over, SFX from library | Agree it sounds like synthetic VO [uncertain; I cannot prove TTS]. |
| Voice | 79 % of duration, pitch ~195 Hz | [uncertain]; my VO stem is -14.21 LUFS. |
| Music | "No sustained music bed detected" | Disagree. A steady bed exists at -32.2 LUFS, 99.4 BPM, E minor (audio.json), 14-22 dB below VO. |
| Sound effects | 29 hits, 12 sounds (ding/pop), 20 on text pops | Agree with the order of magnitude; my sync test: 45 % within 2 f of a caption swap vs chance 38 %. |

### video/rhythm.md
| Field | Value | Agree? |
|---|---|---|
| Key frames per shot | 0-based frame numbers per shot | Agree after +1 offset; note rea shot boundaries @37, @99, @144, @209, @307, @386, @557, @831, @883, @965, @1100, @1160, @1308, @1400 vs mine: 38, 100, 143-149 dissolve, 210, 306-315 dissolve, 388, 557-562, 830-838, 885, 965-972, 1102, 1162, 1308-1313 wipe, 1399-1406 dissolve. It misses f480 and several later ones (f1498, f1658, f1686, f1803). |
| Cut rate | 17.4 cuts/min, avg 3.28 s | My measured values: 19.28 shots/min, ASL 3.112 s. Differences come from the missed joins. |

### video/look.md
| Field | Value | Agree? |
|---|---|---|
| Visual style | flat 2D bean characters, 14-16 px dark outline, stick limbs, "3D painted-texture sets" | Agree on characters; disagree on "painted-texture sets": sets are lit glossy CG (priority A). Limbs are 15-21 px thick tubes, not hairline sticks. |
| Framing | medium close-up 47 %, medium 43 %, wide 7 % | [uncertain]; my head-width measure: MS ~33 % W, CU ~60 %, wide 7-14 %. |
| Camera | moving camera 100 %, push-in typical | Disagree on 100 %: the dashcam hold f1658-1804 is static (speed 0.01-0.02). |
| Lighting | soft frontal, ratio 1.2:1, cool, shallow DOF | Partly. Light varies per scene (sun, dusk, window, string lights, overcast), as the agent-review rows say. Shallow DOF/bloom: agree. |
| Grade | natural, normal sat/contrast, overall cool | [uncertain]; palette flips per beat. |
| Editing | 17.4 cuts/min, 3.28 s, no live-action | Cut rate see rhythm; "no live action": agree. |
| Per-item measurements (19) | framing, camera, lighting rows | Agree with agent-review rows (virtual CG camera, game-engine render, motivated key per scene). |

### video/packaging.md
| Field | Value | Agree? |
|---|---|---|
| Subtitles | 56 lines, white text black outline, line height 5.2 %, hard in x42, fade in x4 | Partly. Real captions: 182 swaps (2.92/s), 1-3 words, ascender ~41 px median, stroke ~7 px, baseline 71.7 % H, hard swap. Rea's 56 merges swaps. |
| Text labels x91 | "The money", "comes"... | Disagree: these are the same captions split by OCR plus in-world text. |
| Counters x2 | "120", "160-100" | Disagree: in-world props [uncertain which]. |
| Stickers x1 | in-world text note, corrected in review | Agree with the correction. |
| SFX hits on | subtitle x10, label x10, cut x1 | Agree roughly. |
| Persistent layers | the real captions 0.0-62.2 s | Agree. |
| Exports | subtitles.srt, overlays.ass, timeline.json | n/a (not copied; text of the lines is not reproduced here). |
| Text timeline (120 rows) | per-row time/kind/text/style | Agree on timing to within a frame or two for sampled rows; style row "fade in" x4 is a short fade not a hard swap [uncertain]. |

### video/remake.md
| Field | Value | Agree? |
|---|---|---|
| Step by step (8 steps) | write content, collect material, AI shots, voice, edit, subtitles, SFX, compare | n/a (planning; this task is analysis only; not used). |
| Generation units G1-G5 | 5 units of <=15 s | n/a. |
| Real material to collect | UI screenshot | Disagree (none). |
| Acting and emotion | per-shot smug / worried / deadpan cues | Agree with the performance fields I set in review. |

### video/shots/01.md ... 19.md
Each shot file lists time span, label_probs, evidence, description, narrative role, performance, remake route. After my review all 19 carry: render class 3D (CG set) with 2D flat characters; descriptions rewritten from the frames; shot 7 split suggested at 16.07 s (= my join f480). I agree with the final text of every shot file (I wrote it); the only residual disagreement is with the automatic fields I could not override (confidence number, remake unit grouping).
