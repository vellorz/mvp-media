# Ledger report: Detroit ROUND 10 (final candidate) against the Rick gap-report ledger (41 measures) and the render-spec scorecard

Independent measurer (slice 6 of 6), 2026-11-23. Video: /root/det/out/det_r10_2k.mp4 (sha256 4f0c4164...5dae, checked). Pacing and camera tools ran on the small copy det_r10_small.mp4 (1652 f, 55.067 s), as in BF rounds 5 and 9; captions, bodies, ink and surface detail were measured on the 2K file. Inputs were read only. Scratch files are in my session scratchpad (`.../scratchpad/w/`). The blend was opened by Blender 4.2 in background mode and not saved (sha256 is the same before and after).

Spec checked: master guide sha256 cdd746f3... (v1.18, matches RESUME). Gap report sha256 12fdd3a1... (S.11, matches RESUME). Ranges come from gap-report section I, entry L/O/R (v1.3-v1.6) and RENDER_SPEC v1.4 G + v1.5 G.

## Round-3 re-check
There is no round-3 ledger report: /root/det/verify/r3/ has prompt_ledger.txt but no ledger_report.md. That leaves no round-3 FAIL in this slice to mark FIXED or NOT FIXED. Every row below is a fresh measurement.

## How it was measured

| what | tool | notes |
|---|---|---|
| rows 1-25 (shots, joins, captions, events, narration) | `new-analysis/_tools/pacing.py` | Joins CSV built from frozen_r10/shots.json: 14 hard cuts (0-based first new frame 105, 181, 309, 366, 431, 476, 603, 664, 787, 1040, 1082, 1140, 1302, 1318) and 6 dissolves (overlaps 523-528/6, 990-998/9, 1169-1175/7, 1455-1465/11, 1518-1528/11, 1585-1595/11). Words: vo_final.wav.words.json (186 words). Main run uses word times +0.1 s, because mix.py delays the VO by `adelay=100`. The unshifted run is also given |
| automatic cut scan | `rick-spec/transitions.py` + frame-difference spike scan (180x320) | Spike scan: exactly 14 isolated spikes, at 105, 181, 309, 366, 431, 476, 603, 664, 787, 1040, 1082, 1140, 1302 and 1318 (ratio 9.5-68.5). It finds every build hard cut and no other. transitions.py lists 18 items: all 6 dissolves (525/8, 991/8, 1172/4, 1453/10, 1521/8, 1581/12) and 12 of the 14 cuts. It misses 664 and 1318 (frame diff 40.0 and 34.1, both clean single-frame cuts). Result: 20 joins, 21 shots |
| dissolve length | build overlaps + `rick-spec/dissolve_curve.py` (visible 5-95 % span) | build 6, 9, 7, 11, 11, 11 (median 10); visible 5, 7, 5, 8, 9, 10 (median 7.5) |
| audio rows 26-37 | `new-analysis/_tools/audio.py`, `new-analysis-3/_tools/au_bed.py`, `au_keytempo.py`, with pyloudnorm and librosa 1.0.1 in a scratch venv | [method differs] for the stems: I rebuilt them from the build files with mix.py's chain (VO panned to stereo and delayed 100 ms; bed -14.07 dB; SFX -8.11 dB). The rebuild matches frozen premix.wav to -74.7 dB residual, which confirms COMMON's gains. Note: audio/mixlog.txt shows an older run with a -12.47 bed gain. Master gain +1.315 dB and the limiter delay of 95 samples were fitted against mix.wav (correlation 0.9996). Vocals = VO. Music = bed + SFX, as in Rick's separated music stem. Mix = the mp4's audio track |
| camera moving share, still runs, moves | `new-analysis-3/_tools/cam4_track.py` L and D + `new-analysis-2/_tools/camstats.py` on the BG layer (0.05 % W per frame) + `frozen_r10/camstill.py` in Blender | |
| caption geometry | `rick-spec/captions.py` on 2K | |
| caption lag | [method differs] no Rick tool | Card start frame (post.json) minus the VO onset, read from my vocals stem at 5 ms resolution (half-rise after the dip). Used on the 21 caption starts that follow a gap of at least 0.10 s |
| surface detail (39) | DEFS.md S1, re-implemented | 20 frames from 20 to 1580, 2 patches each, seed 2026112310. Caption band and sky excluded; flat near-white fills and skin rejected automatically. [method differs: no hand-drawn character boxes] |
| bodies (41), fingers, ink, outline | 2K frames with a 50 px grid, read by eye; pixel row scans across heads | [method differs] One measurer, error about +-0.1 H (hats hide head tops) |

## Task A. The 41 measures

| # | measure | Rick range (source) | BF round 9 (entry R) | Detroit r10 (tool) | in? |
|---|---|---|---|---|---|
| 1 | average shot length s | 2.65-4.54 [I] | 2.92 | 2.622 (pacing) | OUT (by 0.03) |
| 2 | median shot s | 1.93-3.97 [v1.3] | 2.62 | 2.10 | in |
| 3 | shortest s | 0.07-1.20 [I] | 1.40 | 0.533 (S17 1302-1317) | in |
| 4 | longest s | one-takes 9.5-14.7 [v1.3] | 5.57 | 6.917 (S11 787-994) | OUT (no packed long take) |
| 5 | P10 s | 0.87-1.52 [I] | 1.585 | 1.40 | in |
| 6 | shots per min | 13.2-22.6 [I] | 20.55 | 22.88 | OUT (by 0.28) |
| 7 | share under 2 s | 0.10-0.53 [v1.3] | 0.20 | 0.381 (8 of 21) | in |
| 8 | share over 4 s | 0.20-0.47 [v1.3] | 0.25 | 0.238 (5 of 21: S03 4.27, S10 4.10, S11 6.92, S16 4.32, S18 4.75) | in |
| 9 | joins per 10 s | 2.03-3.60 [I] | 3.25 | 3.63 | OUT (by 0.03) |
| 10 | first join inside 3 s | none in 3 s, 6 of 7 [v1.3] | no | no (first cut at 3.50 s, frame 105) | in |
| 11 | payoff: mean visible shot / shots starting in payoff s | 0.93-2.98 / 1.57-5.37 [I] | 2.00 / 1.77 | 1.423 / 2.128 (payoff 48.68-54.37 s; the same unshifted) | in |
| 12 | payoff cuts per min | 9.9-39.6 [I] | 20.0 | 31.63 (3 joins) | in |
| 13 | hard or fast joins | 0-19 [I] | 5 | 14 (all confirmed by the spike scan) | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | 8 / 8.5 | build 10, visible 7.5 (range 5-10) | in |
| 15 | character / prop / FX events per s | 1.49-1.78 [I] | 1.16 | 0.71 (39 object events / 55.07 s) | OUT |
| 16 | camera events per min | 64-87 [I] | 58.6 | 52.3 (48 events). The v1.4 measure, tracker moves per min (18.6-28.3), reads L 24.0 and D 24.0: inside | OUT |
| 17 | visual changes per min, no captions | 169-213 [I] | 147.9 | 116.6 | OUT |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.897 / 0.882 | L 0.876, D 0.888 (pacing 0.856; Blender 0.940) | in |
| 19 | caption cards per word | 0.77-0.85 [I] | 0.773 | 0.849 (158 detected swaps / 186 words; build 164 cards = 0.88) | in (top edge) |
| 20 | caption dwell mean s | 0.32-0.35 [I] | 0.376 | 0.334 | in |
| 21 | caption dwell P90 s | 0.53-0.57 [I] | 0.63 | 0.55 | in |
| 22 | words per s | 3.37-3.85 [v1.3] | 3.42 | 3.43 | in |
| 23 | cuts per sentence | 0.78-1.36 [v1.3] | 1.27 | 1.43 (14 sentences; one sentence has 4 cuts) | OUT (by 0.07) |
| 24 | joins within 3 f of a phrase start | 0.22-0.47 [I] | 0.42 | 0.45 with audible times (0.20 unshifted) | in (OUT unshifted) |
| 25 | end after last word starts s | 0.27-0.89 [v1.3] | 0.82 | 1.147 ("around." heard at 53.92 s; 1.247 unshifted) | OUT |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 | -14.0 (ebur128, mp4 audio) | in |
| 27 | LRA LU | 2.2-2.9 [I] | 2.5 | 2.2 | in (edge) |
| 28 | true peak dBTP | -1.9 to -2.2 [v1.3] | -2.0 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -13.99 | -14.22 [method differs: build stem with the mix gain] | in |
| 30 | VO minus music, mean dB | 14.4-18.6 [v1.3] | 17.27 | 14.08 (audio.py, music = bed+SFX); au_bed gap median A 13.96, B 13.9. Bed only: 14.40 (audio.py), 14.4 (au_bed) | OUT (by 0.32; the bed alone sits on the edge) |
| 31 | closest approach dB | [uncertain] | 9.29 | min 6.18 (audio.py); p5 9.16 / 9.1 (au_bed A/B) | not scored |
| 32 | bed level range dB | [uncertain] | 12.31 | 11.59 max-min (audio.py); au_bed p95-p5 8.45/8.5, max-min 11.46/11.5 | not scored |
| 33 | ducking depth dB | -0.3 to +1.3 [v1.3] | -0.09 | 2.13 (envelope correlation -0.26); bed only 2.14. The builder's own bedcheck.py reads 4.69 dB in the VO gaps | OUT |
| 34 | key | [uncertain] | F maj tool | K1 C major, K2 F major, K3 A minor, K4 F# minor; audio.py C major. Build chords Am-F-C-G (musicstyles 'house') | not scored |
| 35 | tempo BPM | [uncertain] (inferred 80-100) | 95.7 | 99.4 (audio.py), T2/T3 100.0; build 100 | not scored (inside the inferred band) |
| 36 | energy under 250 Hz | 56-69 % [I] | 61.9 % | 75.0 % (sub 10.0 + bass 65.0) | OUT (too bass-heavy) |
| 37 | percussive : harmonic | 0.51-1.42 [I] | 0.222 | 0.316 | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | 56 / 71.7 | box 56 px, bottom 71.7 %, centre 49.9 %, on 97 % of sampled frames (captions.py) | in |
| 39 | surface detail (Laplacian var) | 75-142 [I] | 14.2 | 44.1 median over 40 patches (non-blank 45.8; 23 % of patches at 100 or more) [method differs] | OUT (much better than BF) |
| 40 | set-edge line | [uncertain] | not re-measured | not re-measured | not scored |
| 41 | torso / legs, head widths | torso about 1.0, legs 1.1-1.3, total 2.9-3.35 [v1.4/v1.6] | 1.02 / 1.32 | 8 characters on screen: f240 seller 0.99/1.17; f456 newsboy 0.79/0.92; f1032 left man 0.98/1.12, kid 0.86/1.08, grandpa 0.80/0.99; f1080 clerk 1.04/1.18; f1368 Richards 0.83/0.91; f1512 Richards 0.84/1.03. **Median torso 0.85, legs 1.06.** Totals 2.74 (f1368), 2.87 (f1512), 3.16 (f240), 3.2 (f1080). The rig (castcheck): 0.89 / 1.12 / 3.00 [method differs: one measurer, by eye] | OUT (torso short; legs on screen short) |

**Count: 21 inside (2, 3, 5, 7, 8, 10, 11, 12, 13, 14, 18, 19, 20, 21, 22, 24, 26, 27, 28, 29, 38), 15 outside (1, 4, 6, 9, 15, 16, 17, 23, 25, 30, 33, 36, 37, 39, 41), 5 not scored (31, 32, 34, 35, 40).** BF round 9 was 24 / 12 / 5.
Near-misses (by a hair): 1 (0.03 s), 9 (0.03 joins/10 s), 6 (0.28 shots/min), 23 (0.07), 30 (0.32 dB). Rows 1, 6 and 9 all fail because the cut rate sits just above Rick's top edge. Rows 19 and 27 are inside only at the edge. Row 24 is inside only with the audible (+0.1 s) word times.

## Task B. Scorecard (RENDER_SPEC v1.4 G, then v1.5 G, then extra items)

| item | target | measured | result |
|---|---|---|---|
| v1.4 G1 camera-moving share | at least 85 % | L 87.6 %, D 88.8 % (Rick's trackers, BG at 0.05 % W per frame); Blender camstill 94.0 %; pacing 85.6 % | PASS |
| v1.4 G2 no still run over 1 s | 30 f or less | camstats longest hold L 25 f (S08 527-603), D 23 f (S03 182-309). The raw L run 578-608 is 31 f, but it crosses the 603 hard cut and is 26 f inside S08. camstill: longest 12 f (S01 1-12), none over 30 | PASS |
| v1.4 G3 dissolve median | 6-10 f | build 10, visible 7.5 | PASS |
| v1.4 G4 shots under 2 s | 10-53 % | 38.1 % | PASS |
| v1.4 G5 shots over 4 s | 20-47 % | 23.8 % | PASS |
| v1.4 G6 torso / head on full-body frames | 0.9-1.2 | median 0.85, 3 of 8 inside (0.98, 0.99, 1.04); rig 0.89 | FAIL |
| v1.4 G7 no fingers | none | round mittens on every hand seen (f144, f240, f456, f1032, f1080, f1368, f1512, S18 strip 1340-1391) | PASS |
| v1.4 G8 outline ink not black | plum / maroon / navy | head outline pixels median RGB (57,33,49) at f1368 L and R and f1512 L; (63,35,45) at f1512 R; 0.0 % near-black (<25) pixels in 5 head crops | PASS |
| v1.4 G9 mix | -14 LUFS | -14.0 | PASS |
| v1.4 G10 true peak | under -1.5 dBTP | -2.0 | PASS |
| v1.4 G11 caption lag | at most +2 f | 21 readable onsets: median -0.1 f, range -3.05 to +1.8; nominal (card start minus word +0.1 s) on 156 cards: max 0.0 f | PASS |
| v1.5 G1 action travel within table +-3 f | per named action | S18 arm pumps (Richards, 1340-1391): each drop snaps in **1 f** (1344>1345, 1354>1355, 1365>1366, 1374>1375), and each rise takes 2-4 f (1348-1351, 1360-1363, 1369-1371, 1385-1389). Against react 5 (+-3 = 2-8 f), the rises are in and the drops are out | FAIL (minor) |
| v1.5 G2 throw has anticipation | | no throw in the film (276 sampled frames) | N/A |
| v1.5 G3 no squash and stretch on walks | rigid card | S05 crowd walkers 384-406 every 2nd frame: torso and head shapes constant, legs alternate | PASS |
| v1.5 G4 falls ease-in, no bounce | | no fall in the film | N/A |
| v1.5 G5 bed louder at payoff than at start | louder | bed-only stem, 3 s windows: 0-6 s mean -29.1 LUFS, payoff windows -25.1, a gain of **+4.0 dB** (music+SFX +3.8); last 3 s -23.5 | PASS |
| v1.5 G6 loop length | 6-11 s | au_keytempo L1 9.599, L2 9.60, L3 9.60 s; build 4 bars at 100 BPM = 9.6 s (audio.py heuristic 19.32 s = 2x) | PASS |
| v1.5 G7 key minor | minor | tools: C major (K1, audio.py), F major (K2), A minor (K3), F# minor (K4); build Am-F-C-G | [uncertain] |
| extra: VO pace | 3.4-4.1 w/s | 3.43 (pacing) | PASS |
| extra: bed std | 2.3-4.0 dB | 2.62 (music), 2.56 (bed only) | PASS |
| extra: VO minus bed mean | 14.4-18.6 dB | 14.08 (with SFX); 14.40 bed only | FAIL (by 0.32, edge without SFX) |
| extra: no ducking | about 0 (-0.3 to +1.3) | 2.13 dB (audio.py), 4.69 dB (bedcheck) | FAIL |
| extra: one-take 9.5-14.7 s | at least one | longest 6.92 s | FAIL (guidance) |

**Scorecard (18 spec lines): 13 PASS, 2 FAIL (G6 torso 0.85; v1.5 G1 1 f arm drops), 1 [uncertain] (key), 2 N/A (throw, falls).** Extra rows: 2 PASS, 3 FAIL.

## Task C. The three core findings (owner must-haves, v1.7 ranges)

**1. Scene time: PASS.** VO pace is 3.43 words/s (3.4-4.1). 38.1 % of shots are under 2 s (10-53) and 23.8 % are over 4 s (20-47); the median is 2.10 s (1.93-3.97). The camera moves on 87.6 % (L) and 88.8 % (D) of frames by Rick's trackers, and on 94.0 % by the Blender probe (at least 85). The longest still hold is 25 f by the trackers and 12 f in Blender (1 s at most). Dissolves are 6-11 f by the build and 5-10 f visible (5-12). Still open as guidance: there is no packed one-take (longest 6.92 s against 9.5-14.7). The cut rate is a hair over Rick's top edge (22.9 shots/min, 3.63 joins/10 s). Events inside shots are low (0.71/s against 1.49-1.78). The tail is long: the film ends 1.15 s after the last word starts, against 0.27-0.89.

**2. Music: FAIL (CRITICAL).** Mix -14.0 LUFS, true peak -2.0, LRA 2.2. Bed std 2.62 dB (2.3-4.0). The bed is louder into the payoff by +4.0 dB. The loop is 9.6 s at 100 BPM. Two numbers miss. The mean VO-to-music gap is 14.08 dB with SFX (14.4-18.6), and the bed alone sits exactly on the edge at 14.40. "No ducking" fails: the bed is 2.1 dB louder in VO gaps than under the VO (audio.py, correlation -0.26), and the builder's own bedcheck.py reads 4.69 dB (its rule 244 limit is 1.2). This looks like the bed's level map swelling between lines rather than a sidechain duck, but on Rick's measure it reads as ducking. Also outside Rick: bass weight 75 % under 250 Hz (56-69) and percussive-to-harmonic 0.32 (0.51-1.42). Key is [uncertain]: the chords are Am-F-C-G and the tools read C major / F major / A minor.

**3. Sets and bodies: FAIL (CRITICAL).** Hands are mittens with no fingers. Ink is dull plum (57,33,49), never black. The head outline is about 1.8x thicker on one side: f1368 reads 26-29 px left and 14-17 px right at 1440 W (about 21 / 12 px at 1080 against Rick 13-16 / 7-10), and f1512 reads 21 / 12. So the ratio matches Rick, but both sides are about 30 % thicker. Proportions are short of the owner's ranges. On 8 on-screen characters the torso median is 0.85 H (about 1.00) and legs 1.06 H (1.25-1.28; v1.6 1.1-1.3). Totals are 2.74-3.2 H (3.2-3.35). The rig itself (castcheck 0.89 / 1.12 / 3.00) is also outside the owner's legs and total ranges. Arms are single strokes with no elbow, but they read as straight sticks in S18 (f1340-1391, f1368) and f1512, not curved noodles (a slight bend only at 1346-1348). Sets improved a lot: surface detail median 44.1 (BF 14.2), but it is still under Rick's 75-142.

## Other defects noticed
- Rows 1/6/9: the cut rate is just above Rick's top edge (21 shots in 55 s). One shot of 0.53 s (S17 1302-1317) sits between two hard cuts.
- Tail: 1.15 s after the last word starts (row 25), above Rick's 0.27-0.89.
- transitions.py misses two hard cuts (664, 1318); the frame-difference scan confirms both. This is a tool note, not a video defect.
- S18 1340-1391: arm pumps drop in a single frame. That reads as a pop, not the 5 f react in the v1.5 table.
- f456 newsboy: hair tufts show outside the flat cap at both sides (rule 333b says "no hair poking out of hats"; the newsboy is listed as flat cap + messy hair, so the owner may judge this). Minor.
- audio/mixlog.txt records BED gain -12.47 dB, but the final mix uses -14.07 (my null test confirms -14.07). This is a stale log only.

## Final tables

| # | measure | Rick range | BF r9 | Detroit r10 | in? |
|---|---|---|---|---|---|
| 1 | average shot s | 2.65-4.54 [I] | 2.92 | 2.62 | OUT (hair) |
| 2 | median shot s | 1.93-3.97 [v1.3] | 2.62 | 2.10 | in |
| 3 | shortest s | 0.07-1.20 [I] | 1.40 | 0.53 | in |
| 4 | longest s | 9.5-14.7 [v1.3] | 5.57 | 6.92 | OUT |
| 5 | P10 s | 0.87-1.52 [I] | 1.585 | 1.40 | in |
| 6 | shots/min | 13.2-22.6 [I] | 20.55 | 22.88 | OUT (hair) |
| 7 | share <2 s | 0.10-0.53 [v1.3] | 0.20 | 0.381 | in |
| 8 | share >4 s | 0.20-0.47 [v1.3] | 0.25 | 0.238 | in |
| 9 | joins/10 s | 2.03-3.60 [I] | 3.25 | 3.63 | OUT (hair) |
| 10 | first join in 3 s | none [v1.3] | no | no (3.50 s) | in |
| 11 | payoff visible / starting s | 0.93-2.98 / 1.57-5.37 [I] | 2.00 / 1.77 | 1.42 / 2.13 | in |
| 12 | payoff cuts/min | 9.9-39.6 [I] | 20.0 | 31.6 | in |
| 13 | hard/fast joins | 0-19 [I] | 5 | 14 | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | 8 / 8.5 | 10 build / 7.5 visible | in |
| 15 | events/s | 1.49-1.78 [I] | 1.16 | 0.71 | OUT |
| 16 | camera events/min | 64-87 [I] | 58.6 | 52.3 | OUT |
| 17 | visual changes/min | 169-213 [I] | 147.9 | 116.6 | OUT |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.897 / 0.882 | 0.876 / 0.888 | in |
| 19 | cards/word | 0.77-0.85 [I] | 0.773 | 0.849 | in (edge) |
| 20 | dwell mean s | 0.32-0.35 [I] | 0.376 | 0.334 | in |
| 21 | dwell P90 s | 0.53-0.57 [I] | 0.63 | 0.55 | in |
| 22 | words/s | 3.37-3.85 [v1.3] | 3.42 | 3.43 | in |
| 23 | cuts/sentence | 0.78-1.36 [v1.3] | 1.27 | 1.43 | OUT (hair) |
| 24 | joins within 3 f of phrase | 0.22-0.47 [I] | 0.42 | 0.45 (raw 0.20) | in |
| 25 | end after last word s | 0.27-0.89 [v1.3] | 0.82 | 1.15 | OUT |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 | -14.0 | in |
| 27 | LRA | 2.2-2.9 [I] | 2.5 | 2.2 | in (edge) |
| 28 | true peak | -1.9 to -2.2 [v1.3] | -2.0 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -13.99 | -14.22 | in |
| 30 | VO-music mean dB | 14.4-18.6 [v1.3] | 17.27 | 14.08 (bed only 14.40) | OUT (hair) |
| 31 | closest approach | [uncertain] | 9.29 | 6.18 / p5 9.16 | not scored |
| 32 | bed range | [uncertain] | 12.31 | 11.59 | not scored |
| 33 | ducking dB | -0.3 to +1.3 [v1.3] | -0.09 | 2.13 | OUT |
| 34 | key | [uncertain] | F maj tool | C maj / F maj / A min tools; Am-F-C-G build | not scored |
| 35 | tempo | [uncertain] | 95.7 | 99.4 / 100 | not scored |
| 36 | energy <250 Hz | 56-69 % [I] | 61.9 % | 75.0 % | OUT |
| 37 | perc:harm | 0.51-1.42 [I] | 0.222 | 0.316 | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | 56 / 71.7 | 56 / 71.7 | in |
| 39 | surface detail | 75-142 [I] | 14.2 | 44.1 | OUT |
| 40 | set-edge line | [uncertain] | not measured | not measured | not scored |
| 41 | torso / legs H | 1.0 / 1.1-1.3 [v1.6] | 1.02 / 1.32 | 0.85 / 1.06 | OUT |

**Count: 21 inside, 15 outside, 5 not scored. Near-misses: 1, 6, 9, 23, 30.**

| item | target | measured | result |
|---|---|---|---|
| camera moving share | >= 85 % | L 87.6, D 88.8, Blender 94.0 | PASS |
| still run | <= 1 s | 25 f L / 23 f D / 12 f Blender | PASS |
| dissolve median | 6-10 f | 10 build / 7.5 visible | PASS |
| shots <2 s | 10-53 % | 38.1 % | PASS |
| shots >4 s | 20-47 % | 23.8 % | PASS |
| torso/head full-body | 0.9-1.2 | median 0.85 (3 of 8) | FAIL |
| fingers | none | mittens only | PASS |
| ink colour | not black | plum (57,33,49) | PASS |
| mix | -14 LUFS | -14.0 | PASS |
| true peak | < -1.5 | -2.0 | PASS |
| caption lag | <= +2 f | median -0.1, max +1.8 (n 21) | PASS |
| action travel +-3 f | table | arm drops 1 f, rises 2-4 f (S18) | FAIL (minor) |
| throw anticipation | | no throw | N/A |
| walks, no squash and stretch | rigid | S05 384-406 rigid | PASS |
| falls | | no fall | N/A |
| bed louder at payoff | louder | +4.0 dB | PASS |
| loop length | 6-11 s | 9.6 s | PASS |
| key minor | minor | tools disagree; Am-F-C-G | [uncertain] |

**Scorecard: 13 PASS, 2 FAIL, 1 [uncertain], 2 N/A.**

| owner must-have | result | evidence |
|---|---|---|
| (1) scene time | PASS | 3.43 w/s; <2 s 38 %; >4 s 24 %; median 2.10 s; moving 87.6/88.8 %; longest hold 25 f; dissolves 5-11 f |
| (2) music | FAIL (CRITICAL) | ducking 2.13 dB (bedcheck 4.69) against -0.3 to +1.3; gap 14.08 dB with SFX (14.40 bed only) against 14.4-18.6; -14.0 LUFS, std 2.62, payoff +4.0 dB pass |
| (3) sets and bodies | FAIL (CRITICAL) | torso 0.85 H (about 1.00), legs 1.06 H (1.25-1.28), total 2.74-3.2 (3.2-3.35); arms straight sticks; mittens, no fingers, plum ink and 1.8x outline ratio pass |

Critical fails: (a) owner must-have 2, music: ducking 2.1 dB / 4.7 dB, and the VO gap 14.08 dB is just under 14.4; (b) owner must-have 3, bodies: torso 0.85 H, legs 1.06 H and totals 2.74-3.2 H on screen are short of the owner's ranges, and the arms are straight sticks, not noodles.
