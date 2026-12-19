# Detroit round 3: audio and voice-over verifier (slice 5 of 6)

I read the inputs only and changed none of them. Every number below comes from my own runs in my scratchpad, unless a row says it is a builder probe. My tools:
- ffmpeg ebur128 and loudnorm;
- numpy/scipy scripts on the stems, K-weighted (BS.1770 filters) unless a row says unweighted;
- faster-whisper small.en (word timestamps) on vo_final.wav, mix.wav and vo_trim.wav;
- a read-only re-run of the gapcut4 join arithmetic from the gap log;
- the builder probes bedcheck.py, sfxcheck.py and sfxoverbed.py.

## Inputs checked first
- **Stems.** /root/det/audio/ and /root/det/frozen_r3/audio/ are md5-identical for bed, bed_music, bed_pre, sfx, sfx_pre, mix, premix, vo_st, sfx_events.json and mixlog.txt. /root/det/audio_r3/vo_final.wav, its gap log and its words file are md5-identical to their frozen_r3/audio copies.
- **Stem fit.** A least-squares fit gives mix.wav = +1.39 dB x (VO delayed 0.1 s + bed at -12.47 dB + SFX at -8.11 dB), with a lag of 95 samples (the 2 ms limiter delay). The residual is -25.8 dB, and the 0.4 s end fade is not modelled. So the stems stand in for the mix.
- **mp4 track.** It correlates with mix.wav at 0.99996, lag 0. Both streams start at 0.000.
- **VO source.** I re-ran gapcut4's join arithmetic: the 34 gap-log cuts applied to /root/det/audio3/vo_trim.wav (58.334 s) reproduce audio_r3/vo_final.wav exactly. Max abs difference is 1.2e-7, at 2,614,285 samples = 54.464 s, which is 58.334 - 3.87 s removed.

## Round-2 FAILs re-checked

| R2 FAIL | Now | New evidence |
|---|---|---|
| A4c abs r > 0.15 (minor) | **NOT FIXED** | VO vs bed K-weighted envelope r over the VO span: -0.081 (0.1 s windows), **-0.156 (0.4 s)**, **-0.28 (1 s)**. The unshaped bed_music.wav already gives -0.24 at 1 s, so the cause is music.py's story level map, not a ducker (see A4c). |
| A4d payoff bed dip (CRITICAL) | **FIXED** | bed.wav vs bed_pre.wav differs by at most 0.018 dB over the whole file (0.1 s windows), so sfxlevel no longer dips the bed. Bed level in 1.3 s (2-beat) windows, 48.0-54.5 s: -28.0, -27.6, -27.4, -28.2, -29.0, -29.2, -28.9, -28.9, -28.8, -27.7, -24.0. That is a smooth rise into the end, with no duck-and-swell. |
| A6a rule 319 (minor) | **NOT FIXED** (it moved) | Without the dip, the payoff events sit at +3.2 (f1591) and +2.7 (f1608) against +6, and the map ding f937 at +2.4 against +4. See A6a. |
| A6c density 14.2/min (minor) | **FIXED** | 10 groups in 55.07 s = 10.9 per minute. |
| V6 sibilants cut (CRITICAL) | **FIXED** | Sibilant frames (> -45 dBFS, > 50 % of energy above 4 kHz) total 6.50 s in vo_trim and 6.50 s in vo_final. Voice frames total 40.41 s in both. Whisper now hears "champs," (round 2 heard "champ,"). |
| MUST-HAVE (2) (CRITICAL) | Dip FIXED; the row still fails, as **minor** | The only failing part left is the abs r metric (A4c). |
| L3 sibilant chops at joins (minor) | **FIXED** | At the 23.370 join ("champs") the > 8 kHz energy is now -27.7 dB against its surround (round 2: +14.2). At 46.020 ("next") it is -10.5 (round 2: +14.9). The worst join is now +6.0 dB at 31.845, a breath cut at a -40 dBFS join level. |
| L4 loud end chop (minor) | **FIXED** | The 0.4 s fade is in. The last 50 ms of mix.wav sit at -43.0 dBFS (round 2: -15.7). In the mp4 they sit at -48.4. |

## Result table

| ID | PASS/FAIL (CRITICAL/minor) | measured evidence |
|---|---|---|
| A1 -14 LUFS +-0.5 | PASS | ebur128 integrated I = -14.0 LUFS on mix.wav and on the mp4 AAC track. loudnorm input_i gives -14.12 (wav) and -14.13 (mp4). |
| A2 TP <= -2 dBTP (+0.1) | PASS | ebur128 true peak -2.0 dBFS on both. loudnorm input_tp gives -2.02 (wav) and -2.01 (mp4). Sample peak is 0.7800 (wav) and 0.7875 (mp4). |
| A3 LRA <= 3.2 LU | PASS | ebur128 LRA 2.2 LU on both. loudnorm gives 1.80 on both. |
| A4a bed 14.4-18.6 dB under the VO | PASS | Mine, 3 s mean (K-weighted; VO speech-only frames > -45 dBFS; 3 s windows, hop 0.5 s, n = 103): **16.69 dB**, window range 9.4-23.7. Mine, integrated over the speech span (VO speech-only vs bed): 15.25 dB. bedcheck.py, 3 s mean: 16.7. mix.py target in the mixlog: 14.8. |
| A4b bed std 2.3-4.0 dB (3 s windows) | PASS | K-weighted 3 s bed level std: 3.37 (hop 0.5 s), 3.32 (hop 0.1 s), 3.24 (VO span only). Bed+SFX: 3.43. Range 14.3 dB (mine); bedcheck reports 14.9. |
| A4c no ducking, abs r <= 0.15 | FAIL (minor) | Pearson r of the K-weighted dB envelopes, VO vs bed, over the VO span: -0.081 (0.1 s windows), **-0.156 (0.4 s)**, **-0.28 (1 s)**. Whole file: -0.266, -0.264 and -0.437. The bed_music.wav stem, before bedshape, already gives -0.24 at 1 s. So the cause is the level map in music.py, which dips under the doubters and the loss. It is not a ducker: no stage gains the bed from the VO except music.py's "hold the level in gaps >= 0.3 s", and there are no such gaps before the end. It still fails the stated metric at 0.4 s and 1 s. |
| A4d no ducking or pumping (owner: smooth constant bed) | PASS | bed.wav = bed_pre.wav within 0.018 dB, so there is no SFX dip. There is no 400 ms VO gap inside the speech. bedcheck's "6.57 dB, max 7.42" comes only from the end hold after "around.", where the +9 lift plays: that is the planned lift, not a duck. The 1.3 s bed windows across the payoff are smooth (see the re-check table). Mine, 100 ms VO-inactive windows inside the speech: n = 8, mean +2.3 dB vs the bed under the VO within +-1 s. That spread (-5.7 to +8.9) is beat-level noise on a kick-driven bed, not a pattern. |
| A4e bed louder into the payoff than at the start | PASS | K-weighted bed: first 3 s -31.48, last 3 s -26.74 (+4.7 dB). Over "turkey around." (mix 53.37-54.28) -28.92, which is +2.6 above the opening. First 10 s of speech -34.84, last 10 s -29.59. bedcheck: open +3.6, end +8.9 vs median. |
| A5 minor loop bed, 80-100 BPM, loop 6-11 s [INFERRED] | PASS (guidance) | music.py: E minor, Em7-Cmaj7-Gmaj7-D7, BPM = 92. Measured tempo 92.3 BPM (onset-envelope autocorrelation, period 0.65 s; the strongest peak is 1.30 s, 2 beats). Spectral self-similarity peaks at 10.45 s (4 bars) and 20.85 s (8 bars), so the loop is 10.4 s. Owner brief: sub bass with octave pops, swung garage hats and a mallet/pluck melody give a melodic house/garage feel. The kick is coded as a "pulse, not a thump", so the bass is soft rather than punchy (note). |
| A6a rule 319 [G]: >= +4 dB over the local bed, payoff >= +6 | FAIL (minor) | sfxoverbed.py (unweighted RMS, loudest 50 ms vs bed RMS over the event span, gains from mixlog): OVERBED_MIN 2.4. My run of the same metric: 10, 123, 372, 642, 719, 1055 and 1228 at +4.50. **f937 (map ding) +2.37**, **f1591 (payoff whoosh) +3.22**, **f1608 (payoff hit on "turkey") +2.71**. In K-weighted 400 ms terms (mine), f1608 is -3.9 dB under the bed: the payoff hit is the weakest event, not "one bigger hit". |
| A6b rule 192 [C]: >= 8 LU under the VO | PASS | sfxcheck.py -8.11 (K-weighted 400 ms momentary vs the VO over -1..+2 s, VO padded to the SFX stem length 55.67 s): SFX_WORST -8.5 PASS. f937 and f1591 are at -8.5, f1608 at -8.5, and the rest at -11.6 to -26.8. In my run, the VO window is cut at the true mix end (55.07 s), so f1608 reads **-9.35**: 0.85 dB of headroom unused. The two metrics differ only past the video end. |
| A6c rule 192 [C]: content and density | PASS | 10 groups in 55.07 s = 10.9/min (rule: about 10-12). Every SFX is soft()-low-passed at 0.7-2.4 kHz. The whistle is 1.8 kHz (under 2 kHz). There is no horn, chalk or ring in EV. sfxcheck 2-5 kHz HF share is -5.2 to -69 dB. |
| A6 payoff conflict (~53.5 s), judged | Resolution correct, execution short (counted in A6a) | Rule 192 [C] and the owner's smooth-bed brief outrank 319 [G], so no bed dip is the right call. But f1608 stops at +2.7 / -9.35 LU when 0.85 dB more was allowed under 192 (my end-truncated metric), and the hit still lands under the VO line. The fix round 2 suggested was not taken: put the hit just after "around." (mix 54.28 s, VO absent) and start the +9 lift on it. There, rule 192 has no VO to cap against. |
| A7 synthesized music, no chart songs | PASS | Every part in music.py is synthesized (sine, Karplus-Strong, triangle pad, noise). Its only file reads are /root/det/bridge/warpmap.json, vo_final.wav (gating) and vo_final.wav.words.json. |
| V1 voice id and model | PASS (from the record only) | script.md line 10: "Voice: ElevenLabs Drew (q0IMILNRPxOgtBTS4taI), model eleven_v4". The generation id FJk7q2sjipyu8ziwxArn is not in script.md; it appears only in the verifier prompts. I could not query the generation. |
| V2 open tag, no soft tags | PASS | Opening tag `[energetic, fast-paced, playful storytelling]`. The others are [mocking], [fast-paced], [excited], [deadpan], [fast-paced] and [impressed]. None is warm, cozy, soft or intrigued. |
| V3 pace 3.4-4.1 w/s | PASS (marginal) | Rick's method (whisper tokens / speech span): my faster-whisper run gives 185 tokens / 54.18 s = **3.415** (3.437 to the last onset). The builder's words file gives 186 / 54.18 = 3.433. By script word count, 183 / 54.18 = **3.378, under 3.4**. Margin by Rick's method is +0.015. |
| V4 <= 3 gaps > 0.8 s, none > 1.2 s | PASS | Largest whisper word gap is 0.54 s (NBC, → 94); there are 0 over 0.8 s, in vo_final and in the mix. By energy (< -45 dBFS, 10 ms frames), the longest pause inside the speech is 0.15 s, at mix 32.11 s. |
| V5 first word <= 0.2 s in the mix | PASS | The first word is at 0.00 s in vo_final, plus the 0.1 s delay. VO energy onset (> -40 dBFS, 5 ms frames) in mix time: 0.130 s. |
| V6 only silence trimmed | PASS | trim.py: sample-level > -40 dBFS time is 42.47 s in the raw take and 42.47 s in the trim (trimlog agrees). gapcut4, trim → final: voice frames 40.41 → 40.41 s, sibilant frames 6.50 → 6.50 s. Frame > -40 dBFS time falls 48.56 → 48.35 s, and sample-level time 42.47 → 42.32 s: those are breath frames between -40 and -35 dBFS, which the brief allows. Per cut, the removed source regions peak at -19.2 to -47.4 dBFS, and the RMS of the fully removed cores is -40.8 to -68.9 dBFS. One frame in one cut region classes as sibilant: NBC, at -45 to -40 dBFS, inside the plan's silence run. One classes as voice: the 10 ms cut at 53.085 s (that → lost), a -35 to -38 dBFS closure that gapplan4 classed as breath, with join step ratio 0.6 and no click. Whisper hears every word, including "champs,", "bucks,", "Lions.", "seats." and "next,". |
| R01 not slower than 3.4 w/s | PASS (marginal) | 3.415 w/s by Rick's method (script count 3.378). |
| R02 not 15-16 gaps > 0.8 s | PASS | 0 gaps over 0.8 s. |
| R03 no soft tags, LRA ok | PASS | No soft tags. LRA 2.2 LU. |
| MUST-HAVE (1), VO pace part | PASS (marginal) | 3.415 w/s (Rick's method); the script count gives 3.378. |
| MUST-HAVE (2) music | FAIL (minor) | Passing parts: -14.0 LUFS; gap 16.7 dB (3 s mean) / 15.25 (integrated); std 3.37 dB; louder at the end (+4.7 dB); bed dip removed. Failing part: abs r = 0.156 (0.4 s) and 0.28 (1 s) against 0.15. It comes from the authored level map, it is not audible pumping, and the guide's own "duck depth" metric cannot be measured (no voice gaps). |
| L1 clipping | PASS | No sample at or above 0.999 in the wav or the mp4. The peak is the 0.78 limiter ceiling: 228 samples within 0.5 % of it in the wav, 4 in the mp4. |
| L2 VO absent > 1.5 s where it should speak | PASS | The longest VO pause inside the speech is 0.15 s. VO energy (> -40 dBFS) runs from 0.13 to 54.40 s in mix time, and the script ends there. Whisper on mix.wav gets all 185 tokens. |
| L3 clicks at the gapcut joins | PASS | 34 cuts. Join times in vo_final, in s (add 0.1 for the mix): 3.990, 8.980, 9.180, 9.910, 10.885, 12.080, 13.390, 13.680, 14.200, 17.330, 18.690, 19.980, 22.460, 22.600, 22.770, 23.370, 23.530, 25.220, 26.075, 29.490, 31.845, 34.470, 35.790, 39.465, 40.830, 43.240, 43.775, 45.325, 46.020, 46.460, 48.510, 49.120, 49.250, 52.510. The largest sample step within +-1 ms of a join, divided by the largest step in the surrounding +-50 ms, is <= 0.92 at every join (max 0.92 at 31.845, 0.60 at 49.250, all others <= 0.22). So there is no digital click. > 8 kHz energy within +-5 ms of the join vs its +-50 ms surround: -43.7 to +6.0 dB. The max is at 31.845 (breath cut, join level -40 dBFS); the next highest are +0.5 (45.325) and -0.0 (34.470). Join RMS levels are -36.4 to -63.6 dBFS. |
| L4 start/end clicks | PASS | Start: the first sample is 0.0 (wav) and -0.0017 (mp4). The max step in the first 10 ms is 0.077, the attack of the 2 ms kick at 0, not a click. End: 0.4 s fade. The last 50 ms are -43.0 dBFS (wav) and -48.4 (mp4); the last 10 ms are -55.2 and -103.5; the max step in the last 10 ms is 0.0003. |
| L5 audio vs video duration | PASS | mix.wav 55.0667 s (2,643,200 samples). Video 55.0667 s (1652 f). mp4 audio stream 55.066 s (decodes to 55.083 with AAC padding). |
| L6 tail after the last word (guide a19, <= 1.2 s) | PASS | "around." runs from 53.92 to 54.28 s in mix time. The end is at 55.067 s: 1.15 s after the onset and 0.79 s after the word ends. |

## Probe outputs and the metric behind each number (rule 322)
- **bedcheck.py -12.47.** Metric: K-weighted 3 s short-term, channels averaged, VO loudness taken on samples with abs > 0.003. It printed:
  - "VO speech loudness -18.0 | bed 3s mean -34.7 gap 16.7". This is the **3 s mean gap**.
  - "bed 3s range 14.9 dB".
  - "open first 3s vs median 3.6 | end last 3s vs median 8.9".
  - "bed in VO gaps minus under VO (local): 6.57 dB mean, max 7.42". This uses 400 ms windows with VO RMS < 0.01. The only such window before the end is the end hold after the last word (the +9 lift), so it is **not** ducking.

  bedcheck prints no std; the std figures above are mine.
- **sfxcheck.py -8.11.** Metric: K-weighted 400 ms momentary loudness of the SFX vs the VO over -1..+2 s, with the VO zero-padded to the 55.67 s SFX stem. Result: SFX_WORST -8.5 PASS. f937, f1591 and f1608 are at -8.5. My version, with the VO cut at the 55.07 s mix end, gives -9.35 for f1608.
- **sfxoverbed.py.** Metric: unweighted RMS, loudest 50 ms vs bed RMS over the event span, gains from mixlog. Result: OVERBED 10:4.5 123:4.5 372:4.5 642:4.5 719:4.5 **937:2.4** 1055:4.5 1228:4.5 **1591:3.2 1608:2.7**, OVERBED_MIN 2.4.
- **The gap metrics differ** (all PASS against 14.4-18.6):

  | metric | gap |
  |---|---|
  | 3 s mean, mine | 16.69 dB |
  | 3 s mean, bedcheck | 16.7 dB |
  | integrated over the speech span, speech-only VO, mine | 15.25 dB |
  | mix.py integrated target (mixlog) | 14.8 dB |
  | local, over "turkey around." | 21.73 - 28.92 = 7.2 dB |

## Other defects noticed
- script.md is stale for round 3. It still describes gapcut3, "184 tokens over 54.0 s = 3.41", "last word starts at 53.66 s" and 1648 frames / 54.9 s. Round 3 is gapcut4, 186 builder tokens over 54.18 s, last word at 53.82 s (53.92 in the mix), 1652 f / 55.07 s.
- The payoff hit f1608 on "turkey" is K-weighted 3.9 dB under the bed and the weakest SFX in the film. The "one bigger hit on the payoff" (rule 192 text, rule 188) is effectively inaudible.
- The probes still read /root/det/audio/, not frozen_r3/audio/. They are md5-identical today, but the frozen package is not self-contained. music.py also writes to /root/det/audio/.
- gapcut4 cuts one 10 ms slice at 53.085 s inside the "that → lost" closure (-35 to -38 dBFS). It is inside the stated rule (breath class), and the join is clean, but it is closure, not a pause.

## Count
31 rows:
- **27 PASS:** A1, A2, A3, A4a, A4b, A4d, A4e, A5 (guidance), A6b, A6c, A7, V1 (from the record only), V2, V3 (marginal), V4, V5, V6, R01 (marginal), R02, R03, MUST-HAVE (1) (marginal), L1, L2, L3, L4, L5, L6.
- **0 FAIL (CRITICAL).**
- **3 FAIL (minor):** A4c abs r 0.156/0.28, A6a rule 319 (f937 +2.4, payoff +3.2/+2.7), MUST-HAVE (2) (the r metric only).
- **1 judgement row:** the A6 payoff conflict. The resolution is correct; the execution leaves the payoff hit short.
