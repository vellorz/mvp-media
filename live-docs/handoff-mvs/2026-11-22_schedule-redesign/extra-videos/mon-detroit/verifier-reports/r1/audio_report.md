# Detroit round 1: audio and voice-over verifier (slice 5 of 6)

Inputs were read only. Every number below comes from my own runs: ffmpeg ebur128/loudnorm/astats, numpy/scipy scripts on the stems, faster-whisper small.en on vo_final.wav, and the builder probes bedcheck.py, sfxcheck.py and sfxoverbed.py, re-run here.

How the stems were aligned: mix.wav equals (VO + bed x -13.8 dB + SFX x -3.99 dB) x +1.46 dB, shifted 95 samples (2.0 ms, the limiter delay). After the limiter the residual is -30.2 dB. The stems therefore stand in for the mix.

| ID | PASS/FAIL (CRITICAL/minor) | measured evidence |
|---|---|---|
| A1 -14 LUFS +-0.5 | PASS | ebur128 gives I -14.0 LUFS on mix.wav and -14.0 on the mp4 AAC track. loudnorm gives -14.17 and -14.16. |
| A2 TP <= -2 dBTP (+0.1) | PASS | ebur128 TP -2.0 on both. loudnorm TP -2.02 (mix.wav) and -2.04 (mp4). Sample peak -2.16 dBFS (wav) and -2.06 dBFS (mp4). |
| A3 LRA <= 3.2 | PASS | LRA 2.4 LU on both (loudnorm 2.30). |
| A4 bed vs VO | FAIL (CRITICAL) | **Gap: PASS.** Bed is 15.87 dB under the VO (mean of 3 s windows, hop 0.5 s, K-weighted, VO speech-only, n=106, range 7.6-20.7). Gated integrated gap is 14.96 dB. bedcheck.py gives 16.2 dB (its 3 s-mean metric). **Std: FAIL.** Bed 3 s level std is 1.91 dB (hop 0.5 s), 1.88 (hop 0.1 s) and 1.74 over the VO span only, against a target of 2.3-4.0. Bed+SFX, which matches Rick's "music" stem, gives 2.32 (whole) and 2.23 (VO span): right at the floor. **No ducking (depth): PASS.** In 100 ms word gaps the bed sits +0.53 dB vs under the words within +-1 s (n=22). **No ducking (abs r <= 0.15): FAIL minor.** Correlation of the dB envelopes, VO vs bed, over the VO span is -0.134 (0.1 s windows), -0.159 (0.4 s) and -0.287 (1 s). Over the whole file it is -0.276, -0.386 and -0.496, pulled by the payoff lift after the last word. **Louder into payoff: PASS.** First 3 s -31.97 LUFS, last 3 s -28.69. First 10 s -33.94, last 10 s -30.15. |
| A5 minor loop bed 80-100 BPM, loop 6-11 s [INFERRED] | PASS (guidance) | music.py: E minor Em7-Cmaj7-Gmaj7-D7, `BPM=92`. Measured tempo is 92.3 BPM (onset autocorrelation) and 92.0 (comb). The spectral self-similarity peak is at 10.45 s (4 bars), with 20.85 s for the 8-bar melody variant. Energy under 250 Hz is 67 %, above 4 kHz 0.4 %. The file header still says "96 BPM ... loop = 10 s" (stale comment). Owner brief: swung garage hats and sub bass are present. The kick is written as "pulse, not a thump" (soft, not punchy), and the bus uses gentle tanh. No pumping was measured (see A4 ducking). |
| A6a rule 319 SFX >= +4 dB over local bed, payoff >= +6 | FAIL (minor, [G]) | sfxoverbed.py measures each event's loudest 50 ms, unweighted RMS, against the bed RMS over the event span. Results: OVERBED_MIN 1.2. Ten of 22 events are under +4: 119 3.9, 626 3.4, 671 3.7, 856 3.9, 884 3.9, 906 3.9, 1075 3.9, 1221 3.9, 1384 3.9, 1587 3.9. The payoff events are 1587 at +3.9 and 1604 at **+1.2**, both short of +6. |
| A6b rule 192 >= 8 LU under VO | PASS on level | sfxcheck.py -3.99 measures K-weighted 400 ms momentary loudness against the VO over -1..+2 s. Result: SFX_WORST -8.2 PASS, closest events 1604 -8.2, 856 -8.9, 626 -9.2, 1587 -9.5. Called without the gain argument it reads -18.8, because its default -14.56 dB is wrong for this mix: pass the mixlog gain. |
| A6c rule 192 [C] sound content and density | FAIL (CRITICAL, [C] rule text) | music.py horn() is a square wave (`np.sign(np.sin(...))`, low-passed 2.2 kHz) and plays at f304. Rule 192 says "no square-wave horns". chalk() is a scratch noise and plays at f754. Rule 192 says "no chalk ... scratch noise". It has the highest 2-5 kHz share of any event (-2.5 dB, sfxcheck). There are also crowd roars of 1.6 s and 2.0 s at f358 and f1075. Density is 22 event groups in 55.7 s = 23.7/min, against rule 192's "about 10-12 per minute". |
| A6 payoff conflict (~53.5 s) | Judged: the conflict is real; rule 192 wins | Over "turkey around." (53.46-54.16 s) the bed is only 7.8 dB under the VO (VO -21.0, bed -28.8, K-weighted). At f1604, over a 0.3 s window, it is 4.3 LU under. The cause is the +8 dB payoff lift, remapped so that it lands under the last words. An event at +6 over that bed would sit about 2 LU or less under the VO, breaking 192 [C]. Two fixes: start the lift after "around." (54.16 s), or put the payoff hit in the 54.2-55.6 s tail (bed -26.8, no VO), where +6 is free. |
| A7 synthesized, no chart songs | PASS | Every music and SFX part in music.py is synthesized (sine, Karplus-Strong, noise, triangle). Its only external read is vo_final.wav, which is used for gating, and its only writes are bed.wav and sfx.wav. |
| V1 Drew q0IMILNRPxOgtBTS4taI, eleven_v4 | PASS (from the record only) | script.md says "Voice: ElevenLabs Drew (q0IMILNRPxOgtBTS4taI), model eleven_v4". The brief's matched flow jaEXocN5uGsKgkjJMDwq (read with creative_get_flow) has a tts node with model_id eleven_v4. That is the reference flow, not generation FJk7q2sjipyu8ziwxArn, which I could not query (no session id). The mp3 holds no voice/model tags. My F0 median is 219 Hz (autocorrelation) against 186.6 in the record (another estimator). |
| V2 open tag, no soft tags | PASS | The opening tag is `[energetic, fast-paced, playful storytelling]`. The other tags are [mocking], [fast-paced], [excited], [deadpan], [fast-paced] and [impressed]. None is [warm]/[cozy]/[soft]/[intrigued]. |
| V3 pace 3.4-4.1 w/s | PASS (marginal) | Rick's method (whisper tokens / speech span): builder words 185/54.06 s = 3.42. My faster-whisper run gives 186/54.06 = 3.44. Script word count: 183/54.06 = **3.39, under 3.4**. The token counts include split tokens (",000", "-town", "-to", "-coast"). Only 0.02-0.04 w/s of margin. |
| V4 <= 3 gaps > 0.8 s, none > 1.2 s | PASS | Largest word gap is 0.28 s (builder words, NBC→94) and 0.24 s (my whisper). Energy-based (<-40 dBFS) longest pause is 0.24 s at 34.14. 0 gaps > 0.8 s. |
| V5 first word <= 0.2 s in mix | PASS | The first word starts at 0.00 in vo_final, +0.1 s delay. The VO energy onset in the mix is 0.127 s. |
| V6 only silence trimmed | FAIL (CRITICAL) | Voiced (>-40 dBFS) duration is 42.47 s in vo_trim and 41.42 s in vo_final: **-1.05 s**. The trim step is clean (trimlog 42.47→42.47); gapcut is not. Periodic voiced speech was cut at three joins. Cut 9 (trim 19.90-20.00 s, F0 314-336 Hz, -19 to -21 dBFS) took off the top of the rising "holiday?". Cut 14 (trim 32.04-32.18 s, F0 124-203 Hz, -16 to -25 dBFS) took the onset of "ninety-four". Cut 2 (trim 5.06-5.34 s, low F0 95-125 Hz, -19 to -26 dBFS) removed 0.28 s between "1934," and "a". Cause: whisper word edges are about 0.1 s off and the cut keeps only 0.08 s of margin. Whisper on the final still hears every scripted word. |
| R01 not slower than 3.4 w/s | PASS | 3.42-3.44 w/s by Rick's method, against Dresden/Salzburg 2.54-2.66 (script count 3.39, see V3). |
| R02 not 15-16 gaps > 0.8 s | PASS | 0 gaps > 0.8 s, max 0.28 s. |
| R03 no soft tags, LRA ok | PASS | No soft tags; LRA 2.4 LU. |
| MUST-HAVE (2) music | FAIL (CRITICAL) | -14.0 LUFS PASS, gap 15.87 dB PASS, no ducking depth PASS, payoff louder PASS. **Bed std 1.91 dB < 2.3** (bed+SFX 2.32 at the floor). |
| MUST-HAVE (1) VO pace part | PASS (marginal) | 3.42 / 3.44 w/s (script count 3.39). |
| L1 clipping | PASS | No samples at 0 dBFS. 100 samples sit at the 0.780 limiter ceiling, with a longest run of 2. Limiter gain reduction is at most 2.0 dB (42 10-ms windows over 1 dB, 0 over 3 dB). The mp4 has 0 samples >= 0.999. |
| L2 VO absent > 1.5 s where it should speak | PASS | There is no VO gap over 0.24 s inside the speech span. |
| L3 clicks at the 24 gapcut joins | PASS | For each join, high-pass (>5 kHz) energy within +-5 ms of the join was compared with the source edges. Excess ranges from -16.0 to -1.0 dB, so no join adds HF energy. Join output times in s: 3.800, 4.615, 9.490, 10.585, 11.620, 12.255, 13.890, 17.005, 18.200, 19.515, 22.110, 23.145, 25.960, 29.335, 31.510, 34.145, 35.580, 39.175, 40.510, 42.965, 43.560, 45.115, 45.830, 48.305 (add 0.1 s for mix time). Joins 9, 14 and 2 are voice truncations (V6), not clicks. The largest sample step in the file (0.408 at VO 34.35 s) is already in vo_raw.mp3 (38.25 s). |
| L4 start/end clicks | FAIL (minor) | Start: first sample 0, and the bed starts with a 2 ms-attack kick (max step in the first 10 ms 0.064): no click. End: there is no fade. mix.wav's last sample is 0.043 (last 50 ms at -26.4 dBFS). The mp4's last 50 ms are at -28.1 dBFS and then drop to digital 0 (AAC). That is an abrupt cut, audible on a loop. |
| L5 audio vs video duration | PASS | mix.wav 55.6667 s, video 55.6667 s (1670 f), mp4 AAC stream 55.666 s (decoded 55.680 with encoder padding). The 2.0 ms limiter delay is negligible. |
| L6 tail after last word (guide a19: end <= 1.2 s after the payoff word) | FAIL (minor) | The last word "around." ends at 54.16 s in the mix (VO energy ends 54.30). The video ends 55.67 s, leaving a 1.51 s tail (1.37 by energy). The newest Rick videos run 0.37-0.87 s. |

## Probe outputs and which metric produced each number (rule 322)
- **bedcheck.py -13.8** (3 s short-term means, K-weighted, channels averaged) printed:
  - VO -18.0, bed 3 s mean -34.2, gap 16.2.
  - Range 8.9 dB.
  - Open +2.5 and end +5.8 vs the median.
  - "bed in VO gaps minus under VO 4.29 dB mean, max 4.72". This is **not ducking**. The only 400 ms "gap" windows it finds are 54.4, 54.8 and 55.2 s: the post-VO payoff lift. gapcut left no pause long enough inside the speech.
  - It prints no std, so the std above is mine.
- **sfxcheck.py -3.99**: K-weighted 400 ms momentary loudness vs the VO over -1..+2 s. SFX_WORST -8.2 PASS. The default gain argument (-14.56) is stale and gives -18.8.
- **sfxoverbed.py**: unweighted RMS, loudest 50 ms vs bed RMS across the span, gains parsed from mixlog. OVERBED_MIN 1.2 (f1604).
- **The three gap metrics differ:**

  | metric | gap |
  |---|---|
  | 3 s mean, mine (VO speech-only) | 15.87 dB |
  | bedcheck 3 s | 16.2 dB |
  | gated integrated | 14.96 dB |
  | mix.py integrated target | 14.8 dB |

## Other defects noticed
- The music.py header comment says 96 BPM and a 10 s loop; the code and the audio give 92 BPM and 10.43 s.
- Whisper hears "called in And every favor" around VO 26.4-26.7 s. No join is there (nearest is 25.96 s), so it is a possible stumble in the raw take. Listen to it.
- The 2-5 kHz share of the S01 whistle (f10) is -8.1 dB and of the f1437 click -7.1 dB. Both are low-passed and well under the VO; this is just a note.

## Count
27 rows: 19 PASS (A1, A2, A3, A5 guidance, A6b, A7, V1 from the record only, V2, V3 marginal, V4, V5, R01, R02, R03, MUST-HAVE (1) marginal, L1, L2, L3, L5), 7 FAIL and 1 judgement row (the A6 payoff conflict).

The 7 FAILs:
- **CRITICAL (4):**
  - A4 bed std 1.91 dB
  - A6c rule 192 content (square-wave horn, chalk scratch, 23.7 events/min)
  - V6 voiced speech cut at gapcut joins 2, 9 and 14
  - MUST-HAVE (2), the bed std again
- **minor (3):**
  - A6a rule 319 (10 events under +4, payoff +1.2)
  - L4 abrupt end
  - L6 tail 1.51 s

A4's |r| sub-check also fails (minor). It is counted inside the A4 row.

Judgement row: the A6 payoff conflict is real, and rule 192 wins.
