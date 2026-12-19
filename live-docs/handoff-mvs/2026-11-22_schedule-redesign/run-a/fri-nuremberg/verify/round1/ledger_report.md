# Ledger report: Nuremberg r1 (nb_r1_2k.mp4) against the Rick 41 measures and the render-spec scorecard

Measurer: independent ledger measurer, 2026-11-24. Inputs were opened read-only. Scratch scripts and outputs are in /tmp/claude-0/-home-user/27168bf8-edc0-5d23-8665-44231bbdbbcf/scratchpad/ledger/ (pace.py, audio_m.py, cam.py, surf.py, limb/).
Video: 1440x2560, 30 fps, 1906 f, 63.53 s (ffprobe). Guide rick-master-guide.md sha256 a399538a155c... (v1.34, matches COMMON).
Range sources: [I] = gap report section I; [v1.3]/[v1.4]/[v1.6] = the guide version, as collected in gap report entry R (the newest 41-row table). Later entries S to Z.2 add no new Rick range for these 41 rows. Narration is timed on word times +0.1 s, the mix VO delay.

## Automatic cut scan
- **transitions.py** (rick-spec tool) finds 16 joins: 130, 193, 331, 501, 725, 815, 935, 1061, 1158, 1246, 1334, 1403, 1520, 1586, 1676, 1800. Each is a 2 to 6 f "blend" window sitting on one of the listed hard cuts, within 4 f (camera motion widens the window). It misses **668** (S05 to S06, macro to macro), because the colour-histogram change there is 0.23, under the tool's 0.37 gate. It finds no dissolve.
- **Frame-difference scan** (metrics.py diff column, my threshold: diff > 8 and > 4x the local median): this finds all 17 listed cuts. The lowest diff at a cut is 30.3 (f935). The highest diff not at a cut is 27.4 (f1189, S11). Nothing else counts as a join. Every join is a hard cut, as COMMON says.

## Task A: the 41 measures

| # | measure | Rick range (latest; source) | Nuremberg r1 | in / OUT / not scored |
|---|---|---|---|---|
| 1 | average shot s | 2.65-4.54 [I] | 3.53 (18 shots, cuts list) | in |
| 2 | median shot s | 1.93-3.97 [v1.3] | 3.37 | in |
| 3 | shortest shot s | 0.07-1.20 [I] | 1.90 (S06) | OUT |
| 4 | longest shot s | one-takes 9.5-14.7 [v1.3] | 5.77 (S04) | OUT |
| 5 | P10 s | 0.87-1.52 [I] | 2.22 | OUT |
| 6 | shots/min | 13.2-22.6 [I] | 17.0 | in |
| 7 | share < 2 s | 0.10-0.53 [v1.3] | 0.056 (1 of 18) | OUT |
| 8 | share > 4 s | 0.20-0.47 [v1.3] | 0.333 (6 of 18) | in |
| 9 | joins / 10 s | 2.03-3.60 [I] | 2.68 | in |
| 10 | first join inside 3 s | none (6 of 7) [v1.3] | no (4.33 s) | in |
| 11 | payoff visible / starting s | 0.93-2.98 / 1.57-5.37 [I] | 2.07 visible (last sentence 61.46 s to the end, all S18). No shot starts in the payoff | in (visible); starting n/a |
| 12 | payoff cuts/min | 9.9-39.6 [I] | 0 (no cut in the 2.07 s payoff; S18 starts at 60.0 s) | OUT |
| 13 | hard/fast joins | 0-19 [I] | 17 | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | no dissolves (0 of 17 joins) | not scored |
| 15 | events/s | 1.49-1.78 [I] | not measured: no tool, needs hand labels | not scored |
| 16 | camera events/min | 64-87 [I] | 21.7 camera move starts/min [method differs: my LK+RANSAC tracker]. Inside the v1.4 tracker band 18.6-28.3, but not comparable to the [I] event count | not scored |
| 17 | visual changes/min | 169-213 [I] | not measured: no tool | not scored |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.915 at 0.05 % W/f (0.779 at 0.10) [method differs: own tracker, 540x960] | in |
| 19 | caption cards/word | 0.77-0.85 [I] | 0.797 (169 cards / 212 words; post.json) | in |
| 20 | caption dwell mean s | 0.32-0.35 [I] | 0.353 | OUT (hair) |
| 21 | caption dwell P90 s | 0.53-0.57 [I] | 0.567 | in |
| 22 | words/s | 3.37-3.85 [v1.3] | 3.373 (script_stats.py method: 212 / (62.50-0.00+0.35)) | in (edge) |
| 23 | cuts/sentence | 0.78-1.36 [v1.3] | 0.773 (17 / 22) | OUT (hair) |
| 24 | joins within 3 f of a phrase start | 0.22-0.47 [I] | 0.35 (6 of 17: 130, 193, 1158, 1404, 1588, 1676; 1158 and 1404 sit at exactly -3.0 f). Unshifted: 15 of 17 = 0.88 [method differs: phrase start = after punctuation or a gap of 0.25 s or more] | in |
| 25 | end after last word starts s | 0.27-0.89 [v1.3] | 0.93 (unshifted 1.03) | OUT |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.1 (ffmpeg ebur128 on the mp4; numpy BS.1770 on mix.wav -14.05) | in |
| 27 | LRA LU | 2.2-2.9 [I] | 4.0 | OUT |
| 28 | true peak dBTP | -1.9 to -2.2 [v1.3] | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -14.16 [method differs: vo_trim rebuilt at mix gain +2.15 dB, not separated from the mix] | in (edge) |
| 30 | VO minus music, mean dB | 14.4-18.6 [v1.3] | 15.36 (3 s windows, 0.5 s hop, windows with VO). Integrated VO minus bed mean: 15.85 | in |
| 31 | closest approach dB | [uncertain] | 6.88 min / 10.99 p5 | not scored |
| 32 | bed level range dB | [uncertain] | 11.64 max-min / 8.10 p95-p5; std 2.50 (rule-grade band 2.3-4.0: inside) | not scored |
| 33 | ducking depth dB | -0.3 to +1.3 [v1.3] | -0.1 (only 2 VO gaps of 400 ms or more) | in |
| 34 | key | [uncertain] | my chroma/Krumhansl tool reads C# minor (next: E major); the build is E minor | not scored |
| 35 | tempo BPM | [uncertain] | 92.2 (onset autocorrelation); build 92 | not scored |
| 36 | energy < 250 Hz | 56-69 % [I] | 61.1 % (bed stem) | in |
| 37 | percussive : harmonic | 0.51-1.42 [I] | 0.218 [method differs: scipy median-filter HPSS] | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | captions.py: box 56 px at 1920, bottom 71.7 %, centre 49.9 %, on 96 % of sampled frames | in |
| 39 | surface detail (Laplacian var) | 75-142 [I] | all tiles median 127.6, plain-surface quartile 17.1. Only 1 of 18 shots has plain tiles of 75 or more [method differs: 64 px tiles on the 1080x1920 mid-frame of each shot] | OUT (plain walls and floors) |
| 40 | set-edge line | [uncertain] | not measured | not scored |
| 41 | torso / legs H | 1.0 / 1.1-1.3 [v1.6] | 1.077-1.114 / 1.209 on 23 trousered characters (limbcheck_nb.py on nb.blend, sheet texture). The 4 dress characters read 2.04 / 0.24, i.e. legs hidden by the dress [method differs: sheet, not on screen per 336b] | in (sheet) |

**Count: 21 in (1, 2, 6, 8, 9, 10, 11, 13, 18, 19, 21, 22, 24, 26, 28, 29, 30, 33, 36, 38, 41), 11 OUT (3, 4, 5, 7, 12, 20, 23, 25, 27, 37, 39), 9 not scored (14, 15, 16, 17, 31, 32, 34, 35, 40).** Misses by a hair: 20 (0.003 s) and 23 (0.007). Edge passes: 22 and 29.

## Task B: render-spec scorecard (v1.4 G + v1.5 G)

| item | target | measured | result |
|---|---|---|---|
| v1.4 camera-moving share | >= 85 % | 91.5 % (0.05 % W/f); 77.9 % at 0.10 | PASS |
| v1.4 no still run over 1 s | <= 30 f | longest 22 f (S04), then 14 f (S18), at 0.05 % W/f. At 0.10 % W/f, S04 holds 59 f | PASS (threshold-dependent) |
| v1.4 dissolve median | 6-10 f | no dissolves | [uncertain] N/A |
| v1.4 shots under 2 s | 10-53 % | 5.6 % (1 of 18) | **FAIL [C]** (owner must-have 1) |
| v1.4 shots over 4 s | 20-47 % | 33 % (6 of 18) | PASS |
| v1.4 torso/head on full-body frames | 0.9-1.2 | 1.077-1.114 on the sheet texture; not measured on screen | [uncertain] |
| v1.4 no fingers | none | limbcheck mitten L/R true on all 27 instances; f400 shows mittens | PASS |
| v1.4 outline ink not black | not black | darkest ink RGB about (35-60, 16-28, 25-43), plum/maroon, at f400 (5 regions), f760 and f1360; 0 % of pixels with all channels < 20 | PASS |
| v1.4 mix | -14 LUFS | -14.1 | PASS |
| v1.4 true peak | < -1.5 dBTP | -2.0 | PASS |
| v1.4 caption lag | <= +2 f | card start minus word start: median -0.4 f, max 0 f, 0 cards over +2 (post.json vs words +0.1 s) | PASS |
| v1.5 action travel in the table +-3 f | +-3 f | not measured | [uncertain] |
| v1.5 throw has anticipation | yes | no throw identified; not measured | [uncertain] |
| v1.5 no squash and stretch on walks | none | not measured | [uncertain] |
| v1.5 falls ease-in, no bounce | yes | not measured (S13 banner string) | [uncertain] |
| v1.5 bed louder at the payoff than at the start | yes | payoff mean -24.1 vs first 3 s -25.9 (+1.8 dB); last 3 s +2.1 dB. Under the [INFERRED] +3 to +10 | PASS (small) |
| v1.5 loop length | 6-11 s | 10.5 s (spectral autocorrelation peak; build 10.4) | PASS |
| v1.5 key minor | minor | tool reads C# minor, build E minor: the tool family confuses relatives | [uncertain] |

Scorecard: **10 PASS, 1 FAIL [C], 7 [uncertain]/N/A** (18 rows).

T1 exception for S17 f1746-1762: the caption bottom sits at 89.9 % H at f1752, against 71.7 % elsewhere (f1740 at 72.4, f1766 at 71.6). This is a T1 miss on 17 f (0.9 % of the runtime). **I agree with the exception:** at the normal line the card would cover the "350 JAHRE" banner during the crane, and that banner is the story's reveal.

## Task C: the three core findings

1. **SCENE TIME: partly open.** Median shot 3.37 s (Rick 1.93-3.97) and 33 % over 4 s (20-47 %) are inside. The camera moves on 91.5 % of frames (80-98 %), with no still run over 22 f. The owner must-have fails on short shots: only 1 of 18 shots (5.6 %) is under 2 s (Rick 10-53 %). The shortest shot is 1.90 s against 0.07-1.20, and P10 is 2.22 against 0.87-1.52. There is no packed one-take (longest 5.77 s; Rick 9.5-14.7). The payoff has no cut (0/min; Rick 9.9-39.6), and the video ends 0.93 s after the last word starts (0.27-0.89). Captions are on the word: 0.797 cards per word, dwell 0.353 s, a hair over 0.35.
2. **MUSIC: level findings closed.** The bed sits 15.36 dB under the VO (14.4-18.6), bed std is 2.50 dB (2.3-4.0), there is no ducking (-0.1 dB), the mix is -14.1 LUFS at -2.0 dBTP, and the bed is louder into the payoff by +1.8 to +2.1 dB, under the inferred +3 to +10. Energy under 250 Hz is 61.1 % (56-69). Still open: LRA 4.0 LU (Rick 2.2-2.9) and the weak low pulse, percussive to harmonic 0.22 (0.51-1.42). Tempo 92 BPM and the 10.5 s loop sit inside the soft targets. Key [uncertain].
3. **SETS AND BODIES: bodies near target on the sheet; sets plain.** Trousered cast: torso 1.08-1.11 H, legs 1.21 H, total 3.29-3.32 (Rick 1.0 / 1.1-1.3 / 2.9-3.35), sheet texture only. Mittens and no fingers on all 27, and the ink is plum/maroon, not black. Still open: plain walls and floors read 17.1 Laplacian variance against 75+ (all-tile median 127.6 is carried by props and texture-heavy shots). At f400 the arms read as long, near-straight sticks rather than curved noodles (by eye, not measured). On-screen body lengths under 336b were not measured.

## Other defects seen (frame numbers)
- f400 (S04): arms are near-straight sticks, and the yellow-coat man's arm stretches across to the next character. Owner must-have 3 asks for curved noodle arms. [by eye]
- f1878-1905 (S18 end): the lower half of the frame is a dark plum stall front under the poster. I did not check rule 317 (no flat near-black band); it needs the visual verifier.
- limbcheck_nb.py fails 4 instances (S12_giver, S16_giver, S16_recip, S17_christkind) on "two legs". These are dress characters with legs hidden (0.24 H visible). The probe's test does not fit robes; I did not inspect them on frames.
- Cut 668 is invisible to transitions.py (histogram gate). A cut scan relying on that tool alone would miss it.
