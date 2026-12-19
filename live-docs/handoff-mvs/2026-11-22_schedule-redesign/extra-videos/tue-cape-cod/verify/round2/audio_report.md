# Cape Cod round 2: audio and VO verifier (slice 4 of 5)

Inputs (read-only): /root/cc/audio/mix.wav (sha256 8b5a96e3..., 13:27), bed.wav, sfx.wav, sfx_lev.wav, sfx_lev.json, sfx_events.json, premix.wav, vo_st.wav; /root/cc/vo/vo_trim.wav (sha256 92f1ba56...), words.json, trimlog.json, vo_A_raw.mp3; /root/cc/src/mix_cc.py, music_cc.py, bedcheck_cc.py, sfxcheck_cc.py, audiometrics_cc.py; tue-cape-cod/script.md; master guide (sha256 37670bcf... matches COMMON_r2.md); /root/cc/out/cc_r2_2k.mp4, measured after post_r2.log showed `POST_DONE /root/cc/out/cc_r2_2k.mp4` (425,886,570 bytes, 17:19). Scratch scripts only in /tmp/claude-verify-audio/.

Mix gains, rebuilt from the files: a least-squares fit of premix = VO(+0.1 s) + bed*g_b + sfx_lev*g_s gives VO 0.00 dB, bed -17.00 dB, sfx_lev +1.00 dB (residual -94.1 dBFS). This matches `mix_cc.py 16.0`: ebur128 VO stereo -16.7, bed -15.7 LUFS, so g_b = -16.7-16-(-15.7) = -17.0 and g_s = g_b+18 = +1.0. Master gain +2.55 dB, then alimiter 0.78 (95-sample latency). All "in the mix" numbers below use these gains. The probes bedcheck_cc.py / sfxcheck_cc.py differ from bedcheck.py / sfxcheck.py only in the Cape Cod paths and the 1817/30 s window (diff checked); sfxcheck_cc reads sfx_lev.wav.

## Probe output

- `bedcheck_cc.py -16.0`: `VO speech loudness -19.0 | bed 3s mean -36.0 gap 17.0` / `bed 3s range 11.6 dB` / `open first 3s vs median 4.9 (+2..+6) | end last 3s vs median 7.1 (+5..+10)` / `no VO gaps >= 400 ms ... ducking not measurable`.
- `bedcheck_cc.py -17.0` (real gain): `gap 18.0`, range 11.6, open +4.9, end +7.1.
- `sfxcheck_cc.py 1.0`: every event -8.3 to -21.5 LU vs the VO; `SFX_WORST -8.3 PASS`.
- `audiometrics_cc.py -17.0 1.0 sfx_lev.wav`: `BED_STD 3s hop 0.5 2.56`, `hop 3.0 2.81`, `GAP mean 17.02`, `R 0.2 -0.089`, `R 0.4 -0.093`, `OPEN 4.35 PAYOFF-START 2.59`, `SFX median 9.0 min 5.0 max 9.0 in8-12 15 / 19`.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| A1 loudness | PASS | mix.wav: ebur128 `I: -14.0 LUFS`, loudnorm input_i -14.08. mp4 AAC track: ebur128 `I: -14.0 LUFS`, loudnorm -14.09. Both within -14 +-0.5. |
| A2 true peak | PASS | mix.wav: ebur128 `Peak: -2.0 dBFS` (true peak), loudnorm input_tp -1.96. mp4: ebur128 -2.0, loudnorm -1.97, highest decoded sample -2.06 dBFS. Limit <= -1.9: pass. Rick -1.7 to -2.2: inside. RENDER_SPEC v1.4 G line (`true peak under -1.5 dBTP`): pass. |
| A3 LRA | PASS | mix.wav 2.7 LU (ebur128), 2.90 (loudnorm). mp4 2.7 (ebur128), 2.80 (loudnorm). Limit <= 3.2. |
| A4 bed (v1.7) | PASS | Gap: 3 s per-window mean 17.02 dB; speech loudness minus mean 3 s bed 18.04 (bedcheck at -17.0: 18.0; at -16.0: 17.0); integrated VO -19.82 vs bed -35.82 = 16.0. All in 14.4-18.6. Ducking: 400 ms K-weighted dB envelope r = -0.093, 200 ms -0.089, 100 ms -0.072, 1 s +0.095, linear RMS 400 ms -0.032, 3 s-detrended 100 ms -0.131; all \|r\| <= 0.15 (3 s envelope +0.233 is the story level ride, not a duck, and is positive). Guide-style duck depth (bed in the 21 inner 100 ms VO gaps minus bed under VO within 1.5 s, beat-length 0.652 s windows): mean +0.45 dB, median +0.5 (guide within +-1.2). Std of 3 s level: 2.56 (0.5 s hop), 2.52 (1 s hop), 2.81 (non-overlap); in 2.3-4.0. Louder into payoff: last 3 s -30.59 vs first 3 s -32.70 LUFS (+2.11); from "So Plymouth" 57.22 s: -30.35, +7.24 over the 3 s median; audiometrics PAYOFF-START +2.59. |
| A5 bed type [INFERRED] | PASS (report only) | music_cc.py: `BPM=92`, `4-bar loop = 10.4 s`, E minor, CH Em7-Cmaj7-G-D. Onset autocorrelation peak 0.650 s = 92.31 BPM (ac 0.892; 88/96/100 BPM all <= -0.008). Spectral self-similarity: 20.9 s (0.624, melody octave alternates every 4 bars), 10.4 s (0.498) = 16 beats at 92 = 10.435 s, inside 6-11. Energy: first 0.5 s +5.33 dB over the 3 s median, first 3 s +4.89; last 1 s +5.87, last 3 s +7.00. Bed present from sample 0. Under 250 Hz 62.4 %, above 4 kHz 0.39 % (guide 55-70 % / < 4 %). Round-1 stale header ("D-minor ... 96 BPM") is fixed. |
| A6 SFX over bed | **FAIL** | Loudest 50 ms of each of 19 event groups vs bed RMS across its span, mix units: median +9.0, range +5.0 to +9.0. **15 of 19 in 8-12 dB.** Out: f92 +7.7, f300 +7.7, f936 +5.0, payoff whoosh f1772 +7.0. Payoff ding f1793 +8.1 (in range only against the stop-time dipped bed, see notes; vs bed with 0.5 s context it is +2.3). Rule 319 (>= +4, payoff >= +6) holds on the span method: 19/19 >= +4, f1772 +7.0, f1793 +8.1. Cause in mix_cc.py: rule 192 cap ("cap each event so its loudest 400 ms ... stays >= 8.3 LU under the VO"): f92, f300, f818, f936, f1772, f1793 all sit at the -8.3 LU cap in sfxcheck. Rule 192 holds (SFX_WORST -8.3). Scorecard A6 has no C flag: not critical. |
| A7 original music | PASS | music_cc.py line 1: "all synthesized here, nothing licensed". The only file I/O is json.dump (line 153) and wave.open 'wb' (line 156); grep for open/read/load/.mp3/.wav finds no audio read. Instruments: numpy sine mallets, Karplus-Strong plucks, sine sub bass, noise hats, sine-sweep kick, triangle pad. No chart song. |
| V1 voice/model | PASS | script.md: "ElevenLabs Drew `q0IMILNRPxOgtBTS4taI`, eleven_v4, one generation (flow `Ld5gVQ2Oo2WCORoYM5uQ`, generation `fjwuPUU80W2wFEs3U8wV`)." vo_trim.wav and vo_A_raw.mp3 unchanged since 07:38 (round 1 confirmed model_id eleven_v4 on the live flow). Voice id is from the written record only. |
| V2 tags | PASS | script.md Delivery tags: Opening `[energetic, playful storytelling] [talking fast]`, then [amused], [brisk], [curious, building excitement], [impressed]. grep -i "warm\|cozy\|soft" on script.md: no match. |
| V3 pace | PASS | 208 words, first start 0.00, last end 60.00 s: 3.467 w/s (3.445 over the 60.378 s file). Range 3.4-4.1. (script.md says 3.49.) |
| V4 gaps | PASS | Gaps > 0.8 s: 0; > 1.2 s: 0. Largest 0.54 s (after "themselves.", mix 18.94 s), 0.42 ("Cod.", 12.96), 0.38 ("shore,", 34.44). Longest VO stretch under peak-40 dB: 0.24 s. |
| V5 first word | PASS | words.json word 1 `["America's", 0.0, 0.54]` -> 0.10 s in the mix. VO energy: first 20 ms frame above peak-40 dB at 0.02 s in vo_trim, 0.12 s in the mix. Limit <= 0.2. |
| V6 trim only | PASS | 229 voiced 0.25 s chunks of vo_trim aligned into vo_A_raw.mp3: median norm-corr 1.000. The raw-minus-trim offset is constant inside segments (max drift 0.04 ms) and steps 16 times, each step = logged cut minus 0.14 s (e.g. 0.394->0.2544, 0.156->0.0162, 0.465->0.3248), final offset 3.3816 s = log `removed_s 3.382`. Logged regions in the raw take: RMS -70.5 to -60.9 dBFS. Log voiced_src = voiced_dst = 42.139. No stretch, no uniform speed change. |
| R01 (pace not repeated) | PASS | 3.467 w/s, not 2.54-2.66. |
| R02 (gaps not repeated) | PASS | 0 gaps > 0.8 s, max 0.54 s (not 15-16 gaps, max 1.5-1.66). |
| R03 (soft tags/LRA not repeated) | PASS | No [warm]/[cozy]/[soft]/[intrigued] tags; LRA 2.7 LU (not 4.7). |
| Rule 324 VO pace gate | PASS (rule text not found) | grep "324" in RULES_CONSOLIDATED.md (409 lines, last rule 322), RULES_CLONE_v2.md, RENDER_SPEC_v1.5.md, BRIEF_tue-cape-cod.md, script.md, FINDINGS.md: no match. Scored as the VO pace gate 3.4-4.1 w/s: 3.467. |
| Owner brief (house/garage, punchy bass, VO clean, smooth bed, no pumping) | PASS (note) | Kick every beat (four-on-the-floor), swung 16th hats (+35 ms), sub bass with octave pops on the "and"s, mallet + pluck melody, pad; 62.4 % energy < 250 Hz. VO clean: fit gain 0.00 dB, residual -94 dBFS, mix_cc.py applies only resample, mono-to-stereo pan and 100 ms delay. No sidechain; static tanh bus; |r| <= 0.131 at 0.1-0.4 s envelopes (no pumping). Note: one 12 dB, 0.36 s bed "stop-time" at 59.74-60.10 s under the last word "first." (see notes) — an ear check is advised. Conflict kept from round 1: "smooth constant bed" vs must-have std 2.3-4.0; the must-have is met. |
| Owner must-have 2: Music bed | PASS | Gap 17.02 (3 s) / 16.0 (integrated) in 14.4-18.6; mix -14.0 / mp4 -14.0 LUFS; no ducking (\|r\| 0.093 at 400 ms, duck depth +0.45 dB); std 2.56 / 2.81; louder into payoff (+2.11 dB last 3 s vs first 3 s, +7.0 vs median). |
| Listen-proxy: clipping | PASS | mix.wav max 0.7800 (-2.16 dBFS), 0 samples >= 0.999, 414 samples on the limiter ceiling. mp4 decoded max 0.7893 (-2.06 dBFS), 0 samples >= 0.999. |
| Listen-proxy: VO-absent > 1.5 s | PASS | Longest VO quiet run 0.24 s (at 13.02, 19.12, 39.12 s in the VO). Words span 0.10-60.10 s of a 60.567 s video. |
| Listen-proxy: clicks first/last 20 ms | PASS (note) | mix first sample 0.0000; first-20 ms largest step 0.0525 at sample 100 (kick onset after the limiter delay; file median step 0.0061, p99.9 0.24). Last 20 ms: largest step 0.0033, last sample 0.0173 (-35 dBFS, no fade, as the spec says "no fade"). mp4: first-20 ms largest step 0.0503; decoded padding after the mix end peaks at 0.0002. |
| Listen-proxy: audio vs video duration | PASS | mix.wav 2,907,200 samples = 60.56667 s = 1817/30. mp4: video 60.566667 s, nb_frames 1817; AAC 48 kHz stereo, 60.566 s, start 0.000 (decoded with priming/padding 60.587 s). mp4 audio vs mix.wav: lag 0 samples, gain -0.009 dB, residual -40.8 dB (AAC). |

**Count: 23 rows. 22 PASS, 1 FAIL** (A6, not critical). No [C] fail.

## Round-1 FAILs in round 2

- A4 bed (round 1 [C]): **fixed.** Std 2.24 -> 2.56 (0.5 s hop), 2.44 -> 2.81 (non-overlap); r at 400 ms -0.163 -> -0.093, at 200 ms -0.157 -> -0.089.
- Owner must-have 2 (round 1 [C]): **fixed** (same numbers).
- A6 SFX over bed: **partly fixed, still FAIL.** 0/19 -> 15/19 in 8-12 dB; median +4.0 -> +9.0; worst -2.06 -> +5.0. Payoff ding f1793 -2.1 -> +8.1 (but see stop-time note).

## Other defects and notes

1. **Payoff stop-time (music_cc.py "cc r2: stop-time").** The bed drops 12 dB with 40 ms ramps at 59.74-60.10 s, exactly under the final VO word "first." (words.json 59.68-60.00 s, +0.1 = 59.78-60.10) and the payoff ding f1793. 200 ms bed levels across 58.6-60.56 s: -27.1, -29.1, -34.3, -30.2, -30.0, -29.2, **-42.2**, -28.9, -32.1 LUFS. It is 0.6 % of the runtime (guide: Rick's bed is 12 dB under its level 0.6-2.3 % of the time), so it is not scored as ducking, but it is a bed dip under a VO word at the payoff and an audible hole is possible. The ding reaches +8.1 over the bed only because of this dip; vs bed with 0.5 s of context it is +2.3.
2. **Metric-fitted level map.** music_cc.py MAP comment: "map times/levels searched so |r| VO vs bed <= 0.15 at 0.2-0.5 s windows". The r values pass at 0.1-0.4 s and on linear RMS too, and the beat-window duck depth is +0.45 dB, so this looks robust, but the bed map was tuned to the test.
3. Louder into the payoff is only +2.1 dB vs the first 3 s (round 1: +7.4), because round 2 lifts the open by +3 to +5 dB (open +4.9 vs median, bedcheck +2..+6). Against the median it is +7.0 (guide inferred +3 to +10).
4. K-weighted 400 ms SFX-over-bed (alternative metric): median +4.8 dB, only 1/19 in 8-12. The scorecard metric (50 ms peak vs span RMS) is the one scored above.
5. bedcheck at the prompt value -16.0 prints `gap 17.0`, at the real gain -17.0 `gap 18.0`; both inside the v1.7 14.4-18.6 (the probe's printed "rule 243: 14.5-17" label is the old range).
6. words.json word 11 `['You', 4.02, 4.02]` has zero length (unchanged from round 1).
7. Process note: post_r2.log contains many ffmpeg reader `Broken pipe` / `Error muxing a packet` lines, and a kernel OOM kill happened during the wait; the final mp4 still has 1817 video frames and an audio track identical to mix.wav (lag 0, residual -40.8 dB). POST_DONE arrived at about 17:19, about 60 min after the wait began (10 min past the 50 min guard).
