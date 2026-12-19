# Ledger report, Cape Cod ROUND 4, against the Rick gap-report ledger (41 measures) and the render-spec scorecard

Independent measurer, 2026-11-23. This is the first ledger run on Cape Cod. The prompt's table header says "Cape Cod r1 value", but the video under audit is round 4, so that column holds **round-4** values.

**Video:** /root/cc/out/cc_r4_2k.mp4 (1440x2560, 30 fps, 1817 f, 60.567 s; sha256 4273aa7d8743e7d3...).
- The pacing, cut-scan and tracker tools ran on the same-bytes small copy cc_r4_small.mp4 (720x1280, 1817 f), as in round 5/9.
- Looks were measured on full 2K frames.

**Read-only handling:**
- Every input was read only. Scratch files are in my session scratchpad (`.../scratchpad/w/`; files dated 23 Nov 06:xx are mine; older files in that folder are from an earlier session and were not used).
- The frozen blend /root/cc/out/cc4b.blend was opened read-only by Blender in background mode and was not saved.
- Nothing in /mnt/project-files or /root/cc was changed except this file.

**Spec sources read:**
- gap report section I and entries L to T.
- master guide, now v1.20. The v1.7 part is unchanged byte for byte per the v1.8 header (sha 37670bcf). The current file sha is 4c68f196.
- RENDER_SPEC_v1.4 G and v1.5 G.
- BF round 9 ledger_report.md (method template).

## How it was measured (same tools as on Rick wherever one exists)

| what | tool | notes |
|---|---|---|
| rows 1-25 (shots, joins, events, captions, narration) | `new-analysis/_tools/pacing.py` | **Joins CSV = build joins from post_cc.py SH overlaps.** 14 dissolves (1-based first blended frame/len): 121/8, 208/8, 272/8, 386/8, 503/9, 577/8, 655/9, 1006/8, 1245/9, 1323/9, 1437/8, 1510/8, 1568/8, 1703/11. 4 hard cuts at 0-based first new frame 766, 1141, 1413, 1759. **Words:** vo_trim.wav.words.json +0.1 s (`adelay=100` in mix_cc.py), 208 words. The unshifted run is also reported. |
| automatic cut scan | `rick-spec/transitions.py` + frame-difference spike scan (180x320) | results below |
| audio rows 26-37 | `new-analysis/_tools/audio.py`, `new-analysis-3/_tools/au_bed.py`, `au_keytempo.py` (librosa 1.0.1 and pyloudnorm in a scratch venv) | **[method differs] for stems.** I rebuilt the build stems with mix_cc.py's exact gains: VO mono to stereo, delayed 100 ms; bed -17.0 dB; sfx_lev +1.0 dB; master +2.61 dB. The master gain was fitted premix to mix at lag 95 samples; the premix rebuild error is 4.6e-5. Vocals = VO; music = bed + SFX, as on Rick. Mix = the mp4 audio track. |
| camera moving share / still runs | `new-analysis-3/_tools/cam4_track.py` L and D + `new-analysis-2/_tools/camstats.py` (BG layer, 0.05 % W/f), plus Blender `src/camstill.py` and `camcheck_cc.py` on cc4b.blend | |
| dissolve length | build list + `rick-spec/dissolve_curve.py` (visible 5-95 %) | |
| caption geometry | `rick-spec/captions.py` (2K) | |
| caption lag | [method differs] same as round 9 | post.json card frame minus the audible VO onset (5 ms envelope, half-rise after the dip), on the 29 cards that follow a gap of 0.10 s or more |
| surface detail (39) | DEFS S1 re-implemented as in round 9: 20 frames, 2 patches each, seed 2026112301 | [method differs] automatic character exclusion |
| bodies (41), fingers, ink, outline | 2K frames with a 100 px grid, by eye; darkest-4 % colour; ray scan of the head ring | [method differs] one measurer, about ±0.08 H |

### Shot boundaries and the automatic scan
- **Frame-difference spike scan:** exactly 4 isolated spikes, at 0-based **766 (77.9, ratio 10.3), 1141 (47.1, 38.6), 1413 (62.4, 6.7), 1759 (63.5, 7.9)**. These are the 4 build hard cuts, and the scan finds no others. The next-largest values (32-35) are in-shot motion at 439-441 (anchor splash) and 1780-1784 (payoff push), with no isolated spike.
- **transitions.py** lists 17 joins: 122/6, 209/8, 269/10, 387/10, 504/10, 577/6, 658/4, 764/4, 1008/6, 1141/2, 1243/8, 1322/8, 1412/4, 1438/6, 1512/6, 1705/4, 1759/2.
  - All 17 match build joins.
  - It **misses the S16/S17 dissolve (1568-1575)**. That is the same beach and the same elder on both sides, a match dissolve with little histogram change.
  - It reports nothing extra.
- **Result:** 18 joins (14 dissolves + 4 hard cuts), 19 shots.
  - Shot lengths (s): 4.133, 2.9, 2.133, 3.8, 3.917, 2.45, 2.617, 3.583, **8.1** (S09), 4.4, 3.583, 2.6, 2.883, **0.9** (S14), 2.433, 1.933, 4.55, 1.717, 1.933.

## Task A. The 41 measures

**Source tags:** [I] = section-I range; [v1.3] / [v1.4] / [v1.6] = the latest guide or ledger range, which replaces section I (same sources as entry R). The BF round 9 values are copied from entry R.

| # | measure | Rick range (source) | BF round 9 (entry R) | Cape Cod r4 (tool) | in? |
|---|---|---|---|---|---|
| 1 | average shot length s | 2.65-4.54 [I] | 2.92 | 3.188 (pacing) | in |
| 2 | median shot length s | 1.93-3.97 [v1.3] | 2.62 | 2.883 | in |
| 3 | shortest shot s | 0.07-1.20 [I] | 1.40 | 0.90 (S14 1413-1439 crash-push insert) | in |
| 4 | longest shot s | one-takes 9.5-14.7 [v1.3] | 5.57 | 8.10 (S09 767-1009) | OUT (no 9.5 s one-take) |
| 5 | P10 s | 0.87-1.52 [I] | 1.585 | 1.89 | OUT |
| 6 | shots per minute | 13.2-22.6 [I] | 20.55 | 18.82 | in |
| 7 | share under 2 s | 0.10-0.53 [v1.3] | 0.20 | 0.211 (4 of 19) | in |
| 8 | share over 4 s | 0.20-0.47 [v1.3] | 0.25 | 0.211 (4 of 19: S01, S09, S10, S17) | in (low edge) |
| 9 | joins per 10 s | 2.03-3.60 [I] | 3.25 | 2.97 | in |
| 10 | first join inside 3 s | none (6 of 7) [v1.3] | no (5.57 s) | no (first dissolve 120-127, mid 4.13 s) | in |
| 11 | payoff: mean visible shot s; shots starting in payoff s | 0.93-2.98; 1.57-5.37 [I] | 2.00; 1.77 | 1.505; 1.933 (payoff 57.22-60.23 s audible; unshifted gives the same) | in |
| 12 | payoff cuts per min | 9.9-39.6 [I] | 20.0 | 19.93 (1 join) | in |
| 13 | hard or fast joins | 0-19 [I] | 5 | 4 (frame-difference confirmed) | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | 8 / 8.5 visible | 8 build (8 to 11); visible 6.5 median (6, 6, 6, 7, 7, 6, 9, 6, 8, 7, 6, 6, 8, 9) | in |
| 15 | character / prop / FX events per s | 1.49-1.78 [I] | 1.16 | 1.45 (88 object events) | OUT (by 0.04) |
| 16 | camera events per min | 64-87 [I] | 58.6 | 82.2 (83 events) | in |
| 17 | visual changes per min, no captions | 169-213 [I] | 147.9 | 187.2 | in |
| 18 | camera moving share | 0.80-0.98 [v1.4, trackers L/D] | 0.897 / 0.882 | L 0.946, D 0.961 (cam4_track + camstats); pacing 0.942; Blender camstill 98.2 % | in |
| 19 | caption cards per word | 0.77-0.85 [I] | 0.773 | 0.865 (180 detected swaps / 208 words). Build: 162 cards = 0.78. The detector also counts the card leaving at the dwell cap (DWMAX 17 / NUMX 30 leaves blank gaps; caption on-share 0.937) | OUT (tool); build count would be in |
| 20 | caption dwell mean s | 0.32-0.35 [I] | 0.376 | 0.351 | OUT (by 0.001) |
| 21 | caption dwell P90 s | 0.53-0.57 [I] | 0.63 | 0.567 | in |
| 22 | words per s | 3.37-3.85 [v1.3] | 3.42 | 3.46 | in |
| 23 | cuts per sentence | 0.78-1.36 [v1.3] | 1.27 | 1.38 (18 joins / 13 sentences) | OUT (by 0.02) |
| 24 | joins within 3 f of a phrase start | 0.22-0.47 [I] | 0.42 | 0.222 (audible); unshifted 0.278 | in (low edge) |
| 25 | end after last word starts s | 0.27-0.89 [v1.3] | 0.82 | 0.787 (last word heard at 59.78 s); unshifted 0.887 | in |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 | -14.0 (mp4 audio, ebur128) | in |
| 27 | LRA LU | 2.2-2.9 [I] | 2.5 | 2.7 | in |
| 28 | true peak dBTP | -1.9 to -2.2 [v1.3] | -2.0 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -13.99 | -14.12 [method differs: build stem at mix gain] | OUT (by 0.08) |
| 30 | VO minus music, mean dB | 14.4-18.6 [v1.3] | 17.27 | 15.79 (audio.py, music = bed+SFX); au_bed gap median 15.5 (music), 17.1 (bed only) | in |
| 31 | closest approach dB | [uncertain] | 9.29 / p5 11.8 | min 9.25 (audio.py); p5 11.6 (au_bed A/B) | not scored |
| 32 | bed level range dB | [uncertain] | 12.31 | 11.86 max-min (audio.py); au_bed 12.2 max-min, 8.2 p95-p5 | not scored |
| 33 | ducking depth dB | -0.3 to +1.3 [v1.3] | -0.09 | +0.52 (envelope corr -0.08) | in |
| 34 | key mode | [uncertain], [INFERRED] minor | F maj (tool), D minor build | K1 G major (E minor second), K2 C major, K3 E minor, K4 G major; build E minor (music_cc.py). G major is the relative major | not scored |
| 35 | tempo BPM | [uncertain], [INFERRED] 80-100 | 95.7 / 96 | 92.3 (audio.py), T2/T3 92.0; build 92 | not scored (inside the inferred band) |
| 36 | energy under 250 Hz | 56-69 % [I] | 61.9 % | 56.2 % (sub 7.9 + bass 48.3) | in (low edge) |
| 37 | percussive : harmonic | 0.51-1.42 [I] | 0.222 | 0.35 | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | 56 px / 71.7 % | box 56 px, bottom 71.7 %, centre 49.9 % (captions.py, 182 sampled frames) | in |
| 39 | surface detail (Laplacian variance) | 75-142 [I] | 14.2 | median 8.3 (40 patches, 20 frames); non-blank median 23.9; 7 % of patches at 100 or more [method differs] | OUT |
| 40 | set-edge line | [uncertain] | not re-measured | not measured | not scored |
| 41 | torso / legs, head widths | torso about 1.0, legs 1.1-1.3, total 2.9-3.35 [v1.6]; on screen per character 0.72-1.05 / 0.93-1.31, video medians at least 0.90 / 1.15 (rule 336) | 1.02 / 1.32 | 5 full-body characters (f474 S05 crewman, f888 S09 Pilgrim, f1110 S10 Nauset, f1170 S11 Pilgrim, f1600 S17 elder): torso 0.95, 0.95, 1.09, 0.90, 1.04 (median 0.95); legs 1.21, 1.02, 1.39, 1.12, 1.25 (median 1.21); total about 3.16 [method differs: one measurer, by eye] | in (medians). The f1110 Nauset is outside the per-character band (torso 1.09, legs 1.39, low camera) |

**Count: 27 inside (1-3, 6-14, 16-18, 21, 22, 24-28, 30, 33, 36, 38, 41), 9 outside (4, 5, 15, 19, 20, 23, 29, 37, 39), 5 not scored (31, 32, 34, 35, 40).** BF round 9 was 24 / 12 / 5.

Notes on the count:
- **Misses by a hair:** 15 (by 0.04/s), 20 (by 0.001 s), 23 (by 0.02), 29 (by 0.08 LU, method differs).
- **Row 19** is OUT only by the detector. It counts the blank gaps that the dwell cap creates. The build's card count, 0.78, is inside.
- **Edge passes:** row 8 (0.211 vs 0.20), row 24 (0.222 vs 0.22) and row 36 (56.2 vs 56).
- **Rows that depend on the 100 ms VO delay:** none flip. Row 24 is 0.222 audible and 0.278 unshifted; row 25 is 0.787 and 0.887. Both are inside either way.

## Task B. Scorecard (RENDER_SPEC_v1.4 G, then v1.5 G, then extra items)

| item | target | measured | result |
|---|---|---|---|
| v1.4 G1 camera-moving share | at least 85 % | L 94.6 %, D 96.1 % (Rick's trackers, BG layer at 0.05 % W/f); camstats in-shot 97.8 / 98.3 %; Blender camstill 98.2 %; camcheck_cc 98.5 % (lowest shot S19 91.2 %) | PASS |
| v1.4 G2 no still run over 1 s | longest still 30 f or less | Trackers: no raw still run over 15 f (L or D); longest camstats hold 11 f (L, S11 1142-1248) and 6 f (D, S19). camstill: no run over 8 f. Pacing: longest still 4 f. S13 (1323-1412) looked slow on the contact sheet, but it is moving on both trackers | PASS |
| v1.4 G3 dissolve median | 6-10 f | build 8 f (8, 8, 8, 8, 9, 8, 9, 8, 9, 9, 8, 8, 8, 11); visible 6.5 f (range 6-9) | PASS |
| v1.4 G4 shots under 2 s | 10-53 % | 21.1 % (4 of 19: S14 0.90, S16 1.93, S18 1.72, S19 1.93) | PASS |
| v1.4 G5 shots over 4 s | 20-47 % | 21.1 % (4 of 19: S01 4.13, S09 8.10, S10 4.40, S17 4.55) | PASS (low edge) |
| v1.4 G6 torso / head, full-body frames | 0.9-1.2 | median 0.95 (n 5: 0.95, 0.95, 1.09, 0.90, 1.04); all 5 inside 0.9-1.2 | PASS |
| v1.4 G7 no fingers | none | round ball mittens on every hand checked: f72 (raised hand), f474, f888 (holding a small object), f1110, f1170 (holding a bow), f1600; contact sheets 0-1812 | PASS |
| v1.4 G8 outline ink not black | plum / maroon / navy | darkest 4 % of the character crops (median RGB): f72 (39,23,48), f474 (39,23,46), f888 (39,22,45), f1110 (41,22,46), f1170 (50,22,41), f1600 (39,22,42); near-black (all channels < 25) 0-1.4 % of pixels. Dull plum (rule 308 OK on these frames) | PASS |
| v1.4 G9 mix | -14 LUFS | -14.0 LUFS (mp4 audio), LRA 2.7 | PASS |
| v1.4 G10 true peak | under -1.5 dBTP | -2.0 dBTP | PASS |
| v1.4 G11 caption lag | at most +2 f | 29 readable onsets: median -1.75 f, range -6.8 to +3.15; **28 of 29 at +2 f or less**. **"Nauset" card f1044 is +3.15 f** by the half-rise. The first audible sound of the /n/ is at 34.66 s = f1039.8 (envelope -26.7 dB at 34.66 against -54 dB at 34.60), so the card is about 3-4 f late. Cause: the ASR word start (34.72 + 0.1 s) is late on the soft nasal onset, and post floors the card to that time. This is outside the ±1 f detector error that excused round 9's +2.5 | FAIL (1 card) |
| v1.5 G1 action travel within table ±3 f | per named action | point (S17 elder to the rock) arm rises 1611 to about 1616 = 5-6 f against 5 (3 to 24): in. Face snap (S11 shock to grimace) 1175→1176 = 1 f against snap 1-4 f: in. 2 of 2 timed | PASS |
| v1.5 G2 throw has anticipation | arm back first | no throw seen (every 6th frame on 7 contact sheets; S11 "fired back" shows only arrows already flying) | N/A |
| v1.5 G3 no squash and stretch on walks | rigid card | S07 Pilgrim walk 590-636, every 2nd frame: torso and head outline constant, no squash or stretch. The legs are partly under the caption in my crop | PASS |
| v1.5 G4 falls ease-in, no bounce | ease-in, no bounce | no character fall. Asset fall: the S05 anchor drops 422 to 431 (splash at 431-444), its screen step grows each frame (ease-in), and it does not bounce. The camera tilts to follow it | PASS |
| v1.5 G5 bed louder at payoff than at start | louder (+3 to +10, 6 of 7) | bed-only stem, 3 s pyloudnorm windows: 0-6 s mean -28.8 LUFS, payoff windows -25.3, so **+3.5 dB**. The first 3 s alone are -27.3 (MAP open lift +3), which gives +2.6 dB over 0-3 s and +6.5 over 3-6 s. The music stem with SFX gives +2.0 dB | PASS (low end) |
| v1.5 G6 loop length | 6-11 s | au_keytempo L3 10.44 s (L1/L2 20.9 = 2x); audio.py 10.4 s; build 4 bars at 92 BPM = 10.43 s | PASS |
| v1.5 G7 key minor | minor | K1/K4 G major, K2 C major, K3 E minor; build E minor. The key tools fail known answers | [uncertain] |
| extra: median shot | 1.93-3.97 s | 2.883 s | PASS |
| extra: bed std | 2.3-4.0 dB | 2.77 (music stem) | PASS |
| extra: VO minus bed mean | 14.4-18.6 dB | 15.79 (audio.py); 15.5-17.1 (au_bed) | PASS |
| extra: no ducking | about 0 | +0.52 dB, corr -0.08 | PASS |
| extra: one-take 9.5-14.7 s | at least one | longest 8.10 s (S09) | FAIL (guidance) |

**Scorecard count (18 spec lines): 15 PASS, 1 FAIL (caption lag, "Nauset" f1044), 1 [uncertain] (key), 1 N/A (throw).** Extra rows: 4 PASS, 1 FAIL (no one-take). No scorecard FAIL breaks a [C] rule (caption timing is a rule, not [C]).

## Task C. The three core findings against v1.7 (v1.6 numbers)

**1. Scene time: closed on every rule and guidance band except the one-take.**
- **Shot shape:** 21 % of shots are under 2 s (Rick 10-53 %) and 21 % are over 4 s (20-47 %, at the low edge). The median is 2.88 s (1.93-3.97; all-7 median 2.83).
- **Camera:** it moves on 94.6 % / 96.1 % of frames by Rick's two trackers (80-98). No still run passes 15 f on either tracker, and the Blender probe agrees (98.2 %, no run over 8 f). This is better than BF round 9, where S11's slow drift failed the still rule.
- **Dissolves:** 8 f median build, 6.5 f visible (Rick median 8, 5-12).
- **Events:** events inside shots rose to 1.45 per s (Rick 1.49-1.78; BF r9 1.16). Visual changes are 187 per min (169-213), and camera events are 82 per min (64-87).
- **Open items:**
  - The longest shot is S09 at 8.1 s, short of a 9.5-14.7 s packed one-take.
  - P10 is 1.89 s against 0.87-1.52. Only S14 (0.9 s) is a really short shot.
  - Cuts per sentence are 1.38 (0.78-1.36).
  - Caption dwell mean is 0.351 s, at the top edge.
  - One caption ("Nauset", f1044) lands 3-4 f after the voice.
- **Named actions timed:** point 5-6 f, face snap 1 f. Both are inside the v1.5 table.

**2. Music: closed on every rule and guidance number.**
- **Bed under the voice:** 15.8 dB on average (14.4-18.6; au_bed median 15.5 with SFX, 17.1 bed only).
- **Mix:** -14.0 LUFS (-14.0 to -14.1), true peak -2.0 dBTP (-1.9 to -2.2), LRA 2.7.
- **No ducking:** +0.52 dB, correlation -0.08.
- **Bed std:** 2.77 dB (2.3-4.0).
- **Payoff lift:** the bed is +3.5 dB louder in the payoff than in the first 6 s (Rick +3 to +10 in 6 of 7). This is the low end, and with SFX in the stem it is only +2.0 dB.
- **Tempo and loop:** 92 BPM and a 10.4 s loop, both inside the inferred 80-100 BPM and 6-11 s.
- **Key:** the tools read G major, the relative major of the E-minor build, so the key is [uncertain].
- **Still weak:**
  - The low pulse: percussive to harmonic is 0.35 against 0.51-1.42. That is better than BF r9's 0.22.
  - Energy under 250 Hz sits at the floor (56.2 % vs 56-69).
  - The VO stem reads -14.12 LUFS against -14.2 to -14.4 (build stem, method differs).

**3. Sets and bodies: bodies inside the on-screen band, ink plum, no fingers; sets still flat; skin tone off.**
- **Bodies:** on 5 full-body characters, the torso median is 0.95 H (Rick about 1.00; rule 336 video floor 0.90) and the legs median is 1.21 H (1.1-1.3; floor 1.15). Total height is about 3.16 H (2.9-3.35).
  - The f1110 Nauset is outside the per-character band: torso 1.09, legs 1.39, low camera.
- **Hands:** plain ball mittens, and no fingers anywhere.
- **Ink:** dull plum (39,22,45), not black.
- **Head outline:** thin toward the light and about twice as thick away from it.
  - f888: 14-18 px right, 27-31 px left (1440 W), about 11-13 / 20-23 px at 1080. That is thicker than Rick's 7-10 / 13-16.
  - f474: 11-12 / 19-22 px, about 8-9 / 15-16 at 1080, inside Rick's band.
- **Sets:** still flat. Surface detail has a median of 8.3 (non-blank 23.9) against Rick's 75-142, and only 7 % of patches reach 100.
- **Skin:** this is the new problem.
  - Pilgrim faces render at G/R 0.80, B/R 0.57 (f888, f1600) against rule 335/335a's Rick 0.92 / 0.83 (f1170 is closer, 0.88 / 0.72).
  - The S10 Nauset render at saturated orange (229-244, 82-89, 14-17; G/R 0.36, B/R 0.06) on both skin and mantle (f1084, f1110). cast.json specifies tan skin (206,160,122) and a brown mantle (150,108,70). The S10 grade has satk 2.4, and the skin-protection mask in post_cc.py only covers saturation under 0.62.

## Other defects noticed (with frame numbers)
- **[C] (owner must-have: respectful, accurate depiction of the Nauset, no caricature)** S10 1005-1140, e.g. f1084 and f1110: the Nauset men are rendered with solid saturated orange skin and mantle, about RGB (229-244, 82-89, 14-17).
  - Every Pilgrim in the film is near-white or peach.
  - The build's own cast.json tones (skin 206,160,122 / 188,140,104 / 220,176,138) are lost in the render and grade.
  - A single saturated orange as the skin colour of the Native characters only reads as a caricature colour and fails rule 335a skin ratios by far. I judge this unpostable until it is regraded or re-rendered.
  - No feathers or headdress were seen. The stalks behind the heads at f1056-1084 are beach grass.
- **f1110 (S10):** the Nauset head top reads cut flat at y 1125. The dark hair cap (39,24,46) merges with the dark tree band behind it (37,33,44), and there is no outline between them.
- **Pilgrim skin** at G/R 0.80, B/R 0.57 (f888, f1600) against Rick about 0.92 / 0.83 (rule 335a, warm sets): too orange-peach.
- **Caption "Nauset" at f1044** is 3-4 f after the voice onset (G11 above).
- **Caption gaps:** blank caption frames appear between words because of the dwell cap. On-share is 0.937, and the detector counts 180 swaps for 162 cards. Rule 9/186's timing line says "hard swaps, no gaps".
- **No packed long take:** S09 at 8.1 s is the longest shot.
- **Sets are plain** (row 39). Many sky and sand patches read 1-8.
- **Rule 326 (info only, not scored):**
  - The S08 sailor (654-765) has a large dark full beard (f660-f762).
  - The S01/S09/S18 Pilgrim has a long brown goatee with orange streaks (f54-f90, f864-f1002, f1710-f1758).
  - Both are library items approved under 333c. 326's "no big beards" is reported here only.
- **Rule 327 (info):** the "1620" marker is on the rock in S01 and S14 (f0-f30, f1416-f1434), and "121 years later" (S16) has no in-world year marker.

## Final tables (repeated)

| # | measure | Rick range | BF r9 | CC r4 | in? |
|---|---|---|---|---|---|
| 1 | average shot s | 2.65-4.54 [I] | 2.92 | 3.19 | in |
| 2 | median shot s | 1.93-3.97 [v1.3] | 2.62 | 2.88 | in |
| 3 | shortest s | 0.07-1.20 [I] | 1.40 | 0.90 | in |
| 4 | longest s | 9.5-14.7 [v1.3] | 5.57 | 8.10 | OUT |
| 5 | P10 s | 0.87-1.52 [I] | 1.585 | 1.89 | OUT |
| 6 | shots/min | 13.2-22.6 [I] | 20.55 | 18.82 | in |
| 7 | share <2 s | 0.10-0.53 [v1.3] | 0.20 | 0.211 | in |
| 8 | share >4 s | 0.20-0.47 [v1.3] | 0.25 | 0.211 | in (edge) |
| 9 | joins/10 s | 2.03-3.60 [I] | 3.25 | 2.97 | in |
| 10 | first join in 3 s | none [v1.3] | no | no (4.13 s) | in |
| 11 | payoff visible / starting s | 0.93-2.98 / 1.57-5.37 [I] | 2.00 / 1.77 | 1.51 / 1.93 | in |
| 12 | payoff cuts/min | 9.9-39.6 [I] | 20.0 | 19.9 | in |
| 13 | hard/fast joins | 0-19 [I] | 5 | 4 | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | 8 / 8.5 | 8 / 6.5 visible | in |
| 15 | events/s | 1.49-1.78 [I] | 1.16 | 1.45 | OUT (hair) |
| 16 | camera events/min | 64-87 [I] | 58.6 | 82.2 | in |
| 17 | visual changes/min | 169-213 [I] | 147.9 | 187.2 | in |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.897 / 0.882 | 0.946 / 0.961 | in |
| 19 | cards/word | 0.77-0.85 [I] | 0.773 | 0.865 (build 0.78) | OUT |
| 20 | dwell mean s | 0.32-0.35 [I] | 0.376 | 0.351 | OUT (hair) |
| 21 | dwell P90 s | 0.53-0.57 [I] | 0.63 | 0.567 | in |
| 22 | words/s | 3.37-3.85 [v1.3] | 3.42 | 3.46 | in |
| 23 | cuts/sentence | 0.78-1.36 [v1.3] | 1.27 | 1.38 | OUT (hair) |
| 24 | joins within 3 f of phrase | 0.22-0.47 [I] | 0.42 | 0.222 | in (edge) |
| 25 | end after last word s | 0.27-0.89 [v1.3] | 0.82 | 0.787 | in |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 | -14.0 | in |
| 27 | LRA | 2.2-2.9 [I] | 2.5 | 2.7 | in |
| 28 | true peak | -1.9 to -2.2 [v1.3] | -2.0 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -13.99 | -14.12 | OUT (hair, method differs) |
| 30 | VO-music mean dB | 14.4-18.6 [v1.3] | 17.27 | 15.79 | in |
| 31 | closest approach | [uncertain] | 9.29 | 9.25 / p5 11.6 | not scored |
| 32 | bed range | [uncertain] | 12.31 | 11.86 | not scored |
| 33 | ducking dB | -0.3 to +1.3 [v1.3] | -0.09 | +0.52 | in |
| 34 | key | [uncertain] | F maj tool / D min build | G maj tool / E min build | not scored |
| 35 | tempo | [uncertain] | 95.7 | 92.3 | not scored |
| 36 | energy <250 Hz | 56-69 % [I] | 61.9 % | 56.2 % | in (edge) |
| 37 | perc:harm | 0.51-1.42 [I] | 0.222 | 0.35 | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | 56 / 71.7 | 56 / 71.7 | in |
| 39 | surface detail | 75-142 [I] | 14.2 | 8.3 (non-blank 23.9) | OUT |
| 40 | set-edge line | [uncertain] | not measured | not measured | not scored |
| 41 | torso / legs H | 1.0 / 1.1-1.3 [v1.6] | 1.02 / 1.32 | 0.95 / 1.21 | in |

**Count: 27 inside, 9 outside (4, 5, 15, 19, 20, 23, 29, 37, 39), 5 not scored (31, 32, 34, 35, 40).**

| item | target | measured | result |
|---|---|---|---|
| camera moving share | at least 85 % | L 94.6, D 96.1, Blender 98.2 | PASS |
| still run | 1 s or less | none over 15 f (trackers); 11 f longest hold | PASS |
| dissolve median | 6-10 f | 8 build / 6.5 visible | PASS |
| shots <2 s | 10-53 % | 21.1 % | PASS |
| shots >4 s | 20-47 % | 21.1 % | PASS |
| torso/head full-body | 0.9-1.2 | median 0.95 (5 of 5) | PASS |
| fingers | none | none (6 frames + sheets) | PASS |
| ink colour | not black | plum (39,22,45) | PASS |
| mix | -14 LUFS | -14.0 | PASS |
| true peak | under -1.5 | -2.0 | PASS |
| caption lag | +2 f or less | 28 of 29; "Nauset" f1044 +3.15 (3-4 f) | FAIL |
| action travel ±3 f | table | point 5-6 f, face snap 1 f | PASS |
| throw anticipation | | no throw | N/A |
| walks, no squash and stretch | | S07 590-636 rigid | PASS |
| falls | ease-in, no bounce | anchor 422-431 ease-in, no bounce | PASS |
| bed louder at payoff | louder | +3.5 dB | PASS |
| loop length | 6-11 s | 10.44 s | PASS |
| key minor | minor | tools G major; build E minor | [uncertain] |
| median shot (extra) | 1.93-3.97 s | 2.88 | PASS |

**Scorecard: 15 PASS, 1 FAIL, 1 [uncertain], 1 N/A (extras: 4 PASS, 1 FAIL no one-take).** CRITICAL: the S10 Nauset orange skin and mantle (f1084, f1110; 1005-1140), an owner must-have on respectful depiction.
