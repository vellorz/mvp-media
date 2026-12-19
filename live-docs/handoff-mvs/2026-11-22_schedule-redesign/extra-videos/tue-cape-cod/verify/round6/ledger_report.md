# Ledger report, Cape Cod ROUND 6: Rick gap-report ledger (41 measures) and render-spec scorecard

Independent measurer, 2026-11-23 (late evening). Everything below was re-measured on round 6. The round-5 numbers (/root/cc/verify/round5/ledger_report.md) were used only to say which rows moved.

**Video:** /root/cc/out/cc_r6_2k.mp4. It is 1440x2560, 30 fps, 1817 f (60.567 s), and its sha256 starts 88669ec8b8e3d7dd. All video tools ran on the 2K file.

**What I verified changed versus round 5:**
- **Joins:** the SH table in post_cc.py is identical, so the 14 dissolves and 4 hard cuts are the same.
- **Captions:** the post.json `captions`, `payoff_grade` and `font_px` are identical to round 5. Only `grade` differs (per-shot sat went up, e.g. S07 0.236 → 0.341, S14 0.163 → 0.271).
- **Audio:** the decoded PCM md5 of the r5 and r6 audio tracks is identical (2fadcd62…).
- **Pictures:** S05/S08/S09/S10/S17 were re-rendered, and the whole film was re-graded.

**Read-only handling:**
- Scratch work is in my session scratchpad folder `L6/`.
- I opened /root/cc/out/cc5.blend and /root/cc/pkg/cc6b/cc.blend read-only in Blender background mode and did not save either. Their sha256 values before and after are the same: 87640cb4… and 5634b3e6….
- Probe copies (camstill, camcheck) write only into my scratch folder.
- Nothing in /root/cc/src, /root/cc/out, /root/cc/audio or /mnt/project-files was changed. This file is the only write.

**Spec sources read:**
- Gap report: section I, entries L to R (BF r9 values from R), and S to X. No range changed after R.
- Master guide: the v1.6 top block (THREE CORE FINDINGS), the v1.7 addendum (rules 306-322), and the v1.8 to v1.32 addenda (owner rules 323-367; no new Rick ranges). The file on disk now has sha256 96e9ec66…; v1.7 = 37670bcf, as quoted in the v1.8 header.
- RENDER_SPEC_v1.4 G and RENDER_SPEC_v1.5 G (plus the v1.5 A action table).

## How it was measured

| what | tool | notes |
|---|---|---|
| rows 1-25 | `new-analysis/_tools/pacing.py` | Joins CSV built from post_cc.py SH (1-based first blended frame / length): 121/8, 208/8, 272/8, 386/8, 503/9, 577/8, 655/9, 1006/8, 1245/9, 1323/9, 1437/8, 1510/8, 1568/8, 1703/11. Hard cuts at 0-based 766, 1141, 1413, 1759. Words: vo_trim.wav.words.json +0.1 s (208 words). A second run used unshifted words. |
| cut scan | `rick-spec/transitions.py` + my frame-difference spike scan (180x320 grey, spike = diff / median of ±3 neighbours) | |
| dissolve length | build list + `rick-spec/dissolve_curve.py` (visible 5-95 %) | |
| camera | `new-analysis-3/_tools/cam4_track.py` L and D → BG layer → `new-analysis-2/_tools/camstats.py` (0.05 % W/f) + raw still-run count on the BG track; Blender `camstill.py` / `camcheck_cc.py` copies | Run on both blends; the per-frame series is spliced (S05/S08/S09/S10/S17 from cc6b, the rest from cc5) |
| audio rows 26-37 | `audio.py`, `au_bed.py`, `au_keytempo.py` (librosa 1.0.1, the same version as round 5) | **[method differs] for stems:** I rebuilt them with mix_cc.py gains (VO +100 ms, bed -17.0 dB, sfx_lev +1.0 dB). The premix rebuild error is 4.6e-5. The master gain, fitted on the mp4 audio, is +2.54 dB. The mix is the mp4 audio track, trimmed to 2,907,200 samples (60.567 s) because audio.py fails on the 1-block-longer decode. |
| caption geometry | `rick-spec/captions.py` | |
| caption lag | [method differs] | Card frame from post.json minus the audible VO onset (5 ms envelope of my VO stem, half-rise after the dip), on cards that follow a gap of 0.10 s or more. Flagged cards were re-read on a 10 ms envelope. |
| surface detail (39) | DEFS S1, the same script as round 5 | [method differs] same 20 frames, seed 2026112301 |
| bodies, skin, ink, outline | 2K frames, 50 px grids plus row/column dark-run scans (lum < 70) | [method differs] one measurer, about ±0.08 H. Head width = outer outline to outer outline at the widest row. Torso = head bottom (outer outline, circle fit) to the coat hem. Legs = hem to the lowest foot pixel above the ground shadow. |
| named actions | every-frame strips (360x640): point 1606-1645, anchor 414-445, face 1166-1185, walk 584-646 (every 2nd frame) | |

### Automatic cut scan: what it sees
- **Frame-difference spikes:** exactly 4 isolated spikes, at 0-based **766 (79.3, ratio 13.1), 1141 (48.0, 49.8), 1413 (62.2, 7.2) and 1759 (63.4, 10.8)**. These are the 4 build hard cuts, and the scan finds no other cut.
  - The next-largest values are in-shot motion with ratio about 1.0: the anchor splash at 439-441 (about 34.7) and the payoff push at 1780-1784 (about 33).
- **transitions.py** finds 17 joins: 123/6, 210/6, 272/6, 387/6, 504/8, 577/6, 658/4, 766/2, 1007/6, 1141/2, 1245/6, 1322/8, 1412/4, 1439/4, 1513/4, 1705/4, 1759/2.
  - All 17 are build joins.
  - As in round 5, it misses the S16/S17 match dissolve at 1568-1575 (same beach and elder on both sides).
  - It reports nothing extra.
- **Result:** 18 joins (14 dissolves + 4 hard cuts) and 19 shots, the same as the build.
  - Shot lengths (s): 4.133, 2.9, 2.133, 3.8, 3.917, 2.45, 2.617, 3.583, 8.1, 4.4, 3.583, 2.6, 2.883, 0.9, 2.433, 1.933, 4.55, 1.717, 1.933.

## Task A. The 41 measures

**Sources:** [I] = section I; [v1.3] / [v1.4] / [v1.6] = the latest guide range, as used in entry R. The BF r9 column is copied from entry R. The task line asks for a "Cape Cod r5" column. This report measures round 6, so the r6 value is the measured column, and the r5 value from the round-5 ledger is given for movement.

| # | measure | Rick range (source) | BF r9 (R) | CC r5 | **CC r6 (tool)** | in? |
|---|---|---|---|---|---|---|
| 1 | average shot s | 2.65-4.54 [I] | 2.92 | 3.188 | 3.188 (pacing) | in |
| 2 | median shot s | 1.93-3.97 [v1.3] | 2.62 | 2.883 | 2.883 | in |
| 3 | shortest shot s | 0.07-1.20 [I] | 1.40 | 0.90 | 0.90 (S14) | in |
| 4 | longest shot s | one-takes 9.5-14.7 [v1.3] | 5.57 | 8.10 | 8.10 (S09) | OUT |
| 5 | P10 s | 0.87-1.52 [I] | 1.585 | 1.89 | 1.89 | OUT |
| 6 | shots per min | 13.2-22.6 [I] | 20.55 | 18.82 | 18.82 | in |
| 7 | share under 2 s | 0.10-0.53 [v1.3] | 0.20 | 0.211 | 0.211 (4/19) | in |
| 8 | share over 4 s | 0.20-0.47 [v1.3] | 0.25 | 0.211 | 0.211 (S01, S09, S10, S17) | in (low edge) |
| 9 | joins per 10 s | 2.03-3.60 [I] | 3.25 | 2.97 | 2.97 | in |
| 10 | first join inside 3 s | none (6 of 7) [v1.3] | no | no | no (first join mid 4.13 s) | in |
| 11 | payoff mean visible shot s; shots starting in payoff s | 0.93-2.98; 1.57-5.37 [I] | 2.00; 1.77 | 1.505; 1.933 | 1.505; 1.933 (payoff 57.22-60.23 s; unshifted 57.12 s gives the same) | in |
| 12 | payoff cuts per min | 9.9-39.6 [I] | 20.0 | 19.93 | 19.93 | in |
| 13 | hard or fast joins | 0-19 [I] | 5 | 4 | 4 (spike-confirmed) | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | 8 / 8.5 vis | 8 / 7 vis | build 8 (8-11); visible median 7 (7, 6, 7, 7, 7, 6, 9, 6, 8, 7, 6, 7, 7, 10) | in |
| 15 | character/prop/FX events per s | 1.49-1.78 [I] | 1.16 | 1.45 | **1.486** (90 object events / 60.567 s) | OUT (by 0.004) |
| 16 | camera events per min | 64-87 [I] | 58.6 | 84.2 | **88.2** (89 events) | **OUT (by 1.2)** |
| 17 | visual changes per min, no captions | 169-213 [I] | 147.9 | 189.2 | 195.2 | in |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.897 / 0.882 | 0.945 / 0.974 | L 0.948, D 0.977 (camstats); pacing 0.954 | in |
| 19 | caption cards per word | 0.77-0.85 [I] | 0.773 | 0.865 | 0.865 (180 detected swaps / 208 words). The build has 162 cards = 0.78; the detector also counts dwell-cap blanks (on-share 0.937) | OUT (tool) |
| 20 | caption dwell mean s | 0.32-0.35 [I] | 0.376 | 0.351 | 0.351 | OUT (by 0.001) |
| 21 | caption dwell P90 s | 0.53-0.57 [I] | 0.63 | 0.567 | 0.567 | in |
| 22 | words per s | 3.37-3.85 [v1.3] | 3.42 | 3.46 | 3.46 | in |
| 23 | cuts per sentence | 0.78-1.36 [v1.3] | 1.27 | 1.38 | 1.38 (18/13) | OUT (by 0.02) |
| 24 | joins within 3 f of a phrase start | 0.22-0.47 [I] | 0.42 | 0.222 | 0.222; unshifted 0.278 | in (low edge) |
| 25 | end after last word starts s | 0.27-0.89 [v1.3] | 0.82 | 0.787 | 0.787; unshifted 0.887 | in |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 | -14.0 | -14.0 (ffmpeg ebur128 on the mp4 audio) | in |
| 27 | LRA LU | 2.2-2.9 [I] | 2.5 | 2.7 | 2.7 | in |
| 28 | true peak dBTP | -1.9 to -2.2 [v1.3] | -2.0 | -2.0 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -13.99 | -14.19 | -14.19 [method differs: build stem at fitted gain +2.54 dB] | OUT (by 0.01) |
| 30 | VO minus music, mean dB | 14.4-18.6 [v1.3] | 17.27 | 15.79 | 15.79 (audio.py); au_bed median 15.5 music / 17.1 bed only | in |
| 31 | closest approach dB | [uncertain] | 9.29 / p5 11.8 | 9.25 / 11.6 | min 9.25; au_bed p5 11.6 (music), 12.0 (bed) | not scored |
| 32 | bed level range dB | [uncertain] | 12.31 | 11.86 | 11.86 (audio.py); au_bed bed 11.72 max-min / 8.15 p95-p5 | not scored |
| 33 | ducking depth dB | -0.3 to +1.3 [v1.3] | -0.09 | +0.52 | +0.52 (corr -0.08) | in |
| 34 | key mode | [uncertain] | F maj tool / D min build | G maj / E min build | audio.py G major (E minor second); K1 G maj, K2 C maj, K3 E min, K4 G maj; build E minor | not scored |
| 35 | tempo BPM | [uncertain] | 95.7 | 92.3 | 92.3; T2/T3 92.0 | not scored |
| 36 | energy under 250 Hz | 56-69 % [I] | 61.9 % | 56.2 % | 56.2 % (7.9 + 48.3) | in (low edge) |
| 37 | percussive : harmonic | 0.51-1.42 [I] | 0.222 | 0.35 | 0.35 | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | 56 / 71.7 % | 56 / 71.7 % | box 56 px, bottom 71.7 %, top 68.8 %, centre 49.9 % (182 sampled frames) | in |
| 39 | surface detail (Laplacian var) | 75-142 [I] | 14.2 | 9.3 (nb 28.0) | **median 5.0** (40 patches, 20 frames); non-blank median 11.9; 5 % of patches at 100 or more [method differs] | OUT |
| 40 | set-edge line | [uncertain] | not re-measured | not measured | not measured | not scored |
| 41 | torso / legs, head widths | torso about 1.0, legs 1.1-1.3 [v1.6]; on screen per character 0.72-1.05 / 0.93-1.31, video medians ≥ 0.90 / ≥ 1.15 (rule 336) | 1.02 / 1.32 | 0.98 / 1.08 | 9 full-body characters (below). **Median torso 0.88, legs 1.10** [one measurer, ±0.08] | **OUT (both medians under the 336 floors; legs under 1.1)** |

**Row 41 per character** (head width outer, px at 1440 wide):

| frame | shot | character | head width px | torso H | legs H |
|---|---|---|---|---|---|
| f474 | S05 | Pilgrim | 300 | 0.87 | 1.17 |
| f600 | S07 | left Pilgrim | 217 | 0.86 | 0.93 |
| f600 | S07 | right Pilgrim | 285 | 0.88 | 0.94 |
| f912 | S09 | Pilgrim | 358 | 0.85 | 1.10 |
| f966 | S09 | Pilgrim | 312 | 0.88 | 1.03 |
| f966 | S09 | Wampanoag man | 292 | 0.86 | 1.18 |
| f1110 | S10 | Nauset | about 346; the outline merges with the trees | 0.99 | 1.29 |
| f1170 | S11 | Pilgrim | about 445 | 0.92 | 1.19 |
| f1590 | S17 | elder | 374 | 0.94 | 1.07 (feet 1.00 / 1.14) |

- Every character is inside the per-character band (torso 0.72-1.05, legs 0.93-1.31).
- Both video medians are under the rule-336 floors of 0.90 and 1.15.
- Total height is about 1 + 0.88 + 1.10 ≈ 3.0 H.
- Round 5 read the torso median 0.98 on mostly the same characters. The torso gap is at least partly measurer and definition (outer head width, circle-fit head bottom), so it is not a confirmed build change.

**Count: 25 inside (1-3, 6-14, 17, 18, 21, 22, 24-28, 30, 33, 36, 38), 11 outside (4, 5, 15, 16, 19, 20, 23, 29, 37, 39, 41), 5 not scored (31, 32, 34, 35, 40).** Round 5 was 26 / 10 / 5, and BF round 9 was 24 / 12 / 5.

**Which rows moved since round 5:**
- **Row 16: in → OUT.** Camera events rose from 85 to 89, i.e. 88.2 per min against 64-87. The extra events sit in the re-rendered shots: new camera event frames 295, 678, 684 and 690 (S04/S08 region) and the S09 re-render. This is a pacing-tool event count, not a rule failure; the camera itself passes every Blender check.
- **The 10 round-5 OUT rows are all still OUT.** Values that changed:
  - row 15: 1.45 → 1.486. It now misses the range by 0.004 and would read 1.49 rounded. I keep it OUT under the strict rule.
  - row 39: 9.3 → 5.0 (non-blank 28.0 → 11.9). Same frames and seed. The changed grade and the re-rendered S05/S09/S10/S17 shift the patch picks, and the sets are no less flat.
  - row 41: legs 1.08 → 1.10, torso 0.98 → 0.88 (method note above).
  - All other OUT values are byte-identical inputs (joins, captions, audio): 4, 5, 19, 20, 23, 29, 37.
- **No round-5 OUT row came in.**
- **In-range values that moved:**
  - row 17: 189.2 → 195.2;
  - row 18: L 0.945 → 0.948, D 0.974 → 0.977;
  - row 14 visible dissolves: the same median of 7.
- **Hair misses:** 15 (0.004/s), 20 (0.001 s), 23 (0.02), 29 (0.01 LU, method differs) and 16 (1.2/min).
- **Edge passes:** 8, 24 and 36.
- **VO delay:** no row flips with the 100 ms delay.

## Task B. Scorecard (RENDER_SPEC_v1.4 G, then v1.5 G, then extra rows)

| item | target | measured | result |
|---|---|---|---|
| v1.4 camera-moving share | ≥ 85 % | L 94.8 %, D 97.7 % (BG layer, camstats); pacing 95.4 %; Blender camstill composite 98.1 %; camcheck 98.5 % (lowest S19 91.2 %, S05 92.8 %; S09 cc6b 99.6 %); no double push across any join (rule 306); pitch at most 7.0° up | PASS |
| v1.4 no still run over 1 s | ≤ 30 f | Raw BG track: L 7 f (1241-1247, S11 end running into the 1245 dissolve; and 1811-1817 end hold), D 6 f (1812-1817). camstats longest hold 11 f (L, S10). Blender camstill: no run over 8 f, longest 5 f (1812-1816) | PASS |
| v1.4 dissolve median | 6-10 f | build 8; visible median 7 (6-10) | PASS |
| v1.4 shots under 2 s | 10-53 % | 21.1 % (S14 0.90, S16 1.93, S18 1.72, S19 1.93) | PASS |
| v1.4 shots over 4 s | 20-47 % | 21.1 % (S01 4.13, S09 8.10, S10 4.40, S17 4.55) | PASS (low edge) |
| v1.4 torso/head, full-body frames | 0.9-1.2 | 0.85, 0.86, 0.86, 0.87, 0.88, 0.88, 0.92, 0.94, 0.99; median 0.88; **3 of 9 inside** | **FAIL** (one measurer, ±0.08; round 5 read 0.98) |
| v1.4 no fingers | none | Ball mittens on every hand in f474, f600, f680, f700, f740 (S08 akimbo/cross-arms combos), f830 (eureka point up), f852, f912 (basket), f966, f1080, f1110, f1170 (bow), f1590, f1630 and the point strip 1606-1645 | PASS |
| v1.4 outline ink not black | plum / maroon / navy | Head-ring medians: f474 (42,23,48)/(44,23,48), f600 (43,25,52)/(43,22,47), f912 (45,24,50)/(46,24,52), f966 (44,24,49)/(46,24,51), f1590 (45,24,50)/(45,26,52). Dull plum | PASS |
| v1.4 mix | -14 LUFS | -14.0 LUFS, LRA 2.7 | PASS |
| v1.4 true peak | under -1.5 dBTP | -2.0 dBTP | PASS |
| v1.4 caption lag | ≤ +2 f | 29 readable onsets (median -0.4 f). **"Nauset" f1044:** the voice rises from -60 dB at 34.62 s to -27 dB at 34.66 s = f1039.8, so the card is **+4.2 f late**. "but" f278: +3.8 by half-rise on a faint sound; clear speech is at f282, so the card is early (OK). "So Plymouth" f1716: +2.25 by half-rise, about +1.8 by eye (borderline OK) | **FAIL (1 card)** |
| v1.5 action travel within table ±3 f | per named action | **Point (S17 elder, cc6b turn_and_point):** the arm lifts from rest at 1610, is held half-raised 1616-1622, and snaps out to the point 1622 → 1624 (2-3 f). The whole move is 14 f, inside point 5 (3-24) ±3. **Face snap (S11):** 1175 → 1176, 1 f (snap 1-4). **Anchor (S05, asset):** leaves 421, hits the water about 430, so about 9 f, inside fall 10.5 (7.5-20.5) | PASS |
| v1.5 throw has anticipation | arm back first | No throw on screen. The cc6b combo list for S05/S08/S09/S10/S17 has no `toss`, and the S11 "fired back" beat shows arrows in flight | N/A |
| v1.5 no squash and stretch on walks | rigid card | S07 walk 584-646, every 2nd frame: head and torso size and shape constant, only the legs swing | PASS |
| v1.5 falls ease-in, no bounce | ease-in, no bounce | No character fall. The anchor's screen step grows frame by frame 421-429 (ease-in), the splash starts at 432, and the anchor does not bounce | PASS |
| v1.5 bed louder at payoff than at start | louder (+3 to +10 dB) | Bed stem (pyloudnorm): payoff 57.22-60.23 s -24.6 LUFS; 0-3 s -27.4, 3-6 s -31.3. That is **+4.7 dB** against the mean, +2.8 dB against 0-3 s alone. Music + SFX stem: +4.5 dB | PASS |
| v1.5 loop length | 6-11 s | au_keytempo L3 10.44 s (L1/L2 20.87 = 2x); audio.py 10.4 s | PASS |
| v1.5 key minor | minor | Tools read G major (E minor second), K3 E minor; build E minor. The tool family fails known answers | [uncertain] |
| extra: median shot | 1.93-3.97 s | 2.883 s | PASS |
| extra: bed std | 2.3-4.0 dB | 2.77 dB | PASS |
| extra: VO minus bed mean | 14.4-18.6 dB | 15.79 dB (audio.py); 15.5-17.1 dB (au_bed) | PASS |
| extra: no ducking | about 0 | +0.52 dB, corr -0.08 | PASS |
| extra: one-take 9.5-14.7 s | at least one | longest 8.10 s (S09) | FAIL (guidance) |
| extra: rule 336 video medians | torso ≥ 0.90, legs ≥ 1.15 | 0.88 / 1.10 | FAIL (one measurer, ±0.08) |

**Scorecard count (18 spec lines): 14 PASS, 2 FAIL (torso/head 0.88 median; caption lag "Nauset" +4.2 f), 1 [uncertain] (key), 1 N/A (throw).**
- Round 5 was 15 / 1 / 1 / 1. The torso line flipped, and the flip is measurer-sensitive.
- Extra rows: 4 PASS, 2 FAIL (no one-take; rule-336 medians).
- No scorecard line breaks a [C] rule. See the S10 grade defect below for a critical candidate outside the scorecard.

## Task C. The three core findings against v1.7 (v1.6 numbers)

**1. Scene time: closed on every rule band; the cut list is identical to round 5.**
- **Shot shape:**
  - 21.1 % of shots are under 2 s (Rick 10-53 %).
  - 21.1 % are over 4 s (20-47 %, low edge).
  - The median shot is 2.88 s (1.93-3.97; Rick all-7 median 2.83).
- **Camera:**
  - It moves on 94.8 % / 97.7 % of frames by Rick's two trackers (80-98 %); Blender agrees at 98.1 %.
  - No still run inside a shot is longer than 7 f by tracker or 5 f in Blender (limit 30 f).
- **Dissolves:** 8 f in the build and 7 f visible (median 8, 5-12).
- **Named actions are quick and inside the v1.5 table:**
  - the new S17 point snaps out in 2-3 f after a 14 f lift;
  - the face snap is 1 f;
  - the anchor fall is about 9 f, ease-in.
- **Still open:**
  - the longest shot is 8.1 s against 9.5-14.7 s one-takes;
  - P10 is 1.89 s (0.87-1.52);
  - cuts per sentence are 1.38 (0.78-1.36);
  - events inside shots are 1.486/s (1.49-1.78);
  - camera events now read 88.2/min, just over 64-87;
  - the "Nauset" card lands +4 f after the voice.

**2. Music: closed on every rule and guidance number; the audio is byte-identical to round 5.**
- **Closed:**
  - The bed sits 15.8 dB under the voice on average (14.4-18.6); au_bed reads 15.5 / 17.1 dB with and without SFX.
  - The mix is -14.0 LUFS, -2.0 dBTP, LRA 2.7.
  - There is no ducking (+0.52 dB, corr -0.08).
  - Bed std is 2.77 dB (2.3-4.0).
  - The bed is +4.7 dB louder in the payoff than over the first 6 s (Rick +3 to +10 in 6 of 7).
  - Tempo is 92 BPM and the loop 10.4 s, inside the inferred 80-100 BPM and 6-11 s.
- **[uncertain]:** the key. Tools read G major, the relative major of the E-minor build.
- **Still weak:**
  - the low pulse: percussive to harmonic 0.35 against 0.51-1.42;
  - energy under 250 Hz is at the floor: 56.2 % against 56-69;
  - the VO stem is -14.19 against -14.2 to -14.4 (method differs).

**3. Sets and bodies: ink, hands and outline are on spec; body length medians read short to this measurer; sets are still flat, and flatter on this measure.**
- **Bodies (9 full-body characters):**
  - The torso median is 0.88 head widths (Rick about 1.00; rule-336 floor 0.90).
  - The leg median is 1.10 (Rick 1.1-1.3; floor 1.15).
  - Every character is inside the per-character on-screen band.
  - Total height is about 3.0 H (2.9-3.35).
- **Hands:** ball mittens everywhere, including the new cc6b combo poses (akimbo, cross arms, eureka point up, turn and point).
- **Ink:** dull plum, about (44,24,50).
- **Head outline:** thin on one side and about 1.7-1.8x on the other. At 1440 wide it is 9-13 px against 16-23 px (f474 10/17, f912 12/21, f1590 13/23, f600 9/16), which is about 7-10 px / 12-17 px at 1080 (Rick 7-10 / 13-16): on spec.
- **Pilgrim skin:** G/R 0.84-0.91 and B/R 0.66-0.81 (f912 0.86/0.73, f966 0.88/0.76, f1590 0.84-0.86/0.66-0.70, f600 0.87-0.90/0.74-0.78), about the same as round 5 and still warmer than the 335a target of about 0.92/0.83-0.86.
- **Sets:** still flat. Surface detail has a median of 5.0 (non-blank 11.9) against Rick's 75-142.

## Other defects noticed (with frame numbers)
- **[C] candidate, S10 Nauset: the new grade turns the Nauset mantles and face rims saturated orange.**
  - At f1110:
    - face centre (163,99,73) is unchanged from round 5;
    - the face rim at (600,1200) is (204,82,25) against r5 (156,97,68);
    - (640,1330) is (202,70,1) against r5 (135,83,57);
    - the mantle at (700,1600) is (225,90,0) against r5 (162,104,66).
  - Share of saturated-orange pixels (R > 170, B < 40, G < 0.55 R) on the S10 every-6th-frame samples: r5 0.00-0.02 % on every sample; r6 rises from 0.2 % (f1020) to 2.8 % (f1140).
  - This reads as the round-4 "orange Nauset" critical returning through the narrowed skin mask: pixels with sat over 0.55 now get the full saturation boost.
  - It touches the owner's respect/accuracy item for the Nauset people. The visual verifier should confirm.
- **f1110 (S10), head top cut flat at about y 1105.** The dark hair cap merges with the dark tree band, so there is no visible outline on top. This is unchanged from rounds 4 and 5.
- **Caption "Nauset" f1044** is +4.2 f after the voice onset (scorecard row).
- **Caption gaps from the dwell cap** remain (on-share 0.937; 180 detected swaps for 162 cards).
- **f474 (S05):** the Pilgrim's raised right arm and mitten run into the right frame edge (mitten at x about 1430, y about 1210).
- **No packed long take** (S09 is 8.1 s), and sets are plain (row 39).
- **Rule 326 (info only):**
  - The S08 sailor still has a large dark full beard (f660-f762, also f680/f700 at 2K).
  - The S09 Pilgrim has a long goatee (f864-f1002).
- **Rule 327 (info only):** same as round 5. "121 years later" (S16) has no in-world year marker.
- **Rules 354b and 356-364:** the cc6b combos seen on screen were akimbo_scold / cross_arms_huff (S08), eureka_point_up (S09 f822-834) and turn_and_point (S17 1610-1624), all with mitten hands. Rig faults are out of my slice. Rule 367 (S03 shadows) is out of my slice.

## Final tables (repeated)

| # | measure | Rick range | BF r9 | CC r5 | CC r6 | in? |
|---|---|---|---|---|---|---|
| 1 | average shot s | 2.65-4.54 [I] | 2.92 | 3.19 | 3.19 | in |
| 2 | median shot s | 1.93-3.97 [v1.3] | 2.62 | 2.88 | 2.88 | in |
| 3 | shortest s | 0.07-1.20 [I] | 1.40 | 0.90 | 0.90 | in |
| 4 | longest s | 9.5-14.7 [v1.3] | 5.57 | 8.10 | 8.10 | OUT |
| 5 | P10 s | 0.87-1.52 [I] | 1.585 | 1.89 | 1.89 | OUT |
| 6 | shots/min | 13.2-22.6 [I] | 20.55 | 18.82 | 18.82 | in |
| 7 | share <2 s | 0.10-0.53 [v1.3] | 0.20 | 0.211 | 0.211 | in |
| 8 | share >4 s | 0.20-0.47 [v1.3] | 0.25 | 0.211 | 0.211 | in (edge) |
| 9 | joins/10 s | 2.03-3.60 [I] | 3.25 | 2.97 | 2.97 | in |
| 10 | first join in 3 s | none [v1.3] | no | no | no (4.13 s) | in |
| 11 | payoff visible / starting s | 0.93-2.98 / 1.57-5.37 [I] | 2.00 / 1.77 | 1.51 / 1.93 | 1.51 / 1.93 | in |
| 12 | payoff cuts/min | 9.9-39.6 [I] | 20.0 | 19.9 | 19.9 | in |
| 13 | hard/fast joins | 0-19 [I] | 5 | 4 | 4 | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | 8 / 8.5 | 8 / 7 | 8 / 7 visible | in |
| 15 | events/s | 1.49-1.78 [I] | 1.16 | 1.45 | 1.486 | OUT (hair) |
| 16 | camera events/min | 64-87 [I] | 58.6 | 84.2 | 88.2 | **OUT (moved)** |
| 17 | visual changes/min | 169-213 [I] | 147.9 | 189.2 | 195.2 | in |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.897 / 0.882 | 0.945 / 0.974 | 0.948 / 0.977 | in |
| 19 | cards/word | 0.77-0.85 [I] | 0.773 | 0.865 | 0.865 (build 0.78) | OUT |
| 20 | dwell mean s | 0.32-0.35 [I] | 0.376 | 0.351 | 0.351 | OUT (hair) |
| 21 | dwell P90 s | 0.53-0.57 [I] | 0.63 | 0.567 | 0.567 | in |
| 22 | words/s | 3.37-3.85 [v1.3] | 3.42 | 3.46 | 3.46 | in |
| 23 | cuts/sentence | 0.78-1.36 [v1.3] | 1.27 | 1.38 | 1.38 | OUT (hair) |
| 24 | joins within 3 f of phrase | 0.22-0.47 [I] | 0.42 | 0.222 | 0.222 | in (edge) |
| 25 | end after last word s | 0.27-0.89 [v1.3] | 0.82 | 0.787 | 0.787 | in |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 | -14.0 | -14.0 | in |
| 27 | LRA | 2.2-2.9 [I] | 2.5 | 2.7 | 2.7 | in |
| 28 | true peak | -1.9 to -2.2 [v1.3] | -2.0 | -2.0 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -13.99 | -14.19 | -14.19 | OUT (hair, method differs) |
| 30 | VO-music mean dB | 14.4-18.6 [v1.3] | 17.27 | 15.79 | 15.79 | in |
| 31 | closest approach | [uncertain] | 9.29 | 9.25 | 9.25 / p5 11.6 | not scored |
| 32 | bed range | [uncertain] | 12.31 | 11.86 | 11.86 | not scored |
| 33 | ducking dB | -0.3 to +1.3 [v1.3] | -0.09 | +0.52 | +0.52 | in |
| 34 | key | [uncertain] | F maj / D min | G maj / E min | G maj tool / E min build | not scored |
| 35 | tempo | [uncertain] | 95.7 | 92.3 | 92.3 | not scored |
| 36 | energy <250 Hz | 56-69 % [I] | 61.9 % | 56.2 % | 56.2 % | in (edge) |
| 37 | perc:harm | 0.51-1.42 [I] | 0.222 | 0.35 | 0.35 | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | 56 / 71.7 | 56 / 71.7 | 56 / 71.7 | in |
| 39 | surface detail | 75-142 [I] | 14.2 | 9.3 | 5.0 (non-blank 11.9) | OUT |
| 40 | set-edge line | [uncertain] | not measured | not measured | not measured | not scored |
| 41 | torso / legs H | 1.0 / 1.1-1.3 [v1.6]; medians ≥ 0.90 / 1.15 (336) | 1.02 / 1.32 | 0.98 / 1.08 | 0.88 / 1.10 | OUT |

**Count: 25 inside, 11 outside (4, 5, 15, 16, 19, 20, 23, 29, 37, 39, 41), 5 not scored (31, 32, 34, 35, 40).** Moved since round 5: row 16 in → OUT. No round-5 OUT row came in.

| item | target | measured | result |
|---|---|---|---|
| camera moving share | ≥ 85 % | L 94.8, D 97.7, Blender 98.1 | PASS |
| still run | ≤ 1 s | longest 7 f (tracker), 5 f (Blender) | PASS |
| dissolve median | 6-10 f | 8 build / 7 visible | PASS |
| shots <2 s | 10-53 % | 21.1 % | PASS |
| shots >4 s | 20-47 % | 21.1 % | PASS |
| torso/head full-body | 0.9-1.2 | median 0.88 (3 of 9 inside) | FAIL (±0.08) |
| fingers | none | none (15 frames + strips) | PASS |
| ink colour | not black | plum about (44,24,50) | PASS |
| mix | -14 LUFS | -14.0 | PASS |
| true peak | under -1.5 | -2.0 | PASS |
| caption lag | ≤ +2 f | 28 of 29; "Nauset" f1044 +4.2 f | FAIL |
| action travel ±3 f | table | point snap 2-3 f (14 f whole), face snap 1 f, anchor about 9 f | PASS |
| throw anticipation | arm back first | no throw | N/A |
| walks, no squash and stretch | rigid | S07 584-646 rigid | PASS |
| falls | ease-in, no bounce | anchor 421-430 ease-in, no bounce | PASS |
| bed louder at payoff | louder | +4.7 dB | PASS |
| loop length | 6-11 s | 10.44 s | PASS |
| key minor | minor | tools G major; build E minor | [uncertain] |

**Scorecard: 14 PASS, 2 FAIL, 1 [uncertain], 1 N/A.** Extras: 4 PASS, 2 FAIL (no one-take; rule-336 medians 0.88 / 1.10).

Critical candidate outside the scorecard: the S10 Nauset mantle and face rims are graded saturated orange (B ≈ 0), up to 2.8 % of frame pixels against 0.02 % in round 5.
