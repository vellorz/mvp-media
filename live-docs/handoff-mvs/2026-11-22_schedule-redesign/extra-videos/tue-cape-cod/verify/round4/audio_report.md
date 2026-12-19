# Cape Cod round 4: audio and VO verifier (slice 4 of 5)

Every number below comes from my own measurements in this run (Nov 23 2026). My scratch scripts are in /tmp/claude-verify-audio-r4/s/:
- m1.py: mix fit, bed metrics, clipping and clicks, mp4 vs mix.
- m1b.py: limiter lag and master gain.
- m2.py: V6 alignment, VO quiet runs, bed tempo and loop.
- m3.py: frame difference at the SFX frames, r4 vs r3.

I changed no input file. I opened no blend, because no audio check needs one.

## Inputs and state

- **Video:** /root/cc/out/cc_r4_2k.mp4, 427,627,918 bytes, dated 05:58 Nov 23.
  - Video: h264, 1817 frames, 30 fps, 60.566667 s.
  - Audio: AAC, 48 kHz, stereo, 60.566 s, start 0.000.
- **Audio is unchanged since round 2 (confirmed):**
  - mix.wav sha256 8b5a96e3..., the same hash as rounds 2 and 3. Dated 13:27 Nov 22.
  - vo_trim.wav sha256 92f1ba56..., the same. Dated 07:38 Nov 22.
  - bed.wav sha256 7a81f54c... and sfx_lev.wav sha256 dff1857a..., dated 13:27.
  - mix_cc.py (13:26) and music_cc.py (13:27) are older than mix.wav.
- **Master guide.** The sha256 is now 4c68f196..., at v1.20 (be.12 dated Nov 23, 12:15 AM CT).
  - `head -c 155356 | sha256sum` = 37670bcf3b3f..., so the v1.7 text is unchanged byte for byte. I scored against v1.7.
  - The appended text (v1.8 to v1.20) adds no audio or music change except bd (rules 323-325) and bg (rule 328, music options).
- **Mix gains, rebuilt from the files.**
  - A least-squares fit of premix = VO(+0.1 s) + g_b·bed + g_s·sfx_lev (channels averaged) gives VO -0.00 dB, bed -17.00 dB and sfx_lev +1.00 dB. The residual is -101.1 dBFS.
  - The master gain is +2.58 dB. The limiter adds a lag of 95 samples (2.0 ms).
  - This matches `mix_cc.py 16.0`.

## Probe output (run in this session)

- **`bedcheck_cc.py -16.0`:**
  - `VO speech loudness -19.0 | bed 3s mean -36.0 gap 17.0`
  - `bed 3s range 11.6 dB`
  - `open first 3s vs median 4.9 (+2..+6) | end last 3s vs median 7.1 (+5..+10)`
  - `no VO gaps >= 400 ms below 0.01 RMS: ducking not measurable`
- **`bedcheck_cc.py -17.0` (the real bed gain):** `gap 18.0`, range 11.6, open +4.9, end +7.1.
- **`sfxcheck_cc.py 1.0`:**
  - Every event sits 8.3 to 21.5 LU under the VO.
  - f92, f300, f818, f936, f1772 and f1793 are exactly at -8.3.
  - Output: `SFX_WORST -8.3 PASS`.
- **`audiometrics_cc.py -17.0 1.0 sfx_lev.wav`:**
  - `BED_STD 3s hop 0.5 2.56`, `hop 3.0 2.81`
  - `GAP mean 17.02`
  - `R 0.2 -0.089`, `R 0.4 -0.093`
  - `OPEN 4.35 PAYOFF-START 2.59`
  - `SFX median 9.0 min 5.0 max 9.0 in8-12 15 / 19`
- **Probe paths:**
  - bedcheck_cc.py and sfxcheck_cc.py differ from bedcheck.py and sfxcheck.py only in the Cape Cod paths and the 1817/30 s window. I checked with diff.
  - Both probes average the stereo channels.
  - audiometrics_cc.py reads channel 0 only. My m1.py averages the channels and gets the same numbers.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| A1 loudness | PASS | **mix.wav:** ebur128 `I: -14.0 LUFS`; loudnorm input_i -14.08. **mp4 track:** ebur128 `I: -14.0 LUFS`; loudnorm -14.09. Both are inside -14 +-0.5. |
| A2 true peak | PASS | **mix.wav:** ebur128 (peak=true) `Peak: -2.0 dBFS`; loudnorm input_tp -1.96. **mp4:** -2.0 / -1.97. Limit <= -1.9 (-2 plus the 0.1 tolerance): pass. Rick -1.7 to -2.2: inside. RENDER_SPEC v1.4 G ("true peak under -1.5 dBTP"): pass. RENDER_SPEC v1.4 E ("-1.9 to -2.2 dBTP"): inside. |
| A3 LRA | PASS | **mix.wav:** 2.7 LU (ebur128), 2.90 (loudnorm). **mp4:** 2.7 / 2.80. Limit <= 3.2. |
| A4 bed (v1.7) | PASS | **Gap**, mean over 3 s windows: 17.02 dB (0.5 s hop), 17.03 (1 s hop), 16.97 (3 s hop); all inside 14.4-18.6. Integrated, voiced VO -18.97 vs bed -35.82. bedcheck reads 17.0 at -16 and 18.0 at -17. **Ducking:** dB envelope r = -0.072 (0.1 s), -0.089 (0.2 s), -0.093 (0.4 s), +0.095 (1 s); all \|r\| <= 0.15. **Std of the 3 s level:** 2.56 / 2.52 / 2.81; inside 2.3-4.0. **Louder into the payoff:** last 3 s -30.59 vs first 3 s -32.70 LUFS (+2.11). Last 3 s vs the 3 s median: +7.00. 5 s blocks run -33.9, -35.4, -38.3 ... -36.0, -31.1; the last block is the loudest. **Spec conflict:** scorecard A4 says "~20 dB under (17-23), constant". The v1.7 / clone music finding wins, as the prompt says. |
| A5 bed type [INFERRED] | PASS (report only) | **Source:** music_cc.py line 2: "loop-based E-minor garage bed, 92 BPM, 4-bar loop = 10.4 s". **Tempo:** onset autocorrelation peaks at 0.650 s = 92.3 BPM (ac 0.617); 80/84/88/96/100/120/128 BPM all read <= -0.025. **Loop:** spectral self-similarity peaks at 10.5 s (0.849) and 20.75 s (0.829); 10.4-10.5 s is inside 6-11. **Key:** E minor (source). **Energy:** first 0.5 s +5.33 dB over the 3 s median; last 1 s +5.87. **Spectrum:** 62.3 % of energy under 250 Hz, 0.39 % above 4 kHz. |
| A6 SFX over bed | **FAIL** (not [C]) | Measured as the loudest 50 ms of each of 19 event groups vs the bed RMS across the group's span, in mix units (audiometrics). **Result:** median +9.0, range +5.0 to +9.0. **15/19 in 8-12.** **Out:** f92 +7.7, f300 +7.7, f936 +5.0, payoff whoosh f1772 +7.0. The payoff ding f1793 (+8.1) only clears 8 because the 12 dB stop-time dip sits under it (bed 200 ms -42.2 LUFS vs -29 to -30 around it). **Cause:** mix_cc.py caps every event at 8.3 LU under the VO (rule 192 wins: sfxcheck `SFX_WORST -8.3 PASS`). Scorecard A6 has no C flag. |
| A7 original music | PASS | **Source:** music_cc.py line 1: "all synthesized here, nothing licensed". **File I/O:** grep shows only `json.dump(... 'w')` (line 153) and `wave.open(path,'wb')` (line 156); the script reads no audio file. **Instruments:** synth mallets, plucks, sub bass, noise hats and synthesized SFX. No chart song. |
| V1 voice/model [C] | PASS | script.md line 8: "ElevenLabs Drew `q0IMILNRPxOgtBTS4taI`, eleven_v4, one generation (flow `Ld5gVQ2Oo2WCORoYM5uQ`, generation `fjwuPUU80W2wFEs3U8wV`)." This comes from the written record only; I did not query the live flow. The VO files are unchanged since 07:38 Nov 22. |
| V2 tags | PASS | script.md line 23: Opening `[energetic, playful storytelling] [talking fast]`. Lines 24-27: [amused], [brisk], [curious, building excitement], [impressed]. `grep -c -iE "warm\|cozy\|soft"` on script.md returns 0. |
| V3 pace [C] | PASS | 208 words, from 0.00 to 60.00 s (words.json): **3.467 w/s**. Range 3.4-4.1. |
| V4 gaps [C] | PASS | Gaps > 0.8 s: **0**. Gaps > 1.2 s: **0**. Largest gaps (mix time): 0.54 s after "themselves." (18.94 s), 0.42 s after "Cod." (12.96), 0.38 s after "shore," (34.44). |
| V5 first word | PASS | words.json word 1 `["America's", 0.0, 0.54]` lands at 0.10 s in the mix (+2 ms limiter lag). The first 20 ms VO frame above peak-40 dB is at 0.12 s of mix time. Limit <= 0.2. |
| V6 trim only | PASS | **Alignment:** 229 voiced 0.25 s chunks of vo_trim align into vo_A_raw.mp3 with median normalized correlation 1.0000 (min 0.9907). **Offsets:** 16 offset steps and constant offsets in between, so no speed change. Each step = logged cut - 0.140 s (0.394->0.2544, 0.156->0.0162, 0.308->0.1676, 0.325->0.185 ...). Final offset 3.3816 s = trimlog `removed_s 3.382`; raw 63.760 - trim 60.378 = 3.382. **Silence:** raw RMS in the 16 logged cut regions is -70.5 to -60.9 dBFS. The log reads `voiced_src = voiced_dst = 42.139`. |
| R01 [C] (pace not repeated) | PASS | 3.467 w/s, not 2.54-2.66. |
| R02 [C] (gaps not repeated) | PASS | 0 gaps > 0.8 s, max 0.54 s; not 15-16 gaps with a max of 1.5-1.66 s. |
| R03 [C] (soft tags / LRA not repeated) | PASS | No [warm]/[cozy]/[soft]/[intrigued] tags (grep 0). LRA 2.7 LU, not 4.7. |
| Rule 324 VO pace gate | PASS | Text from guide bd: "Right after recording: 3.4-4.1 words/s, at most 3 gaps over 0.8 s, none over 1.2 s, beats re-checked on real word times". **Measured:** 3.467 w/s, 0 gaps > 0.8 s. **Beats on real word times:** 9 words start before 3.0 s (hook range 9-21: on the floor). "You see," at 4.12 s (3-8 s window). The payoff word "first." ends at 60.10 s of 60.567. **Source:** the local RULES_CONSOLIDATED.md (409 lines) has no rule 324 entry, so I scored from the guide text. |
| Owner brief (melodic house/UKG feel, punchy bass, VO clean, smooth constant bed, no pumping) | PASS (note) | **Groove:** music_cc.py describes "melodic house feel, rounded sub bass, shuffled garage hats"; 62.3 % of energy is under 250 Hz. **VO clean:** fitted VO gain 0.00 dB, residual -101 dBFS; the VO is only resampled, panned and delayed. **No pumping:** no sidechain or compressor on the bed in mix_cc.py (grep); \|r\| <= 0.095 from 0.1 to 1 s. **Notes:** 92 BPM is far below typical house/UKG tempo (about 120-135). The 12 dB stop-time dip under "first." is not "constant". "Smooth constant" also conflicts with the must-have std 2.3-4.0, which is met. An ear check is advised. |
| Owner must-have 2: Music bed | PASS | Gap 17.02 (3 s windows) and 16.85 (integrated). -14.0 LUFS on mix and mp4. No ducking (\|r\| 0.093 at 0.4 s). Std 2.56 / 2.81. Louder into the payoff: +2.11 dB last 3 s vs first 3 s, +7.00 vs the median. |
| Listen-proxy: clipping | PASS | **mix.wav:** max 0.7800 (-2.16 dBFS), 0 samples >= 0.999, 420 samples at the limiter ceiling (>= 0.779). **mp4 decoded:** max 0.7893 (-2.06 dBFS), 0 samples >= 0.999. |
| Listen-proxy: VO-absent > 1.5 s | PASS | The longest quiet run (below peak-40 dB, 20 ms frames) inside speech is 0.24 s, at 13.12, 19.22 and 39.22 s of mix time. VO energy runs from 0.12 to 60.36 s of the 60.567 s mix. |
| Listen-proxy: clicks first/last 20 ms | PASS (note) | **mix first 20 ms:** first sample 0.0000; largest step 0.0525 (kick onset after the 2 ms limiter lag). For scale: the file's median step is 0.0061 and p99.9 is 0.240. **mix last 20 ms:** largest step 0.0033; last sample 0.0173, so it ends without a fade but with no step. **mp4:** first sample 0.0004, first-20 ms largest step 0.0503, last-20 ms 0.0033. The decoded tail after the mix end peaks at 0.00016. |
| Listen-proxy: audio vs video duration | PASS | **mix.wav:** 2,907,200 samples = 60.56667 s = 1817/30. **mp4:** video 60.566667 s; AAC 60.566 s, start 0 (decodes to 60.587 s with padding). **mp4 audio vs mix.wav:** lag 0 samples, gain -0.009 dB, residual -40.8 dB (AAC). The round-4 mux carries the round-2 mix unchanged. |
| Info: rules 326-328 | info | Rule 328 (bed options): one bed only. No re-mix happened this round, so no options sheet was due. Not scored. |

**Count: 23 scored rows: 22 PASS, 1 FAIL** (A6, not critical). **No [C] FAIL.** One info row.

## Round-3 FAILs in round 4

- **A6 SFX over bed: not fixed.** The audio is byte-identical to rounds 2 and 3 (same mix.wav sha256 8b5a96e3), and the numbers are identical.
  - 15/19 events in 8-12, median +9.0, min +5.0 (f936), payoff whoosh +7.0.
  - The cause is unchanged: mix_cc.py caps every event at 8.3 LU under the VO, because rule 192 wins.

## Other defects and notes

1. **Payoff stop-time.** The bed drops 12 dB at 59.74-60.10 s, under the last word "first." and the ding f1793.
   - Bed levels in 200 ms windows over 58.6-60.4 s: -27.1, -29.1, -34.3, -30.2, -30.0, -29.2, **-42.2**, -28.9, -32.1 LUFS.
   - This may be an audible hole at the payoff; an ear check is advised.
2. **SFX timing vs the round-4 re-render.** SFX frames were not re-timed after round 2, but the round-4 scenes changed (S05, S08, S09, S10, S13, S15, S17).
   - **Method:** global frame difference at 90x160 on cc_r4_small.mp4 vs cc_r3_small.mp4, 17 frames around each event (m3.py).
   - **Unchanged:** the motion shape is the same for 18 of 19 events (mean abs difference 0.15-2.7).
     - The f1413 whoosh still lands on the hard cut (spike 61.3 at 1412->1413).
     - The S05 anchor dip/rise around f433 is unchanged (minimum 6.2 at 432).
     - At the payoff f1793, motion decays to rest by about 1800.
   - **Changed: f936 "basket handed back" (S09)** differs by 5.13 on average.
     - r3 holds a motion plateau of about 22 through 936-942.
     - r4 falls smoothly from 16.6 to 11.3 instead.
     - The handover may no longer sit on the ding. A global proxy cannot confirm this; check it on frames 928-945 (visual slice).
   - f1169 and f1197 (arrows and muskets) are small objects that a global frame difference cannot check.
3. **Probe label.** bedcheck still prints the old "rule 243: 14.5-17" label. At -17.0 (the real gain) it reads 18.0, which is inside v1.7's 14.4-18.6 but outside the printed old range.
4. **Zero-length word.** words.json word 11 `['You', 4.02, 4.02]` has zero length. It is unchanged from round 3 and has no effect on pace or gaps.
5. **Master guide changed again.** The sha256 is now 4c68f196 (v1.20), so COMMON_r4's 37670bcf matches only the first 155,356 bytes. The v1.7 prefix is intact.
