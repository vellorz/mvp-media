# Detroit round 2: audio and voice-over verifier (slice 5 of 6)

I read the inputs only and changed none of them. Every number below comes from my own runs, made in my scratchpad:
- ffmpeg ebur128 and loudnorm;
- numpy/scipy scripts on the stems;
- faster-whisper small.en on vo_final.wav and on mix.wav;
- a read-only re-run of gapcut3's cut selection, which reproduces vo_final.wav exactly (max abs difference 1.2e-7, same length of 2,606,377 samples);
- the builder probes bedcheck.py, sfxcheck.py and sfxoverbed.py.

**Stem alignment.** The /root/det/audio/ files the probes read are md5-identical to /root/det/frozen_r2/audio/. A least-squares fit gives mix.wav = 1.45 dB x (VO delayed 0.1 s + bed x -12.47 dB + SFX x -8.11 dB), shifted 95 samples (the 2 ms limiter delay). The residual is -30.1 dB, so the stems stand in for the mix.

**VO source.** The source of audio_r2/vo_final.wav is /root/det/audio3/vo_trim.wav (58.334 s). Its length minus the gaplog's 3.92 s, minus 23 crossfades of 5 ms, gives exactly the 54.300 s of vo_final.

## Round-1 FAILs re-checked

| R1 FAIL | Now | New evidence |
|---|---|---|
| A4 bed std 1.91 dB | **FIXED** | 3 s bed std is 3.23 dB (hop 0.5 s), 3.24 (hop 0.1 s) and 3.20 over the VO span. |
| A4 abs r > 0.15 (minor) | **NOT FIXED (partly)** | r = -0.109 (0.1 s windows) and -0.106 (0.4 s) pass. r = -0.221 (1 s) still fails. |
| A6a rule 319 | **FIXED (marginal)** | 11 events at +4.50 dB. Payoff events: f1586 at **+5.95**, f1602 at +6.00. |
| A6c horn, chalk, density | **FIXED on content**, density still high | horn(), chalk() and ring() are defined but no longer in EV. 13 event groups remain (see A6c). |
| V6 voiced speech cut | **NOT FIXED (new form)** | Periodic voicing is now kept. But 8+ joins cut word-final sibilants instead (see V6). |
| MUST-HAVE (2) bed std | std FIXED, row still FAILS | New payoff bed dip (see A4d). |
| L4 abrupt end | **NOT FIXED** (worse) | The last 50 ms of mix.wav sit at -15.7 dBFS (round 1: -26.4). |
| L6 tail 1.51 s | **FIXED** | The video ends 1.14 s after the last word start (0.80 s after its end). |

## Result table

| ID | PASS/FAIL (CRITICAL/minor) | measured evidence |
|---|---|---|
| A1 -14 LUFS +-0.5 | PASS | ebur128 I = -14.0 LUFS on mix.wav and on the mp4 AAC track. loudnorm gives -14.1 on both. |
| A2 TP <= -2 dBTP (+0.1) | PASS | ebur128 true peak -2.0 dBTP on both, loudnorm -2.0 on both. Sample peak 0.7800 = -2.16 dBFS (wav) and -2.10 dBFS (mp4). |
| A3 LRA <= 3.2 | PASS | ebur128 LRA 2.4 LU on both. loudnorm gives 2.1 (wav) and 2.2 (mp4). |
| A4a gap 14.4-18.6 dB | PASS | 3 s-mean metric, mine (K-weighted, VO speech-only, windowed, hop 0.5 s, n=104): 17.01 dB, range 9.7-24.1. bedcheck.py's 3 s-mean metric: 17.0. Gated integrated (mine): 14.97. mix.py target in the mixlog: 14.8. |
| A4b bed std 2.3-4.0 | PASS | 3 s windows: 3.23 (hop 0.5 s), 3.24 (hop 0.1 s), 3.20 (VO span only). Bed+SFX: 3.33. 3 s range 12.7 dB. |
| A4c no ducking, abs r <= 0.15 | FAIL (minor) | Envelope correlation (K-weighted dB), VO vs bed, over the VO span: -0.109 (0.1 s windows), -0.106 (0.4 s), **-0.221 (1 s)**. Whole file: -0.264, -0.287 and -0.223. Ducking depth: 14 VO-inactive 100 ms windows sit +0.58 dB above the bed under the words within +-1 s (no gap lift on average). |
| A4d no ducking or pumping (owner: smooth constant bed) | **FAIL (CRITICAL)** | sfxlevel.py dipped the bed under SFX events: bed.wav vs bed_pre.wav is -2.45 dB at 30.9-31.7 s (f935) and **-6.26 dB at 52.6-53.95 s** (f1586/f1602, payoff). The dip is under the VO line "country plans its turkey". The script caps this at 4 dB; 6 iterations compounded it to 6.26. 0.5 s bed levels: -28.3 (52.0 s), -34.1, **-36.3 (53.0)**, -30.5, -27.5 (54.0), -21.7 (54.5). That is an 8 dB drop, then a 14.6 dB rise within 1.5 s: a duck-and-swell, right on the punchline. |
| A4e bed louder into the payoff than at the start | PASS (with note) | Bed first 3 s -31.66, last 3 s -27.58. First 10 s of speech -34.95, last 10 s of speech -30.18. But over "turkey around." (53.40-54.10) the bed is -31.1, only 0.5 dB above the opening. At 53.0 s it is 4.6 dB below the opening, because of the A4d dip. The lift comes only after the last word. |
| A5 minor loop bed 80-100 BPM, loop 6-11 s [INFERRED] | PASS (guidance) | music.py: E minor, Em7-Cmaj7-Gmaj7-D7, BPM=92. Measured tempo 92.3 BPM (onset autocorrelation, period 0.650 s). Spectral self-similarity peaks at 10.38 s (4 bars) and 20.87 s (8 bars). Owner brief: sub bass with octave pops, swung garage hats, mallet/pluck melody (melodic house/garage, present). The kick is a "pulse, not a thump": not punchy (note). |
| A6a rule 319 >= +4 over local bed, payoff >= +6 | FAIL (minor, [G]) | sfxoverbed.py (unweighted RMS, loudest 50 ms vs bed RMS over the span, gains from mixlog): OVERBED_MIN 4.5. To 2 decimals (mine, same metric): 11 events at 4.50. **f1586 (payoff whoosh) at 5.95, 0.05 dB under +6.** f1602 at 6.00. These levels were reached only with the A4d bed dip. |
| A6b rule 192 >= 8 LU under VO | PASS | sfxcheck.py -8.11 (K-weighted 400 ms momentary vs VO over -1..+2 s): SFX_WORST -8.5 PASS. Worst events f935, f1586 and f1602 at -8.5. Next: f268 -11.1, f10 -11.7. |
| A6c rule 192 [C] content and density | FAIL (minor) | Content is fixed. No horn, chalk or ring in EV. Every sound is low-passed 0.9-2.6 kHz; the whistle is 1.8 kHz, low-passed 2.4 kHz. The roars are 0.8 and 0.9 s, not a continuous bed. Density: sfx_events.json has **13 groups** (15 onsets) in 54.9 s = **14.2 per minute**, against "about 10-12". The change note says "11 groups"; that is wrong. f632 and f641 are 9 f apart, so they form two groups. |
| A6 payoff conflict (~53.5 s), judged | Rule 192 is held, but the resolution is wrong | Both numbers now hold: f1602 is -8.5 LU under the VO and +6.0 over the bed. That was bought with a 6.3 dB bed dip under the payoff line (A4d), which breaks the owner brief ("smooth constant bed, no pumping"). The owner brief and rule 188 [C] outrank 319 [G]. Fixes: drop the bed dip and accept the payoff at about +4 to +5 (a 319 minor), or move the hit to after "around." (54.0 s) and start the +9 lift on the hit. |
| A7 synthesized, no chart songs | PASS | Every part in music.py is synthesized (sine, Karplus-Strong, triangle pad, noise). Its only reads are vo_final.wav (for gating), its words file and warpmap.json. |
| V1 Drew q0IMILNRPxOgtBTS4taI, eleven_v4 | PASS (from the record only) | script.md line 10: "Voice: ElevenLabs Drew (q0IMILNRPxOgtBTS4taI), model eleven_v4 ... Take 3". I could not query generation FJk7q2sjipyu8ziwxArn directly. |
| V2 open tag, no soft tags | PASS | The opening tag is `[energetic, fast-paced, playful storytelling]`. The others are [mocking], [fast-paced], [excited], [deadpan], [fast-paced] and [impressed]. None is warm, cozy, soft or intrigued. |
| V3 pace 3.4-4.1 w/s | PASS (marginal) | Rick's method (whisper tokens / speech span): my faster-whisper run gives 184 / 54.00 s = **3.407**, the same as the builder's words file. Script word count: 183 / 54.00 = **3.389, under 3.4** (3.41 if the span ends at the last onset, 53.66). Margin +0.007. |
| V4 <= 3 gaps > 0.8 s, none > 1.2 s | PASS | Largest whisper word gap is 0.54 s (NBC → 94). Energy-based (< -45 dBFS, 10 ms frames): longest pause 0.16 s at mix 9.87 s. 0 gaps over 0.8 s. |
| V5 first word <= 0.2 s in the mix | PASS | The first word is at 0.00 s in vo_final, plus the 0.1 s delay. VO energy onset (> -40 dBFS) in mix time: 0.130 s. |
| V6 only silence trimmed | **FAIL (CRITICAL)** | trim.py is clean: > -40 dBFS duration 48.58 s raw vs 48.56 s trim. gapcut3 is not. voicedmap's periodic-voicing count is kept (39.11 → 39.18 s), but > -40 dBFS duration falls 48.56 → **47.69 s (-0.87 s)** and > -50 dBFS falls 52.81 → 51.09 s. voicedmap counts zcr >= 0.12 as "unvoiced", so sibilants are cut as if they were silence. Removed segments with centroid 4.9-7.1 kHz and 88-95 % of their energy above 4 kHz, at -25 to -32 dBFS RMS (peaks -20.5 to -25 dBFS): cut 1 "lost." (0.43 s removed, sibilant 0.18 → 0.03 s), cut 3 "bucks," (0.08 → 0.00), cut 4 "Lions." (0.37 s removed, 0.09 → 0.00), cut 7 "seats.", cut 11 "champs," (0.12 → 0.06), cut 14 "coast,", cut 18 "lost,", cut 22 "next,". Cuts 5 "was," and 9 "eat!" are partial. Audible proof: whisper heard "champs," on vo_trim and hears "**champ**," on vo_final and on the mix. |
| R01 not slower than 3.4 w/s | PASS (marginal) | 3.407 w/s by Rick's method (script count 3.389). |
| R02 not 15-16 gaps > 0.8 s | PASS | 0 gaps over 0.8 s; max word gap 0.54 s. |
| R03 no soft tags, LRA ok | PASS | No soft tags. LRA 2.4 LU. |
| MUST-HAVE (1), VO pace part | PASS (marginal) | 3.407 w/s (script count 3.389). |
| MUST-HAVE (2) music | **FAIL (CRITICAL)** | Passing parts: -14.0 LUFS; gap 17.0 dB (3 s mean) / 14.97 (integrated); std 3.23 dB; louder at the end (+4.1 dB, last 3 s vs first 3 s). Failing part, "no ducking": the 6.26 dB bed dip under the payoff line (A4d), and abs r 0.22 at 1 s windows. |
| L1 clipping | PASS | No sample at or above 0.999 in the wav or the mp4. The peak is the 0.78 limiter ceiling: 242 samples within 0.5 % of it in the wav, 12 in the mp4. |
| L2 VO absent > 1.5 s where it should speak | PASS | The longest VO pause inside the speech is 0.16 s. VO energy runs from 0.13 to 54.24 s, and the script ends there. |
| L3 clicks at the gapcut joins | FAIL (minor) | The gap log has 25 pauses: 23 were cut, and 2 had "no silent room" (11.36, 51.12). Join output times (s, add 0.1 for the mix): 3.780, 4.565, 9.680, 11.925, 12.520, 14.135, 17.200, 18.525, 19.745, 22.265, 23.170, 26.015, 29.430, 31.645, 34.395, 35.725, 39.380, 40.645, 43.070, 43.655, 45.220, 45.820, 48.320. Every join has a 5 ms crossfade. No join has a sample step above the largest step in the +-50 ms around it (ratio <= 1.0), so there is no digital click. But > 8 kHz energy at the join sits above its surround by **+14.2 dB at 23.170 ("champs")**, **+14.9 at 45.820 ("next")** and +5.7 at 9.680 ("bucks"); 12 other joins are -45.1 to +3.8 dB. The 5 ms fade cuts a sibilant off: a hard "s" chop, which is the audible side of V6. |
| L4 start/end clicks | FAIL (minor) | Start: the first sample is 0. The max step in the first 10 ms is 0.076 (a 2 ms kick attack), so no click. End: no fade. mix.wav's last 50 ms are at **-15.7 dBFS** (last sample -0.020) because the +9 lift holds to the last frame. In the mp4, the last 50 ms are at -16.9 dBFS, and the last 10 ms (AAC padding) at -69.9. A loud chop, audible on a loop. |
| L5 audio vs video duration | PASS | mix.wav 54.900 s (2,635,200 samples). Video 54.900 s (1647 f). mp4 audio stream 54.900 s (decodes to 54.912 with AAC padding). |
| L6 tail after the last word (guide a19, <= 1.2 s) | PASS | Last word "around." starts at 53.76 and ends at 54.10 in mix time. The end is 54.90: 1.14 s after the start, 0.80 s after the end, 0.66 s after VO energy ends. |

## Probe outputs and the metric behind each number (rule 322)
- **bedcheck.py -12.47.** Metric: 3 s short-term, K-weighted, channels averaged; VO loudness taken on samples where abs(v) > 0.003. It printed:
  - "VO speech loudness -18.0, bed 3 s mean -35.0, gap 17.0 (rule 243: 14.5-17)". This is the 3 s-mean gap.
  - "bed 3 s range 14.2 dB" (hop 1 s).
  - "open first 3 s vs median 3.6; end last 3 s vs median 8.2".
  - "**bed in VO gaps minus under VO 8.22 dB mean, max 8.36**". This is **not ducking**. The only 400 ms window below 0.01 VO RMS is at 54.4 s, which is the end hold after the last word, where the +9 payoff lift plays. gapcut3 left no 400 ms pause inside the speech. bedcheck prints no std, so the std figures above are mine.
- **sfxcheck.py -8.11.** Metric: K-weighted 400 ms momentary loudness of the SFX vs the VO over -1..+2 s. Result: SFX_WORST -8.5 PASS. Its default gain argument (-14.56) is stale, so always pass the mixlog gain.
- **sfxoverbed.py.** Metric: unweighted RMS, loudest 50 ms vs bed RMS over the event span, gains parsed from mixlog. Result: OVERBED_MIN 4.5. Per event: 10, 119, 268, 367, 632, 641, 716, 935, 1052, 1081 and 1223 at 4.5; 1586 at 5.9; 1602 at 6.0.
- **The gap metrics differ** (all PASS against 14.4-18.6):

  | metric | gap |
  |---|---|
  | 3 s mean, mine | 17.01 dB |
  | bedcheck 3 s mean | 17.0 dB |
  | gated integrated, mine | 14.97 dB |
  | mix.py integrated target | 14.8 dB |
  | local, over "turkey around." | 10.2 dB |

## Other defects noticed
- /root/det/frozen_r2/audio/vo_raw.mp3 (66.35 s) and vo_trim.wav (63.38 s) are an older take, not the take-3 source of vo_final. The real source is /root/det/audio3/vo_raw.mp3 (59.87 s) and /root/det/audio3/vo_trim.wav (58.33 s). The frozen package does not hold the VO source it claims.
- sfxlevel.py's "max 4 dB" bed dip is applied once per iteration, 6 iterations, so it compounds to 6.26 dB.
- bedcheck.py, sfxcheck.py and sfxoverbed.py read /root/det/audio/, not frozen_r2/audio/. They are md5-identical today, but the frozen probes are not self-contained.
- gapcut3/voicedmap: "zcr >= 0.12 = unvoiced" treats fricatives (s, z, st, ts, xt) as removable silence. The fix is to class a frame as silence only by level (for example rms <= -45 dBFS), or to exclude high-centroid frames.

## Count
31 rows:
- **22 PASS:** A1, A2, A3, A4a, A4b, A4e, A5 (guidance), A6b, A7, V1 (from the record only), V2, V3 (marginal), V4, V5, R01, R02, R03, MUST-HAVE (1), L1, L2, L5, L6.
- **3 FAIL (CRITICAL):** A4d payoff bed dip/pumping, V6 sibilants cut at gapcut joins, MUST-HAVE (2) (no-ducking part).
- **5 FAIL (minor):** A4c abs r 0.22 at 1 s, A6a f1586 +5.95 < +6, A6c density 14.2/min, L3 sibilant chops at joins, L4 loud end chop.
- **1 judgement row:** the A6 payoff conflict. Rule 192 is held, but by a bed dip that breaks the owner brief.
