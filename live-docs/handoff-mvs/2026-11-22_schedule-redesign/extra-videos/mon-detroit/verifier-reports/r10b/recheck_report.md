# Detroit r10b: independent recheck of the post-only fixes (captions, ink, mix level)

Audited: `/root/det/out/det_r10b_2k.mp4`. Its sha256 is 9fe59613...7dd796 (verified); it is 1440x2560 with 1652 frames.
Small copy: `det_r10b_small.mp4`, 720x1280, 55.07 s.
Baseline: `det_r10_2k.mp4` (r10).

All numbers below come from my own runs. Scripts and crops are in my scratchpad (`.../scratchpad/rc/`).

What changed in the source (I diffed `src/post.py` against `frozen_r10/post.py`):
- "town," now ends at f431 and "the Tigers" starts at f431, both on the band.
- A new rule in `pick_bases`: a card stays on the band when its tight glyph box touches face boxes by less than 1e-5 of the frame area.
- A new `inkfix` ring: dark pixels (graded value < 0.30) in a ring about 2 px wide around the keyed line are set to the ink colour.
- `mix.py` is unchanged. Only the bed gain moved. `bed.wav` and `sfx.wav` are md5-identical to frozen_r10.

## Results

| ID | PASS/FAIL | r10 | r10b | Evidence |
|---|---|---|---|---|
| 1a T1 baseline (fill bottom on the 71.7 % band; the S21 top band is allowed) | **PASS** (meets the round target) | 6 cards off 0.7168: "baseball" 76.52 %, "town," 60.62 %, "the Tigers" 60.78 %, and S21 "its" / "turkey" / "around." | 4 cards off: "baseball" (f405-413) at **76.52 %**, plus S21 "its" (19.53 %), "turkey" (20.27 %) and "around." (19.53 %), which are allowed | Full-2K caption-mask scan of all 1652 frames (white min >= 235 within 2 px of black max <= 35; pixels present on >= 80 % of each card's frames). The 113 cards without descenders have their fill bottom at **71.68-71.72 %** (median 71.72) in both versions. The 50 cards with descenders measure 72.30-72.46 %. "town," is now 72.30 % (top 69.02) and "the Tigers" 72.46 % (top 68.44). The S21 cards clear the poster by +175 / +91 / +83 px at their worst frames, the same as r10. Under Rick's strict reading, "baseball" is still a 9-frame drop of 4.8 % H. |
| 1b T7 caption box vs face box (zero overlap frames) | **FAIL (minor)** | 0 overlap frames; tightest 17.7 px (f413 "baseball") | **6 overlap frames, f425-430** ("town,"), up to 7x7 px; tightest gap **-6.6 px** (f430); next 17.7 px (f413) | I used r10's method: the fill box plus 9 px top and left and 16 px right and bottom, against `bridge/faceboxes.json` (identical to frozen_r10). The overlaps grow from 1x6 px at f425 to 7x7 px at f430. **Where:** the bottom-left padding corner of the "town," box meets the top-right corner of the bounding box of the orange-cap boy's face (box 0.33-0.39 W, 0.726-0.759 H). **Why:** post.py's new rule tests only the tight glyph box and accepts contact under 1e-5 of the frame. Without the padding the fill box clears the face box (about 9 px), and the nearest caption pixel is about 47 px from the face disc (f428). The 2K crop of f428 shows "town," clear of every face and cap. No face is covered, so this is minor, but it breaks the "0 frames" probe. |
| 1c T5 max caption lag (+2 f allowed) | **PASS** | max 0.0 f, min -3.0 f (card 0, forced to f0) | max **+0.2 f** ("the Tigers" starts at 431 against its onset at 430.8), min -3.0 f; 0 cards over +2 f | 164/164 cards matched to `vo_final.wav.words.json` onsets (+0.1 s). Lag = start - (onset + 0.1) x 30. "town," keeps its start at f414 (lag -0.6). |
| 2a Rule 308 ink, darkest-2 % head-ring probe per shot | **FAIL (CRITICAL by the letter of [C] rule 308; not visible at viewing size)** | Shots reading saturated dark red or near-black in the darkest 2 %: S01 (42,7,2), S05 (73,10,12), S07 (29,6,5), S08 (58,16,4), S13 (73,11,7), S14 (36,7,3), S15 (55,16,6), S20 (43,7,3), S21 (34,6,2) | Almost unchanged: S01 (43,7,2), S05 (78,12,13), S07 (32,7,6), S08 (58,16,4), S13 (82,10,7), S14 (37,8,3), S15 (61,16,4), S20 (45,8,2), S21 (33,7,1) | **Method:** every 3rd frame; a ring at 0.88-1.18 of the face-box ellipse, for heads >= 3 % W, with caption pixels excluded. **Ring mode at luma < 55** is plum (60,36,52) in 18 of 20 shots in both versions. In r10b, S14 moved from (76,44,20) to plum; S15 stays (92,36,20). **Per-ray darkest core** (every 6th frame, heads >= 5 % W, 96 rays at r 0.85-1.30): core median r10 to r10b is S01 (52,16,11) to (55,21,17), dark red on 63 % to 54 % of rays; S05 (78,23,24) to (79,23,25), 65 %; S13 (64,16,16) to (69,17,19), 75-76 %; S14 (51,14,5) to (54,18,9), 71 % to 63 %; S20 (54,17,13) to (56,22,19), 62 % to 53 %; S07 near-black cores 29 % to **17 %** (median (34,10,9) to (46,20,16)). S02, S09, S12, S17 and S18 read clean plum (58,32,49) in both. **Targeted check of the lower head outline:** f30 dad core median (61,22,22) to (63,23,24), dark red 62 % to 65 %; f1550 (59,22,21) to (61,24,26); f490 #7 near-black cores 57 % to 20 %, but the median is still (37,15,13). **Visual check:** the orange-red inner fringe between the line and the skin on Richards at f690 is unchanged in r10b, because the new ring only catches pixels with value < 0.30. **Verdict:** the fix moved the probe by 0-3 levels in most shots. Only S07 (fewer near-black pixels) and the S14 mode improved. **Caveat:** the ring also collects dark red-brown background (S05 brick, S13 booth, S01/S20 sofa), but r10's verifier used the same probe. |
| 2b Line damage or thickening, 2K crops f30, f490, f560, f690, f1400, f1550 | **PASS** | n/a | No visible damage or thickening | Side-by-side r10 / r10b crops (head 1:1 and 2.5x) look the same: the plum line has the same weight and the same anti-aliasing, and there are no halos or blobs. Outline run widths (luma < 75, median of 9 rows through the head centre), r10 to r10b in px: f30 18 to 18; f490 5/5 to 5/5; f690 22/7 to 22/6; f1400 28/13 to 28/14; f560 is the same. At f1550 the right run is 31 to 20, where the run in r10 merged with a dark sofa shadow; the crop shows the line itself unchanged. The f560 speckled grandpa outline and the f690 stair-stepping are still there (pre-existing, not new). |
| 3a Integrated loudness, 2K (-14 LUFS) | **PASS** | -14.0 LUFS (ebur128); -14.2 (loudnorm) | **-14.0 LUFS** (ebur128); -14.1 (loudnorm); LRA 2.2 LU | ffmpeg ebur128 and loudnorm on the mp4 AAC track. mix.wav also reads -14.0. |
| 3b True peak, 2K (-1.9 to -2.2 dBTP) | **PASS (at the edge)** | -2.0 (ebur128); -1.98 (my 4x oversampled) | **-1.9** (ebur128 and loudnorm); **-1.93** (my 4x oversampled); sample peak -2.12 dBFS | The margin to the -1.9 limit is only 0.03 dB by my oversampled measure. mix.wav reads -2.01. |
| 3c True peak, small (under -1.9 dBTP) | **PASS** (fixed) | **-1.3 dBTP** (FAIL) | **-2.2** (ebur128 and loudnorm); -2.15 (4x) | The small copy now reads -14.2 LUFS (ebur128). |
| 3d Mix gains (least-squares stem fit on the mp4 audio) | **PASS** | bed -14.02, SFX -8.10 dB re VO | **bed -14.61, SFX -8.10 dB re VO** (lag 95 samples, residual -29.1 dB) | Matches the stated BED -14.67 / SFX -8.11. The bed moved by -0.59 dB and the SFX are unchanged. |
| 3e VO-to-bed mean gap (14.4-18.6 dB) | **PASS** (margin widened) | 3 s mean **14.61** (mine), 14.8 (bedcheck); integrated **13.97** (under 14.4) | 3 s mean **15.21** (mine; n 106, windows 5.2-21.6); bedcheck **15.4**; integrated **14.57** (now in range) | K-weighted. VO frames are 10 ms frames over -45 dBFS. Windows are 3 s with a 0.5 s hop. `bedcheck.py -14.67` and `-14.07` were run as given. |
| 3f Bed in VO gaps vs under VO, and where the gaps fall | **PASS** (no ducking) | +4.69 dB mean, max 4.77 | **+4.69 dB mean, max 4.77** (identical; a gain-only change) | The only 400 ms windows with VO RMS < 0.01 are **54.40-54.80 s (f1632-1644)** and **54.80-55.07 s (f1644-1652, video end)**, plus one window at 55.2-55.6 s that lies past the end of the video in the stem. All of them are in the end hold after "around." (VO energy ends at 54.41 s), where the planned payoff lift plays. **No VO-gap window falls inside the speech.** Inside the speech there are only 8 short 100 ms dips (3.2, 22.2, 26.1, 26.8, 31.9, 32.1, 34.5 and 39.5 s), and none is long enough to duck. Bed into the payoff: first 3 s -31.20, last 3 s -25.65 (+5.6 dB, the same delta as r10). |
| 4a Unintended changes outside the caption areas | **PASS** | n/a | Only ink-line pixels and encode noise changed | Every frame (1652) was diffed at 2K, excluding caption masks dilated by 30 px. The mean abs diff is a median of 1.87 levels per frame (max 3.25, f1136). 0 frames have a blurred (3 px) change over 8 levels away from dark or ink pixels. The exceptions are the dissolves at f525, f1525 and f1588 (max 13 blurred levels). The amplified diff map at f1588 follows only the character outlines in the ghosted layer, so the ink ring was applied before the blend, as intended. The caption-area changes are at f414-440 only ("town," / "the Tigers" moved). |
| 4b Poster payoff last frames | **PASS** | n/a | Unchanged beyond encode noise | f1636, f1640, f1645 and f1651: poster-quad mean luma 142.08 / 142.07 / 141.90 / 141.85 in r10 against 142.08 / 142.07 / 141.91 / 141.85 in r10b. Mean abs diff inside the poster is 3.6-4.1 levels (encode noise on fine texture); the 3 px-blurred max diff is 5.0-6.0 and there are 0 blurred pixels over 6. There is no caption on f1637-1651 in either version. |

## Other notes
- The new T7 rule in `pick_bases` (tight glyph box, contact under 1e-5 allowed) is what lets "town," sit on the padded face box at f425-430. Any future recheck should keep r10's padded-box probe, or the rule should test the padded box.
- Rule 308 needs a different fix: a ring that catches the orange-red inner fringe (bright pixels) and the dark red outer fringe at value >= 0.30. A gate at value < 0.30 leaves most of the fringe untouched.
- The 2K true peak is -1.93 dBTP by 4x oversampling, which is 0.03 dB inside the window.

## Count

| Item | r10 | r10b | Result |
|---|---|---|---|
| T1 baseline | 3 non-S21 cards off band | only "baseball" (f405-413, 76.52 %) | PASS |
| T7 caption vs face | 0 overlap frames, tightest 17.7 px | 6 frames (f425-430), -6.6 px (padding corner only) | FAIL (minor) |
| T5 max lag | 0.0 f | +0.2 f | PASS |
| Rule 308 ink probe | dark red / near-black in about 9 shots | the same about 9 shots (S07 improved) | FAIL (CRITICAL) |
| Line damage (2K crops) | n/a | none visible | PASS |
| LUFS 2K | -14.0 | -14.0 | PASS |
| TP 2K | -2.0 (-1.98) | -1.9 (-1.93) | PASS (edge) |
| TP small | -1.3 | -2.2 | PASS |
| VO-bed gap (3 s mean / integrated) | 14.61 / 13.97 | 15.21 / 14.57 (bedcheck 15.4) | PASS |
| Bed in VO gaps vs under | +4.69, end hold only | +4.69, end hold only (f1632-1652) | PASS |
| Other frame changes | n/a | ink and encode noise only | PASS |
| Poster payoff frames | n/a | unchanged | PASS |

PASS 10, FAIL (minor) 1, **FAIL (CRITICAL) 1** (rule 308 ink probe: the fix had almost no effect).
