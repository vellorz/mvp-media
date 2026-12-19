# Detroit round 1: shot-by-shot verifier (slice 2 of 6)
Video: /root/det/out/det_r1b_2k.mp4 (sha256 fa9007ce1b8ae565..., ffprobe: h264 1440x2560, 30/1, 1670 frames, AAC 48 kHz, 55.667 s).
Method: all 279 six-frame samples were viewed as per-shot labelled montages. S01, S04 and S20 were checked at every 2nd frame (face-band crops at 2K). Suspect spots were checked frame by frame at 2K with ffmpeg select. Other checks: a frame-difference scan (90x160 grey, every frame), a phase-correlation and ORB-affine camera tracker on the 720p copy, rick-spec/metrics.py, and rick-spec/dissolve_curve.py. The five builder probes were re-run read-only on /root/det/blend/det.blend (sha256 15d1557d... before and after, unchanged). occprobe was run from a scratch copy so that it did not overwrite /root/det/bridge/occprobe.json (unchanged, 8f061ebc...). Three extra read-only Blender probes were written in scratch: a face-card count per head per frame, a camera-key dump and an event-key count.

## Probe re-runs (output)
- armprobe.py: `ARMPROBE 0 samples 0 pairs`. There were no hits, but the probe models each arm as a straight 2-point card from bend presets, so it is weak evidence. My every-2nd-frame look at S01/S04/S20 found no arm crossing a face.
- occprobe.py (MIN=0.08): `OCC S05 S05_x0_fanman 406-406 n 1 max 0.08 by S05_x1_fanlady_arm-1_arm`. One frame sits exactly at the limit, the same result the builder reported.
- check_scene.py: `static 438 dynamic 1154 / CHECK_FLOAT PASS 0 / CHECK_WALKCLIP PASS 0`.
- camstill.py: `CAMSTILL moving 94.8 % still runs >30f (not ending): []`; runs >8 f: `(787, 795, 'S11')`.
- camrules.py: all 20 joins `ok`, `JOINCHECK 0 PASS`. `LOWCAM S16` (max pitch up 29.1 deg at 1215). This is the scoreboard look-up. The players that enter at 1230-1242 are seen full body while the camera is still tilting down. I accept the exception: by 1248 the camera is level, and the legs at 1236-1242 measure normal.
- Extra facecount probe (every frame, every head): 47 anomalies.
  - Zero face cards: f0 (all S01 cast), f353 (all S04 cast), f468 (S06 newsboy), f665-668 (S10 Richards and the Bears player), f785, f1173-1177 (S16 cast, off screen), f1670 (not a rendered frame).
  - Two face cards: S02_rich at f123 and f148.
  - The video confirms that each zero-card frame is the whole character missing; see defects below.

## Per-shot table (frames = 0-based video frames)
| shot | defects (frame numbers) or "none seen" |
|---|---|
| S01 0-104 | **f0: the family of four is missing.** Frame 0 shows an empty sofa and the cast pops in at f1 (frame diff 8.2 against 0.3-0.9 around it; facecount 0 faces). The dad's cheering arms jump between extreme poses within 2 f (f6-f14, f40-f44), which reads fast or jerky after the retime. Arms never cross a face in the every-2nd-frame check (f0-f104). |
| S02 105-166 | f123 and f148: two face cards are visible on Richards (probe). On screen the hat and outline darken for 1 frame (2K crops f122-124, f147-149) but there is no second mouth. The face reads as one, so this is a 1-frame flicker. |
| S03 167-289 | The left seller's head is cut about 30 % by the frame edge for the whole shot (f168-f288). f254-f262: the money stack fans and slides across the desk with no hand on it (Richards' hand stops short and the seller's hand is at the desk front), so the prop moves untouched. |
| S04 290-353 | **f353: all characters vanish for the last frame** (truck bed empty, facecount 0). **f338-f353: the lamp pole crosses the final "S" of the LIONS sign.** **The painter's brush never touches the LIONS banner**: the painter stands on the ladder below the sign with his arm pointing left at shop-front height (f332, f342, f352). The LIONS sign slides in cropped ("LI", "LION") over f326-f336. No arm crosses a face (every 2nd frame, f290-f352). |
| S05 354-421 | Crowd figures stand and bob; nobody walks. f406: background fan arm at the 0.08 occlusion limit. The caption "was"/"a" sits over the striped kid's head at f380-f383 (that is the text verifier's item). |
| S06 422-468 | **f468: the newsboy and the front newspaper disappear and the framing widens for 1 frame** (diff 20.7 into f468, then the cut at f469). This is an unintended stray frame at a hard cut. The overlapping newspapers cut each other's headlines ("TIGERS WIN PENN") at f426-f462. |
| S07 469-517 | none seen (the player's face changes; the bleachers are empty by design). |
| S08 513-589 | The quoted line runs f515-f585 (word file 17.08 s to 19.24 s, +0.1 s). **No mouth moves on it**: every 3rd frame from f519 to f588 shows closed or static mouths on all four diners until f570, when "o" and laugh shapes start. The doubter (grey head, glasses) is never lip-synced. The grey head is not the near-white head fill. |
| S09 590-664 | The calendar "9" is cropped at the left edge for f594-f618, then leaves (the sign is not fully in or out). Near-still f644-f664 (20 f, 0.027 % W/f edge speed; under 30 f, allowed). |
| S10 665-785 | **f665-f668: Richards is missing, then pops in at f669** (diff 8.8; facecount 0 faces at f665-668). **f714: the Bears player pops into the doorway fully formed.** The door opens over f710-f713 to an empty frame, then he appears with no walk-in. **f754: the red circle on "29" appears in one frame with no pen or marker anywhere** (f746-f757 per frame). f726-f740: the green lamp shade sweeps across the lower frame as a large out-of-focus blob, close to the camera (foreground sweep, near-grazing). |
| S11 786-987 | **The operator's hands never reach the jacks.** His arms stretch in a T-pose past the board's sides with the cord tips outside the board (f858, f876, f900). Still run f787-f795 (9 f). Richards is half out of frame at f840 during the pan. |
| S12 979-1030 | none seen |
| S13 1031-1072 | The SOLD OUT placard pops on in 1 frame at f1046 (Rick's props fade in over 2-3 f). The ticket man's arm raise could not be timed from my crops. |
| S14 1073-1126 | none seen (tiny crowd faces) |
| S15 1127-1180 | No character or prop keys in 54 f (steam wisps only, f1134-f1158). |
| S16 1173-1294 | **f1220-f1268: a whip-speed tilt and truck.** It goes from the scoreboard to the field, then to the bench, at frame differences of 15-31 against a video median of 3.05. The goalpost travels about 15 % of frame width per frame at f1258-f1263 (Rick's pan p90 is 2.8 % W/f). The scoreboard leaves cropped at f1242. The score flip 0-0 to 16-19 at f1219-f1224 is fine. |
| S17 1295-1312 | **The ink fix failed here**: Richards' hat and head outline are still bright magenta, RGB (198,31,102) and (215,25,101), with 55,185 magenta pixels in f1302. Thin dark jagged rims and specks sit where the key caught the line edges. |
| S18 1313-1460 | Magenta ink remains at f1350 (10,444 px). The pointing arm swings up (f1336-f1339), drops (f1340-f1342) and swings up again (f1343-f1344), a double swing that reads jittery. |
| S19 1450-1524 | none seen (the hand-held stick is attached at f1470 and f1500) |
| S20 1512-1592 | No arm crosses a face (every 2nd frame, f1520-f1592). The held stick comes close to the mom's head edge at f1524-f1526 without covering her face. |
| S21 1582-1670 | The dissolve runs straight into a fast push-in (diff 13.8 into f1593 against the shot's median of 0.73). There is no jump, the ramp is continuous, but the shot does not "start from rest" (rule 306, second clause). The ending hold is f1616-f1669 (54 f, allowed). |

## Ink fix (round-1 post inkfix) artefacts
Comparing the same frame in det_r1 and det_r1b: at f110 (Richards' head ring) the fixed line is blotchy and stair-stepped, with a pink fringe left on both edges. In the S17/S18 close-ups the key missed most of the line, which is still magenta. Set objects with similar hues, such as S05's purple shirts and blue shop fronts at f390, did not change: no wrong recolouring seen.

## Named actions against RENDER_SPEC_v1.5 section A (travel frames, +-3 f)
| action | frames | travel | spec | result |
|---|---|---|---|---|
| S09 Richards points at map | f600-f605 | about 5-6 f | point 5 (3-24) | PASS |
| S03 Richards reaches/points to stack | f220-f225 | about 5-6 f | point 5 | PASS |
| S18 Richards points at calendar | f1336-f1339 | about 4 f | point 5 | PASS (but double swing f1340-f1344) |
| S02 face change smile to open mouth | f120-f124 | 1-2 f snaps | face change about 3 f | PASS |
| S10 door opens (push/rotate) | f709-f713 | 4 f | push 13.5 / rotate 9.5 | FAIL (more than 3 f short) |

## Joins
Dissolve fits (dissolve_curve.py, 0-based): 513-517 (5 f), 980-986 (7), 1174-1179 (6), 1451-1459 (9), 1513-1523 (11), 1584-1592 (9). Median 8, all smoothstep-like fits (err 0.03-0.19). The other 14 joins are hard cuts (rule 290: free).

Phrase-onset joins (+0.1 s delay, within 3 f): 11 of 20. Misses:
- S02 105 (+2.4 f after "lost.", mid-sentence end)
- S03 167
- S10 665 (-4.0)
- S12 979
- S15 1127 (+3.8)
- S16 1173
- S19 1450 (-4.4)
- S20 1512
- S21 1582

Camera interior keys (41, Bezier): 16 land within 2 f of a noun, name or number onset (Thanksgiving 50, stunt 87.6, radio 147.5, team 218, 8,000 257.5, Lions 340.2, town 403.6, holiday 537.2, Bears 736.7, Thanksgiving 752.7, 94 884.3, stations 906.4, NFL 963, years 1412, game 1547.2, turkey 1604.2). Most of the rest land on function words or verbs ("to" 303, "was" 380.6, "the" 445.9, "stay" 563.4, "most" 615.7, "on" 855.8, "sold" 1045.8, "very" 1489.5) or miss by 3-14 f (S16 1207 +7.2, 1241 +5.1; S02 127 +5.4).

## Item table
| ID | result | evidence |
|---|---|---|
| C4 | PASS | One face per visible head in all 279 samples and every-2nd frames of S01/S04/S20. The facecount probe finds two cards on S02_rich at f123/f148, but the 2K crops show a single face (1-frame hat darkening, listed as a defect). Zero-face frames are whole-body vanishes (counted under F3/C8). |
| C5 | PASS | At least 10 distinct expressions seen (smile, laugh, o-shock, wink, smug, frown, tongue-out, sweat drop, squint, wavy mouth, glasses grin). Faces change every 6-24 f in held shots (S01, S08, S09, S12, S16 bench). |
| C6 | FAIL (minor) | The quote runs f515-f585; no mouth moves on it (crops every 3rd frame f519-f588). Note: revised rule 185 lets mouths move on narration too, so only the "lips on the quoted line" part is scored. |
| C8 | FAIL (CRITICAL) | Pop-ins and pop-outs: f0 (family), f353 (all of S04), f468 (newsboy), f669 (Richards), f714 (Bears player). Nobody walks on screen. |
| K1 | PASS | camstill: 94.8 % moving, no still run over 30 f. metrics.py diff<0.5: no run over 45 f. Zoom-aware tracker: quasi-still only f644-664 (20 f), f1269-1294 (25 f) and the ending f1616-1669. |
| K2 | PASS | metrics.py diff median 5.44 (>= 4.5) |
| K3 | PASS | 20 joins in 55.67 s = 3.6 per 10 s |
| K4 | PASS | Dissolves 5, 7, 6, 9, 11, 9 f (fit), all within 4-14. Hard cuts are free under revised 290; no overlapping frames at hard cuts in shots.json. Stray frames at cuts are scored under N-001/F3. |
| K5 | PASS | 6 dissolves, 5 distinct lengths (5-11 f) |
| K6 | PASS (clone rule wins; scorecard 50 % not met) | Bridged: S15>S16 turkey to scoreboard, S11>S12 head to head (offset about 15 % H), partly S20>S21 wall frames to poster. That is 2-3 of 6 (33-50 %), against Rick's 41 %; clone rule 137 says "no rule above 50 %". |
| K7 | FAIL (minor) | 11 of 20 joins within 3 f of a phrase onset (list above) |
| K8 | FAIL (minor) | 16 of 41 eased keys within 2 f of a noun. Rule 315 needs 12 of 14 (about 86 %); measured 39 %. No 9 f crash push on a climax word was found. |
| K9 | FAIL (minor) | S16 f1220-f1268 whip-speed tilt/truck (about 15 % W/f at f1258-1263, frame diff up to 31). No slide wipes, zoom blur or flashes. |
| F1 | PASS | ffprobe: h264 1440x2560, 30 fps, AAC 48 kHz |
| F2 | PASS | 55.67 s |
| F3 | FAIL (CRITICAL) | Pop frames: f0, f353, f468, f665-669, f714, and the calendar circle at f754 (1 frame, no pen) |
| N-001 | FAIL (CRITICAL) | No range overlap at hard cuts, but stray 1-frame wrong pictures at the cuts: f353 (S04 last frame, cast gone) and f468 (S06 last frame, wider framing, newsboy gone). f0 is similar. |
| R04 | PASS | motion median 5.44 (Dresden 2.45-3.34) |
| R05 | PASS | no still run over 30 f (camstill); longest quasi-still 25 f outside the ending |
| R08 | PASS | Held shots change faces (S01 f0-104: 8 or more swaps; S16 bench f1266-1290; S09 f594-660) |
| R12 | PASS | Dissolves 5-11 f, smoothstep-like fit, not one fixed 5 f linear ramp |
| R13 | PASS | 2-3 of 6 dissolves bridged (about 40 %, Rick 41 %) |
| 306 [C] | FAIL (minor) | joincheck 0 double push (PASS on the main clause). Second clause, "first frame after a dissolve < 2x the shot median", fails: S20>S21 ratio 18.8 (the push-in starts during the dissolve) and S07>S08 ratio 2.3. There is no spike (continuous ramp), so nobody sees a double zoom. |
| 312 | FAIL (minor) | Longest shot S11 is 6.6-6.7 s; no 8-12 s packed take |
| 313 | PASS | Keyed character and prop events are well over 1.5/s over the video. S15 (1.8 s) has only steam. |
| 316 [C] | PASS | No card prop shows its back in the 279 samples (calendars, newspapers, SOLD OUT, map, poster) |
| 318 [C] | PASS | camstill: no still run over 30 f at 0.05 % W/f. Zoom-aware tracker: slow windows are pushes (S01 x1.196 over 85 f), and the near-stills are at most 25 f except the 54 f ending hold. |
| G1 (floats) | PASS | check_scene FLOAT 0 |
| G2 (clips) | PASS | check_scene WALKCLIP 0; occprobe 1 f at the limit (S05 f406) |
| G3 (camera grazes) | FAIL (minor) | S10 f726-f740: the lamp shade sweeps through the lower frame, out of focus, very close to the camera |
| G5 (faces covered, main chars in frame) | PASS | No arm or hand over a face (S01, S04, S20 every 2nd frame; armprobe 0). The S03 seller is about 30 % cropped (noted). |
| G6 (lettering) | FAIL (CRITICAL) | The lamp pole cuts the "S" of LIONS at f338-f353. The overlapping newspapers cut each other's headlines at f426-f462. The calendar is cropped at the edge at f594-f618. |
| Work touches material | FAIL (CRITICAL) | The painter's brush is not on the banner (f332-f352). There is no pen at the calendar circle (pops in at f754). The operator's plugs are not in the jacks (T-pose, f858-f900). The S03 money stack moves untouched (f254-f262). |
| Must-have 1 scene time | FAIL (CRITICAL, borderline) | Pace 3.42 tokens/s (3.31 if "small-town" and "8,000" count as one word). Under 2 s: 33 %. Over 4 s: 19 % by join midpoints (24 % by raw shots.json ranges); the range is 20-47 %. Median 2.27 s. Camera moving 94.8 %. No still run over 1 s except the ending. Dissolves 5-11 f. |
| Must-have 2 music | FAIL (CRITICAL) | Mix -14.0 LUFS, LRA 2.4. Bed stem 3 s level std 1.63 dB (needs 2.3-4.0). VO-bed gap 13.5 dB on 3 s RMS (bed stem x -13.8 dB mix gain; VO stem ungained, so indicative). Bed +2.6 dB louder in the last 9 s than the first. Deferred to the audio verifier. |
| Must-have 3 sets/bodies | FAIL (CRITICAL) | Torso about 1.0 H (Richards f110: head 385 px, torso 390 px). Mittens, no fingers, noodle arms seen. Ink is not plum: magenta (198,31,102) in S17 f1302 (55,185 px) and S18 f1350 (10,444 px); blotchy, jagged ink with a pink fringe after the inkfix (f110). |

**Count: 36 rows. PASS 21, FAIL 15 (CRITICAL 8: C8, F3, N-001, G6, work-touches-material, must-have 1, must-have 2, must-have 3; minor 7: C6, K7, K8, K9, 306, 312, G3).**

## Other defects noticed
- Retime: S01 cheering arms jump pose every 2 f (f6-f14). S18 double arm swing (f1336-f1344). S10 door opens in 4 f. S16 whip-speed move (f1220-f1268). S21 push begins inside the dissolve.
- Stray frames at the start and end of shots point to visibility-key rounding in warp_det.py: f0, f353, f468, f665-668.
- S13 SOLD OUT placard: 1-frame pop at f1046.
- S02 hat and outline darken for 1 frame at f123/f148 (two face cards).
