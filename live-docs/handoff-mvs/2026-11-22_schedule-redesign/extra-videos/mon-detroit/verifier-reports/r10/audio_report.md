# Detroit round 10 (final candidate): audio and voice-over verifier (slice 5 of 6)

I only read the inputs and changed none of them. Every number below comes from my own runs in my scratchpad, unless a row names a builder probe. My tools:
- ffmpeg ebur128 and loudnorm;
- numpy/scipy, K-weighted with the BS.1770 filters unless a row says unweighted;
- faster-whisper small.en (word timestamps) on mix.wav and vo_final.wav;
- a least-squares stem fit;
- the builder probes bedcheck.py, sfxcheck.py and sfxoverbed.py.

## Inputs checked first (these change how the probes must be read)

- **Which mix.** /root/det/frozen_r10/audio/ is md5-identical to /root/det/audio/ for every stem, the mix, sfx_events.json and mixlog.txt. The probes read /root/det/audio/, so they measure the frozen r10 stems. The mp4 audio of /root/det/out/det_r10_2k.mp4 (sha256 4f0c4164..., checked) correlates with mix.wav at **0.9999, lag 0**. The prompt names det_r3_2k.mp4, which is stale; I audited det_r10_2k.mp4 as COMMON.md says.
- **Actual mix gains (stem fit).** mix.wav = VO (delayed 0.1 s) at +1.31 dB, bed at -12.70 dB and SFX at -6.79 dB, at a lag of 95 samples (the limiter delay). The residual is -30.1 dB. Relative to the VO, the bed sits at **-14.01 dB** and the SFX at **-8.10 dB**. This matches COMMON's `BED_GAIN=-14.07 SFX_GAIN=-8.11`.
- **mixlog.txt is stale.** The file is dated Nov 22 13:24, which is earlier than the mix.wav it should describe (20:24). It still says `bed -17.4 ->gain -12.47`, `bed_under_vo 14.8`. The prompt's "BED_GAIN=-12.47 mix.py 14.8" comes from this stale log. sfxoverbed.py reads its bed gain from mixlog.txt, so **sfxoverbed's printed numbers are computed 1.6 dB too loud on the bed** (see A6a).
- **Music.** bed_music.wav correlates with /root/det/musopt/house/bed.wav at r = 1.0000, so it is the "house" option from musicstyles.py (option A, deep house, 100 BPM).
- **VO is unchanged since round 3.** /root/det/audio_r3/vo_final.wav, its words file and its gap log have the same md5 as frozen_r3. The VO-stage sources are in /root/det/audio3/: vo_raw.mp3 is 59.84 s, vo_trim.wav is 58.334 s, and the trimlog shows removed 1.465 s, voiced 42.47 -> 42.47.
- **Stale take-1 files in the frozen package.** frozen_r10/audio/vo_trim.wav (63.38 s) and vo_trim.wav.trimlog.json (removed 2.891 s, voiced 44.924) are **take-1 files**, not the take-3 chain. So the frozen package does not hold the real trim stage.

## Round-3 FAILs re-checked

| R3 FAIL | Now | New evidence |
|---|---|---|
| A4c abs r VO vs bed > 0.15 (minor) | **NOT FIXED** (improved) | K-weighted dB envelopes over the VO span: r = -0.088 (0.1 s), **-0.143 (0.4 s, now within)**, **-0.233 (1 s)**. Whole file: -0.134, -0.300, -0.448. The unshaped bed_music.wav already gives -0.219 at 1 s, so the cause is music.py's authored level map, not a ducker. |
| A6a rule 319 shortfall (minor) | **NOT FIXED** (it moved) | At the actual gains (-14.07/-8.11), unweighted loudest 50 ms vs bed RMS: **f10 +1.2** (needs +4), **f1591 +4.3** and **f1608 +3.9** (payoff needs +6). f937 is now +4.5, so the round-3 ding shortfall is fixed. |
| MUST-HAVE (2) (minor, r metric only) | **NOT FIXED** (minor) | r at 1 s is still -0.233. The gap has also tightened to a marginal 14.58 / 14.8 dB (3 s mean), and the integrated metric reads 13.89 (see A4a). |

## Result table

| ID | PASS/FAIL (CRITICAL/minor) | measured evidence |
|---|---|---|
| A1 -14 LUFS +-0.5 | PASS | ebur128 I = **-14.0 LUFS** on mix.wav and on the det_r10_2k.mp4 AAC track. loudnorm input_i: -14.16 (wav), -14.18 (mp4). The small copy reads -14.1. |
| A2 TP <= -2 dBTP (+0.1) | PASS (2K); FAIL minor (small copy) | ebur128 true peak **-2.0 dBFS** on mix.wav and on the 2K mp4. loudnorm input_tp: -2.00 (wav), -1.97 (mp4), so within +0.1. Sample peak 0.7800 (wav) and 0.7862 (mp4). The **720p det_r10_small.mp4 reads -1.3 dBTP** (loudnorm -1.30, sample peak 0.8145), which is over the limit if that file is ever posted. |
| A3 LRA <= 3.2 LU | PASS | ebur128 LRA **2.2 LU** on the wav and on both mp4s. loudnorm gives 1.90. |
| A4a bed 14.4-18.6 dB under the VO | PASS (marginal) | **3 s mean gap**, mine (K-weighted, VO speech-only 10 ms frames > -45 dBFS, 3 s windows, hop 0.5 s, n = 105): **14.58 dB**, window range 5.9-20.8. bedcheck.py -14.07, 3 s mean: **14.8**. **Integrated** over the speech span (VO speech-only -16.92 vs bed -30.81): **13.89 dB, which is under 14.4**. So it passes only by the 3 s mean metric, with a margin of +0.18 / +0.4 dB. Round 3 measured 16.7 on the same metric: this round's bed is 1.9 dB hotter. |
| A4b bed std 2.3-4.0 dB (3 s windows) | PASS | K-weighted 3 s bed level std: **2.53** (hop 0.5 s), 2.51 (hop 0.1 s), 2.45 (VO span only). Bed+SFX: 2.58. Range 11.9 dB (mine); bedcheck reports 13.4. |
| A4c no ducking, abs r <= 0.15 | FAIL (minor) | r = -0.088 (0.1 s), -0.143 (0.4 s), **-0.233 (1 s)** over the VO span; the whole file gives -0.448 at 1 s. The cause is the authored map (bed_music r = -0.219 at 1 s). bed.wav = bed_pre.wav within 0.008 dB, so there is no SFX dip. |
| A4d no ducking or pumping (owner: smooth constant bed) | PASS | The only 400 ms window with VO RMS <= 0.01 is at 54.4 s, the end hold after "around." where the planned lift plays. So bedcheck's "4.69 dB mean, max 4.77" is that lift, not a duck. There are 0 VO-inactive 100 ms windows inside the speech. Bed in 1.2 s windows, 44.0-54.8 s: -29.3, -29.4, -28.5, -27.4, -26.1, -28.2, -29.0, -28.2, -24.5. That is smooth, with no duck-and-swell. |
| A4e bed louder into the payoff than at the start | PASS | K-weighted bed: first 3 s -29.23, last 3 s **-25.44 (+3.8 dB)**. S21 (f1585-1652): -24.67, +4.6 over the opening. First 10 s of speech -31.48, last 10 s -27.98. Under the last line (52.24-54.28 s) the bed reads -27.68, +1.6 over the opening. bedcheck: open +2.1, end +7.2 vs median. |
| A5 minor loop bed, 80-100 BPM, loop 6-11 s [INFERRED guidance] | PASS (guidance) | Onset-flux autocorrelation peaks at 0.600 s, which is **100.0 BPM**. Spectral self-similarity peaks at **9.6 s** (0.809; 4 bars) and 19.2 s (8 bars). Pitch classes 100-1500 Hz: A 0, C -0.8, G -4.6, F -6.8, E -7.7 dB, which is **A minor** (musicstyles house: Am-F-C-G with added 7ths/9ths). |
| A5-owner melodic house / garage feel, punchy bass, VO clean | PASS | The house option has a four-on-the-floor kick with a 4 ms click transient, offbeat open hats, claps on 2 and 4, FM e-piano offbeat stabs, a rolling 8th sub bass with saw harmonics and a mallet melody. The 40-120 Hz band holds a -3.3 dB share of the bed energy (strong low end). There is no garage swing in this option (owner-picked house). The VO is clean: whisper on the mix recovers 185/185 tokens. |
| A6a rule 319 [G]: >= +4 dB over the local bed, payoff >= +6 | FAIL (minor) | My run of the sfxoverbed metric at the real gains (-14.07/-8.11): 10:**+1.2**, 123:+4.4, 372/642/719/937/1055/1228: +4.5, 1591:**+4.3**, 1608:**+3.9**. So three groups are short: the opening whistle by 2.8 dB, and the two payoff groups by 1.7 and 2.1 dB. In K-weighted 400 ms terms the payoff events sit **under** the bed (f1591 -1.3, f1608 -2.1 dB), and so do f123, 642, 719, 1055 and 1228 (-0.2 to -4.7). |
| A6b rule 192 [C]: >= 8 LU under the VO | PASS | sfxcheck.py -8.11: **SFX_WORST -8.5 PASS**. f10, f1591 and f1608 sit at -8.5 (the cap), f937 at -8.8, and the rest at -12.0 to -25.9. In my version, with the VO cut at the true mix end (55.07 s), f1608 reads -9.35. |
| A6c rule 192 content/density | PASS | 10 groups in 55.07 s = **10.9 per minute**. sfxcheck's 2-5 kHz HF share runs -3.4 (f123 click) to -68.7 dB. music.py's EV has no horn, chalk or ring; every sound goes through soft() low-passing at 700-2400 Hz. |
| A6 payoff conflict (~53.5 s), judged | Resolution correct; execution short (counted in A6a) | f1591 (53.03 s) and f1608 (53.60 s, on "turkey" at mix 53.58) are both capped by rule 192 at -8.5 LU, so 319's +6 cannot hold under the VO. Rule 192 [C] plus the owner's smooth-bed brief outrank 319 [G], and the bed is not dipped (bed = bed_pre within 0.008 dB). That ranking is right. But the payoff hit is K-weighted 2.1 dB under the bed: the "one bigger hit on the payoff" is not audible as a hit. It also loses 0.85 dB of allowed headroom (-9.35 by the end-truncated metric). The fix from rounds 2 and 3 is still untaken: move the hit to just after "around." (mix 54.28 s), where there is no VO to cap against. |
| A7 synthesized music, no chart songs | PASS | music.py and musicstyles.py build every layer from sine, FM, Karplus-Strong, saw/triangle and noise. musicstyles.py reads no files. music.py reads only bridge/warpmap.json, vo_final.wav and its words file. bed_music equals the musopt/house render (r = 1.0000). |
| V1 voice id and model | PASS (record only) | script.md: "Voice: ElevenLabs Drew (q0IMILNRPxOgtBTS4taI), model eleven_v4", take 3. The generation id FJk7q2sjipyu8ziwxArn appears **nowhere in script.md** (grep found 0 hits); it is only in the verifier prompt. I did not query ElevenLabs. |
| V2 open tag, no soft tags | PASS | Tags in script.md: `[energetic, fast-paced, playful storytelling]`, [mocking], [fast-paced], [excited], [deadpan], [fast-paced], [impressed]. None is warm, cozy, soft, gentle or intrigued. |
| V3 pace 3.4-4.1 w/s | PASS (marginal); the script count is under | **Rick's method:** faster-whisper on vo_final gives 185 tokens / 54.18 s = **3.415** (3.437 to the last onset). On mix.wav it gives 185 / 54.28 = 3.408. The builder's words file gives 186 / 54.18 = 3.433. **Script word count:** 183 (my count of the tagged text minus tags) / 54.18 = **3.378, under 3.4**. |
| V4 <= 3 gaps > 0.8 s, none > 1.2 s | PASS | Whisper word gaps: max 0.54 s (NBC, -> 94) in vo_final and 0.44 s in the mix. **0 gaps over 0.8 s.** By energy (10 ms frames > -45 dBFS) the longest pause inside the speech is 0.16 s, at mix 32.1 s. |
| V5 first word <= 0.2 s in the mix | PASS | VO energy onset (> -40 dBFS, 5 ms frames) at **0.130 s** mix time. |
| V6 only silence trimmed | PASS | trim (audio3): sample-level > -40 dBFS time is 42.47 s in raw and 42.47 s in trim. gapcut4 (trim -> final), 10 ms frames: voice (> -35 dBFS, < 50 % above 4 kHz) **40.49 -> 40.49 s**; sibilant 6.41 -> 6.40 s (one 10 ms frame); > -40 dBFS frames 48.56 -> 48.35 s (breath frames). Duration drops 58.334 -> 54.464 s, which is the 3.87 s the gap log records. Whisper hears every word, including "champs," "bucks," "seats." and "next,". |
| R01 not slower than 3.4 w/s | PASS (marginal) | 3.415 by Rick's method; 3.378 by script count. |
| R02 not 15-16 gaps > 0.8 s | PASS | 0 gaps over 0.8 s. |
| R03 no soft tags, LRA ok | PASS | No soft tags; LRA 2.2 LU. |
| MUST-HAVE (1), VO pace part | PASS (marginal) | 3.415 w/s by Rick's method (script count 3.378). |
| MUST-HAVE (2) music | FAIL (minor) | **Passing parts:** -14.0 LUFS; gap 14.58 / 14.8 dB (3 s mean, in range by +0.18 / +0.4); std 2.53 dB; louder into the payoff (+3.8 dB last 3 s vs first 3 s); no dip and no pumping. **Failing parts:** abs r 0.233 at 1 s against 0.15. The integrated gap of 13.89 dB is also under 14.4, so the gap passes only by the 3 s mean metric. |
| L1 clipping | PASS | No sample >= 0.999 in the wav or either mp4. The peak is the 0.78 limiter ceiling: 108 samples >= 0.776 in the wav. |
| L2 VO absent > 1.5 s where it should speak | PASS | VO energy runs from 0.12 to 54.40 s in mix time, with the longest internal pause 0.16 s. Whisper on mix.wav gets all 185 tokens. |
| L3 clicks at the gapcut joins | PASS | 34 cuts. Join times in vo_final (s, add 0.1 for the mix): 3.995, 8.985, 9.185, 9.915, 10.890, 12.085, 13.395, 13.685, 14.205, 17.335, 18.695, 19.985, 22.465, 22.605, 22.775, 23.375, 23.535, 25.225, 26.080, 29.495, 31.850, 34.475, 35.795, 39.470, 40.835, 43.245, 43.780, 45.330, 46.025, 46.465, 48.515, 49.125, 49.255, 52.515. At every join, the max sample step within +-3 ms divided by the max step within +-50 ms is <= 0.52: max 0.52 at 46.025, then 0.38 at 18.695 and 0.33 at 34.475, all others <= 0.26. So there is no step discontinuity. The > 8 kHz energy within +-5 ms of the join vs +-50 ms is <= -0.1 dB at every join (worst 34.475), so there is no HF tick. Join RMS is -36.1 to -63.2 dBFS. A whole-mix scan finds 268 steps > 0.3; all but 7 coincide with VO consonant steps, and those 7 sit on the 16th-note beat grid (kick/clap transients). |
| L4 start/end clicks | PASS | Start: the first samples are 0.0. The max step in the first 10 ms is 0.21, against a median of 0.17 (max 0.39) at the other kick onsets: it is the bed's first kick, not a click. The bed starts at full level with no fade-in (-22.7 dBFS in the first 5 ms). End: a 0.4 s fade; the last 50 ms sit at -40.2 dBFS, the last 10 ms at -51.3, and the max step in the last 10 ms is 0.0006. |
| L5 audio vs video duration | PASS | mix.wav 55.0667 s (2,643,200 samples); video 55.0667 s (1652 f); mp4 audio stream 55.066 s, start 0.000 (decodes to 55.083 with AAC padding). |
| L6 tail after the last word (<= 1.2 s) | PASS | "around." runs from 53.90 to 54.28 s in the mix (whisper). The end at 55.067 s comes 1.17 s after the onset and 0.79 s after the word ends. |

## Probe outputs and the metric behind each number (rule 322)

- **bedcheck.py -14.07.** Metric: K-weighted 3 s short-term, channels averaged, VO loudness on samples with abs > 0.003. It printed:
  - "VO speech loudness -18.0 | bed 3s mean -32.9 gap 14.8". This is the **3 s mean gap**.
  - "bed 3s range 13.4 dB".
  - "open first 3s vs median 2.1 | end last 3s vs median 7.2".
  - "bed in VO gaps minus under VO (local): 4.69 dB mean, max 4.77". This uses 400 ms windows with VO RMS < 0.01. The only such window is 54.4 s, the end-hold lift, so it is not ducking.

  Run with the stale mixlog gain (-12.47), bedcheck reports a gap of 13.2: the gap depends on which gain is right, and the stem fit says -14.0.
- **sfxcheck.py -8.11.** Metric: K-weighted 400 ms momentary SFX vs VO over -1..+2 s, with the VO zero-padded to the 55.67 s stem. Result: f10 -8.5, 123 -16.8, 372 -12.0, 642 -14.8, 719 -17.7, 937 -8.8, 1055 -12.8, 1228 -25.9, 1591 -8.5, 1608 -8.5, **SFX_WORST -8.5 PASS**.
  - COMMON.md quotes "SFX_WORST -15.0". The probe does **not** reproduce that; it gives -8.5.
- **sfxoverbed.py.** Metric: unweighted RMS, loudest 50 ms vs bed RMS over the event span, with the gains **read from mixlog.txt (stale -12.47)**. It printed: OVERBED 10:-0.4 123:2.8 372-1228:2.9 1591:2.7 1608:2.3, OVERBED_MIN -0.4.
  - This is where COMMON's "rule-319 shortfall at SFX group 10 (-0.4 dB)" comes from. "Group 10" is the event at frame 10 (the opening whistle), not the 10th group.
  - At the real bed gain (-14.07) the same metric gives 10:+1.2, 1591:+4.3, 1608:+3.9 and the rest +4.4/+4.5. So there are three real shortfalls, not one: f10 and both payoff groups, which need +6.
- **The gap metrics differ:**

  | metric | gap | against 14.4-18.6 |
  |---|---|---|
  | 3 s mean, mine | 14.58 dB | PASS |
  | 3 s mean, bedcheck | 14.8 dB | PASS |
  | integrated over the speech span, speech-only VO, mine | 13.89 dB | FAIL |
  | local, last line (52.24-54.28 s) | VO -17.0 vs bed -27.7, about 10.7 dB | not scored |

## Other defects noticed

- **Stale mixlog.txt** (Nov 22 13:24; the mix is from 20:24). It records bed gain -12.47 and under-VO 14.8, while the actual mix uses -14.07. sfxoverbed.py consumes it, so the builder's 319 report understates the payoff shortfall. (minor, process)
- **The frozen package holds the take-1 trim.** frozen_r10/audio/vo_trim.wav (63.38 s) and its trimlog are take 1; the take-3 chain lives in /root/det/audio3/. The prompt's trim log points at the wrong take. (minor, package)
- **The probes and music.py still use /root/det/audio/ paths**, not frozen_r10/audio/. The two folders are md5-identical today. (minor, package)
- **The payoff hit is inaudible as a hit.** f1608 on "turkey" is K-weighted 2.1 dB under the bed (f1591 is 1.3 dB under), so rule 188/192's "one bigger hit on the payoff" does not read. (minor; also counted in A6a)
- **The opening whistle (f10, S01) is +1.2 dB over the bed.** It is capped by rule 192 at -8.5 LU under the first VO words, so it barely clears the house kick. (minor; counted in A6a)
- **det_r10_small.mp4 true peak is -1.3 dBTP**, from AAC re-encoding at a lower bitrate. (minor; only if the small copy is posted)
- **The bed-to-VO gap margin is thin.** The bed moved from 16.7 dB under (round 3) to 14.6-14.8 under (3 s mean), and 13.9 integrated. That is still inside the owner range by the 3 s metric only. (noted under A4a)
- **script.md has no record of the music change** (0 hits for "music") and no generation id. (minor, documentation)

## Count

32 rows. The A2 row is split: PASS for the 2K file, FAIL (minor) for the small copy.
- **28 PASS:** A1, A2 (2K), A3, A4a (marginal), A4b, A4d, A4e, A5 (guidance), A5-owner, A6b, A6c, A7, V1 (record only), V2, V3 (marginal), V4, V5, V6, R01 (marginal), R02, R03, MUST-HAVE (1) (marginal), L1, L2, L3, L4, L5, L6.
- **0 FAIL (CRITICAL).**
- **4 FAIL (minor):**
  - A2 for the small copy (-1.3 dBTP);
  - A4c (abs r 0.233 at 1 s);
  - A6a rule 319 (f10 +1.2, payoff +4.3/+3.9 against +6);
  - MUST-HAVE (2) (the r metric; the gap passes on the 3 s metric only).
- **1 judgement row:** the A6 payoff conflict. The ranking is right, the payoff hit is inaudible, and it is counted in A6a.
- Round-3 FAILs: A4c **NOT FIXED** (0.4 s now within), A6a **NOT FIXED** (it moved: f937 fixed, f10 and payoff short), MUST-HAVE (2) **NOT FIXED** (minor).
