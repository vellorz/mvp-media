# AUDIO verifier, dc16f (independent, fix round)
Video: /root/dc/out/dc16f/dc16f_2k.mp4. I re-checked the sha256: 913154c5...db24ce88, which matches COMMON.
- Audio track: AAC LC, 48 kHz, stereo, 269 kb/s, 69.566 s.
- Video track: 2087 frames at 30 fps = 69.567 s.

Scratch (scripts, frame sheets) in /tmp/claude-0/-home-user/877f8fa9-7000-5716-b5f5-ac1a726c6b02/scratchpad/au16f/:
- a1-a3.py: video audio vs mix.wav, and the joins
- m1.py: stem fit, gap, std, ducking, payoff
- s1.py, s2.py: SFX levels and spectrum
- j.py, j2.py: picture joins
- fr/*.png: frame sheets

The frozen bedcheck_dc.py and sfxcheck_dc.py were copied there and run.

## Method
- **Inputs.** bed.wav, sfx.wav, sfx_lev.wav, premix.wav and mix.wav were rebuilt on Nov 23 23:27. vo_trim.wav is unchanged: its md5 38ed7e67... equals vo_D_c4.wav.
- **New events.** sfx_events.json now holds the frames 118, 264, 330, 580, 833, 909, 1050, 1194, 1230, 1584, 1628, 1682, 1854 and 2054. That is 14 events.
- **Premix fit.** I fitted premix.wav as VO (0.1 s delay) x 0.00 dB + bed x -17.40 dB + sfx_lev x +0.60 dB. The residual is -81.5 dB.
- **Premix to mix.** mix = premix x +2.34 dB, 95 samples late, then limited.
- **Limiter.** Its gain is below -0.5 dB 4.5 % of the time and below -1 dB 2.0 % of the time. Max -2.89 dB at 46.01 s.
- **How I measure.** Levels are K-weighted on one channel. All files are dual mono.
- **What changed since dc16.** I diffed the dc16 video audio against the dc16f video audio. It differs only at 3.5-4.0 s (the thump moved 111 -> 118), 30.0 s (the click moved 905 -> 909), 61.5-62.5 s (the ding moved 1866 -> 1854) and 68.5-69.0 s (the payoff ding level). The bed and the VO are the same as dc16.

## Results
| ID | PASS/FAIL | evidence |
|---|---|---|
| A1 Integrated loudness -14 LUFS | PASS | Video track: ebur128 I -14.0 LUFS, LRA 2.7; loudnorm -14.12, LRA 3.00. mix.wav reads -14.0 / -14.11. |
| A2 True peak (-1.9 to -2.2 dBTP) | PASS (at the edge) | Video: loudnorm TP -1.93 dBTP, ebur128 -1.9. Sample peak -1.93 dBFS, 0 clipped samples. mix.wav reads -2.14 dBTP. The AAC encode adds +0.2 dB: dc16 measured -2.13 in the video, dc16f -1.93. This is inside the band by 0.03 dB. |
| A3 VO-to-bed gap 14.4-18.6 dB | PASS | 134 windows of 3 s (0.5 s hop): mean 16.72 dB, min 8.56 at 66.5 s (payoff ramp), max 21.88. Integrated gated: VO -17.13, bed -33.05, gap 15.92. Frozen bedcheck_dc.py -17.40: gap 17.8. |
| A4 Bed level std 2.3-4.0 dB | PASS | 2.48 dB (0.5 s hop), 2.74 dB (3 s hop). Range 10.57; p95-p5 8.50. |
| A5 No ducking | PASS | corr(VO, bed): -0.076 (200 ms windows, n 344), +0.011 (400 ms, n 173). bedcheck: bed in VO gaps -0.23 dB vs under the VO (max 0.23). |
| A6 No pumping / no dip for an SFX (rule 342 [C]) | PASS | Bed 68.00-68.35 s -28.43; under the payoff ding 68.45-69.05 s -26.74 (+1.7, no dip); 69.15-end -28.95. The 50 ms envelope over 67.5-69.5 s moves only with the kick pulse (-22.5 to -39.5, the same 4-step pattern each beat). |
| A7 Bed louder into the payoff than at the start | PASS | First 3 s -30.14; 65.3-68.3 s -28.39 (+1.75); last 3 s -28.16 (+1.98). Against the median: open +4.56, end +6.54 (bedcheck: +4.6 / +6.5). Small margin, as in dc16. |
| A8 SFX >= 8 LU under the VO (rule 192 [C]) | FAIL (minor), much improved | Frozen sfxcheck_dc.py at the real gain +0.60: worst -8.3 (f1854, f2054), PASS. Against the speech-gated VO within +-1.5 s: worst f1854 -9.1, PASS (was -7.4 at f1866). Against the VO during the 0.3 s event: f1628 seal ding -7.4 (was -5.6), all others <= -8.9. One event still falls 0.6 LU short on the strictest measure. |
| A9 SFX presence (rule 319: >= +4, payoff >= +6; a shortfall must be reported, rule 342) | FAIL (minor), NOT fixed | Loudest 50 ms over the bed RMS across the span: 12 events +9.0 to +9.3; f1854 +4.8 (passes +4). The payoff f2054 is -4.9 dB (K-weighted against the bed 1 s before: -2.9), so it misses +6 by about 11 dB; its per-event gain is -2.93 dB. FINDINGS.md (Nov 23 23:22) still does not report it: grep for 319, 2054, shortfall and "payoff ding" finds no audio entry. |
| A10 SFX density (rule 192 [C]) | PASS | 14 events in 69.57 s = 12.1/min. |
| A11 SFX spectrum (192: LP about 2.6 kHz, no pure tones above 2 kHz) | FAIL (minor), NOT fixed | music_dc.py still uses soft(ding(..),3000) and the 3.93x mallet partial. The dings f580, 1628, 1854 and 2054 have their strongest component above 2 kHz at 4616 / 4113 / 4616 / 3882 Hz, -26 to -32 dB relative to the fundamental, with a peak/median of 75-78 dB in 2-6 kHz: a quiet pure tone. The thumps, boom and whooshes are clean (above 2.6 kHz: -34 to -66 dB). The click f909 is broadband, -13.6 dB above 2.6 kHz. |
| A12 SFX sync with picture | FAIL (minor), mostly fixed | **Stem onsets** land within 1 ms of the logged frame for 12 of 14 events; the whooshes 1194 and 1584 are at +27 / +31 ms (fade-in). **f118 bin thump: FIXED.** fr/sheet_a: the letter leaves the hand at 112-114 and falls past the rim at 117; at 118 its tip enters the bin, and at 119 it is inside with the puff. **f909 click: improved, borderline.** fr/stack_b and stack_b2 (2K crop): no falling letter is visible. A puff outline begins over the stack at 905-906, is clear at 907-908 and grows to 915. The click at 909 lands inside the puff's growth, 3-4 f (100-133 ms) after its first outline; dc16 was 0 to -3 f. **f1854 "pie lands": NOT fixed.** fr/s19 and fr/pie (2K crop, 1838-1861): the roast is on its plate on the table from the first S19 frame (1734) through 1861 and does not move. Nothing lands at 1854. The ding falls about 4 f after the onset of the VO word "down" (61.66 s), so it plays as a word accent, not an action sound. **Re-checked in the re-rendered shots:** f264 the new X appears at 264 (absent at 263), in sync; f330 the sack lands at 329-330 with its puff at 330, in sync. **Also in sync:** f1584 leaves blowing through 1578-1589 (ambient whoosh); f2054 payoff word "writing" at 68.46 s = f2053.8. |
| A13 VO clean | PASS | vo_trim.wav is byte-identical to dc16 / dc14c (md5 38ed7e67...). The video has 0 clipped samples. |
| A14 VO pace | PASS | vo_D_c4.words.json: 237 words over 0.00-68.68 s = 3.45 words/s. |
| A15 No clicks or silence gaps | PASS | 50 ms RMS of the video track: min -45.2 dBFS at 25.45 s, p1 -40.4, none under -50. First 50 ms -22.5 dBFS; last 20 ms -29.5 dBFS (hard cut on the last frame, by design). |
| A16 Music style (melodic house / UK garage) | FAIL (minor), NOT fixed | The bed is unchanged from dc16: the dc16 and dc16f video audio differ only at the 4 SFX spots listed above. So it is still about 95 BPM, slow for house or garage; the hats are present but quiet. dc16 measurements carried over. |
| A17 Stereo | PASS | mix.wav has L = R exact; video L/R correlation 0.99998. |
| A18 Video audio = mix.wav, in sync for 69.57 s | PASS | Whole-file cross-correlation lag 0 samples; gain -0.01 dB; residual -38.7 dB (AAC). In 34 blocks of 2 s, the best lag is 0 in every block (search +-200 samples), with corr >= 0.99967. Audio 69.566 s, video 69.567 s. The video ends 1.11 s after the payoff word (rule 178: <= 1.2 s). |
| A19 Joins at 522 / 1044 / 1566 | PASS | **Picture:** final frames 521/522, 1043/1044 and 1565/1566 are pixel-identical (MAD 0.0) to the last and first frames of seg s0/s1, s1/s2 and s2/s3. Segment lengths 522 + 522 + 522 + 521 = 2087. **Frame-to-frame difference:** no spike, no duplicate and no drop. At 522: 5.19 -> 6.24 -> 6.13, inside the S06 camera move. At 1044: a smooth ramp 9.8 -> 11.25 -> 12.44 (S11 move). At 1566: flat at about 12.9-14.3. Mean RGB is continuous within 0.4 levels at each join. **Audio:** muxed once from mix.wav over the whole concatenated picture (post_seg.py), so there is no audio join; the residual around 17.4, 34.8 and 52.2 s is -31 to -54 dB. The largest local AAC error is 17.15-17.20 s (-16 dB relative, on the VO word "no", 2-8 kHz): it is codec smear on a transient, 0.2 s before the join and present in the dc16 encode too, not a join glitch. |
| A20 Probe hygiene (rules 322/343) | FAIL (minor), NOT fixed | sfxcheck_dc.py line 13 still defaults to gs = -14.56. Run without an argument, it reports SFX_WORST -23.5 PASS; the real gain +0.60 gives -8.3. The default checks the wrong gain by 15 dB. |
| MH2 Owner must-have (2) | PASS | gap 16.72 dB (integrated 15.92); -14.0 LUFS; no ducking (corr -0.08 / +0.01); bed std 2.48 / 2.74 dB; bed +1.75 to +1.98 dB over the opening into the payoff. |

## dc16 FAILs, status in dc16f
| dc16 ID | was | dc16f |
|---|---|---|
| A8 SFX >= 8 LU under the VO | FAIL minor (f1866 -7.4 speech-gated; f1628 -5.6 during the event) | PARTLY fixed: speech-gated worst -9.1 (PASS); during-event f1628 -7.4 (0.6 short) |
| A9 payoff presence / shortfall not reported | FAIL minor (-4.5 dB, not reported) | NOT fixed: -4.9 dB, still not in FINDINGS |
| A11 dings LP 3.0 kHz, partial at 4 kHz | FAIL minor | NOT fixed (code unchanged; partials at 3.9-4.6 kHz) |
| A12 SFX/picture sync | FAIL minor (f111 6-9 f early; f905 3-6 f early; f1866 no event) | f118 FIXED; f909 improved (now 3-4 f after the first puff outline, inside its growth); f1854 NOT fixed (the roast sits still on the table 1734-1861) |
| A16 music style (tempo 95 BPM) | FAIL minor | NOT fixed (bed unchanged) |
| A19 probe hygiene (sfxcheck default gain) | FAIL minor | NOT fixed (default -14.56 still in line 13) |

## Other defects / notes
- **True peak** in the delivered video is -1.93 dBTP, at the very edge of the -1.9 to -2.2 band. The AAC encode adds about 0.2 dB over mix.wav (-2.14). A limiter at about 0.74 would keep margin after encoding.
- **Narrowest VO-to-bed window:** 8.56 dB at 66.5 s (the payoff ramp). This is unchanged from dc16.
- **f118 coverage:** the bin thump marks the first letter only. The second letter falls into the bin at 120-123 with no sound, by design (one hit per beat, rule 192).
- **f1854 fix suggestion:** either animate a dish landing at about 1854, or move the ding to an action that is visible on screen. The other option is to drop it, which gives 13 events = 11.2/min, still inside rule 192.

| ID | PASS/FAIL | evidence |
|---|---|---|
| A1 loudness | PASS | -14.0 LUFS / -14.12, LRA 2.7-3.0 |
| A2 true peak | PASS (edge) | -1.93 dBTP video, -2.14 mix.wav |
| A3 VO-bed gap | PASS | 16.72 dB mean; integrated 15.92; bedcheck 17.8 |
| A4 bed std | PASS | 2.48 / 2.74 dB |
| A5 no ducking | PASS | corr -0.076 / +0.011; bedcheck -0.23 dB |
| A6 no dip / pumping (342 [C]) | PASS | -26.74 under the ding vs -28.43 before |
| A7 payoff louder than start | PASS | +1.75 / +1.98 dB; end +6.5 vs median |
| A8 SFX >= 8 LU under VO | FAIL (minor) | probe -8.3 PASS, speech-gated -9.1 PASS; during-event f1628 -7.4 |
| A9 SFX presence (319) | FAIL (minor) | payoff f2054 -4.9 dB vs +6, not reported in FINDINGS |
| A10 SFX density | PASS | 14 = 12.1/min |
| A11 SFX spectrum | FAIL (minor) | dings LP 3 kHz, partials 3.9-4.6 kHz at -26..-32 dB |
| A12 SFX/picture sync | FAIL (minor) | f118 fixed; f909 +3-4 f after the puff starts (borderline); f1854 no visible event |
| A13 VO clean | PASS | VO md5 unchanged, 0 clipped samples |
| A14 VO pace | PASS | 3.45 words/s |
| A15 no clicks / silence | PASS | min 50 ms RMS -45.2 dBFS |
| A16 music style | FAIL (minor) | bed unchanged, about 95 BPM |
| A17 stereo | PASS | dual mono, L/R corr 0.99998 |
| A18 video audio = mix, sync | PASS | lag 0 in all 34 blocks, corr >= 0.99967, residual -38.7 dB |
| A19 joins 522/1044/1566 | PASS | frames identical to the segments, no frame-diff spike, audio continuous |
| A20 probe hygiene | FAIL (minor) | sfxcheck default -14.56 |
| MH2 owner must-have (music) | PASS | 16.72 dB, -14.0 LUFS, no ducking, std 2.48, payoff +1.75..+1.98 |

Count: 21 rows. PASS 15 (A1, A2, A3, A4, A5, A6, A7, A10, A13, A14, A15, A17, A18, A19, MH2), FAIL 6 (CRITICAL 0; minor 6: A8, A9, A11, A12, A16, A20).

VERDICT: PASS
Criticals: none.
Minors: A8 (f1628 0.6 LU short during the event); A9 (payoff ding -4.9 dB, shortfall not reported); A11 (ding partials above 2 kHz); A12 (f1854 ding has no visible pie landing; f909 is 3-4 f after the puff starts); A16 (tempo); A20 (sfxcheck default gain). True peak -1.93 dBTP sits at the band edge.
