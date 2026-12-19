# Ledger report: Cape Cod ROUND 3 against the Rick gap-report ledger (41 measures) and the render-spec scorecard

Independent measurer, 2026-11-22. This is the first ledger run on Cape Cod.
- **Video:** /root/cc/out/cc_r3_2k.mp4 (1440x2560, 1817 f, 60.57 s). The pacing and transition tools ran on the small copy cc_r3_small.mp4 (720x1280, 1817 f), as on BF round 5 and round 9. The look measures used the 2K file.
- **Read only:** nothing in /root/cc, /mnt/project-files or mvp-media was changed. Scratch files are in my session scratchpad (`.../scratchpad/w/`) and /tmp/claude-verify-ledger/.
- **Frozen blend:** /home/user/mvp-media/render-test/cc1/cc.blend was opened in Blender background mode with the unmodified /root/cc/src/camstill.py (that probe has no output file). It was not saved, and its sha256 was 178332ce... both before and after.
- **Post script:** the join list comes from /root/cc/src/post_cc_r3.py, which made this video. post_cc.py is already the round-4 edit (CLAR 0.55, new floor_) and was not used.
- **Column note:** the prompt's column header says "Cape Cod r1". The video under audit is round 3, so the column below holds round-3 values.
- **Guide version:** the guide on disk is now v1.8/v1.9 (sha256 c24c366a...). It holds v1.7 (37670bcf...) byte for byte, plus owner-rule addenda bd-bh and be.1. Those addenda add no Rick numbers, so the v1.7 ranges apply.

## How it was measured

| what | tool | notes |
|---|---|---|
| rows 1-25 (shots, joins, narration, captions, events) | `new-analysis/_tools/pacing.py` (round-5 tool), unchanged | **Joins CSV:** 14 dissolves from the post_cc_r3.py SH overlaps (1-based first blended frame/length: 121/8, 208/8, 272/8, 386/8, 503/9, 577/8, 655/9, 1006/8, 1245/9, 1323/9, 1437/8, 1510/8, 1568/8, 1703/11), plus 4 hard cuts (first new frame 0-based 766, 1141, 1413, 1759; length 0). **Words:** vo_trim.wav.words.json +0.1 s, because the mix delays the VO 100 ms (`adelay=100` in mix_cc.py). A run on the unshifted times is also reported. |
| automatic cut scan | `rick-spec/transitions.py` + a frame-difference spike scan (180x320, ratio to the local median) | see below |
| rows 26-37 (audio) | `new-analysis/_tools/audio.py` (pyloudnorm, librosa 1.0.1 in a scratch venv); `new-analysis-3/_tools/au_bed.py`, `au_keytempo.py` | **[method differs] for stems.** I rebuilt them from the build files with mix_cc.py's gains: VO stereo, delayed 0.1 s; bed -17.0 dB; sfx_lev.wav +1.0 dB; master +2.55 dB fitted to mix.wav after a 95-sample limiter delay (residual -24 dB). Vocals = VO; music = bed + SFX. Mix = the audio track pulled from the mp4. **One patch to my copy of audio.py:** a 1-frame array-length guard on the mix energy curve, which crashed on a length mismatch of 2610 vs 2609. It does not affect any ledger value. |
| row 18, G1, G2 (camera) | `new-analysis-3/_tools/cam4_track.py` L and D + `new-analysis-2/_tools/camstats.py` on the BG layer (0.05 % W/f); also camstill.py in Blender | |
| row 14 / G3 | build list + `rick-spec/dissolve_curve.py` | |
| row 38 | `rick-spec/captions.py` on the 2K file | |
| row 39 | DEFS.md S1 reimplemented (100 px patches, 25 px grid at 1080x1920, caption band out, blue sky out, gradient > 20 rejected, Laplacian variance; 20 frames, 2 patches each, seed 2026112203) | **[method differs]** characters were excluded automatically (flat near-white rejected), not by hand-drawn boxes |
| row 41, G6-G8 | 2K frames with a 20 px grid read by eye, plus a head-outline pixel sample (dark pixels within 20 px outside the cream head fill) | **[method differs]** one measurer, by eye, about +-0.1 H |
| caption lag (G11) | [method differs] There is no Rick tool. Lag = caption on-frame (post.json) minus the VO onset, read from my vocals stem at 5 ms resolution (half-rise between the dip after the previous word and the peak, rise of at least 25 dB). Only the 28 caption starts that follow a gap of at least 0.10 s were used. | |

### Shot boundaries and the automatic scan
- **Frame-difference spike scan:** exactly 4 isolated spikes, at first-new-frame **766 (85.2, ratio 10.0), 1141 (45.8, 27.3), 1413 (63.6, 5.7) and 1759 (65.2, 6.9)**. These confirm the 4 build hard cuts and find no other.
  - The next-largest differences are sustained runs, not spikes: 1775-1787 (29-38, the payoff push) and 437-442 (30-38, the S05 anchor splash and camera swing). Both are in-take motion.
- **transitions.py** lists 17 items, and all 17 match build joins. Its starts and lengths are coarse: 764/4 for the 766 cut, 1412/4 for the 1413 cut, 1141/2, 1759/2, and 123/4 through 1703/6 for the dissolves.
  - It **misses the S16-S17 dissolve (1567-1574)**: dAB is low, because both shots are the same beach.
  - It reports nothing that is not a build join.
- **Result:** 18 joins (14 dissolves + 4 hard cuts) and 19 shots.
  - Shot lengths (s): 4.133, 2.9, 2.133, 3.8, 3.917, 2.45, 2.617, 3.583, 8.1, 4.4, 3.583, 2.6, 2.883, 0.9, 2.433, 1.933, 4.55, 1.717, 1.933.

## Task A. The 41 measures

Range source: [I] = section I (no later range exists); [v1.3]/[v1.4]/[v1.6] = the latest guide or ledger range (as entry R used them).

| # | measure | Rick range (source) | BF round 9 (entry R) | Cape Cod round 3 (tool) | in? |
|---|---|---|---|---|---|
| 1 | average shot length s | 2.65 to 4.54 [I] | 2.92 | 3.188 (pacing) | in |
| 2 | median shot length s | 1.93 to 3.97 [v1.3] | 2.62 | 2.883 | in |
| 3 | shortest shot s | 0.07 to 1.20 [I] | 1.40 | 0.90 (S14 crash insert 1413-1439, mid to mid) | in |
| 4 | longest shot s | one-takes 9.5 to 14.7 [v1.3] | 5.57 | 8.10 (S09 766-1009) | OUT |
| 5 | P10 s | 0.87 to 1.52 [I] | 1.585 | 1.89 | OUT |
| 6 | shots per minute | 13.2 to 22.6 [I] | 20.55 | 18.82 | in |
| 7 | share under 2 s | 0.10 to 0.53 [v1.3] | 0.20 | 0.211 (4 of 19) | in |
| 8 | share over 4 s | 0.20 to 0.47 [v1.3] | 0.25 | 0.211 (4 of 19) | in (low edge) |
| 9 | joins per 10 s | 2.03 to 3.60 [I] | 3.25 | 2.97 | in |
| 10 | first join inside 3 s | none (6 of 7) [v1.3] | no (5.57 s) | no; first join mid at 4.13 s | in |
| 11 | payoff: mean visible shot time s; shots starting in payoff s | 0.93-2.98; 1.57-5.37 [I] | 2.00; 1.77 | 1.505; 1.933 (payoff 57.22-60.23 s, audible times). Unshifted: same | in |
| 12 | payoff cuts per min | 9.9 to 39.6 [I] | 20.0 | 19.93 (1 join) | in |
| 13 | hard or fast joins | 0 to 19 [I] | 5 | 4 (frame-diff confirmed) | in |
| 14 | dissolve median f | median 8 (5-12) [v1.4] | 8 / 8.5 visible | 8 build (range 8-11); 6.5 visible (dissolve_curve: 6,6,6,6,7,7,9,6,8,7,6,6,9,10) | in |
| 15 | character / prop / FX events per s | 1.49 to 1.78 [I] | 1.16 | 1.62 (98 object events) | in |
| 16 | camera events per min | 64 to 87 [I] | 58.6 | 86.2 (87 events). v1.4 tracker moves/min: L 23.8, D 21.8 (18.6-28.3) | in (top edge) |
| 17 | visual changes per min, no captions | 169 to 213 [I] | 147.9 | 201.1 | in |
| 18 | camera moving share | 0.80 to 0.98 [v1.4] | 0.897 / 0.882 | L 0.942, D 0.958 (pacing 0.951) | in |
| 19 | caption cards per word | 0.77 to 0.85 [I] | 0.773 | **0.870 by the tool** (181 detected swaps / 208 words). The build has 162 cards = 0.779. The tool also counts card-off swaps: the 17 f dwell cap leaves empty gaps (caption on 91.6 % of sampled frames; Rick 100 %, no gaps) | OUT (tool; build count would be in) |
| 20 | caption dwell mean s | 0.32 to 0.35 [I] | 0.376 | 0.342 (build 0.342) | in |
| 21 | caption dwell P90 s | 0.53 to 0.57 [I] | 0.63 | 0.567 (17 f cap) | in (top edge) |
| 22 | words per s | 3.37 to 3.85 [v1.3] | 3.42 | 3.46 | in |
| 23 | cuts per sentence | 0.78 to 1.36 [v1.3] | 1.27 | 1.38 (13 sentences) | OUT (by 0.02) |
| 24 | joins within 3 f of a phrase start | 0.22 to 0.47 [I] | 0.42 | 0.222 (audible times); unshifted 0.278 | in (low edge) |
| 25 | end after last word starts s | 0.27 to 0.89 [v1.3] | 0.82 | 0.787 (last word heard at 59.78 s); unshifted 0.887 | in |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 | -14.0 (mp4 audio, ebur128) | in |
| 27 | LRA LU | 2.2 to 2.9 [I] | 2.5 | 2.7 | in |
| 28 | true peak dBTP | -1.9 to -2.2 [v1.3] | -2.0 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -13.99 | -14.19 [method differs: build stem with mix gains] | OUT (by 0.01; rounds to -14.2) |
| 30 | VO minus music, mean dB | 14.4 to 18.6 [v1.3] | 17.27 | 15.79 (audio.py, music = bed+SFX); au_bed gap median 15.5 (bed only 17.1) | in |
| 31 | closest approach dB | [uncertain] | 9.29 / p5 11.8 | min 9.25 (audio.py); p5 11.6 (au_bed A/B) | not scored |
| 32 | bed level range dB | [uncertain] | 12.31 | 11.86 max-min (audio.py); au_bed 12.2-12.3 max-min, 8.2-8.3 p95-p5 | not scored |
| 33 | ducking depth dB | -0.3 to +1.3 [v1.3] | -0.09 | 0.62 (envelope corr -0.08) | in |
| 34 | key mode | [uncertain], [INFERRED] minor | F maj tool / D min build | K1 G major (E minor second), K2 C major, K3 E minor, K4 G major; audio.py G major / E minor. Build: E minor (music_cc.py). G major is E minor's relative major | not scored |
| 35 | tempo BPM | [uncertain], [INFERRED] 80-100 | 95.7 / 96 | 92.3 (audio.py), T2/T3 92.0; build 92 | not scored (inside the inferred band) |
| 36 | energy under 250 Hz | 56 to 69 % [I] | 61.9 % | 56.2 % (sub 7.9 + bass 48.3) | in (low edge) |
| 37 | percussive : harmonic | 0.51 to 1.42 [I] | 0.222 | 0.35 | OUT |
| 38 | caption cap height / baseline | 53-56 px / 71.67 % [I] | 56 px / 71.7 % | box 56 px, bottom 71.7 %, centre 49.9 % (captions.py, 1080x1920); build cap 72 px @2560 = 54 @1920 | in |
| 39 | fine surface detail (Laplacian variance) | 75 to 142 [I] | 14.2 | 8.0 median of 40 patches (non-blank 27.6; 10 % at 100 or more). 18 of the 40 are pale grey/lavender sky that the blue test misses; set surfaces only: 27.7 (n 22, 18 % at 100 or more). Water and rock read 121-377 [method differs] | OUT |
| 40 | set-edge line | [uncertain] | not re-measured | not measured | not scored |
| 41 | torso / legs, head widths | torso about 1.0 (0.92-1.18), legs 1.1-1.3, total 2.9-3.35 [v1.4/v1.6] | 1.02 / 1.32 | 6 full-body characters (f30, f600, f870, f1200, f1590, f1740).<br>Torso: 1.19, 0.96, 1.20, 1.00, 1.10, 0.98 (median 1.05).<br>Legs: >=1.2 (feet under the caption), 0.98, 1.27, 1.20, 1.08, 1.18 (median 1.18).<br>Total: 2.98, 3.48, 3.20, 3.18, 3.16 (median 3.18).<br>[method differs: one measurer, by eye] | in (medians; f870 low camera total 3.48, f600 legs 0.98) |

**Count: 29 inside (1-3, 6-18, 20-22, 24-28, 30, 33, 36, 38, 41), 7 outside (4, 5, 19, 23, 29, 37, 39), 5 not scored (31, 32, 34, 35, 40).** BF round 9 was 24 / 12 / 5.
- **Misses by a hair:** 23 (by 0.02) and 29 (by 0.01, method differs).
- **Row 19** is OUT only because the tool counts the dwell-cap gaps as swaps. The build card count (0.779) is inside.
- **Edges:** rows 8, 16, 21, 24 and 36 are inside only at the edge.
- **Rows that depend on the 100 ms VO delay:** none changes class. Row 24 reads 0.222 audible and 0.278 raw; row 25 reads 0.787 and 0.887.

## Task B. Scorecard (RENDER_SPEC_v1.4 G, then v1.5 G, then extra rows)

| item | target | measured | result |
|---|---|---|---|
| v1.4 G1 camera-moving share | at least 85 % | L 94.2 %, D 95.8 % (Rick's trackers, BG layer, 0.05 % W/f); Blender camstill 98.3 %; pacing 95.1 % | PASS |
| v1.4 G2 no still run over 1 s | longest still run of 30 f or less | L longest hold 10 f (S11); D 6 f (S19); camstill: no run over 8 f; pacing longest still 4 f | PASS |
| v1.4 G3 dissolve median | 6 to 10 f | 8 f build (8-11); 6.5 f visible (6-10) | PASS |
| v1.4 G4 shots under 2 s | 10 to 53 % | 21.1 % (S14 0.90, S16 1.93, S18 1.72, S19 1.93) | PASS |
| v1.4 G5 shots over 4 s | 20 to 47 % | 21.1 % (S01 4.13, S09 8.10, S10 4.40, S17 4.55) | PASS (low edge) |
| v1.4 G6 torso / head on full-body frames | 0.9 to 1.2 | median 1.05; all 6 inside (f870 1.20 and f30 1.19 at the top edge) | PASS |
| v1.4 G7 no fingers | none | ball/mitten hands on every hand read: f30, f600, f870, f1200, f1590, f1740; quill and stick holds at f1470/f1530 are ball hands | PASS |
| v1.4 G8 outline ink not black | plum / maroon / navy | Head-outline pixels: median RGB (38,20,40) f30, (36,19,39) f600, (40,20,41) f870, (36,19,39) f1590, (38,20,39) f1740; 0 % of pixels with all channels < 25. The f1200 red-coat body crop's darkest 4 % is (54,17,21), dark maroon | PASS |
| v1.4 G9 mix | -14 LUFS | -14.0 (mp4 audio) | PASS |
| v1.4 G10 true peak | under -1.5 dBTP | -2.0 | PASS |
| v1.4 G11 caption lag | at most +2 f | 28 readable onsets: median -1.0 f, range -4.5 to +4.2; 26 of 28 at +2 f or less. "So" f1716 reads +2.25 (inside the detector's +-1 f). **"Nauset" f1044 is +4.2 f late:** the VO rises at 34.66 s (envelope -60 to -16 dB at 34.62-34.70), while the ASR word start +0.1 is 34.82 s and the card follows the ASR time | **FAIL** (one card, 4.2 f late) |
| v1.5 G1 action travel within table +-3 f | per named action | Elder point (S17): arm up 1610 to 1615 = about 5 f against 5 (2-8): in. Pilgrim point on the beach (S07, about 596-599): about 3 f, in. Anchor drop (asset, S05): 426-431, about 5 f against the asset fall of 12.5; asset timing is [uncertain] in v1.6, so it is reported, not scored | PASS (2 of 2 character actions) |
| v1.5 G2 throw has anticipation | arm back first | no character throw seen in the contact sheets or strips (S11 arrows fly; nobody throws) | N/A |
| v1.5 G3 no squash and stretch on walks | rigid card | S07 Pilgrim walk 584-630 (every 2nd frame): legs alternate; torso and head shape constant | PASS |
| v1.5 G4 falls ease-in, no bounce | | S05 anchor 426-431: per-frame drop grows (ease-in), enters the water with a splash, no bounce | PASS |
| v1.5 G5 bed louder at payoff than at start | louder | bed-only stem: 0-6 s mean -29.3 LUFS (3 s windows -27.4, -31.3); payoff 57.2-60.2 s -24.6, i.e. **+4.7 dB**. Music stem with SFX: +4.6 dB. Guide: +3 to +10 in 6 of 7 | PASS |
| v1.5 G6 loop length | 6 to 11 s | au_keytempo L3 10.44 s (L1/L2 20.87 = 2x); audio.py 10.4 s; build 4 bars at 92 BPM = 10.43 s | PASS |
| v1.5 G7 key minor | minor | K1/K4 G major (E minor second), K2 C major, K3 E minor; build E minor. The key tools fail known answers | [uncertain] |
| extra: bed std | 2.3 to 4.0 dB | 2.77 (music stem), 2.58 (bed only) | PASS |
| extra: VO minus bed mean | 14.4 to 18.6 dB | 15.79 (audio.py); au_bed median 15.5 (bed only 17.1) | PASS |
| extra: no ducking | about 0 | +0.62 dB (corr -0.08) | PASS |
| extra: one-take 9.5 to 14.7 s | at least one | longest shot 8.10 s (S09) | FAIL (guidance) |
| extra: head outline lit vs shaded | about 1 : 2 | ring scan at 1440 W, right side vs left side: f870 6-15 vs 21-26 px; f1740 4-13 vs 20-24; f1590 5-19 vs 22-37. At 1080 W that is about 8-10 vs 16-20 | PASS (shaded side slightly heavy) |
| owner: scene time | <2 s 10-53 %, >4 s 20-47 %, median 1.93-3.97, moving >= 85 %, no still > 1 s, dissolves 5-12 f | 21 %, 21 %, 2.88 s, 94-96 %, longest 10 f, 8-11 f build / 6-10 visible | PASS |
| owner: music bed | 14.4-18.6 dB under at -14 LUFS, no ducking, std 2.3-4.0, louder at payoff | 15.8 dB, -14.0, +0.62, 2.77, +4.7 dB | PASS |
| owner: sets and bodies | torso about 1.0, legs 1.1-1.3, total 2.9-3.35, noodle arms, mittens, no fingers, plum ink, outline thin/thick | 1.05 / 1.18 / 3.18 medians; ball hands; plum (36-40,19-20,39-41); outline 1 : 2. Arms are single strokes, mostly near-straight (f600, f1590), slightly curved at f870 (inside v1.5 chord/arc 0.7-1.0, at the straight end) | PASS (arms at the straight end) |
| info: rule 326 (report only) | | Pilgrims wear big dark mustaches (f600, f1200 red coat, f1440-1500 writer); no long-hair slabs seen | info |
| info: rule 327 (report only) | | "1620" carved stone in S01 (f0-30) and "1620" on the page in the S14/S15 dissolve (f1440); no in-world marker for "121 years later" (S16-S17) | info |

**Scorecard (18 spec lines, v1.4 G1-G11 + v1.5 G1-G7): 15 PASS, 1 FAIL (caption lag, "Nauset" f1044 +4.2 f), 1 [uncertain] (key), 1 N/A (throw).** Extra rows: 7 PASS, 1 FAIL (no one-take), 2 info.

## Task C. The three core findings against v1.7 (v1.6 top-block numbers)

**1. Scene time: closed on every rule and guidance number except the one-take.**
- **Shot shape:** 21 % of shots are under 2 s (Rick 10 to 53), 21 % are over 4 s (20 to 47, at the low edge), and the median is 2.88 s (1.93 to 3.97; all-7 median 2.83).
- **Camera:** it moves on 94.2 % / 95.8 % of frames by Rick's two trackers (80 to 98), with no still run over 10 f (Blender 98.3 %, no run over 8 f).
- **Dissolves:** 8 f in the build and 6.5 f visible (median 8, 5 to 12). The 4 hard cuts are confirmed by the frame-difference scan, and no other join exists.
- **Events inside shots are now in range:** 1.62 events per s (1.49 to 1.78; BF r9 1.16) and 201 visual changes per minute (169 to 213; BF r9 148).
- **Still open:**
  - There is no packed one-take. The longest shot is S09 at 8.1 s against 9.5 to 14.7.
  - P10 is 1.89 s (0.87 to 1.52): the short shots are not short enough apart from S14.
  - Cuts per sentence are 1.38 (0.78 to 1.36).
  - One caption card ("Nauset", f1044) lands 4.2 f after its word.
- **Named actions timed:** the elder's point (about 5 f) and a beach point (about 3 f) sit inside the v1.6 table.

**2. Music: closed on every rule and guidance number.**
- **Levels:** the bed sits 15.8 dB under the voice on average (14.4 to 18.6). The mix is -14.0 LUFS (-14.0 to -14.1), true peak -2.0 dBTP, LRA 2.7.
- **Movement:** ducking is +0.62 dB (no ducking: -0.3 to +1.3). The bed std is 2.77 dB (2.3 to 4.0), and the bed is +4.7 dB louder in the payoff than in the first 6 s (+3 to +10 in 6 of 7).
- **Inferred bands:** tempo 92 BPM and loop 10.4 s, both inside the inferred 80 to 100 BPM and 6 to 11 s.
- **Not confirmed:** key. The tools read G major or E minor, the build is E minor, and the tools fail known answers.
- **Still weak:** the low pulse. Percussive to harmonic is 0.35 against 0.51 to 1.42 (better than BF r9's 0.22). Energy under 250 Hz is 56.2 %, at the low edge of 56 to 69.

**3. Sets and bodies: bodies closed, sets open.**
- **Bodies:** on 6 full-body characters, the medians are torso 1.05 H (about 1.0), legs 1.18 H (1.1 to 1.3) and total 3.18 H (2.9 to 3.35). The spread is wide:
  - f600 legs 0.98 at a high camera.
  - f870 total 3.48 at a low camera.
- **Hands and ink:** hands are balls/mittens and no fingers appear. Head-outline ink is dull plum, (36-40, 19-20, 39-41), with no near-black pixels.
- **Outline:** thin toward the light and about twice as thick away from it (about 8-10 vs 16-20 px at 1080 W, so the shaded side is a little heavy against 13-16).
- **Arms:** single strokes that are mostly near-straight, at the straight end of the v1.5 band. No curvature tool was run.
- **Sets stay flat:** set-surface detail is 27.7 Laplacian variance on true set patches (8.0 with the unfiltered method, which picks up grey sky), against Rick's 75 to 142. Water and rock patches reach 121-377, but sand, plank walls and decks read 1-40.

## Other defects noticed
- **S17 f1604-1606:** the elder sinks into the sand. At f1605 only his torso and head show above the ground; the horizon, rock and pier stay put, so this is not a camera move. He is back on his feet with a shadow at f1607. This is a 3-frame pop through the terrain, possibly a hop or bob key going below ground. **[C]-level visible glitch candidate**; it should be checked by the shots verifier.
- **Caption gaps:** with the 17 f dwell cap, captions are off on about 8 % of sampled frames, and every gap adds an off-swap. Rick's captions never gap; this is what pushes row 19 to 0.87.
- **Caption late by 4.2 f:** "Nauset" (f1044). The card is placed from the ASR word time, which starts about 0.16 s after the audible onset.
- **Flat surfaces:** set surfaces are flat (row 39); grey haze sky fills many upper frames (f618, f710, f830, f960).
- **No packed long take:** S09 (8.1 s) is the longest shot.
- **transitions.py does not see the S16-S17 dissolve (1567-1574).** It is a same-location join, so a viewer may read it as an in-place shift rather than a join.

## Final tables (repeated)

| # | measure | Rick range (source) | BF r9 | Cape Cod r3 | in? |
|---|---|---|---|---|---|
| 1 | average shot s | 2.65-4.54 [I] | 2.92 | 3.188 | in |
| 2 | median shot s | 1.93-3.97 [v1.3] | 2.62 | 2.883 | in |
| 3 | shortest s | 0.07-1.20 [I] | 1.40 | 0.90 | in |
| 4 | longest s | 9.5-14.7 [v1.3] | 5.57 | 8.10 | OUT |
| 5 | P10 s | 0.87-1.52 [I] | 1.585 | 1.89 | OUT |
| 6 | shots/min | 13.2-22.6 [I] | 20.55 | 18.82 | in |
| 7 | share <2 s | 0.10-0.53 [v1.3] | 0.20 | 0.211 | in |
| 8 | share >4 s | 0.20-0.47 [v1.3] | 0.25 | 0.211 | in |
| 9 | joins/10 s | 2.03-3.60 [I] | 3.25 | 2.97 | in |
| 10 | first join in 3 s | none (6 of 7) [v1.3] | no | no (4.13 s) | in |
| 11 | payoff visible / starting s | 0.93-2.98 / 1.57-5.37 [I] | 2.00 / 1.77 | 1.505 / 1.933 | in |
| 12 | payoff cuts/min | 9.9-39.6 [I] | 20.0 | 19.93 | in |
| 13 | hard/fast joins | 0-19 [I] | 5 | 4 | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | 8 / 8.5 | 8 / 6.5 visible | in |
| 15 | events/s | 1.49-1.78 [I] | 1.16 | 1.62 | in |
| 16 | camera events/min | 64-87 [I] | 58.6 | 86.2 | in |
| 17 | visual changes/min | 169-213 [I] | 147.9 | 201.1 | in |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.897 / 0.882 | 0.942 / 0.958 | in |
| 19 | cards/word | 0.77-0.85 [I] | 0.773 | 0.870 tool (build 0.779) | OUT |
| 20 | dwell mean s | 0.32-0.35 [I] | 0.376 | 0.342 | in |
| 21 | dwell P90 s | 0.53-0.57 [I] | 0.63 | 0.567 | in |
| 22 | words/s | 3.37-3.85 [v1.3] | 3.42 | 3.46 | in |
| 23 | cuts/sentence | 0.78-1.36 [v1.3] | 1.27 | 1.38 | OUT (hair) |
| 24 | joins within 3 f of phrase | 0.22-0.47 [I] | 0.42 | 0.222 (raw 0.278) | in |
| 25 | end after last word s | 0.27-0.89 [v1.3] | 0.82 | 0.787 (raw 0.887) | in |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 | -14.0 | in |
| 27 | LRA | 2.2-2.9 [I] | 2.5 | 2.7 | in |
| 28 | true peak | -1.9 to -2.2 [v1.3] | -2.0 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -13.99 | -14.19 | OUT (hair, method differs) |
| 30 | VO-music mean dB | 14.4-18.6 [v1.3] | 17.27 | 15.79 | in |
| 31 | closest approach | [uncertain] | 9.29 / p5 11.8 | 9.25 / p5 11.6 | not scored |
| 32 | bed range | [uncertain] | 12.31 | 11.86 | not scored |
| 33 | ducking dB | -0.3 to +1.3 [v1.3] | -0.09 | 0.62 | in |
| 34 | key | [uncertain] | F maj / D min build | G maj / E min (tools), E minor build | not scored |
| 35 | tempo | [uncertain] | 95.7 / 96 | 92.3 / 92 | not scored |
| 36 | energy <250 Hz | 56-69 % [I] | 61.9 % | 56.2 % | in (edge) |
| 37 | perc:harm | 0.51-1.42 [I] | 0.222 | 0.35 | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | 56 / 71.7 % | 56 px / 71.7 % | in |
| 39 | surface detail | 75-142 [I] | 14.2 | 8.0 all / 27.7 set patches | OUT |
| 40 | set-edge line | [uncertain] | not re-measured | not measured | not scored |
| 41 | torso / legs H | 1.0 / 1.1-1.3 [v1.6] | 1.02 / 1.32 | 1.05 / 1.18 (total 3.18) | in |

**Count: 29 inside, 7 outside (4, 5, 19, 23, 29, 37, 39), 5 not scored (31, 32, 34, 35, 40).**

| item | target | measured | result |
|---|---|---|---|
| camera moving share | >= 85 % | L 94.2, D 95.8, Blender 98.3 | PASS |
| still run | <= 1 s | L 10 f, D 6 f, Blender none > 8 f | PASS |
| dissolve median | 6-10 f | 8 build / 6.5 visible | PASS |
| shots <2 s | 10-53 % | 21.1 % | PASS |
| shots >4 s | 20-47 % | 21.1 % | PASS |
| torso/head full-body | 0.9-1.2 | median 1.05, 6 of 6 | PASS |
| fingers | none | none (6 characters) | PASS |
| ink colour | not black | plum (36-40,19-20,39-41), 0 % < 25 | PASS |
| mix | -14 LUFS | -14.0 | PASS |
| true peak | < -1.5 dBTP | -2.0 | PASS |
| caption lag | <= +2 f | median -1.0, 26 of 28; "Nauset" f1044 +4.2 | FAIL |
| action travel +-3 f | table | point 5 f, point about 3 f (anchor asset 5 f, [uncertain]) | PASS |
| throw anticipation | | no throw | N/A |
| walks, no squash and stretch | | S07 584-630 rigid | PASS |
| falls ease-in, no bounce | | anchor 426-431 ease-in, no bounce | PASS |
| bed louder at payoff | louder | +4.7 dB | PASS |
| loop length | 6-11 s | 10.4 s | PASS |
| key minor | minor | tools G maj / E min; build E minor | [uncertain] |

**Scorecard: 15 PASS, 1 FAIL, 1 [uncertain], 1 N/A.**
