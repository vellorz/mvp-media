# Audio and VO verifier report, Nuremberg nb1 round 1 (slice 4 of 5)

Video: /root/nb/out/nb_r1_2k.mp4 (1906 f, 63.533 s). Mix /root/nb/audio/mix.wav. VO /root/nb/vo/vo_trim.wav (sample-identical to the run-a copy; the headers differ, so the md5s differ). Spec: SCORECARD_ITEMS A1-A7, V1-V6, R01-R03; rules 188 (rev.), 192, 319, 338, 339, 342; master guide v1.34 (sha256 a399538a155c..., checked).
All numbers below come from my own tool runs on 2026-11-24. My probe scripts are in /tmp/claude-verify-audio/. I did not edit anything in /root/nb/src.

## Builder probes, re-run as briefed
```
bedcheck_nb.py -15.3
VO speech loudness -18.7 | bed 3s mean -35.2 gap 16.5 (rule 243: 14.5-17)
bed 3s range 11.6 dB | open first 3s vs median 4.6 | end last 3s vs median 6.7
bed in VO gaps minus under VO (local): 0.1 dB mean, max 1.1
sfxcheck_nb.py 2.7
SFX f 100/140/684/712/862/871/1376/1491/1565/1730/1878 LU vs VO: -8.6 -13.5 -8.5 -18.7 -9.2 -18.8 -13.0 -10.7 -9.5 -13.3 -8.5
SFX_WORST -8.5 PASS
audiometrics_nb.py -15.3 2.7 /root/nb/audio/sfx_lev.wav
BED_STD 3s hop 0.5 2.5 | hop 3.0 2.67 | GAP mean 15.36 | R 0.2 0.074 | R 0.4 0.119 | OPEN 4.42 PAYOFF-START 1.56
SFX over bed (dB): 100 9.0, 140 9.0, 684 8.8, 712 9.0, 862 9.0, 871 9.1, 1376 9.0, 1491 9.0, 1565 9.0, 1730 9.0, 1878 8.5 (median 9.0, 11/11 in 8-12)
```
These match the builder's AUDIO_nb1.txt line for line.

## Scored items
| ID | Result | Evidence |
|---|---|---|
| A1 loudness | PASS | ffmpeg ebur128: mix.wav I = -14.1 LUFS; mp4 track I = -14.1 LUFS. Both within -14 +-0.5 and within Rick's -14.0 to -14.1. |
| A2 true peak | PASS | ebur128 peak=true: mix.wav -2.1 dBTP; mp4 -2.0 dBTP. Both <= -1.9 and inside Rick's -1.7 to -2.2. Sample peak -2.16 dBFS. (nb_r1_small.mp4 reads -1.6 dBTP. It is not under audit.) |
| A3 LRA | **FAIL [C]** | ebur128 LRA: mix.wav 4.0 LU, mp4 4.0 LU. Limit 3.2 (scorecard A3 [C], rule 188, guide line 60); Rick 2.1-2.9. The revised 8/188 text drops LRA but does not raise it, so the scorecard limit stands. |
| A4 bed | PASS (numbers) | Bed is 16.5 dB under the VO (bedcheck) or 15.36 dB (audiometrics), band 14.4-18.6. Bed std 2.50 dB (0.5 s hop) and 2.67 dB (3 s hop), band 2.3-4.0. VO vs bed envelope r = 0.074 at 200 ms and 0.119 at 400 ms (<= 0.15). Bed in VO gaps minus under VO is +0.1 dB mean (max 1.1). The payoff (from 57 s) is +1.56 dB over the opening 3 s, so it is louder into the payoff. The stop-time dips are scored separately under R342. |
| A5 music (inferred guidance) | PASS (report) | Source music_nb.py: E minor i-VI-III-VII, 92 BPM, 4-bar loop = 10.43 s. Measured beat lag on bed.wav is 0.65 s = 92.3 BPM. A loop autocorrelation peak at 9.13 s is inconclusive, because the melody varies every 4 bars and the level map rides. The bed runs from frame 0 to the end. Owner brief: shuffled garage hats, sub-bass octave bounce, soft four-on-the-floor kick, mallet/pluck melody. Rule 188 says to honour that inside the spec, and it is. |
| A6 SFX | PASS | All 11 events are 8.5-9.1 dB over the bed (8-12). Rule 319 floor (+4; payoff +6): the payoff f1878 is +8.5. Rule 192: the worst event is 8.5 LU under the VO, and every event is low-passed at 1.1-3 kHz in source. Caveat: f1878 (and f1565) reach their offset only because the bed is dipped under them (see R342). Against the undipped bed, the payoff ding would sit about 9 dB under it. |
| A7 original music | PASS | music_nb.py synthesizes every sound (mallet sines, Karplus-Strong plucks, sine kick and bass, noise hats, triangle pad). The header says "nothing licensed". No sample or song is loaded anywhere in the file. |
| V1 voice | PASS (record) | VO_PACE.txt: "Take A: ElevenLabs flow zuwpqKr9H47D9ow8BNL9, generation MkXYDPaL2EE9tTjyAzqb (Drew q0IMILNRPxOgtBTS4taI, eleven_v4)". FINDINGS F1 gives the same. I did not open the generation in ElevenLabs. |
| V2 open tag | PASS (record) | VO_PACE.txt tags: "[energetic, playful storytelling] [talking fast]; [amused] ...; [brisk] ...; [curious, building excitement] ...; [impressed] ...". None is [warm], [cozy] or [soft]. |
| V3 pace (trimmed) | PASS | words.json: 216 script words over a speech span of 0.00-62.88 s = 3.435 w/s (212 ASR tokens = 3.372 tok/s). Band 3.4-4.1, margin 0.035. COMMON, FINDINGS and script.md say 3.449 (span 62.62 s). That figure does not match the word file; VO_PACE's 3.435 does. |
| V3b rule 338 raw floor | **FAIL [C]** (known, F1, accepted by run lead) | vo_A_raw.words.json: 216 words over 67.96 s = 3.178 w/s, under the 3.25 floor by 0.07. The trim adds 0.257 w/s; rule 338 allows "at most about 0.25". |
| V4 gaps | PASS | ASR word gaps over 0.8 s: 1 (1.06 s, "seven." to "1678!"; limit 3). Over 1.2 s: 0. Real silent runs in the VO: longest 0.58 s below -35 dBFS, 0.43 s below -45 dBFS. None is over 0.8 s. |
| V5 first word | PASS | Word 1 "A" starts at 0.00 s + 0.10 s mix delay = 0.10 s. The first VO frame over -40 dBFS is at 0.13 s in mix time. Both <= 0.2 s. |
| V6 only silence trimmed | PASS | Seconds above threshold, raw vs trim: -30 dBFS 42.35/42.36; -35 dBFS 48.10/48.07; -40 dBFS 52.06/51.88 (0.18 s, breath frames). I matched 31 speech chunks of 0.5 s from the trim back to the raw: median xcorr 1.000, offsets non-decreasing from 0.00 to 4.96 s. The 5 chunks under 0.99 straddle cuts, and their 0.1 s sub-chunks match at 0.977-1.0. No stretching, no speed change. I did not re-transcribe for final "s" sounds. |
| R01 not repeated: slow VO | PASS | Trimmed 3.435 w/s, against Dresden/Salzburg 2.54-2.66. |
| R02 not repeated: many gaps | PASS | 1 ASR gap over 0.8 s, max 1.06 s, against 15-16 gaps with max 1.5-1.66 s. |
| R03 not repeated: soft tags and LRA | **FAIL** (same root as A3) | Tags are not soft (V2 passes). The LRA symptom is reduced but still out of spec: 4.0 LU against Salzburg's 4.7, limit 3.2. |
| R342 never dip the bed for an SFX | **FAIL [C]** | music_nb.py has "stop-time" gain cuts timed to the dings: -20 dB at 62.57-63.25 s and -9 dB at 52.13-52.55 s. Measured on bed.wav x -15.3 dB: payoff -26.1 dB before, -43.8 dB inside, -27.1 dB after, a **-17.7 dB dip** under the f1878 "short" ding. 1678 reveal: -32.8 dB before, -36.5 dB inside, -31.9 dB after, a -3.7 dB dip under the f1565 ding. Rule 342 [C]: "the bed is never lowered for an effect". No rule or guide line allows stop-time (searched the rulebook and the guide for "stop-time" and "stop time"). |
| Owner must-have 2 (music bed and brief) | **FAIL [C]** | The numbers pass (gap 15.4-16.5 dB, std 2.50/2.67 dB, r <= 0.12, payoff +1.56 dB, garage/house feel in source). But the owner's "smooth constant bed, no pumping" is broken by the 17.7 dB bed drop on the payoff word (62.57-63.25 s, f1877-1897) and the 3.7 dB drop at f1564-1576. |
| L1 clipping | PASS | mix.wav: 0 samples >= 0.98 FS, peak -2.16 dBFS. mp4: 0 samples >= 0.98, peak -2.09 dBFS. |
| L2 VO-absent stretch > 1.5 s | PASS | The longest silent run inside the VO (0.10-62.98 s) is 0.58 s. After the last word there are 0.55 s to the end of the video. |
| L3 clicks in first/last 20 ms | PASS (minor) | First 20 ms: the mix starts at 0.0 and rises with the bar-1 kick/pluck onset. Max sample step is 0.062, below the median bar-start onset step of 0.085, so this is a musical onset and not a click. Last 20 ms: max step 0.0073. The mix ends at 0.027 FS (about -31 dBFS) with no fade (rule S5, by design). In the mp4, AAC padding takes the last sample to 0 (step 0.03). This is not audible as a click at that level. |
| L4 audio vs video duration | PASS | mix.wav 63.5333 s = 1906/30. The mp4 AAC track is 63.552 s (+19 ms encoder padding). Cross-correlation shows the mp4 audio offset against mix.wav is 0.0 ms. |
| L5 SFX sync to picture | PASS (with note) | Stem onsets (sfx_lev.wav) against frames I looked at in the 2K mp4. Flashes: clicks at f862.0 and f871.0; the flash star shows from f861 and again from f871 (absent f869-870). Snap: the audible event is the whoosh, starting at f1380; the banner visibly breaks at f1379 (frame diff 19.8, against 2.6-3.8 before). Dings: f1491.0 on "blob" (word start f1491.0), with the face change at f1489 and the arm up at f1490-1491. f1565.0, with the 7 showing from f1564 (word "1678!" at f1565.4). f1878.0 on "short" (word start f1878.0), as the poster lands. Every audible event is within +-2 f of its picture. |

## Other defects (not scored separately)
- **f1376 snap click is effectively silent.** It sits at -60 dBFS in sfx_lev.wav, about 20 dB under the bed, so the snap has no sound of its own. The event group passes A6 only because the f1380 whoosh is measured with it.
- **Pace figure mismatch.** COMMON, FINDINGS F1 and script.md quote a trimmed pace of 3.449 w/s (62.62 s span). The word file gives 62.88 s and 3.435 w/s. That still passes, but the documents should match.
- **Trim gain over the cap.** The trim raised pace by 0.257 w/s, slightly over rule 338's "at most about 0.25".
- **Probe hygiene (rule 343a).** bedcheck's gap-vs-under-VO ducking measure does not exclude the end hold after the last word. This does not change the result.
- **Dip-dependent SFX headroom.** The payoff ding's +8.5 dB over the bed depends on the forbidden dip. Without the dip, rules 319 and 192 conflict at f1878. Rule 342 says to report that shortfall and keep the bed, for example with a lower or octave-down ding.

## Summary table
| ID | Result |
|---|---|
| A1 | PASS |
| A2 | PASS |
| A3 | FAIL [C] (LRA 4.0 > 3.2) |
| A4 | PASS |
| A5 | PASS (inferred, report) |
| A6 | PASS (payoff depends on bed dip) |
| A7 | PASS |
| V1 | PASS (record) |
| V2 | PASS (record) |
| V3 | PASS (3.435 w/s trimmed) |
| V3b rule 338 | FAIL [C] (raw 3.178, known F1, accepted) |
| V4 | PASS |
| V5 | PASS |
| V6 | PASS |
| R01 | PASS |
| R02 | PASS |
| R03 | FAIL (LRA part, same root as A3) |
| R342 | FAIL [C] (bed stop-time dip -17.7 dB at payoff, -3.7 dB at f1565) |
| Owner must-have 2 | FAIL [C] (numbers pass; "smooth constant bed" broken by the stop-time dips) |
| L1 clipping | PASS |
| L2 VO-absent > 1.5 s | PASS |
| L3 edge clicks | PASS |
| L4 duration | PASS |
| L5 SFX sync | PASS |

**Count: 19 PASS, 5 FAIL (4 critical: A3, V3b, R342, owner must-have 2; plus R03).**
