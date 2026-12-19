# Cape Cod round 6: audio and VO verifier (slice 4 of 5)

All numbers were measured in this session (Nov 23 2026). Scratch scripts: /tmp/claude-verify-audio-r6/s/ (m1.py mix fit, bed, clipping, clicks, mp4 vs mix; m1b.py limiter lag and master gain; m2.py V6 alignment, VO quiet runs, tempo, loop; m3.py frame difference around each SFX frame, r6 small vs r5 small). They are my round-5 scripts with the paths changed to r6 and re-run. No input file was changed and no blend was opened (no audio check needs one).

## Inputs and state

- **Video:** /root/cc/out/cc_r6_2k.mp4, 435,789,528 bytes, sha256 88669ec8b8e3..., dated 22:36 Nov 23. ffprobe: h264 30/1, 1817 frames, 60.566667 s; AAC 48 kHz stereo, 60.566 s, start 0.000.
- **Audio unchanged since round 2 (sha256 prefixes, same as round 5):** mix.wav 8b5a96e34a4c, bed.wav 7a81f54c221c, sfx_lev.wav dff1857a7e42, vo_trim.wav 92f1ba56e016. Files dated Nov 22 07:38 / 13:27. This matches COMMON_r6 "Audio unchanged".
- **Master guide:** full file now 177,431 bytes, sha256 96e9ec66a363 (adds v1.27 "round 10, walk arms"; no audio text in the new bytes by grep). `head -c 155356 | sha256sum` = 37670bcf3b3f, so the v1.7 text is unchanged and is what I scored against.
- **Mix gains (least-squares fit of premix to VO / bed / sfx_lev):** VO -0.00 dB, bed -17.00 dB, sfx_lev +1.00 dB, residual -101.1 dBFS. Master gain +2.58 dB, limiter lag 95 samples. Consistent with `mix_cc.py 16.0`.

## Probe output (this session)

- bedcheck.py / sfxcheck.py: diffing against bedcheck_cc.py / sfxcheck_cc.py shows the _cc copies differ only in the Cape Cod paths and the 1817/30 s window, so I ran the _cc copies.
- `bedcheck_cc.py -16.0`: `VO speech loudness -19.0 | bed 3s mean -36.0 gap 17.0 (rule 243: 14.5-17)` / `bed 3s range 11.6 dB` / `open first 3s vs median 4.9 (+2..+6) | end last 3s vs median 7.1 (+5..+10)` / `no VO gaps >= 400 ms below 0.01 RMS: ducking not measurable by windows`.
- `bedcheck_cc.py -17.0` (the real bed gain): gap 18.0, range 11.6, open +4.9, end +7.1.
- `sfxcheck_cc.py 1.0`: every event 8.3 to 21.5 LU under the VO; exactly -8.3 at f92, f300, f818, f936, f1772, f1793; `SFX_WORST -8.3 PASS`.
- `audiometrics_cc.py -17.0 1.0 sfx_lev.wav`: `BED_STD 3s hop 0.5 2.56` / `hop 3.0 2.81`, `GAP mean 17.02`, `R 0.2 -0.089`, `R 0.4 -0.093`, `OPEN 4.35 PAYOFF-START 2.59`, SFX over bed per event: f92 7.7, f300 7.7, f818 8.6, f936 5.0, f1772 7.0, f1793 8.1, all others 9.0; `SFX median 9.0 min 5.0 max 9.0 in8-12 15 / 19`.

## Table

| ID | PASS/FAIL | evidence |
|---|---|---|
| A1 loudness | PASS | mix.wav ebur128 `I: -14.0 LUFS`, loudnorm input_i -14.08. cc_r6_2k.mp4 track ebur128 `I: -14.0 LUFS`, loudnorm -14.09. Band -14 +-0.5. |
| A2 true peak | PASS | mix.wav ebur128 peak=true `Peak: -2.0 dBFS`, loudnorm input_tp -1.96. mp4 -2.0 / -1.97. Limit <= -1.9 (-2 +0.1): pass. Rick -1.7 to -2.2: inside. RENDER_SPEC G (under -1.5): pass. |
| A3 LRA | PASS | mix.wav 2.7 LU (ebur128), 2.90 (loudnorm); mp4 2.7 / 2.80. Limit <= 3.2. |
| A4 bed (v1.7) | PASS | Gap (3 s windows): mean 17.02 (0.5 s hop), 17.03 (1 s), 16.97 (3 s); band 14.4-18.6. Integrated voiced VO -18.97 vs bed -35.82 LUFS. Ducking: dB-envelope r -0.072 (0.1 s), -0.089 (0.2 s), -0.093 (0.4 s), +0.095 (1 s); all \|r\| <= 0.15. Std of 3 s levels 2.56 / 2.52 / 2.81; band 2.3-4.0. Payoff: last 3 s -30.59 vs first 3 s -32.70 LUFS (+2.11); last 3 s vs median +7.00; 5 s blocks end -36.0, -31.1 (last block loudest). Scorecard A4 (17-23, constant) conflicts with the v1.7 must-have; v1.7 wins. |
| A5 bed type [INFERRED] | PASS (report only) | music_cc.py line 2: "loop-based E-minor garage bed, 92 BPM, 4-bar loop = 10.4 s". Onset autocorrelation peak 0.650 s = 92.3 BPM (ac 0.617; 80/84/88/96/100/120/128 all <= -0.025). Loop self-similarity peaks 10.5 s (0.849), 20.75 s (0.829); band 6-11. Energy vs 3 s median: first 0.5 s +5.33 dB, last 1 s +5.87 dB. 62.3 % of energy under 250 Hz. |
| A6 SFX over bed | **FAIL** (not [C]) | Loudest 50 ms vs bed RMS over each event span, mix units (audiometrics_cc): median +9.0, range +5.0 to +9.0, **15/19 in 8-12**. Out: f92 +7.7, f300 +7.7, f936 +5.0, payoff whoosh f1772 +7.0. Cause: mix_cc.py caps events at 8.3 LU under the VO (rule 192; music_cc.py line 149 `ATT={1793:-6.8,818:-5.0,936:-5.0,1772:-2.0,92:-1.5}`), sfxcheck `SFX_WORST -8.3 PASS`. |
| A7 original music | PASS | music_cc.py line 1: "all synthesized here, nothing licensed". Its only file writes are `json.dump(...,'w')` (line 153) and `wave.open(path,'wb')` (line 156); grep finds no audio read. No chart song. |
| V1 voice/model [C] | PASS | script.md line 8: "ElevenLabs Drew `q0IMILNRPxOgtBTS4taI`, eleven_v4, one generation (flow `Ld5gVQ2Oo2WCORoYM5uQ`, generation `fjwuPUU80W2wFEs3U8wV`)." Written record only; live flow not queried. VO hash unchanged since round 2. |
| V2 tags | PASS | script.md line 23: `\| Opening \| [energetic, playful storytelling] [talking fast] \|`; other tags [amused], [brisk], [curious, building excitement], [impressed]. `grep -c -iE "warm\|cozy\|soft"` on script.md = 0. |
| V3 pace [C] | PASS | words.json: 208 words, 0.00-60.00 s = **3.467 w/s**; band 3.4-4.1. (script.md says 3.49 on 59.6 s; minor.) |
| V4 gaps [C] | PASS | 0 gaps > 0.8 s, 0 > 1.2 s. Largest (mix time): 0.54 s after "themselves." (18.94 s), 0.42 s after "Cod." (12.96 s), 0.38 s after "shore," (34.44 s). |
| V5 first word | PASS | words.json `["America's", 0.0, 0.54]` + 0.1 s = 0.10 s in the mix; first VO 20 ms frame above peak-40 dB at 0.12 s. Limit <= 0.2. |
| V6 trim only | PASS | 229 voiced 0.25 s chunks align into vo_A_raw.mp3, median corr 1.0000 (min 0.9907); 16 offset steps, constant in between (no speed change); final offset 3.3816 s = trimlog `removed_s 3.382` = raw 63.760 - trim 60.378. The 16 logged cut regions have raw RMS -70.5 to -60.9 dBFS. Trimlog `voiced_src = voiced_dst = 42.139`. |
| R01 [C] pace not repeated | PASS | 3.467 w/s, not 2.54-2.66. |
| R02 [C] gaps not repeated | PASS | 0 gaps > 0.8 s, max 0.54 s (not 15-16 gaps, max 1.5-1.66 s). |
| R03 [C] soft tags / LRA not repeated | PASS | Soft-tag grep 0; LRA 2.7 LU, not 4.7. |
| Rule 324 VO pace gate | PASS (with note) | Gate numbers: 3.467 w/s, 0 gaps > 0.8 s, 0 > 1.2 s. Doubter line (sailors' "Pick a spot soon"): "sailors" 22.26 s, "pick" 23.38 s mix time, **outside the rule's 8-15 s** (the first "but ... shoved it back" turn is at 9.28 s). Reveal "Cape Cod got them first" from 58.66 s = 96.9 % of 60.57 s, outside 50-85 %; the rock reveal "never wrote" at 48.70 s = 80.4 %, inside. No VO_PACE.txt found at /root/cc/, /root/cc/vo/ or tue-cape-cod/ (known paths checked). Scored PASS on the measurable pace/gap gate; the timing-placement and probe-file parts are reported, see notes. |
| Owner brief (melodic house/UKG, punchy bass, VO clean, smooth constant bed, no pumping) | PASS (note) | Bass: 62.3 % energy < 250 Hz; music_cc.py line 3 "melodic house feel, rounded sub bass, shuffled garage hats". VO clean: fit gain 0.00 dB, residual -101 dBFS. No pumping: mix_cc.py has no sidechain/compressor/duck (line 1 says "no ducking"); \|r\| <= 0.095. Notes: 92 BPM is under usual house/UKG tempo (120-135); 12 dB stop-time dip at the payoff is not "constant". Ear check advised. |
| Owner must-have 2: Music bed | PASS | Gap 17.02 dB; -14.0 LUFS mix and mp4; \|r\| 0.093 (0.4 s); std 2.56 / 2.81; payoff last 3 s +2.11 dB vs first 3 s, +7.00 vs median. |
| Listen-proxy: clipping | PASS | mix.wav max 0.7800 (-2.16 dBFS), 0 samples >= 0.999, 420 at the limiter ceiling. mp4 decoded max 0.7893 (-2.06 dBFS), 0 >= 0.999. |
| Listen-proxy: VO-absent > 1.5 s | PASS | Longest quiet run inside the speech 0.24 s (13.12, 19.22, 39.22 s). VO active 0.12-60.36 s of 60.567 s. |
| Listen-proxy: clicks first/last 20 ms | PASS (note) | mix first 20 ms: first sample 0.0000, largest step 0.0525 (kick onset; median step 0.0061, p99.9 0.240). Last 20 ms: largest step 0.0033, last sample 0.0173 (no fade, no step). mp4: first sample 0.0004, steps 0.0503 / 0.0033. |
| Listen-proxy: audio vs video duration | PASS | mix.wav 2,907,200 samples = 60.56667 s = 1817/30. mp4 video 60.566667 s, AAC 60.566 s, start 0. mp4 track vs mix.wav: lag 0 samples, gain -0.009 dB, residual -40.8 dB (AAC); decoded tail after end peaks 0.00016. |
| SFX sync on the 5 re-rendered shots | PASS | m3.py global frame-difference, r6 vs r5 small, 17 f around each event: 18/19 events mean abs diff <= 0.47 (f420 0.16, f433 0.35 with the anchor dip min 6.1 at f432, f486 0.06, f804 0.04, f818 0.47, f1624 0.12, payoff f1772/f1793 0.03/0.04). Changed: f936 (S09) 4.49, because the camera no longer dollies. Frames 926-940 (cropped strip, every 2nd frame) checked: the Pilgrim holds the basket at f934, the Wampanoag man holds it at f936, so the f936 ding lands on the handover frame. |
| Info: rules 326-328 | info | Rule 328: one bed only, no re-mix this round. Not scored. |

**Count: 24 scored rows: 23 PASS, 1 FAIL (A6, not [C]). No [C] FAIL.** One info row.

## Round-5 FAILs in round 6

- **A6 is not fixed.** The audio is byte-identical to round 5 (same mix.wav, bed.wav, sfx_lev.wav and vo_trim.wav hashes), and the numbers are the same: 15/19 in 8-12, min +5.0 at f936, payoff whoosh f1772 +7.0.

## Other defects and notes

1. **Payoff stop-time dip.** The bed falls about 12 dB under "first." and the f1793 ding: bed levels in 200 ms windows over 58.6-60.4 s are -27.1, -29.1, -34.3, -30.2, -30.0, -29.2, **-42.2**, -28.9, -32.1 LUFS. It may sound like a hole; an ear check is advised.
2. **Rule 324 placement items (new in my scoring this round, not in round 5).** The doubter line (sailors, 22.26-23.38 s) sits after the rule's 8-15 s window, and the final "Cape Cod got them first" line starts at 96.9 % (the rock reveal is at 80.4 %, inside 50-85 %). No VO_PACE.txt was found at the known paths. The VO was not reopened this round, so these are reported, not failed.
3. **S09 basket handover (visual slice).** In the cropped frames the basket is in the Pilgrim's hand at f934 and in the Wampanoag man's hand at f936, with no frame showing it between them. The ding matches, but the hand-off may read as a jump. Frames 932-938 should be checked.
4. **Probe label.** bedcheck still prints the old "rule 243: 14.5-17" label. At -17.0 it reads 18.0, which is inside the v1.7 band (14.4-18.6).
5. **Zero-length word.** words.json word 11 is `['You', 4.02, 4.02]`. It has no effect on pace or gaps.
6. **m1.py master gain** printed nan from a stereo-mean sign issue. m1b.py measures it as +2.58 dB, and I used that value.
