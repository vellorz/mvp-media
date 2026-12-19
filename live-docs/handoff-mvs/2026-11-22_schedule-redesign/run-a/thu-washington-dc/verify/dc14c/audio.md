# AUDIO verifier, dc14c (independent)
Video: /root/dc/out/dc14c/dc14c_2k.mp4, sha256 2223b442...ef1e (re-checked). Audio track: AAC LC, 48 kHz, stereo, 266 kb/s, 69.566 s.
Spec read: COMMON.md; RULES_CONSOLIDATED f8f2f8a (rules 8/188, 192, 243-248, 319, 322, 342, 343); master guide core finding 2. The guide file on disk is now v1.24 (sha256 95963aba...), not v1.22 as COMMON says. Its MUSIC core finding has the same text, so no audio threshold changed.
Scripts and outputs: /tmp/claude-0/-home-user/877f8fa9-7000-5716-b5f5-ac1a726c6b02/scratchpad/au/ (a1-a4, stems.py, m1-m8).

## Method
- I decoded the video's audio track. It equals /root/dc/audio/mix.wav at lag 0, with residual -37.8 dB (AAC). mix.wav has L = R bit-exact. bed.wav, sfx.wav and sfx_lev.wav are all dual mono (L-R = -240 dB).
- How the stems sit in the final mix:
  - I fitted premix.wav by least squares as VO (0.1 s delay) + bed x -16.70 dB + sfx_lev x +1.30 dB. Residual -81.6 dB.
  - mix.wav = premix x +2.31 dB, 95 samples (2.0 ms) late (limiter lookahead), then limited.
  - I took the limiter gain curve from mix/premix (5 ms).
  - So the stems play in the final mix at VO +2.31 dB, bed -14.39 dB, sfx_lev +3.61 dB, times the limiter curve.
  - Rebuilding the VIDEO track from these stems leaves a residual of -32.8 dB, so I attribute levels from these stems.
- Stereo (r9 lesson): no `-ac 1` anywhere. All levels are K-weighted on one channel (the channels are identical). A stereo-file reading is +3.01 dB over that: the video measures -14.0 LUFS stereo against -17.03 on one channel.

## Results
| ID | PASS/FAIL | evidence |
|---|---|---|
| A1 Integrated loudness (-14.0 to -14.1 LUFS, LRA <= 3.2) | PASS | Video track: ebur128 I -14.0 LUFS, LRA 2.7 LU. loudnorm I -14.10, LRA 3.0. mix.wav gives the same (-14.0 / -14.09). |
| A2 True peak (-1.9 to -2.2 dBTP) | FAIL (minor) | Video track: ebur128 TP -1.8 dBFS, loudnorm -1.84 dBTP. Sample peak -2.08 dBFS. mix.wav is already -1.83 dBTP: the alimiter limit 0.78 (-2.16 dBFS) caps sample peaks, not true peaks, so inter-sample peaks come out 0.06 dB hot. |
| A3 VO-to-bed gap, mean 14.4-18.6 dB (3 s short-term) | PASS | 3 s windows, 0.5 s hop, 134 windows: mean 16.18 dB, min 9.51 at 66.5 s, max 21.40. Integrated gated VO - bed: 15.54 dB. The builder's bedcheck method (VO speech samples vs bed 3 s mean) over the full length: 17.08 dB. |
| A4 Bed level std 2.3-4.0 dB (3 s) | PASS | std 2.44 dB (0.5 s hop), 2.63 dB (3 s hop). Range 10.3 dB, p95-p5 8.2 dB. Without the windows that touch the payoff stop-time (A6): 2.34 dB, just above the floor. |
| A5 No ducking (bed in VO gaps vs under VO; envelope correlation) | PASS | corr(VO dB, bed dB): -0.056 (200 ms windows, n 342), +0.106 (400 ms, n 171). There are no 400 ms VO gaps (pauses were trimmed to about 0.14 s). In 200 ms gaps (n 8) the bed is +2.38 dB above its level under the nearby VO. That is inside the null spread (random VO-active windows: mean -0.07, sd 3.64) and identical in the pre-limiter bed stem (+2.22 to +5.64 per gap), so it is the composed groove, not a ducker. |
| A6 No pumping / never dip the bed for an SFX (rule 342 [C], owner "smooth constant bed") | FAIL (CRITICAL) | The payoff "stop-time" drops the bed for the ding. Bed level (K-weighted): -28.06 at 68.00-68.35 s, -41.82 at 68.45-69.05 s (-13.8 dB), back to -28.60 at 69.15-69.57 s, then a hard cut at the last frame (last 20 ms -28.7 dBFS). The 50 ms envelope reads -27.0 at 68.2, -42.5 at 68.4, -49.7 at 68.7, -31.1 at 69.1 and -24.3 at 69.4. Source: music_dc.py `_st` ramp, -18 dB at 68.38-69.1 s (its comment says 12 dB). That is a dip and a re-swell in the last 1.2 s, exactly what rule 342 forbids. |
| A7 Bed louder into the payoff than at the start | FAIL (minor) | First 3 s: -29.74. Payoff section 57.6-68.3 s: -29.25 (+0.5 dB). The 3 s before the payoff word, 65.3-68.3 s: -27.99 (+1.75 dB). Against the median (-34.33): open +4.6, payoff +5.1. Louder only on paper. Under the payoff word itself (68.45-69.05) the bed is 12.1 dB BELOW the opening because of A6. The builder's FINDINGS already list "last 3 s +4.4 dB against +5..+10" as open. |
| A8 SFX >= 8 LU under the VO (rule 192 [C]) | FAIL (minor) | The rule's own probe (400 ms max against the VO's mean over -1..+2 s, sfxcheck method) passes, but with only 0.1 LU margin: worst -8.1 (f1050), -8.2 (f1866), -8.3 (f1682, f1700). Against the VO's speech loudness within +-1.5 s (momentary > -50 gated), f1700 is -7.3 and f1866 is -7.5 (FAIL). Against the VO loudness during the event, f1628 (seal ding) is -4.9 and f1866 is -7.3. Per-event table in m4.py output. |
| A9 SFX enough over the bed (rule 319: >= +4, payoff >= +6) | PASS (see note) | Loudest 50 ms over the local bed RMS across the event span, 34 events: min +4.6 (f1866), f1458 +7.1, all others +8.4 to +9.2. Payoff f2054: +10.0. Note: f2054 clears the bed only because of the 13.8 dB dip (A6). Against the bed in the 1 s before it, it is -4.7 dB. Rule 342 says report that shortfall instead of dipping. |
| A10 SFX sparse, about 10-12 per minute (rule 192 [C]) | FAIL (CRITICAL, [C] rule) | sfx_events.json has 34 events in 69.57 s = 29.3/min. Merging onsets within 1 s gives 16 clusters = 13.8/min. Examples: 4 bin thumps at f111-144, 4 press strokes at f833-887, 3 clicks at f905-951, 4 thumps at f1050-1150, 3 calendar clicks at f1446-1469. |
| A11 SFX spectrum (192: 4th-order LP about 2.6 kHz, no pure tones above 2 kHz) | FAIL (minor) | Thumps and whooshes: share above 2.6 kHz -34 to -64 dB, PASS. Clicks are low-passed at 1.5-1.6 kHz (share above 2.6 kHz -13.6 to -16.4 dB, broadband, not tonal). The dings (f580, 1628, 1686, 1866, 2054) are low-passed at 3.0 kHz, not 2.6 (music_dc.py `soft(ding(..),3000)`). Their sine partial at 3.93 x the fundamental (3.9-5.2 kHz) stays at -26 to -34 dB relative to the fundamental, which is a pure tone above 2 kHz (minor, quiet). |
| A12 VO clean (clipping, clicks, noise) | PASS | vo_trim.wav (= vo_D_c4.wav, md5 identical): peak -1.63 dBFS, 0 samples >= -0.1 dBFS, no run at >= 0.98. 23 high-frequency spike candidates (1 ms, more than 20 dB over a 41 ms median): 22 are sample-exact copies of the raw take D (8 ms window corr 1.0000), so they are consonants and no edit added them. The one at 12.512 s (corr 0.9972) is a crossfade join at -36 dBFS with a max 2nd difference of 0.0037: no click. 50 ms noise floor p1 -74.8, p5 -56.5 dBFS. Energy below 80 Hz is -35.9 dB of total. |
| A13 VO not uniformly speed-changed | PASS | 270 voiced 0.25 s chunks of vo_trim each match vo_D.wav at an integer-sample offset with median corr 1.00000. There are 35 constant-offset runs and 34 offset steps, which equals the 34 cuts in vo_D_c4.wav.cutlog.json. Within every run the speed ratio is exactly 1. Removed in total: 7.971 s (76.96 -> 68.99 s). VO_PACE.txt says 7.83 s removed, which disagrees with its own 76.96 -> 68.99 (doc slip only). |
| A14 Music style per owner brief (melodic house / UK garage, punchy bass, smooth constant bed) | FAIL (minor) | Measured: tempo 95.3 BPM (onset ACF; design 96). Four-on-the-floor sine kick. 63.8 % of energy under 250 Hz (60-120 Hz 42.8 %). Low-band per-beat crest factor 13.5 dB (bass has punch). Mallet melody, Karplus plucks, pad. The "shuffled garage hats" the header promises are generated (T['hat']) but NOT summed into the bed (music_dc.py line 70 omits 'hat'): 2-8 kHz holds only 1.0 % of the energy, above 8 kHz 0.1 %. Without the hats and at 95 BPM, the garage feel is missing; the tempo follows the Rick 80-100 BPM guidance. Key: Krumhansl-Schmuckler reads Bb major 0.861 / G minor 0.68 (relative pair, [uncertain]). The "smooth constant bed" is broken by A6. I did not listen (no listening tool), so the genre call rests on these features. |
| A15 Stereo handling | PASS | Track is stereo. L/R corr 0.99996 (L-R -40.8 dB, AAC noise); the source mix is L = R exact. The VO is mono, sent equally to both channels (pan c0 -> c0, c1); the mix script measures it as vo_st.wav (+3 dB stereo), not with -ac 1. bedcheck/sfxcheck use the r9 channel average. My numbers are single-channel K-weighted, which is consistent across all stems. Observation: the mix is dual mono, so the bed has no stereo width (no rule). |
| A16 Delivery and sync | PASS | Video audio = mix.wav (lag 0, residual -37.8 dB). Duration 69.566 s = 2087 f / 30. The mix is 2.0 ms (95 samples) behind the stems (limiter lookahead), which is negligible against the 0.1 s VO offset. |
| A17 Probe hygiene (rules 322/343) | FAIL (minor) | bedcheck_dc.py cuts at `int((1817/30)*sr)` = 60.57 s, a stale frame count (this video has 2087 f). Its 18.0 dB gap and "last 3 s +4.4" skip the final 9 s, which hold the whole payoff ramp and the stop-time dip. Over the full length the same method gives 17.08 dB. sfxcheck_dc.py takes the SFX gain from argv with a hard-coded default of -14.56. |
| MH2 Owner must-have (2): gap 14.4-18.6, -14 LUFS, no ducking, std 2.3-4.0, payoff louder than start | FAIL (CRITICAL) | gap 16.18 dB PASS; -14.0 / -14.10 LUFS PASS; no ducking (r -0.06/+0.11) PASS; std 2.44 dB PASS (2.34 without the dip). Bed into the payoff only +0.5 / +1.75 dB over the start, then a 13.8 dB dip and re-swell under the payoff word (A6/A7). |

## Other defects / notes
- The master limiter is driven by VO peaks, which lowers the whole mix, bed included: gain reduction > 0.5 dB on 3.5 % of the time and > 1 dB on 1.3 %, max -2.97 dB at 46.01 s; corr(VO level, limiter gain) -0.25. Short (60 ms release) and probably inaudible, but it is the only VO-keyed movement of the bed. Biggest 100 ms reductions: 48.6 s -1.8 dB, 46.0 s -1.6 dB, 15.6 s -1.2 dB, 12.1 s -1.2 dB.
- The bed cuts hard on the last frame at about -28.7 dBFS, after re-entering 0.47 s earlier (69.10 s). Per S5 "no fade" this is by design, but together with A6 the last 1.2 s read as drop, pop back, cut.
- The narrowest VO-to-bed window is 9.5 dB at 66.5 s (bed ramp toward the payoff, +5.5/+6 map points). No window is above the bed, and the 3 s mean is fine.
- The bed's envelope ACF loop period reads 7.5 s against the designed 10 s (4 bars at 96 BPM). The level map probably masks it; [uncertain], no rule.
- COMMON names guide v1.22; disk has v1.24 (95963aba). No audio change.

## Fix suggestions (for the builder)
1. Remove the payoff stop-time (music_dc.py `_st`). Lower the payoff ding's own pitch or low-pass it, or accept less than +6 over the bed and report it (rule 342).
2. Put T['hat'] into the bed sum at a low level (garage shuffle).
3. Use a true-peak limiter or ceiling (for example -2.2 dBFS sample, or an oversampled measure) so TP lands at -1.9 to -2.2.
4. Thin the SFX to about 12-14 per minute: merge the 3-4 event bursts into one hit each.
5. Fix bedcheck's END to 2087/30.

| ID | PASS/FAIL | evidence |
|---|---|---|
| A1 loudness | PASS | -14.0 LUFS (ebur128) / -14.10 (loudnorm), LRA 2.7-3.0 |
| A2 true peak | FAIL (minor) | -1.8 / -1.84 dBTP vs -1.9..-2.2 |
| A3 VO-bed gap | PASS | 16.18 dB (3 s, 0.5 hop); integrated 15.54; bedcheck method full length 17.08 |
| A4 bed std | PASS | 2.44 / 2.63 dB (2.34 without the dip) |
| A5 no ducking | PASS | env corr -0.056 / +0.106; gap +2.4 dB inside null sd 3.6, same pre-limiter |
| A6 no dip / no pumping (342 [C]) | FAIL (CRITICAL) | bed -28.06 -> -41.82 (-13.8 dB) at 68.45-69.05 s, back to -28.6 at 69.15 s |
| A7 payoff louder than start | FAIL (minor) | +0.5 dB (57.6-68.3) / +1.75 dB (65.3-68.3); -12.1 dB under the payoff word |
| A8 SFX >= 8 LU under VO (192) | FAIL (minor) | probe method worst -8.1 (0.1 margin); speech-gated f1700 -7.3, f1866 -7.5; during-event f1628 -4.9 |
| A9 SFX over bed (319) | PASS (note) | min +4.6 (f1866), payoff +10.0 only thanks to the dip (-4.7 without) |
| A10 SFX sparse (192 [C]) | FAIL (CRITICAL) | 29.3/min (34 events); 13.8/min clustered |
| A11 SFX spectrum (192) | FAIL (minor) | dings LP 3.0 kHz, partials 3.9-5.2 kHz at -26..-34 dB |
| A12 VO clean | PASS | peak -1.63 dBFS, 0 clips, no cut clicks (22/23 spikes sample-exact raw), floor p5 -56.5 dBFS |
| A13 VO speed unchanged | PASS | 270 chunks at integer offsets, corr 1.00000; 34 steps = 34 logged cuts |
| A14 music style | FAIL (minor) | 95.3 BPM, 64 % < 250 Hz, punchy low band (13.5 dB crest), garage hats NOT mixed in (only 1.1 % > 2 kHz) |
| A15 stereo handling | PASS | dual mono, L=R exact in the mix; VO via pan (+3 dB) not -ac 1; single-channel metering consistent |
| A16 delivery/sync | PASS | video = mix.wav, lag 0, 69.566 s |
| A17 probe hygiene | FAIL (minor) | bedcheck END = 1817/30 s (stale), skips the last 9 s |
| MH2 owner must-have (music) | FAIL (CRITICAL) | gap/LUFS/ducking/std pass; payoff barely louder plus 13.8 dB dip under the payoff word |

Count: 18 rows. PASS 9 (A1, A3, A4, A5, A9, A12, A13, A15, A16), FAIL 9 (CRITICAL 3: A6, A10, MH2; minor 6: A2, A7, A8, A11, A14, A17).
