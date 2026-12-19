# Ledger report: Nuremberg r2 (nb_r2_2k.mp4) against the Rick 41 measures and the render-spec scorecard

Measurer: independent ledger measurer, 2026-11-24. All inputs were opened read-only (nb2.blend opened by Blender in background and never saved). Scratch scripts and outputs: /tmp/claude-0/-home-user/27168bf8-edc0-5d23-8665-44231bbdbbcf/scratchpad/ledger2/ (pace.py, audio_m.py, cam.py, camstat.py, surf.py, metrics.csv, trans.log, captions.log, cam.json, au.json, limb/limbcheck.json, fr/).
Video: 1440x2560, 30 fps, 1906 f, 63.53 s. Guide rick-master-guide.md sha256 a399538a155cc2e7... (v1.34, matches COMMON). Gap report 05_gap-report.md still ends at entry Z.2 (607 lines); ranges are the same as in round 1.
Range sources: [I] = gap report section I; [v1.3]/[v1.4]/[v1.6] = guide version, as collected in gap report entry R (the newest 41-row table). Entries S to Z.2 add no new Rick range for these 41 rows. Narration is timed on word times +0.1 s (mix VO delay).

**Shot basis.** COMMON lists 19 hard cuts, including two in-shot cuts in S04 (423, 477) that did not exist in round 1. A hard cut is a join for every Rick measure, so the pacing rows use the 20 cut-to-cut shots (S04 = 3.03 s + 1.80 s + 0.93 s). The 18-set view is given where it changes the answer.

## Automatic cut scan
- **transitions.py** (rick-spec tool) finds 17 joins: 130, 193, 330, 475, 505, 725, 815, 935, 1061, 1158, 1246, 1334, 1403, 1520, 1586, 1676, 1798. Each is a 2 to 4 f "blend" window on a listed hard cut, within 2 f. It misses **423** (S04 A to B, histogram distance 0.297) and **668** (S05 to S06, 0.226), both under its gate, as 668 was in round 1. It finds no dissolve.
- **Frame-difference scan** (metrics.py diff column; my rule: diff > 8 and > 4x the 31-f local median) finds all 19 listed cuts, plus 1379 and 1383 in S13. I looked at f1374/1380/1386 (f6 samples): that is the banner falling in the same set and camera (diff 21.3 and 18.3), not a join. The lowest diff at a cut is 31.0 (f935); the highest diff off a cut is 26.7 (f1180, S11). A plain threshold of about 28 separates them. Every join is a hard cut, as COMMON says; there are no dissolves.

## Task A: the 41 measures

| # | measure | Rick range (latest; source) | Nuremberg r2 value (tool) | in / OUT / not scored |
|---|---|---|---|---|
| 1 | average shot s | 2.65-4.54 [I] | 3.18 (20 shots; pace.py on the COMMON cut list) | in |
| 2 | median shot s | 1.93-3.97 [v1.3] | 3.02 | in |
| 3 | shortest shot s | 0.07-1.20 [I] | 0.93 (S04 C, 477-504) | in |
| 4 | longest shot s | one-takes 9.5-14.7 [v1.3] | 5.43 (S05) | OUT |
| 5 | P10 s | 0.87-1.52 [I] | 1.89 | OUT |
| 6 | shots/min | 13.2-22.6 [I] | 18.9 | in |
| 7 | share < 2 s | 0.10-0.53 [v1.3] | 0.15 (3 of 20: S04 B 1.80, S04 C 0.93, S06 1.90). 18-set view: 0.056 | in |
| 8 | share > 4 s | 0.20-0.47 [v1.3] | 0.25 (5 of 20: S01, S03, S05, S09, S17; S08 is exactly 4.00) | in |
| 9 | joins / 10 s | 2.03-3.60 [I] | 2.99 (19 joins) | in |
| 10 | first join inside 3 s | none (6 of 7) [v1.3] | no (4.33 s) | in |
| 11 | payoff visible / starting s | 0.93-2.98 / 1.57-5.37 [I] | 2.07 visible (last sentence "It's just 50 candles short." 61.46 s to the end, all S18). No shot starts in the payoff | in (visible); starting n/a |
| 12 | payoff cuts/min | 9.9-39.6 [I] | 0 (no cut in the 2.07 s payoff; S18 starts at 60.0 s) | OUT |
| 13 | hard/fast joins | 0-19 [I] | 19 | in (top edge) |
| 14 | dissolve median f | 8 (5-12) [v1.4] | no dissolves (0 of 19 joins) | not scored |
| 15 | events/s | 1.49-1.78 [I] | not measured: no tool, needs hand labels | not scored |
| 16 | camera events/min | 64-87 [I] | 15.1 move starts/min at 0.05 % W/f (r1 cam.json through the same script: 14.2) [method differs: own LK+RANSAC tracker; my round-1 figure 21.7 used an earlier counting rule]. Not comparable to the [I] event count | not scored |
| 17 | visual changes/min | 169-213 [I] | not measured: no tool | not scored |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.932 at 0.05 % W/f (0.772 at 0.10) [method differs: own tracker cam.py, 540x960, caption band masked] | in |
| 19 | caption cards/word | 0.77-0.85 [I] | 0.797 (169 cards / 212 words; post.json) | in |
| 20 | caption dwell mean s | 0.32-0.35 [I] | 0.357 (r1 0.353; the "7." card at 1525-1555 grew from 17 to 30 f) | OUT (hair) |
| 21 | caption dwell P90 s | 0.53-0.57 [I] | 0.567 | in |
| 22 | words/s | 3.37-3.85 [v1.3] | 3.373 (script_stats.py method: 212 / (62.50 + 0.35)) | in (edge) |
| 23 | cuts/sentence | 0.78-1.36 [v1.3] | 0.864 (19 / 22) | in |
| 24 | joins within 3 f of a phrase start | 0.22-0.47 [I] | 0.42 (8 of 19: 130, 193, 423, 477, 1158, 1404, 1588, 1676; 1158 sits at exactly -3.0 f). Unshifted: 17 of 19 = 0.89 [method differs: phrase start = after punctuation or a gap of 0.25 s or more] | in |
| 25 | end after last word starts s | 0.27-0.89 [v1.3] | 0.93 (unshifted 1.03) | OUT |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.0 (ffmpeg ebur128 on the mp4 and on mix.wav; numpy BS.1770 -14.01) | in |
| 27 | LRA LU | 2.2-2.9 [I] | 2.9 (mp4 and mix.wav) | in (top edge) |
| 28 | true peak dBTP | -1.9 to -2.2 [v1.3] | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -14.13 [method differs: vo_comp.wav at its fitted premix gain (0.0 dB) plus the master gain +9.19 dB; least-squares fit of premix = VO + bed + SFX gives -0.0 / -22.3 / -4.3 dB, residual 0.02 %] | OUT (hair, 0.07) |
| 30 | VO minus music, mean dB | 14.4-18.6 [v1.3] | 15.55 (3 s windows, 0.5 s hop, windows with VO). Integrated VO minus bed mean: 15.77 | in |
| 31 | closest approach dB | [uncertain] | 7.24 min / 11.21 p5 | not scored |
| 32 | bed level range dB | [uncertain] | 12.07 max-min / 8.10 p95-p5; std 2.56 (hop 3 s: 2.80); rule-grade band 2.3-4.0: inside | not scored |
| 33 | ducking depth dB | -0.3 to +1.3 [v1.3] | -0.1 (only 2 VO gaps of 400 ms or more, weak evidence) | in |
| 34 | key | [uncertain] | my chroma/Krumhansl tool reads C# minor (next E major); the build is E minor | not scored |
| 35 | tempo BPM | [uncertain] | 92.2 (onset autocorrelation); build 92 | not scored |
| 36 | energy < 250 Hz | 56-69 % [I] | 61.6 % (bed stem) | in |
| 37 | percussive : harmonic | 0.51-1.42 [I] | 0.21 [method differs: scipy median-filter HPSS] | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | captions.py: box 56 px at 1920, bottom 71.7 %, top 68.8 %, centre 49.9 %, on 97 % of sampled frames (191) | in |
| 39 | surface detail (Laplacian var) | 75-142 [I] | all tiles median 140.7, plain-surface quartile 19.5; 3 of 18 shots (S10, S12, S17) have plain tiles of 75 or more [method differs: 64 px tiles on the 1080x1920 mid-frame of each set, surf.py] | OUT (plain walls and floors) |
| 40 | set-edge line | [uncertain] | not measured | not scored |
| 41 | torso / legs H | 1.0 / 1.1-1.3 [v1.6] | 1.077-1.114 / 1.209 on 22 trousered instances (limbcheck_nb.py on nb2.blend, sheet texture; 26 instances). The 4 dress instances (S12_giver, S16_giver, S16_recip, S17_christkind) read 1.76-2.04 / 0.21-0.24: legs hidden by the dress [method differs: sheet, not on screen per 336b] | in (sheet) |

**Count: 24 in (1, 2, 3, 6, 7, 8, 9, 10, 11, 13, 18, 19, 21, 22, 23, 24, 26, 27, 28, 30, 33, 36, 38, 41), 8 OUT (4, 5, 12, 20, 25, 29, 37, 39), 9 not scored (14, 15, 16, 17, 31, 32, 34, 35, 40).** Misses by a hair: 20 (0.007 s), 29 (0.07 LU). Edge passes: 13, 22, 27.
Correction to round 1: row 29 read -14.16 and was called "in (edge)"; strictly that is 0.04 outside -14.2. Round 2's -14.13 is scored OUT.

## Task B: render-spec scorecard (v1.4 G + v1.5 G)

| item | target | measured | result |
|---|---|---|---|
| v1.4 camera-moving share | >= 85 % | 93.2 % (0.05 % W/f); 77.2 % at 0.10 | PASS |
| v1.4 no still run over 1 s | <= 30 f | longest 13 f (S18 from f1893), then 11 f (S16 from f1589), at 0.05 % W/f. At 0.10 % W/f: S16 54 f from 1589 and S04 B 53 f from 424 | PASS (threshold-dependent) |
| v1.4 dissolve median | 6-10 f | no dissolves (all 19 joins hard) | [uncertain] N/A |
| v1.4 shots under 2 s | 10-53 % | 15 % (3 of 20) | PASS (only through the two S04 in-shot cuts; 18-set view 5.6 %) |
| v1.4 shots over 4 s | 20-47 % | 25 % (5 of 20) | PASS |
| v1.4 torso/head on full-body frames | 0.9-1.2 | 1.077-1.114 on the sheet texture; not measured on screen | [uncertain] |
| v1.4 no fingers | none | limbcheck mitten L/R true on all 26 instances; mittens seen at f400, f450, f490, f780, f870, f1830 | PASS |
| v1.4 outline ink not black | not black | darkest 0.5 % of pixels (caption band excluded): f400 RGB (24,13,13), f450 (23,14,14), f490 (31,15,12), f760 (25,12,21), f1360 (25,12,22), f1878 (53,28,21); pixels with all channels < 20: 0.00-0.14 %. Red-dominant maroon/plum, very dark | PASS |
| v1.4 mix | -14 LUFS | -14.0 | PASS |
| v1.4 true peak | < -1.5 dBTP | -2.0 | PASS |
| v1.4 caption lag | <= +2 f | card start minus word start: median -0.4 f, max 0 f, 0 cards over +2 (post.json vs words +0.1 s) | PASS |
| v1.5 action travel in the table +-3 f | +-3 f | not measured | [uncertain] |
| v1.5 throw has anticipation | yes | no throw identified; not measured | [uncertain] |
| v1.5 no squash and stretch on walks | none | not measured | [uncertain] |
| v1.5 falls ease-in, no bounce | yes | S13 banner fall seen at f1374-1386 (frame diff bursts 1378-1389); ease and bounce not measured | [uncertain] |
| v1.5 bed louder at the payoff than at the start | yes | S18 windows mean -22.73 vs first 3 s -25.83 (+3.1 dB); last 3 s -22.75 (+3.1). Inside the [INFERRED] +3 to +10 (r1: +1.8) | PASS |
| v1.5 loop length | 6-11 s | 10.45 s (spectral autocorrelation of bed.wav, r 0.72; build 10.4) | PASS |
| v1.5 key minor | minor | tool reads C# minor, build E minor (tool family confuses relatives) | [uncertain] |

Scorecard: **11 PASS, 0 FAIL, 7 [uncertain]/N/A** (18 rows).

## Owner must-haves (my slice)
| must-have | numbers | result |
|---|---|---|
| 1 Scene time | under 2 s 15 % (10-53), over 4 s 25 % (20-47), median 3.02 s (1.93-3.97), moving 93.2 % (>= 85), longest still run 13 f at 0.05 % W/f | PASS (under-2 s passes only via the S04 in-shot cuts; still run threshold-dependent) |
| 2 Music bed | 15.55 dB under VO (14.4-18.6), ducking -0.1 dB, bed std 2.56 dB (2.3-4.0), payoff +3.1 dB over start, -14.0 LUFS | PASS |
| 3 Sets and bodies | mittens 26/26, ink maroon/plum (not black), sheet torso 1.08-1.11 H / legs 1.21 H. Arms by eye: near-straight sticks in S04 (f400, f450, f490), slight bends at f780, f870. 336b on-screen bands not measured. Outline thinning toward the light not measured | [uncertain]: arms left to the visual verifier |

## Round 1 FAILs in my slice: before / after

| R1 item | before (r1) | after (r2 evidence) | status |
|---|---|---|---|
| A3 shortest shot | 1.90 s | 0.93 s (S04 C, new in-shot cut 477) | FIXED |
| A4 longest shot (one-take 9.5-14.7) | 5.77 s | 5.43 s (S05); no packed one-take | NOT FIXED |
| A5 P10 | 2.22 s | 1.89 s (target 0.87-1.52) | NOT FIXED (closer) |
| A7 share < 2 s | 0.056 | 0.15 (3 of 20) | FIXED |
| A12 payoff cuts/min | 0 | 0 (S18 still runs 60.0 s to end) | NOT FIXED |
| A20 caption dwell mean | 0.353 s | 0.357 s | NOT FIXED (slightly worse: "7." card now 30 f) |
| A23 cuts/sentence | 0.773 | 0.864 | FIXED |
| A25 end after last word | 0.93 s | 0.93 s | NOT FIXED |
| A27 LRA | 4.0 LU | 2.9 LU (VO compressed 2.5:1) | FIXED (top edge) |
| A37 percussive : harmonic | 0.218 | 0.21 | NOT FIXED |
| A39 surface detail, plain tiles | 17.1 (1 of 18 shots >= 75) | 19.5 (3 of 18) | NOT FIXED |
| B v1.4 shots under 2 s [C] | 5.6 % FAIL [C] | 15 % | FIXED |

## Task C: the three core findings

1. **SCENE TIME: owner must-have now met; Rick's edges still open.** With the two new in-shot cuts in S04 there are 20 shots: 15 % under 2 s (Rick 10-53 %), 25 % over 4 s (20-47 %), median 3.02 s (1.93-3.97), shortest 0.93 s (0.07-1.20), 18.9 shots/min and 2.99 joins per 10 s. The camera moves on 93.2 % of frames (80-98 %), and the longest still run is 13 f at 0.05 % W/f (54 f in S16 at the stricter 0.10 reading). Still open: P10 is 1.89 s against 0.87-1.52; there is no packed one-take (longest 5.43 s against 9.5-14.7); the payoff has no cut (0/min against 9.9-39.6); the video ends 0.93 s after the last word starts (0.27-0.89); caption dwell 0.357 s is a hair over 0.35. The short-shot share depends entirely on S04; the other 17 joins are unchanged from round 1.
2. **MUSIC: closed on every level number.** The bed sits 15.55 dB under the VO (14.4-18.6), bed std 2.56 dB (2.3-4.0), ducking -0.1 dB (no ducking), mix -14.0 LUFS at -2.0 dBTP, and LRA is now 2.9 LU (2.2-2.9; it was 4.0). The bed is +3.1 dB louder in S18 than in the first 3 s, now inside the inferred +3 to +10 (r1 +1.8). Energy under 250 Hz is 61.6 % (56-69); loop 10.45 s and tempo 92 BPM sit inside the soft targets. Still open: the weak low pulse, percussive to harmonic 0.21 (0.51-1.42), and VO stem at -14.13 LUFS, 0.07 above the -14.2 to -14.4 band. Key [uncertain].
3. **SETS AND BODIES: bodies near target on the sheet; sets plain.** The 22 trousered instances read torso 1.08-1.11 H and legs 1.21 H (Rick 1.0 / 1.1-1.3), sheet texture only; the 4 dress instances hide the legs. Mittens on all 26 instances; ink is dark maroon/plum, not black. Still open: plain walls and floors read 19.5 Laplacian variance against 75-142 (all-tile median 140.7 is carried by props and the S17 market); only 3 of 18 sets have plain tiles of 75+. Arms in S04 still read as near-straight sticks by eye (f400, f450, f490). On-screen 336b body bands were not measured.

## Other defects seen (frame numbers)
- f400, f450, f490 (S04 A/B/C): arms are long, near-straight sticks; at f400 and f490 one arm crosses to the other character's hand. Owner must-have 3 asks for curved noodle arms. [by eye; visual verifier to judge]
- transitions.py misses cuts 423 and 668 (histogram gate). A cut scan using that tool alone would report 17 joins, not 19.
- My diff scan flags f1379/f1383 (S13 banner fall); this is action, not a join. Worth knowing for anyone re-running a 4x-median rule.
- limbcheck_nb.py still fails the 4 dress instances on "two legs"; the probe's test does not fit robes (same as r1). I did not inspect them on frames.
- Payoff f1830 (f6 sample): the poster stands whole with its border on an easel at the prints stall. Not my slice; seen only in passing.

## Result table

| ID | result | evidence |
|---|---|---|
| A (41 rows) | 24 in / 8 OUT / 9 not scored | OUT: 4 (5.43 s), 5 (1.89 s), 12 (0/min), 20 (0.357 s), 25 (0.93 s), 29 (-14.13), 37 (0.21), 39 (19.5) |
| B scorecard (18 rows) | 11 PASS / 0 FAIL / 7 uncertain | see Task B |
| Owner must-have 1 | PASS | 15 % < 2 s, 25 % > 4 s, median 3.02, moving 93.2 % |
| Owner must-have 2 | PASS | 15.55 dB, std 2.56, -0.1 dB ducking, +3.1 dB payoff |
| Owner must-have 3 | [uncertain] | mittens, ink PASS; arms straight by eye in S04 |
| R1 FAILs re-checked (12) | 6 FIXED / 6 NOT FIXED | see before/after table |

FAIL count: 8 (the 8 Task A OUT rows; 0 scorecard FAILs). Critical [C]: 0 (no render-level critical; the round 1 [C], shots under 2 s, is FIXED).
