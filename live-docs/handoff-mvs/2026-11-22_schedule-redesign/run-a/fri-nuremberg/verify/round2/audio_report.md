# Audio and VO verifier report, Nuremberg nb2 round 2 (slice 4 of 5)

Video: /root/nb/out/nb_r2_2k.mp4 (1906 f, 63.533 s). Mix /root/nb/audio/mix.wav (13:32 Nov 24). VO in mix: /root/nb/vo/vo_comp.wav (from vo_trim.wav). Spec: SCORECARD_ITEMS A1-A7, V1-V6, R01-R03; rules 188, 192, 319 [G], 338, 339, 342, 365; owner brief.
Every number below comes from my own tool runs on 2026-11-24. My probe scripts are in /tmp/claude-verify-audio2/p/ (m.py, s.py, fd2.py). I edited nothing in /root/nb/src.

## Gain arguments: the prompt's arguments are the round 1 gains
The prompt asks for bedcheck -15.3, sfxcheck 2.7 and audiometrics -15.3 2.7. Those are the round 1 mix gains. COMMON says round 2 uses bed -22.3 dB and SFX -4.3 dB, because the VO was compressed and is now quieter. I checked which is right with a least-squares fit of premix.wav = a*VO(+0.1 s) + b*bed + c*sfx_lev. Result: VO 0.00 dB, **bed -22.30 dB, SFX -4.30 dB**, residual -74.5 dB. So I ran the probes both ways and scored on the real gains.

```
# as the prompt says (round 1 gains, NOT the mix)
bedcheck_nb.py -15.3   -> VO -25.5 | bed 3s mean -35.1 gap 9.7 | range 12.1 | open +4.5 end +7.6 | gaps-vs-under 0.1 mean, max 1.1
sfxcheck_nb.py 2.7     -> LU vs VO -1.3 -6.2 -3.2 -12.3 -3.1 -13.1 -9.5 -3.8 -1.3 -5.8 -1.3 | SFX_WORST -1.3 FAIL
audiometrics_nb.py -15.3 2.7 sfx_lev.wav -> BED_STD 2.56 / 2.8 | GAP mean 8.55 | R 0.029 / 0.092 | OPEN 4.42 PAYOFF-START 1.77
   SFX over bed: 100 8.3, 140 9.0, 684 9.0, 712 9.0, 862 9.0, 871 9.1, 1376 9.0, 1491 9.0, 1580 5.3, 1730 9.0, 1889 1.9 (9/11 in 8-12)
# with the gains the mix really uses (fit above)
bedcheck_nb.py -22.3   -> VO speech -25.5 | bed 3s mean -42.1 gap 16.7 | range 12.1 | open +4.5 end +7.6 | gaps-vs-under 0.1 mean, max 1.1
sfxcheck_nb.py -4.3    -> LU vs VO: 100 -8.3, 140 -13.2, 684 -10.2, 712 -19.3, 862 -10.1, 871 -20.1, 1376 -16.5, 1491 -10.8, 1580 -8.3, 1730 -12.8, 1889 -8.3 | SFX_WORST -8.3 PASS
audiometrics_nb.py -22.3 -4.3 sfx_lev.wav -> BED_STD 2.56 / 2.8 | GAP mean 15.55 | R 0.029 / 0.092 | OPEN 4.42 PAYOFF-START 1.77 | SFX over bed: same as above (gain-independent)
```
The real-gain runs match the builder's round 2 numbers: gap 16.7, std 2.56/2.8, |r| 0.03/0.09, 9/11, f1580 +5.3, f1889 +1.9. Read with the prompt's arguments, sfxcheck prints FAIL (-1.3 LU). That reading is wrong, because those gains are not in the mix.

## Scored items
| ID | Result | Evidence |
|---|---|---|
| A1 loudness | PASS | ebur128: mix.wav I -14.0 LUFS; mp4 track -14.0 LUFS. |
| A2 true peak | PASS | ebur128 true peak: mix.wav -2.0 dBTP; mp4 -2.0 dBTP (limit -2 +0.1; Rick -1.7 to -2.2). Sample peak: mix -2.16 dBFS, mp4 -2.11 dBFS. (nb_r2_small.mp4 is -1.6 dBTP. It is not under audit.) |
| A3 LRA | PASS | ebur128 LRA 2.9 LU on mix.wav and on the mp4 (limit 3.2; Rick 2.1-2.9). |
| A4 bed | PASS | Gap 16.7 dB (bedcheck, speech-gated) and 15.55 dB (audiometrics), band 14.4-18.6. (The scorecard's older 17-23 band is superseded by revised rule 188 and the owner band.) Std 2.56 dB (0.5 s hop) and 2.80 dB (3 s hop), band 2.3-4.0. VO vs bed envelope r = 0.029 at 200 ms and 0.092 at 400 ms (<= 0.15). Gaps vs under VO: +0.1 dB mean. Payoff (from 57 s) +1.77 dB over the opening 3 s. No dips (see R342). |
| A5 music (inferred, report) | PASS (report) | music_nb.py: E minor i-VI-III-VII, BPM=92, 4-bar loop 10.4 s. Measured onset autocorrelation on bed.wav: beat lag 0.65 s = 92.3 BPM. Loop-range peak 9.13 s (melody varies per loop, so inconclusive). The bed runs frame 0 to the end with no fade. Owner brief: garage hats, sub bass, soft kick, mallet/pluck melody in source. |
| A6 SFX | **FAIL** (not [C]) | 9/11 events at 8.3-9.1 dB over the bed. f1580 (1678 ding) is +5.3 dB and **f1889 payoff ding +1.9 dB**, outside 8-12. Rule 319 [G]: f1580 meets the +4 floor; payoff +1.9 < +6 FAIL. Rule 192 [C]: worst 8.3 LU under the VO, PASS (1580 and 1889 are capped there). By rule 342 the 192 side wins and the shortfall is reported. But 342 also says to prefer "a ding an octave down", and that was not tried: the dings are still MIDI 83/88 (about 988/1319 Hz) in music_nb.py line 116/118. So the shortfall is not yet shown to be unavoidable. |
| A7 original music | PASS | music_nb.py header: "all synthesized here, nothing licensed". Sines, plucks, noise and triangle pad are generated in code, and no audio file is loaded (the only .wav references are the writes at line 153). |
| V1 voice | PASS (record) | VO_PACE.txt: "Take A: ElevenLabs flow zuwpqKr9H47D9ow8BNL9, generation MkXYDPaL2EE9tTjyAzqb (Drew q0IMILNRPxOgtBTS4taI, eleven_v4)". FINDINGS F1 gives the same. vo_trim.wav is sample-identical to run-a/fri-nuremberg/audio/vo_trim.wav (PCM md5 afd79d79...). I did not open the generation in ElevenLabs. |
| V2 open tag | PASS (record) | VO_PACE.txt: "Tags: [energetic, playful storytelling] [talking fast]; [amused] ...; [brisk] ...; [curious, building excitement] ...; [impressed]". No warm/cozy/soft. |
| V3 pace (trimmed) | PASS | words.json: 216 script words over a 0.00-62.88 s span = 3.435 w/s (212 tokens = 3.372). Band 3.4-4.1. The 3.449 / 62.62 s figure in FINDINGS F1 and COMMON still does not match the word file. |
| V3b rule 338 raw floor | **FAIL [C]** (known F1, accepted by run lead) | vo_A_raw.words.json: 216 / 67.96 s = 3.178 w/s < 3.25. Trim gain is +0.257 w/s (cap "about 0.25"). Not render-level: the VO is not rendered, so it does not force a re-render under rule 365. |
| V4 gaps | PASS | ASR gaps > 0.8 s: 1 (1.06 s "seven." -> "1678!"); > 1.2 s: 0. Real silent runs in vo_comp (mix time): longest 0.58 s < -35 dBFS, 0.43 s < -45 dBFS; none > 0.8 s. |
| V5 first word | PASS | Word 1 "A" at 0.00 s + 0.10 s delay = 0.10 s. First VO 10 ms frame over -40 dBFS at 0.13 s in mix time. |
| V6 only silence trimmed | PASS | vo_trim.wav is unchanged since round 1 (04:50, same PCM md5 as the run-a copy), so the round 1 check still holds: seconds above -40 dBFS go 52.06 -> 51.88 (breath only) and chunk xcorr is 1.000. New in round 2, vo_comp.wav: same length as vo_trim (3,032,171 samples at 48 k), corr 0.970 with vo_trim, no new silent runs. It is compression only, with no edit or stretch. Note: no script in /root/nb/src writes vo_comp.wav (provenance gap; see other defects). |
| R01 not repeated: slow VO | PASS | 3.435 w/s trimmed against Dresden/Salzburg 2.54-2.66. |
| R02 not repeated: many gaps | PASS | 1 gap > 0.8 s (1.06 s), 0 > 1.2 s. |
| R03 not repeated: soft tags / LRA | PASS | Tags are not soft (V2). LRA 2.9 <= 3.2 (Salzburg 4.7). |
| R342 never dip the bed for an SFX | PASS | music_nb.py line 67: the stop-time envelope `_st` is still computed, but it is never applied (the bed formula on line 70 has no `_st`; `pass`). Measured on bed.wav x -22.3 dB, before / inside / after: round 1 payoff window 62.57-63.25 s: -33.4 / -33.7 / -33.0 dB (round 1: -26.1 / -43.8 / -27.1). Round 1 reveal window 52.13-52.55 s: -40.1 / -36.1 / -39.2 (a lift from the map, not a dip). New ding windows: f1889 62.97-63.40 s: -32.6 / -34.8 / -36.8; f1580 52.67-53.10 s: -37.3 / -38.1 / -35.7. These are 1-2 dB beat-level movement, not a dip. |
| Owner must-have 2 (bed and brief) | PASS | Gap 15.6-16.7 dB, std 2.56/2.80 dB, |r| <= 0.092, gaps-vs-under +0.1 dB (no ducking/pumping), payoff +1.77 dB over the start, no stop-time dips. Garage/house elements in source (92 BPM, sub bass, shuffled hats, soft kick, mallet). VO is clean: compressed 2.5:1, no effects found. |
| L1 clipping | PASS | mix.wav and mp4: 0 samples >= 0.98 FS. Peaks -2.16 / -2.11 dBFS. |
| L2 VO-absent stretch > 1.5 s | PASS | Longest silent run inside the VO (0.13-63.09 s) is 0.58 s. After the last VO frame there are 0.44 s to the end. |
| L3 clicks in first/last 20 ms | PASS | Mix first sample 0.0000. Max step in the first 20 ms is 0.060, a musical bar-1 onset (the median of the per-second max steps is 0.436). Last 20 ms max step 0.0072; it ends at -0.029 FS (about -31 dBFS) with no fade (S5 by design). mp4: AAC padding takes the last sample to 0, a step of 0.029, inaudible at that level. |
| L4 audio vs video duration | PASS | mix.wav 63.5333 s = 1906/30. mp4 video 63.5333 s, AAC 63.533-63.552 s. mp4 audio vs mix.wav cross-correlation lag 0 samples. |
| L5 SFX sync to picture | **FAIL** (not [C]; post-fixable) | sfx_lev onsets against the 2K frame differences (fd2.py, mean abs diff; the cut at f1588 = 75.5 confirms the frame index). Flashes: clicks f862.0/871.0, picture bumps at f861 (5.5) and f871 (5.6): OK. Snap: thump f1376.0 (peak -33.4 dBFS vs bed -44.7, now audible); the banner breaks at f1378-1379 (10.6, 23.0); whoosh f1380: OK within 2-3 f. Ding f1491.0 on "blob" (word f1491.0), picture change f1491 (8.1): OK. **Ding f1580** vs the 7 showing at f1564 (15.8 spike; word "1678!" f1565.4): **+15-16 f late**, landing on a settling hold 8 f before the cut at f1588. **Payoff ding f1889** vs "short" at f1878.0 and the push landing at f1878-1879 (diff falls 9.4 -> 5.1): **+10-11 f late**. The prompt's sync points f1565 / f1878 are missed. Both dings were moved after their words by design (music_nb.py line 67, "the dings land just after their words"). |

## Round 1 FAILs: before and after
| R1 item | before (round 1) | after (round 2 evidence) | status |
|---|---|---|---|
| A3 LRA [C] | 4.0 LU mix and mp4 | 2.9 LU mix and mp4 (ebur128) | FIXED |
| V3b rule 338 raw floor [C] | raw 3.178 w/s (known F1) | same take, raw 3.178 w/s (vo_trim PCM identical) | NOT FIXED (accepted exception F1; not render-level) |
| R03 (LRA part) | LRA 4.0 | LRA 2.9, tags not soft | FIXED |
| R342 bed stop-time dips [C] | -17.7 dB dip at payoff, -3.7 dB at f1565 | no dips: -33.4/-33.7/-33.0 dB and -40.1/-36.1/-39.2 dB in the same windows; `_st` not applied in source | FIXED |
| Owner must-have 2 [C] | numbers pass, "smooth constant bed" broken by dips | numbers pass, no dips, no ducking | FIXED |
| (R1 other defect) f1376 snap silent | -60 dBFS, about 20 dB under the bed | thump peak -33.4 dBFS vs bed -44.7 dBFS (+9.0 dB group) | FIXED |
| (R1 note) payoff headroom depended on the dip | +8.5 dB only via the dip | +1.9 dB without the dip (A6 FAIL above); dings 10-16 f late (L5 FAIL) | trade-off moved, see A6/L5 |

## Other defects (not scored separately)
- **Probe arguments.** The verify prompt's gains (-15.3 / 2.7) are the round 1 gains. With them, bedcheck reports gap 9.7 and sfxcheck prints SFX_WORST FAIL. Future prompts should carry -22.3 / -4.3, or the probes should read the gains from a mix log.
- **vo_comp.wav provenance.** No script in /root/nb/src creates it (the comment in mix_nb.py says "made once from vo_trim.wav"). The compressor settings cannot be reproduced from source.
- **Octave-down ding not tried (rule 342).** The payoff ding is B5+E6 sines LP 3 kHz. A lower ding (octave down) would read more over the bed per LU of K-weighted loudness, and could also fix the late placement. The ding LP is 3.0 kHz, slightly above rule 192's "about 2.6 kHz"; the HF 2-5 kHz share is -24 dB, so it is not shrill.
- **Pace figure mismatch.** COMMON/F1 say 3.449 w/s over 62.62 s; the word file gives 3.435 over 62.88 s. It passes either way.
- **Dead code.** music_nb.py line 67 still computes the unused stop-time `_st` after a `; pass` on a commented line. This is the same hazard as the F7 bug note. It is harmless now.

## Summary table
| ID | Result |
|---|---|
| A1 | PASS (-14.0 LUFS mix and mp4) |
| A2 | PASS (-2.0 dBTP) |
| A3 | PASS (LRA 2.9) |
| A4 | PASS (gap 16.7/15.55, std 2.56/2.80, r 0.03/0.09, payoff +1.77) |
| A5 | PASS (report; 92 BPM, 10.4 s loop) |
| A6 | FAIL (f1580 +5.3, payoff f1889 +1.9 over bed; 192 holds at -8.3 LU) |
| A7 | PASS |
| V1 | PASS (record) |
| V2 | PASS (record) |
| V3 | PASS (3.435 w/s) |
| V3b rule 338 | FAIL [C] (raw 3.178, known F1, accepted; not render-level) |
| V4 | PASS |
| V5 | PASS (0.10 s) |
| V6 | PASS |
| R01 | PASS |
| R02 | PASS |
| R03 | PASS |
| R342 | PASS (no dips) |
| Owner must-have 2 | PASS |
| L1 clipping | PASS |
| L2 VO-absent > 1.5 s | PASS |
| L3 edge clicks | PASS |
| L4 duration | PASS |
| L5 SFX sync | FAIL (ding f1580 +15 f after the 7; payoff ding f1889 +11 f after "short") |

**Count: 21 PASS, 3 FAIL, 1 critical (V3b, known accepted exception F1). Render-level criticals (rule 365): 0. All audio findings can be fixed in the mix or post without a re-render.**
