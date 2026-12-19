# Cape Cod round 3: audio and VO verifier (slice 4 of 5)

All numbers are my own, measured in this run. Scratch scripts are in /tmp/claude-verify-audio-r3/ (m1.py mix/bed/SFX, m2.py VO/mp4/bed tempo, m3.py trim alignment). No input file was changed.

## Inputs and state

- **Video:** /root/cc/out/cc_r3_2k.mp4, sha256 817ab411..., 457,822,761 bytes, 20:40.
  - h264 1817 frames, 60.566667 s.
  - AAC 48 kHz stereo, 60.566 s, start 0.000.
- **Audio unchanged since round 2 (confirmed):**
  - mix.wav sha256 8b5a96e3... (same as round 2), 13:27.
  - vo_trim.wav sha256 92f1ba56... (same), 07:38.
  - mix_cc.py 13:26 and music_cc.py 13:27 are older than mix.wav. bed.wav, sfx.wav and sfx_lev.wav are all 13:27.
- **Master guide sha256 is now c24c366a..., not 37670bcf.**
  - The file was rewritten at 20:07 today: a v1.8 addendum (bd-bh) and line be.1 ("v1.9") were appended.
  - I checked `head -c 155356 | sha256sum` = 37670bcf3b3f..., so the v1.7 text is unchanged byte for byte. I scored against v1.7.
  - v1.8 section bd now defines the script gate, rules 323-325. Rule 324 is scored from that text.
- **Mix gains, rebuilt from the files.**
  - A least-squares fit of premix = VO(+0.1 s) + g_b·bed + g_s·sfx_lev (channels averaged) gives VO -0.00 dB, bed -17.00 dB, sfx_lev +1.00 dB. The residual is -101.1 dBFS.
  - Master gain is about +2.57 dB. This matches `mix_cc.py 16.0` (gb = vI-16-bI, gs = gb+18).

## Probe output (run in this session)

- **`bedcheck_cc.py -16.0`:** `VO speech loudness -19.0 | bed 3s mean -36.0 gap 17.0` / `bed 3s range 11.6 dB` / `open first 3s vs median 4.9 (+2..+6) | end last 3s vs median 7.1 (+5..+10)` / `no VO gaps >= 400 ms below 0.01 RMS: ducking not measurable`.
- **`bedcheck_cc.py -17.0` (the real gain):** `gap 18.0`, range 11.6, open +4.9, end +7.1.
- **`sfxcheck_cc.py 1.0`:** every event is -8.3 to -21.5 LU vs the VO. f92, f300, f818, f936, f1772 and f1793 sit at -8.3. Output: `SFX_WORST -8.3 PASS`.
- **`audiometrics_cc.py -17.0 1.0 sfx_lev.wav`:** `BED_STD 3s hop 0.5 2.56`, `hop 3.0 2.81`, `GAP mean 17.02`, `R 0.2 -0.089`, `R 0.4 -0.093`, `OPEN 4.35 PAYOFF-START 2.59`, `SFX median 9.0 min 5.0 max 9.0 in8-12 15 / 19`.
- **Probe paths:** bedcheck_cc / sfxcheck_cc differ from bedcheck.py / sfxcheck.py only in the Cape Cod paths and the 1817/30 s window (diff checked).
  - Both average the stereo channels (rule 322).
  - audiometrics_cc reads channel 0 only. My m1.py averages the channels and gives the same numbers.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| A1 loudness | PASS | **mix.wav:** ebur128 `I: -14.0 LUFS`, loudnorm input_i -14.08. **mp4 AAC track:** ebur128 `I: -14.0 LUFS`, loudnorm -14.09. Both are inside -14 +-0.5. |
| A2 true peak | PASS | **mix.wav:** ebur128 `Peak: -2.0 dBFS` (peak=true), loudnorm input_tp -1.96. **mp4:** ebur128 -2.0, loudnorm -1.97. Limit <= -1.9 (with +0.1): pass. Rick -1.7 to -2.2: inside. RENDER_SPEC G line (under -1.5): pass. |
| A3 LRA | PASS | **mix.wav:** 2.7 LU (ebur128), 2.90 (loudnorm). **mp4:** 2.7 / 2.80. Limit <= 3.2. |
| A4 bed (v1.7) | PASS | **Gap** (all inside 14.4-18.6): mean 3 s window gap 17.02 dB (0.5 s hop), 17.03 (1 s), 16.97 (3 s). Integrated VO -19.80 vs bed -35.82 = 16.00. bedcheck: 17.0 at -16, 18.0 at -17. **Ducking:** dB envelope r = -0.072 (100 ms), -0.089 (200 ms), -0.093 (400 ms), +0.095 (1 s). Linear RMS r = -0.044, -0.020, -0.032, +0.070. All \|r\| <= 0.15. **Std of the 3 s level:** 2.56 (0.5 s hop), 2.52 (1 s), 2.81 (3 s); inside 2.3-4.0. **Louder into the payoff:** last 3 s -30.59 vs first 3 s -32.70 LUFS (+2.11). Last 3 s vs the 3 s median: +6.47. 5 s blocks run -33.9 ... -36.0, -31.1 (the last block is the loudest). Scorecard A4 text ("~20 dB under (17-23), constant") conflicts with the v1.7 / clone music finding; v1.7 wins, as the prompt says. |
| A5 bed type [INFERRED] | PASS (report only) | **Source:** music_cc.py `BPM=92`, "4-bar loop = 10.4 s", E minor, Em7-Cmaj7-G-D. **Tempo:** onset autocorrelation peaks at 0.650 s = 92.3 BPM (ac 0.617; 80/88/96/100 BPM all <= -0.029). **Loop:** spectral self-similarity peaks at 10.5 s (0.810) and 20.75 s (0.714); 10.4 s is inside 6-11. **Energy:** first 0.5 s +5.40 dB over the 3 s median, last 1 s +5.25. bed.wav first sample 0.0568 (the bed starts at sample 0). **Spectrum:** 62.3 % of energy under 250 Hz, 0.39 % above 4 kHz. |
| A6 SFX over bed | **FAIL** | Measured as the loudest 50 ms of each of 19 event groups vs the bed RMS across its span, in mix units. Median +9.0, range +5.0 to +9.0. **15 of 19 are in 8-12.** Out: f92 +7.7, f300 +7.7, f936 +5.0, payoff whoosh f1772 +7.0. The payoff ding f1793 reads +8.1 only against the 12 dB stop-time dip; with 0.25 s of bed context each side it is +2.4. Context-window method: only 7/19 in 8-12 (f1772 +4.6, f1793 +2.4). **Rules that hold:** rule 192 (sfxcheck `SFX_WORST -8.3 PASS`; mix_cc.py caps events at 8.3 LU under the VO, which is the cause). Rule 319 on the span method: 19/19 >= +4, payoff >= +6 (f1772 +7.0, f1793 +8.1). A6 has no C flag: not critical. |
| A7 original music | PASS | **Source:** music_cc.py line 1: "all synthesized here, nothing licensed". **File I/O:** only `json.dump(... 'w')` (line 153) and `wave.open(path,'wb')` (line 156); no audio file is read. **Instruments:** numpy sine mallets, Karplus-Strong plucks, sine sub bass, noise hats, synthesized SFX. No chart song. |
| V1 voice/model | PASS | script.md line 8: "ElevenLabs Drew `q0IMILNRPxOgtBTS4taI`, eleven_v4, one generation (flow `Ld5gVQ2Oo2WCORoYM5uQ`, generation `fjwuPUU80W2wFEs3U8wV`)." vo_trim.wav / vo_A_raw.mp3 are unchanged since 07:38. The voice id comes from the written record only; I did not query the live flow. |
| V2 tags | PASS | script.md Delivery tags: Opening `[energetic, playful storytelling] [talking fast]`, then [amused], [brisk], [curious, building excitement], [impressed]. `grep -ci "warm\|cozy\|soft"` returns 0 on script.md and 0 on vo_text.txt (which has no tags). |
| V3 pace | PASS | 208 words, from 0.00 to 60.00 s: **3.467 w/s**. Range 3.4-4.1. (script.md says 3.49.) |
| V4 gaps | PASS | Gaps > 0.8 s: **0**. Gaps > 1.2 s: **0**. Largest gaps: 0.54 s (after "themselves.", mix 18.94 s), 0.42 ("Cod.", 12.96), 0.38 ("shore,", 34.44). |
| V5 first word | PASS | words.json word 1 `["America's", 0.0, 0.54]` lands at 0.10 s in the mix. Energy check: first 20 ms frame above peak-40 dB is at 0.02 s in vo_trim, 0.12 s in the mix. Limit <= 0.2. |
| V6 trim only | PASS | **Alignment:** 229 voiced 0.25 s chunks of vo_trim aligned into vo_A_raw.mp3, median normalized correlation 0.9915. **Offsets:** 17 constant segments (max drift inside a segment 0.19 ms, so no speed change). 16 steps, each = logged cut - 0.14 s (0.394->0.2544, 0.156->0.0162, 0.465->0.3248, ...). Final offset 3.3816 s = trimlog `removed_s 3.382`. **Silence:** raw RMS in the 16 logged cut regions is -70.6 to -60.9 dBFS. Log `voiced_src = voiced_dst = 42.139`. |
| R01 (pace not repeated) | PASS | 3.467 w/s (not 2.54-2.66). |
| R02 (gaps not repeated) | PASS | 0 gaps > 0.8 s, max 0.54 s (not 15-16 gaps with a max of 1.5-1.66 s). |
| R03 (soft tags / LRA not repeated) | PASS | No [warm]/[cozy]/[soft]/[intrigued] tags (grep 0). LRA 2.7 LU (not 4.7). |
| Rule 324 VO pace gate | PASS | Rule text from guide v1.8 bd (rules 323-325): "Right after recording: 3.4-4.1 words/s, at most 3 gaps over 0.8 s, none over 1.2 s, beats re-checked on real word times". Measured 3.467 w/s, 0 gaps > 0.8 s. Beats on the real word times: 9 words start before 3.0 s (hook 9-21: on the floor, and "second stop." runs to 3.34+); "You see," at 4.12 s (3-8 s window); payoff word "first." ends at 60.10 s of 60.567. The local RULES_CONSOLIDATED.md (409 lines) still ends at rule 322 and commit 58e9902 is not in the local clone, so I scored from the guide text. |
| Owner brief (house/garage feel, punchy bass, VO clean, smooth constant bed, no pumping) | PASS (note) | **Groove:** four-on-the-floor kick, swung hats, sub bass with octave pops on the "and"s, 62.3 % of energy under 250 Hz. **VO clean:** fitted VO gain 0.00 dB, residual -101 dBFS; mix_cc.py only resamples, pans and delays the VO. **No pumping:** no sidechain, \|r\| <= 0.095 at 0.1-1 s. **Notes:** 92 BPM is well below typical house/UKG tempo (about 120-135); the "feel" comes from groove, not tempo (guide az [INFERRED] 80-100 BPM). A 12 dB, 0.36 s stop-time dip sits under the last word "first." (see notes). "Smooth constant bed" conflicts with must-have std 2.3-4.0; the must-have is met. An ear check is advised. |
| Owner must-have 2: Music bed | PASS | Gap 17.02 (3 s) / 16.00 (integrated), inside 14.4-18.6. Mix and mp4 both -14.0 LUFS. No ducking (\|r\| 0.093 at 400 ms). Std 2.56 / 2.81. Louder into the payoff (+2.11 dB last 3 s vs first 3 s; +6.47 vs median). |
| Listen-proxy: clipping | PASS | **mix.wav:** max 0.7800 (-2.16 dBFS), 0 samples >= 0.999, 404 samples on the limiter ceiling. **mp4 decoded:** max 0.7893 (-2.06 dBFS), 0 samples >= 0.999. |
| Listen-proxy: VO-absent > 1.5 s | PASS | Longest quiet run (below peak-40 dB) inside speech is 0.24 s, at 13.02, 19.12 and 39.12 s VO time. VO energy runs from 0.12 to 60.36 s of the 60.567 s mix. |
| Listen-proxy: clicks first/last 20 ms | PASS (note) | **mix first 20 ms:** first sample 0.0000; largest step 0.0525 at sample 100 (kick onset after the limiter delay; file median step 0.0061, p99.9 0.240). **mix last 20 ms:** largest step 0.0033, last sample 0.0173 (no fade). **mp4:** first-20 ms largest step 0.0503; decoded tail after the mix end peaks at 0.0002. |
| Listen-proxy: audio vs video duration | PASS | **mix.wav:** 2,907,200 samples = 60.56667 s = 1817/30. **mp4:** video 60.566667 s, 1817 frames; AAC 60.566 s, start 0 (decoded 60.587 s with padding). **mp4 audio vs mix.wav:** lag 0 samples, gain -0.009 dB, residual -40.8 dB (AAC). The round-3 re-mux carries the round-2 mix unchanged. |
| Info: rules 326-328 | info | Rule 328 (bed options): one bed only, no options sheet in tue-cape-cod/ (folders: audio, round2, round3, verify). Not scored. |

**Count: 23 scored rows: 22 PASS, 1 FAIL** (A6, not critical). No [C] FAIL. One info row.

## Round-2 FAILs in round 3

- **A6 SFX over bed: not fixed.** Audio is byte-identical to round 2 (same mix.wav sha256), and the numbers are identical: 15/19 in 8-12, median +9.0, min +5.0 (f936), payoff whoosh +7.0. The cause is unchanged: mix_cc.py caps events at 8.3 LU under the VO (rule 192 wins).

## Other defects and notes

1. **Payoff stop-time (music_cc.py "cc r2: stop-time").** The bed falls 12 dB at 59.74-60.10 s, under the last VO word "first." (mix 59.78-60.10) and the ding f1793.
   - Bed 200 ms levels across 58.6-60.4 s: -27.1, -29.1, -34.3, -30.2, -30.0, -29.2, **-42.2**, -28.9, -32.1 LUFS.
   - The ding reaches +8.1 over the bed only because of this dip; against the bed with context it is +2.4.
   - A possible audible hole at the payoff; ear check advised.
2. **SFX timing vs the re-rendered video (spot check, global frame difference on cc_r3_small.mp4 at 90x160).**
   - The f1413 whoosh lands on the hard cut (frame-diff spike 62.2 at 1412->1413).
   - S05 anchor whoosh f420 / splash f433: motion rises at 427 and dips at 440 before a second rise (the round-3 "hop"). Only a global proxy; the splash may sit about 7 f before the hop landing.
   - Payoff ding f1793: global motion decays to rest by about 1800, consistent with "push lands on first".
   - f1169/f1197 (arrows/muskets) are small objects that global diff cannot check. SFX times were not re-timed for round 3. COMMON says the S14 push now lands at 1428; no SFX marks 1428.
3. **Bed map tuned to the test.** The MAP comment reads "map times/levels searched so \|r\| VO vs bed <= 0.15 at 0.2-0.5 s windows". The result holds at 0.1 s and 1 s and on linear RMS too.
4. **Probe label.** bedcheck prints the old "rule 243: 14.5-17" label. At -17.0 (the real gain) it reads 18.0, inside v1.7 14.4-18.6 but outside the printed old range.
5. **Zero-length word.** words.json word 11 `['You', 4.02, 4.02]` has zero length (unchanged).
6. **Master guide changed mid-round** (v1.8/v1.9 appended at 20:07). COMMON_r3's sha 37670bcf now matches only the first 155,356 bytes.
