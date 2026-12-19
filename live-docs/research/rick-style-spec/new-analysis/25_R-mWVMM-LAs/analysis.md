# 25_R-mWVMM-LAs - "Why Samurai Feared The Flying Thunder" - thorough analysis

Channel "Ricks Clips". 1080x1920, 30 fps, 1,772 frames (frame n = time (n-1)/30 s), duration 59.067 s. Views 1,077,089 measured 2 days after publication (2026-11-17), so the view count is NOT comparable with the older sister videos. Analysis only; no footage copied. Every number below comes from a tool run in this session; tool and frame/timestamp are cited inline. All steps (1-6, audio, rea-video review and fields) are complete; see "Status" at the end.

Tools used: ffmpeg scene detector (`select='gt(scene,0.25)',showinfo`), every-frame jpgs in /root/work/25_R-mWVMM-LAs/f/ (mean absolute difference between consecutive frames, own script /root/work/zoom/diff.py), 3-frame contact sheets, /root/work/tools/pacing.py, PIL/numpy/scipy on full-res PNG frames at /root/work/zoom/, rea-video CLI.

---
## 1. Verified joins (step 1)

Result: **12 verified joins = 4 dissolves + 8 hard cuts (0 frames)**. Of the 11 auto candidates, **9 are real (all 9 needed a position/length correction)** and **2 were rejected**; **3 joins were added** (2 found by the ffmpeg second detector, 1 found on the contact sheets). File: joins.verified.csv.

How each frame was pinned: every-frame jpgs viewed in 8-16-frame strips around each candidate (/root/work/zoom/m_*.jpg), plus a consecutive-frame difference series (median 4.7; a hard cut shows one spike 25-55 with quiet neighbours; dissolves show 5-10 frames of mild elevation). Blend weights of the dissolves were judged by eye (first frame with a visible ghost of the incoming shot = first blended frame; first clean frame after the ghost vanishes = end + 1). Alpha estimates by least squares (/root/work/zoom/alpha.py) were confounded by camera motion and were NOT used.

| start_frame | len_f | type | bridge | source | auto candidate it came from | what the auto detector got wrong |
|---|---|---|---|---|---|---|
| 26 | 0 | hard | 2D hand-rolled bomb (lower centre f25) -> 3D bomb filling lower centre f26; same night sky | auto | 25 len 2 | 1 frame early; it is a 0-frame cut (f25 clean old shot, f26 clean new shot; diff 26.8 at f26) |
| 266 | 10 | dissolve, shape/position-matched | hero stands at same x/y with bomb raised in hand, moon ring around bomb -> same hero/bomb in the tent (head and bomb overlap) | auto | 263 len 8 | start 3 frames early (f263-265 are clean parapet), length 2 short (ghost of the incoming tent visible f266, ghost of the outgoing head still faint at f275, gone at f276) |
| 374 | 0 | hard | same tent set + same two characters; wide -> over-shoulder close-up | ffmpeg | none (missed) | missed entirely (diff 43.6 at f374; ffmpeg 12.433 s) |
| 474 | 0 | hard | same tent, captain moves from mid-ground to foreground (wide -> medium) | ffmpeg | none (missed) | missed entirely (diff 41.1; ffmpeg 15.767 s) |
| 543 | 6 | dissolve, shape/position-matched | hero holding lantern in the tent doorway (x~0.28, y~0.5) -> hero holding lantern beside the sleeping gate guard at the same x/y | auto | 545 len 4 | start 2 frames late, length 2 short (first ghost f543, last ghost f548, clean f549). The captain's falling body is a foreground object crossing the lower right at f536-545 (the diff elevation 18-21 over f536-544 is that body, not the join) |
| 573 | 6 | dissolve, shape-matched | hero head at the door gap (x~0.3, y~0.5) -> hero head with a white moon disc behind it at the same spot | auto | 575 len 4 | start 2 frames late, length 2 short (first ghost = moon ring f573, last ghost f578, clean f579) |
| 590 | 0 | hard | dark bomb leaving frame right on the hillside (f589) -> bomb rolling into camp (f590); same night palette | auto | 589 len 2 | 1 frame early; 0-frame cut (diff 36.2 at f590) |
| 970 | 0 | hard | same camp set and same three characters; tight hero -> wide camp | auto | 969 len 2 | 1 frame early (diff 37.2 at f970; ffmpeg 32.3 s) |
| 1064 | 0 | hard | same camp set; sword-snap shot -> high-angle wide of the whole camp around the barrel | added (contact sheet f1063/f1066, diff 25.5 at f1064) | none | missed entirely (ffmpeg scene score < 0.25 as both shots are dark blue) |
| 1174 | 0 | hard | close-up gold box on barrel -> medium of club soldier; bomb prop reappears lower right | auto | 1173 len 2 | 1 frame early (diff 55.1 at f1174; ffmpeg 39.1 s) |
| 1629 | 0 | hard | crater with bomb at lower centre (f1628) -> crater with bomb at lower centre in the group shot (f1629) | auto | 1627 len 4 | 2 frames early, length 4 wrong; 0-frame cut (diff 32.0; ffmpeg 54.267 s) |
| 1736 | 7 | dissolve through a white-out (fireball -> mushroom cloud) | fireball glow fills frame -> mushroom-cloud glow at top centre of the rooftop shot | auto | 1739 len 2 | start 3 frames late and length 5 short: first ghost of the roof shot f1736, the white haze is still lifting until f1742, clean at f1743. The fireball that rises f1727-f1735 is an in-shot object filling the frame (a "foreground-object wipe"); the actual join hides behind it |

**Rejected auto candidates (2)**
- 1304 len 20 (blend_err 7.5, postB 10.1): false alarm. f1297-f1345 are one continuous shot: the same banner, hill and tents stay in place; the frame whitens because lightning (a bloom VFX) relights the ground. It is an in-shot relight of the kind named in the brief. Evidence: sheet f1297-1366 and diff (peak 18.7 at f1321, quiet neighbours, no isolated spike).
- 1714 len 16 (dAB 103.5, histd 0.945): false alarm. f1708-f1723 are one continuous shot (the antlered samurai in the same pose and place; sky/sun glow and his face swap from red-eyed grin to sweat-drop f1710-f1712). Evidence: strip m_1708.jpg, diff series without a spike.

**Things that look like joins but are not (checked in the every-frame jpgs, diff spikes in brackets)**
- f26-f270 is ONE continuous camera journey (8.17 s): bomb rolls -> camp -> crane up -> aerial fly-over -> descent to a rooftop parapet. Peak diff 20.3 at f196-f199 is the hero rising into frame from the bottom edge with parapet blocks, not a join. This is the guide's "in-shot move transition".
- f317 (diff 11.2): the captain's head falls. f986 (16.2) sword spark. f1221/f1222 (14.3) sword swing. f1321 (18.7) lightning flash. f1478 (13.8) swordsman walking through frame. f1592 (11.9) a sword blade enters. f1727-f1735 fireball filling the frame (diff 25-56): same set and same characters, so the shot does not change until the dissolve at f1736.

**Second detector (ffmpeg scene>0.25) reconciliation**: it returned 6 times, 12.433 s (f374), 15.767 s (f474), 19.633 s (f590), 32.3 s (f970), 39.1 s (f1174), 54.267 s (f1629) - all 6 are real hard cuts and all 6 are in the verified list (2 of them, f374 and f474, were absent from the auto csv). ffmpeg missed the other 6 joins (f26, f266, f543, f573, f1064, f1736): the three short dissolves and the white-out dissolve are too gradual, f26 and f1064 are low-contrast dark-to-dark cuts. The auto csv found 9 of 12; ffmpeg found 6 of 12; together 11 of 12; f1064 was found only on the sheets.

Join mix: 8 hard cuts (67 %) and 4 dissolves (33 %); dissolve lengths 6, 6, 7, 10 frames (median 6.5). Every join is bridged by a position-matched object (bomb, hero head/lantern, crater, glow) or a same-set setup change. Hard cuts here fall on a word onset or within 3 frames of one (f374 +1 f, f474 -1 f, f590 +1 f, f970 -3 f, f1064 +1 f, f1174 0 f, f1629 +2 f; f26 -2 f); see the offset table in section 2. No wipe, whip, flash-cut, iris or push-through occurs as a join; the only "wipe hidden behind an object" is the fireball f1727-1735 and (weaker) the captain's body f536-545.

---
## 2. Pacing (step 2) - /root/work/tools/pacing.py on joins.verified.csv

Files: pacing.json, motion_per_frame.csv (1,772 rows: camera_speed, object_motion, framediff, caption_on per frame). All numbers below are copied from pacing.json. Shot boundaries use the join midpoint (first blended frame - 1 + len/2), so a shot that sits under a dissolve loses half the blend at each end.

### 2.1 Shot-length statistics (13 shots)
| stat | value |
|---|---|
| n | 13 |
| asl | 4.544 |
| median | 3.333 |
| mode_0p5s_bin | 3.5 |
| min | 0.467 |
| max | 15.167 |
| p10 | 0.866 |
| p90 | 11.767 |
| share_lt1 | 0.154 |
| share_lt2 | 0.308 |
| share_gt4 | 0.231 |
| shots_per_min | 13.21 |
| joins | 12 (4 dissolves, 8 hard cuts) |
| joins per 10 s | 2.03 |
| dissolve length median (f) | 6.5 |

Reading: ASL 4.54 s, median 3.33 s, mode bin 3.5 s, shortest 0.467 s (shot 7, a hill glimpse between two dissolves), longest 15.167 s (shot 11, f1174-f1628, a single continuous 3D take). 15.4 % of shots are under 1 s, 30.8 % under 2 s, 23.1 % over 4 s. The distribution is bimodal: three long takes (8.2, 12.7, 15.2 s = 36.0 s = 61 % of runtime) and ten shots of 0.5-3.7 s. 2.03 joins per 10 s sits on the lower edge of the guide's 2-4.5 per 10 s band; the guide's "shots 1.5-8.5 s" is broken by the 12.7 s and 15.2 s takes.

### 2.2 Per-section stats
| section | window s | joins | cuts/min | s per cut | shots starting n | ASL | median | min | max | share <1 s | <2 s | >4 s | shots overlapping | mean visible shot time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hook_0-3s | [0, 3.0] | 1 | 20.0 | 3.0 | 2 | 4.5 | 4.5 | 0.833 | 8.167 | 0.5 | 0.5 | 0.5 | 2 | 1.5 |
| 3-15s | [3.0, 15.0] | 2 | 10.0 | 6.0 | 2 | 3.383 | 3.383 | 3.333 | 3.433 | 0.0 | 0.0 | 0.0 | 3 | 4.0 |
| body | [15.0, 54.2] | 7 | 10.71 | 5.6 | 7 | 5.5 | 3.133 | 0.467 | 15.167 | 0.143 | 0.286 | 0.286 | 8 | 4.9 |
| payoff | [54.2, 58.95] | 2 | 25.26 | 2.375 | 2 | 2.4 | 2.4 | 1.117 | 3.683 | 0.0 | 0.5 | 0.0 | 3 | 1.583 |
| outro | [58.95, 59.07] | 0 | 0.0 | None | - | - | - | - | - | - | - | - | 1 | 0.117 |

(Windows are pacing.py constants: hook 0-3 s, 3-15 s, body 15 s to the payoff start, payoff = from "And right as ..." at 54.2 s to 58.95 s, outro = last 0.12 s. Section "shots starting here" counts shots whose start falls in the window.)

### 2.3 Cut rate vs visual-change rate
| measure | value |
|---|---|
| joins | 12 in 59.07 s = 12.2 per min = 2.03 per 10 s (dissolves 4, hard 8) |
| shots per minute | 13.21 |
| camera events (pacing.py, camera model peaks) | 66 |
| object events (residual-motion peaks) | 88 |
| caption swaps (text pops) | 183 = 3.10 per s, dwell mean 0.32 s / median 0.30 s (9 f) / p10 0.103 / p90 0.533 / max 0.933 s; caption on screen 100 % of frames |
| visual changes per min, without captions (12 joins + 66 camera + 88 object) | 168.6 (mean gap 0.356 s) |
| visual changes per min, with caption swaps | 354.5 |
| camera moving share of frames (speed > 0.12) | 43.4 % ; camera speed median 0.101, p90 0.989 (px/frame @135 w) |
| object motion median | 0.439 |
| still frames | 1.9 % of frames; longest still run 6 f; still runs over 15 f: 0 |

Reading: the CUT rate is low (12.2/min) but the VISUAL-CHANGE rate stays high (169/min without captions) because the long takes are filled with camera events (fly-over, push, orbit, fuse-spool zoom) and object events (face swaps, props, VFX). Note the camera median is only 0.10 px/frame on pacing.py's flow scale (the guide's 'motion median >= 4.5' is on a different scale and is not comparable), but the camera is moving in 43 % of frames and never still for more than 6 frames.

### 2.4 Pacing curve (5-s windows)
| window s | joins | cuts/min | cam events | obj events | caption swaps | changes/s (no captions) | changes/s (all) | cam speed | obj motion |
|---|---|---|---|---|---|---|---|---|---|
| 0.0-5.0 | 1 | 12.0 | 8 | 9 | 15 | 3.6 | 6.6 | 0.347 | 1.141 |
| 5.0-10.0 | 1 | 12.0 | 5 | 7 | 14 | 2.6 | 5.4 | 0.479 | 1.413 |
| 10.0-15.0 | 1 | 12.0 | 7 | 10 | 13 | 3.6 | 6.2 | 0.232 | 0.324 |
| 15.0-20.0 | 4 | 48.0 | 9 | 10 | 14 | 4.6 | 7.4 | 1.171 | 0.665 |
| 20.0-25.0 | 0 | 0.0 | 3 | 8 | 14 | 2.2 | 5.0 | 0.112 | 0.345 |
| 25.0-30.0 | 0 | 0.0 | 2 | 4 | 15 | 1.2 | 4.2 | 0.085 | 0.296 |
| 30.0-35.0 | 1 | 12.0 | 7 | 7 | 15 | 3.0 | 6.0 | 0.249 | 0.475 |
| 35.0-40.0 | 2 | 24.0 | 7 | 7 | 16 | 3.2 | 6.4 | 0.548 | 0.761 |
| 40.0-45.0 | 0 | 0.0 | 8 | 6 | 17 | 2.8 | 6.2 | 0.441 | 0.833 |
| 45.0-50.0 | 0 | 0.0 | 3 | 7 | 14 | 2.0 | 4.8 | 0.148 | 1.048 |
| 50.0-55.0 | 1 | 12.0 | 2 | 5 | 18 | 1.6 | 5.2 | 0.073 | 0.815 |
| 55.0-59.07 | 1 | 14.8 | 5 | 8 | 18 | 3.44 | 7.87 | 0.548 | 0.841 |

Deciles (5.91 s each):
| window s | joins | cuts/min | cam events | obj events | caption swaps | changes/s (no captions) | changes/s (all) | cam speed | obj motion |
|---|---|---|---|---|---|---|---|---|---|
| 0.0-5.91 | 1 | 10.2 | 10 | 13 | 18 | 4.06 | 7.11 | 0.32 | 1.385 |
| 5.91-11.81 | 1 | 10.2 | 4 | 5 | 15 | 1.69 | 4.23 | 0.393 | 0.776 |
| 11.81-17.72 | 2 | 20.3 | 10 | 13 | 16 | 4.23 | 6.94 | 0.619 | 0.468 |
| 17.72-23.63 | 3 | 30.5 | 7 | 9 | 17 | 3.22 | 6.09 | 0.522 | 0.517 |
| 23.63-29.53 | 0 | 0.0 | 3 | 8 | 18 | 1.86 | 4.91 | 0.081 | 0.315 |
| 29.53-35.44 | 2 | 20.3 | 8 | 8 | 17 | 3.05 | 5.93 | 0.232 | 0.484 |
| 35.44-41.35 | 1 | 10.2 | 9 | 8 | 18 | 3.05 | 6.09 | 0.519 | 0.842 |
| 41.35-47.25 | 0 | 0.0 | 5 | 6 | 21 | 1.86 | 5.42 | 0.373 | 0.788 |
| 47.25-53.16 | 0 | 0.0 | 3 | 9 | 19 | 2.03 | 5.25 | 0.092 | 0.922 |
| 53.16-59.07 | 2 | 20.3 | 7 | 9 | 24 | 3.05 | 7.11 | 0.398 | 0.889 |

Shape: a fast start (first 5 s: 3.6 changes/s without captions), a burst of 4 joins in 15-20 s (the tent/gate/hill sequence, 48 cuts/min), then a 15-s plateau with ZERO joins from 20 s to 30 s (the camp long take f590-f969, camera speed 0.08-0.11, 1.2-2.2 changes/s without captions: the quietest stretch, 25-30 s), a smaller burst 30-40 s (3 joins), the 15-s single take 39.1-54.3 s with the lowest camera speed (0.07-0.15) at 45-55 s while the object motion stays high (0.8-1.0, the fuse spool and sparks), and a closing burst (2 joins in the last 5 s: hard cut at 54.27 s and the white-out dissolve at 57.8 s).

### 2.5 Full shot list
| # | start f | end f | start tc | end tc | dur s | join in (type, first blended f, len f) |
|---|---|---|---|---|---|---|
| 1 | 1 | 25 | 0:00.00 | 0:00.80 | 0.833 | (start of video) |
| 2 | 26 | 270 | 0:00.83 | 0:08.97 | 8.167 | fast/hard, f26, 0 |
| 3 | 271 | 373 | 0:09.00 | 0:12.40 | 3.433 | dissolve, f266, 10 |
| 4 | 374 | 473 | 0:12.43 | 0:15.73 | 3.333 | fast/hard, f374, 0 |
| 5 | 474 | 545 | 0:15.77 | 0:18.13 | 2.4 | fast/hard, f474, 0 |
| 6 | 546 | 575 | 0:18.17 | 0:19.13 | 1.0 | dissolve, f543, 6 |
| 7 | 576 | 589 | 0:19.17 | 0:19.60 | 0.467 | dissolve, f573, 6 |
| 8 | 590 | 969 | 0:19.63 | 0:32.27 | 12.667 | fast/hard, f590, 0 |
| 9 | 970 | 1063 | 0:32.30 | 0:35.40 | 3.133 | fast/hard, f970, 0 |
| 10 | 1064 | 1173 | 0:35.43 | 0:39.07 | 3.667 | fast/hard, f1064, 0 |
| 11 | 1174 | 1628 | 0:39.10 | 0:54.23 | 15.167 | fast/hard, f1174, 0 |
| 12 | 1629 | 1738 | 0:54.27 | 0:57.90 | 3.683 | fast/hard, f1629, 0 |
| 13 | 1739 | 1772 | 0:57.93 | 0:59.03 | 1.117 | dissolve, f1736, 7 |

### 2.6 Joins vs narration (pacing.py narration block + own per-join table)
| measure | value |
|---|---|
| words (tsv rows 216, of which 3 are [music] caption artefacts at 16.38, 43.23, 49.12 s) | 213 real words, 3.66 w/s as counted by pacing.py on 216 tokens (3.61 w/s on 213 real words) |
| sentences / phrases | 16 / 40 |
| cuts per sentence / per phrase | 0.75 / 0.30 |
| sentences with 0 cuts | 9 of 16; max cuts in one sentence 3 |
| seconds per sentence / per phrase | 3.68 / 1.47 |
| join start within 2 f of a word onset | 75 % (chance level for this word density 61.1 %: lift +14 points, weak) |
| join midpoint within 3 f of a word onset | 91.7 % |
| join start within 3 f / 6 f of a phrase onset | 41.7 % / 41.7 % |
| join start within 6 f of a sentence onset | 41.7 % (midpoint 33.3 %) |
| last word start / video end | 58.50 s / 59.067 s = 0.567 s |
| payoff start | 54.2 s |

Per-join offset (own script from words.tsv; offsets in frames, + = join after the onset):
| first frame | spoken word at the join | nearest word onset | nearest phrase onset | nearest sentence onset |
|---|---|---|---|---|
| f26 (0.83 s) | "bomb" | "into" -2 f | +25 f | +25 f |
| f266 (8.83 s) | "So," | "he" -2 f | -2 f | +4 f |
| f374 (12.43 s) | "back." | "back." +1 f | -11 f | -11 f |
| f474 (15.77 s) | "tent." | "So," -1 f | -1 f | -1 f |
| f543 (18.07 s) | "sneaks" | "sneaks" +2 f | +8 f | +68 f |
| f573 (19.07 s) | "and" | "rolls" -4 f | +38 f | -52 f |
| f590 (19.63 s) | "into" | "into" +1 f | -35 f | -35 f |
| f970 (32.30 s) | "inside." | "So," -3 f | -3 f | -3 f |
| f1064 (35.43 s) | "Soon," | "Soon," +1 f | +1 f | +1 f |
| f1174 (39.10 s) | "one" | "one" 0 f | +51 f | -66 f |
| f1629 (54.27 s) | "And" | "And" +2 f | +2 f | +2 f |
| f1736 (57.83 s) | "finally" | "reaches" -5 f | +13 f | +109 f |

Note: the on-screen caption word-swap leads the YouTube auto-caption times by about 3-4 frames (e.g. caption "finally" appears at f1725, tsv time 57.6 s = f1729), so the offsets above are to tsv times, not to on-screen captions.

---
## 3. Audio (step 3) - /root/work/tools/audio.py on rea-video stems

Files: audio.json (+ rea-video stems /root/work/out/25_R-mWVMM-LAs/stems/original.wav, vocals.wav, music.wav). rea-video also produced stems/effects.wav (its SFX guess, 48 kHz mono, 59.118 s); audio.py was run with `--sfx effects.wav` (audio.json: stems.sfx, loudness.sfx_stem_I_LUFS, sfx_active_share). Because the music stem still contains music + SFX (the two cannot be separated cleanly), the onset lists in 3.4 stay [heuristic] candidates; the effects.wav envelope (3.7) is a second, independent estimate whose reliability is stated there. The audio is 59.118 s, 0.051 s longer than the picture (59.067 s).

### 3.1 Loudness, balance and ducking
| measure | value | tool / note |
|---|---|---|
| Mix integrated loudness | **-14.1 LUFS** | pyloudnorm / ffmpeg ebur128 on original.wav |
| Mix loudness range | 2.4 LU | ebur128 |
| Mix true peak | -2.0 dBTP | ebur128 (guide: -14 LUFS, -2 dBTP, LRA <= 3.2: all three match) |
| VO stem integrated | -14.31 LUFS | vocals.wav (VO is 95.3 % of the time active) |
| Music(+SFX) stem integrated | -29.38 LUFS | music.wav |
| SFX stem (rea-video effects.wav) integrated | **-29.33 LUFS**; active (non-silent) share 21.3 % | audio.json loudness.sfx_stem_I_LUFS / sfx_active_share. Level 8 dB over the 'music' bed is NOT shown here: effects.wav is a sparse estimate (median 50-ms level -87 dB = silence), so its integrated value is dominated by a few loud hits |
| Music-to-VO gap | mean 17.03 dB, median 17.59, by integrated 15.07, min 7.28, max 22.78, std 3.22 | 3-s window LUFS difference, audio.json music_to_vo_gap_dB |
| Music level stability | std 3.19 dB, range 15.0 dB, largest step per 0.5 s 8.37 dB | the larger swings are SFX hits inside the music stem, see 3.4 |
| Ducking | duck depth **0.88 dB** (music -37.27 dB while VO vs -36.39 dB in VO gaps), envelope correlation VO-vs-music -0.02 | = constant bed, no sidechain pumping. Separation bleed biases this toward 0 [uncertain +/-2 dB] |
| Silence | music stem is below -12 dB relative for only 2.3 % of the time; no break/silence event found | events_heuristic.breaks = none |

Gap over time (3-s windows, centre time: dB): 1.5: 16.4, 2.5: 18.5, 3.5: 20.3, 4.5: 21.1, 5.5: 21.3, 6.5: 19.7, 8.5: 18.8, 10.5: 17.0, 11.5: 15.1, 14.5: 22.6, 18.5-20.5: 15.1-14.5, 26.5-28.5: 20.0-19.9, 32.5-33.5: 11.4-11.7 (sword spark), 40.5-43.5: 13.1-10.6 (lightning / bomb opening), last windows 9.6 and 7.3 (explosion). So the bed sits 15-22 dB under the VO for most of the video and rises to 7-12 dB under the VO only at the sword spark (32.5 s), the lightning (43-44 s) and the final blast (57-59 s): the SFX moments, not a ducked music bed.

### 3.2 Music attributes (attributes only; no melody transcribed)
| attribute | value | reliability |
|---|---|---|
| Genre / sub-genre | mid-tempo, minor-key, bass-weighted pulse underscore, steady loop, no vocals; closest attribute description "dark/tense cinematic-comedy bed" | [uncertain] - inference from the numbers below, not from listening |
| Tempo | 92.3 BPM (beat tracker and tempogram agree; 89 beats, inter-beat std 32.2 ms = very steady); per 10 s window: 92.3, 99.4, 92.3, 95.7, 92.3, 92.3 | the 99.4 and 95.7 windows are estimator wobble, no real tempo change [uncertain]; octave alternatives 46.1 / 184.6; felt pulse = 92 |
| Tempo changes | none measurable | - |
| Key / mode | A minor (profile score 0.572), second D minor (0.413) | confidence [uncertain] (small margin) |
| Chroma weights | A 1.00, A# 0.87, G# 0.78, E 0.78, D 0.68, F 0.65, G 0.64, C 0.58, B 0.57 | the strong A#/G# energy next to A suggests non-tonal (SFX / low-register) content mixed into the stem [uncertain] |
| Spectral balance | sub (<60 Hz) 16.9 %, bass 60-250 Hz 47.8 %, low-mid 250-1k 24.0 %, mid 1-4k 9.4 %, high >4k 1.9 % ; centroid 1,688 Hz ; percussive:harmonic energy 1.02 ; flatness 0.0088 | 65 % of the energy is below 250 Hz: a low-register, dark bed |
| Instrumentation | cannot be measured from these numbers | [uncertain]; the guide's "plucked / pizzicato bed" is NOT confirmable here, and the high-band energy (1.9 %) is low |
| Onset density | 252 onsets = 4.26 /s ; strong onsets 51 = 8.63 per 10 s | - |
| Loop | most likely loop = 32 beats = 20.81 s (similarity 2.35 at lag 32 beats, 2.23 at 16) | [heuristic] |

### 3.3 Structure, energy and first 3 seconds
| section | start - end s | mean dB (music stem) | onsets/s | picture at the boundary |
|---|---|---|---|---|
| A | 0.09 - 33.39 | -37.8 | 4.14 | long bed through hook, tent, gate, camp long take; ends mid-shot 9 as the sword hits the bomb (f1003) |
| (low-onset hole) | 33.39 - 34.04 | -34.4 | 1.54 | the sword whack and its sparks (f985-f1040); a 0.65 s gap in the beat pattern |
| B | 34.04 - 44.47 | -35.7 | 4.60 | barrel/camp crowd, soldiers swinging, lightning at 43.4 s |
| (low-onset hole) | 44.47 - 45.05 | -35.3 | 1.72 | the bomb rises out of the lightning (f1334-f1351) |
| C | 45.05 - 53.64 | -37.7 | 4.31 | the bomb opens, fuse spool, sparks |
| D | 53.64 - 59.12 | -32.6 | 4.74 | crater approach f1610 (0.63 s before the f1629 hard cut), samurai with hammer, explosion; loudest section (+5.1 dB over C) |

Boundaries 33.39 s, 44.47 s and 53.64 s fall inside shots (shots 9, 11, 11), not on joins: the music structure follows the VFX moments (sword hit, lightning, final approach), the picture cuts do not follow the music structure. Energy curve (music stem, dB per second, copied from audio.json): 0-9 s -36.4 to -41.3 with no trend; local maxima +4 to +6 dB at 19 s (-30.3: gate door opens f568-f572 and the dissolve to the hill; SFX/music split not possible), 33 s (-35.4/-30.6: sword spark), 39-43 s (-32.7, -31.5, -34, -35.6, -30.7: swing hits and lightning), 55-58 s (-31.5, -29.9, -26.6: hammer lift and blast). The mix curve (3-s) stays within -15.3 to -25.7 dB per second (VO-dominated).

First 3 s: music starts at 0.07 s (first onset) and is already within 3 dB of its median level at 0.023 s; levels -36.9 dB (0-0.25 s), -40.5 (0.25-0.5), -34.1 (0.5-1), -34.8 (1-2), -35.2 (2-3); median over the whole video -36.8. VO starts at 0.12 s (first word "He" t = 0.00 in the caption file). First strong onset 0.813 s = the hard cut at f26 (0.833 s; offset +0.6 f). So the track opens at full bed level from frame 1 with no intro and no fade; the first strong hit is the first join.

### 3.4 Events (all [heuristic]: music + SFX share one stem; listen-check needed)
- SFX candidates (strong onsets off the 16th grid): 0.81, 1.58, 2.97, 23.89, 25.87, 43.44, 45.88, 48.46, 53.10, 54.50, 56.03 s = 11 in 59 s = 1.86 per 10 s. Picture events that fall on them (checked on the every-frame jpgs): 0.81 s = hard cut to the rolling bomb (f26); 23.89 s = guards dive, hats and buckets fly (f706-f718); 43.44 s = lightning bloom (f1313-f1320); 48.46 s = swordsman's head enters (f1450); 54.50 s = 7 f after the hard cut to the crater (f1629); 56.03 s = hammer lift (f1681-f1690). The others (1.58, 2.97, 25.87, 45.88, 53.10) have no matching single event I could confirm [uncertain].
- Low impacts: 0 (no <90 Hz thump detected, although sub-bass is 16.9 % of the energy).
- Risers (energy rises that stop), end times: 33.2, 39.87, 41.17, 47.35 s. 33.2 s is the sword-hit; 39.87 s and 41.17 s are inside the swing montage; 47.35 s is the fuse-wrapping line "...the fuze wrapped around it". [heuristic]
- Whoosh candidates (noise bursts): 50.22 and 50.50 s = fuse starts to burn and the spark flies (f1507-f1510). [heuristic]
- Stingers / drops / silences / breaks: none detected. The two low-onset holes (33.39-34.04 and 44.47-45.05 s) are the only thinning of the beat and each follows a VFX hit.
- Layered SFX density: about 1.9 candidates per 10 s, never more than 2 within 2 s. Sparse and in the bed bus, as the guide says.

### 3.5 Sync of hits to cuts and text pops (+/- 2 frames, lift = hit share / chance share over 200 random shifts; n = 12 joins is small, so lift values are indicative only)
| pair | n | hits within 2 f | chance | lift | median abs offset (f) |
|---|---|---|---|---|---|
| join start -> beat | 12 | 41.7 % (5: f374 -0.4, f474 +0.7, f573 +1.5, f590 -1.0, f1629 -0.6) | 20.0 % | 2.08 | 3.4 |
| join midpoint -> beat | 12 | 33.3 % | 20.6 % | 1.62 | 4.3 |
| join start -> strong onset | 12 | 33.3 % (f26 +0.6, f266 -1.8, f474 +0.7, f1629 0.0) | 11.0 % | 3.02 | 7.7 |
| join midpoint -> strong onset | 12 | 25.0 % | 12.0 % | 2.08 | 5.3 |
| join midpoint -> any onset | 12 | 66.7 % | 56.2 % | 1.19 | 0.9 |
| join midpoint -> SFX candidate | 12 | 8.3 % (1: f1629 / 54.50 s) | 2.3 % | 3.57 | 156.8 |
| camera event -> strong onset | 66 | 3.0 % | 11.8 % | 0.26 | 10.4 |
| camera event -> beat | 66 | 16.7 % | 20.1 % | 0.83 | 5.2 |
| object event -> strong onset | 88 | 9.1 % | 11.4 % | 0.80 | 10.7 |
| caption swap -> beat | 183 | 18.0 % | 20.1 % | 0.90 | 4.5 |
| caption swap -> strong onset | 183 | 8.2 % | 11.6 % | 0.71 | 9.5 |

Reading: hard cuts are placed on the beat grid or on a hit about twice as often as chance (the 4 hard cuts at f374, f474, f590, f1629 are all within 1 frame of a beat), but the sample is 12 joins; camera moves, face/prop events and text pops show NO sync to the music (lift 0.26-0.9): they are locked to the voice, not the beat. The picture follows the narration; the music follows the VFX.

### 3.6 Per-shot audio line (VO words in the shot, music state, SFX candidates inside)
| shot | time s | VO words in shot | music level (3-s LUFS curve at shot mid / mean of per-s dB over the shot) | VO level (3-s LUFS at mid) | music-VO gap dB (at mid) | SFX candidates inside [heuristic] | other heuristic events inside | strong music/SFX onsets in shot | effects.wav peaks inside (s, dB) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-0.83 | He rolled the bomb (4 words) | -29.6 LUFS / -36.4 dB | -13.2 | 16.4 | [0.81] | - | 1 | - |
| 2 | 0.83-9.00 | into the enemy camp, but made sure it ... they attack at sunrise. So, he (27 words) | -34.3 LUFS / -37.3 dB | -13.2 | 21.1 | [1.58, 2.97] | - | 5 | 0.9 (-19.5), 1.4 (-37.1), 4.0 (-34.8) |
| 3 | 9.00-12.43 | shows his captain the bomb he built, but the captain tosses it right back. (14 words) | -31.1 LUFS / -38.5 dB | -14.2 | 17.0 | - | - | 2 | - |
| 4 | 12.43-15.77 | A bomb that doesn't even explode? Get out of my tent. (11 words) | -35.9 LUFS / -40.2 dB | -13.3 | 22.6 | - | - | 3 | - |
| 5 | 15.77-18.17 | So, the second his captain falls asleep, he sneaks (9 words) | -32.2 LUFS / -37.8 dB | -13.8 | 18.4 | - | - | 1 | 17.05 (-35.3), 17.55 (-28.5) |
| 6 | 18.17-19.17 | out the gate and (4 words) | -28.6 LUFS / -33.1 dB | -13.5 | 15.1 | - | - | 2 | 18.95 (-24.3) |
| 7 | 19.17-19.63 | rolls it into (3 words) | -28.8 LUFS / -30.3 dB | -13.7 | 15.1 | - | - | 1 | 19.35 (-26.9) |
| 8 | 19.63-32.30 | the samurai camp. It stops by a fire, ... got to be something good inside. (43 words) | -34.6 LUFS / -37.8 dB | -16.3 | 18.3 | [23.89, 25.87] | - | 11 | 20.05 (-22.8), 21.0 (-21.2), 23.45 (-32.3), 24.95 (-35.5), 31.9 (-36.7) |
| 9 | 32.30-35.43 | So, he whacks it with his sword, but the sword just snaps. Soon, (13 words) | -24.7 LUFS / -35.6 dB | -12.9 | 11.7 | - | [33.2] | 2 | 34.7 (-32.6), 35.2 (-35.2) |
| 10 | 35.43-39.10 | the whole camp is crowded in, betting on who can crack it open while (14 words) | -34.0 LUFS / -37.9 dB | -13.9 | 20.1 | - | - | 2 | - |
| 11 | 39.10-54.27 | one guy after another takes a swing. So, ... that tube this whole time. And (53 words) | -32.8 LUFS / -35.8 dB | -15.3 | 17.5 | [43.44, 45.88, 48.46, 53.1] | [39.87, 41.17, 47.35, 'whoosh-cand 50.22', 'whoosh-cand 50.5'] | 16 | 39.2 (-35.7), 39.55 (-32.8), 41.4 (-33.2), 43.9 (-25.8) |
| 12 | 54.27-57.95 | right as the biggest guy in camp lifts a hammer over his head, it finally (15 words) | -23.7 LUFS / -34.2 dB | -14.1 | 9.6 | [54.5, 56.03] | - | 5 | 56.2 (-25.7), 57.55 (-15.4) |
| 13 | 57.95-59.07 | reaches the powder. (3 words) | -21.2 LUFS / -28.2 dB | -13.9 | 7.3 | - | - | 0 | - |

Music state key: the 3-s music LUFS curve at the shot midpoint and the mean per-second music dB over the shot; VO level = 3-s VO LUFS at the midpoint; gap = music-to-VO gap at the midpoint. Words are assigned to the shot containing their YouTube caption start time (a word that starts within ~4 frames of a join can fall on either side).

### 3.7 SFX stem (effects.wav) - what rea-video's SFX guess contains, and how far to trust it
Measured with soundfile/numpy on /root/work/out/25_R-mWVMM-LAs/stems/effects.wav (own one-off script, 50-ms RMS envelope; peaks = level > P90 (-37.1 dB) with prominence 6 dB and 0.3-s spacing).
- Level: integrated -29.33 LUFS (audio.py); envelope percentiles 5/25/50/75/95/99 = -100 / -94 / -87.3 / -53.6 / -28.1 / -20.2 dB; 16.6 % of the 50-ms frames are above -45 dB and 12.6 % above -40 dB. It is silent in most of the video and appears in bursts: this matches the "sparse, no silence moments" guide pattern only partly - the music bed carries the continuous layer and the SFX layer is event-only.
- Envelope vs other stems: correlation with the music stem 0.47, with the vocals stem 0.07 (so it is not leaked VO; it does share content with the music stem, e.g. the same hits appear in both).
- Per-second mean level (dB, seconds 0-58): -72.7 -56.1 -81.5 -87.5 -47.0 -54.9 -68.4 -95.8 -94.2 -95.2 -56.4 -92.6 -64.9 -93.8 -87.1 -96.7 -92.0 -50.8 -74.3 **-31.6** **-37.2** -53.2 -97.9 -64.1 -66.1 -76.3 -93.1 -96.3 -101.3 -95.6 -104.0 -76.6 -67.4 -69.2 -66.2 -69.6 -84.6 -70.1 -73.3 -41.7 -61.3 -64.1 -90.5 -68.8 -62.6 -81.6 -79.1 -93.7 -92.1 -86.0 -92.3 -93.5 -94.6 -80.9 -86.9 -76.1 -46.7 -53.3 **-23.7**. The three loudest seconds are 19-20 s (gate door and bomb rolling out), 20-21 s, and 58-59 s (the blast).
- Peaks (s, dB) and the picture event at that time (every-frame jpgs): 0.90 (-19.5) = ball impact after the hard cut at f26 (0.833 s; the cut leads the hit by 2 frames); 17.55 (-28.5) = the captain collapses (f523-f538); 18.95 (-24.3) = gate door swings open (f568-f572); 19.35 (-26.9) = the dissolve to the hill (f573-f578); 20.05 (-22.8) and 21.00 (-21.2) = bomb rolls into the camp and stops by the fire (f602, f631); 23.45 (-32.3) = guards dive (f705); 34.70 (-32.6) = the sword snaps (f1042; word "snaps." 34.7 s); 39.20 and 39.55 (-35.7, -32.8) = sparks from the club swing (f1189-f1198); 41.40 (-33.2) = the next swing (f1240-f1250 region) [uncertain]; 43.90 (-25.8) = lightning (f1318-f1330); 56.20 (-25.7) = hammer lift (f1685); **57.55 (-15.4, the loudest event in the video) = the blast: the fireball enters the frame at f1727 = 57.53 s**. Weaker peaks at 1.40, 4.00, 17.05, 24.95, 31.90, 35.20 s (-35 to -37 dB) have no unique picture event [uncertain].
- Reliability: rea-video's effects.wav is a spectral/transient estimate. Its big peaks line up with identifiable picture events (13 of the 20 peaks were matched to a frame-level event within about 3 frames, 1 is uncertain, 6 weak ones have no event), so the loud ones are trustworthy as "SFX hits"; weak peaks (< -33 dB) and the exact attack time (+/- 50 ms envelope hop) are not. It misses nothing I could see on the big events but it also lacks the sword-whack at 32.8-33.0 s (that hit lives in the music stem, riser end 33.2 s), so it is incomplete [uncertain].
- Sync of SFX peaks with joins: 1 of 12 joins (f26) is within 2 f of an effects.wav peak (0.90 s); the blast (57.55 s, f1727) leads the white-out dissolve (f1736) by 9 frames; every other loud SFX is a diegetic action (door, dive, snap, swing, thunder, hammer, blast), i.e. SFX follow the picture events, not the joins.

---
## 4. Transcript and script (step 4)

Source: transcripts/txt/25_R-mWVMM-LAs.words.tsv and .txt (YouTube auto captions). Two artefacts handled: (a) "[music]" tokens at 16.38, 43.23 and 49.12 s are caption artefacts, not words (not counted); (b) at 16.00-16.50 s the caption file reads "the second [music] his captain" and the on-screen captions (frames f481-f499) read "the second" then "his" then "captain", so the sentence is "the second his captain falls asleep" (the [music] token simply sits between two real words). "flying thunder" (43.3-43.9 s) is what the on-screen captions show (f1300-f1312 "flying", f1315-f1330 "thunder."), and it matches the title "Flying Thunder". No word was changed.

### 4.1 Full transcript with sentence start times
| # | start s | frame | end of last word start s | words | text | beat in the story template |
|---|---|---|---|---|---|---|
| 1 | 0.00 | 1 | 3.40 | 15 | He rolled the bomb into the enemy camp, but made sure it wouldn't go off. | HOOK (strange act + paradox: a bomb that must not explode) |
| 2 | 3.80 | 115 | 7.90 | 14 | You see, 10,000 samurai are camped outside his city, and they attack at sunrise. | WORLD RULE with the "You see," marker + the one number + deadline |
| 3 | 8.70 | 262 | 12.40 | 16 | So, he shows his captain the bomb he built, but the captain tosses it right back. | DOUBTER set-up (authority refuses) |
| 4 | 12.80 | 385 | 13.90 | 6 | A bomb that doesn't even explode? | DOUBTER line (mockery, delivered as an unquoted character line; captain) |
| 5 | 14.80 | 445 | 15.20 | 5 | Get out of my tent. | DOUBTER line / expulsion (unquoted character line) |
| 6 | 15.80 | 475 | 20.40 | 19 | So, the second his captain falls asleep, he sneaks out the gate and rolls it into the samurai camp. | ESCALATION 1 (plan: time marker "the second ... falls asleep") |
| 7 | 20.80 | 625 | 24.00 | 12 | It stops by a fire, and every guard nearby dives for cover. | ESCALATION 1 consequence (tension) |
| 8 | 24.50 | 736 | 25.20 | 3 | Then, nothing happens. | PUNCH LINE (3-word deflation; the guide's "then ..." marker) |
| 9 | 25.80 | 775 | 28.10 | 10 | One guy creeps over, picks it up, and shakes it. | ESCALATION 2 |
| 10 | 28.30 | 850 | 31.70 | 15 | It's a dud, but it's sealed shut, so there's got to be something good inside. | ESCALATION 2 + question planted (what's inside?) |
| 11 | 32.40 | 973 | 34.70 | 12 | So, he whacks it with his sword, but the sword just snaps. | ESCALATION 3 (physical failure gag, sword snaps) |
| 12 | 35.40 | 1063 | 40.70 | 22 | Soon, the whole camp is crowded in, betting on who can crack it open while one guy after another takes a swing. | ESCALATION 3b (crowd / stakes rise) |
| 13 | 41.30 | 1240 | 42.00 | 4 | So, what's in there? | TURN (rhetorical question) |
| 14 | 42.40 | 1273 | 48.80 | 25 | Well, it's called flying thunder, and inside that ball is a little wooden tube with the fuse wrapped around it like thread on a spool. | REVEAL (name + mechanism + everyday analogy "like thread on a spool") |
| 15 | 49.50 | 1486 | 53.70 | 16 | So, instead of burning through in seconds, it's been creeping around that tube this whole time. | REVEAL explanation (why it looked like a dud) |
| 16 | 54.20 | 1627 | 58.50 | 19 | And right as the biggest guy in camp lifts a hammer over his head, it finally reaches the powder. | PAYOFF (consequence lands on the last word "powder") |

Frames = round(start_s * 30) + 1.

### 4.2 Measures
| measure | value | guide target / note |
|---|---|---|
| Runtime | 59.067 s (video) | guide 58-64 s |
| Words | 213 real words (216 tsv rows incl. 3 [music] artefacts) | guide ~225 |
| Words per second | 3.61 (213 words / 59.07 s); 3.66 as counted by pacing.py on 216 tokens; 3.61 from first word to last word start+0.5 s | guide 3.4-4.1 : inside |
| Sentences / mean words per sentence | 16 / 13.3 (range 3-25) | guide mean 15 |
| First word start | 0.00 s | guide <= 0.2 s : inside |
| Hook | sentence 1, 15 words, ends 3.4 s | guide 9-21 words : inside. Type: "He [did strange concrete thing] to [object] into [place], but [paradox]" = strange act + built-in contradiction; no quoted warning line (unlike #14) |
| Hook oddity stated in sentence 1 | yes (a bomb deliberately set not to go off) | rule 1 |
| World rule | "You see," at 3.80 s (6.4 % of runtime); the only "You see," in the video | guide 3-8 s : inside |
| Doubter | s.3-5, 8.7-15.2 s (14.7-25.7 %): captain scorns the bomb. Lines are unquoted | guide: quoted line; here 2 character lines without quote marks: "A bomb that doesn't even explode?" and "Get out of my tent." |
| Number of quoted lines | 0 formal quotes; 2 character lines (s.4, s.5), plus 1 narrator question (s.13) | - |
| Escalations | 3 (s.6-8, s.9-10, s.11-12), time markers "the second ... falls asleep", "Then,", "Soon," | guide 2-3 : inside |
| Turn | "So, what's in there?" at 41.30 s = 69.9 % of runtime | guide "Wait, what?" style turn; here a plain question |
| Reveal position | reveal sentence starts 42.40 s = **71.8 %**; the name "flying thunder" at 43.90 s = 74.3 %; the mechanism analogy "like thread on a spool" at 48.10-48.80 s = 81.4-82.6 % | guide 50-85 % : inside |
| Payoff | sentence 16 starts 54.20 s = 91.8 %; last word "powder." starts 58.50 s = 99.0 % | rule 19 |
| Last word vs video end | last word starts 58.50 s; video ends 59.067 s: **0.567 s** after the last word starts | guide <= 1.2 s : inside |
| Longest start-to-start interval between words | 0.9 s ("10,000" at 4.3 -> "samurai" 5.2, and "explode?" 13.9 -> "Get" 14.8); both contain the word itself; largest gap between a sentence end word start and the next start: 0.9 s | guide: <= 3 gaps > 0.8 s and none > 1.2 s : inside (2 intervals of 0.9 s, 1 of 0.8 s ("sunrise." 7.9 -> "So," 8.7)). True silence length needs the vocals stem (see 3.1: VO active 95.3 % of the time, i.e. 4.7 % = 2.8 s of silence in total) |
| Numbers used | 1 digit-number ("10,000"); other quantity words: "one guy" (twice), "the second", "seconds" | guide 1-4 concrete numbers : inside |
| Roles not names | yes: "he", "his captain", "the samurai", "one guy", "the biggest guy in camp"; no personal names | rule |
| Joke / punch lines | "Then, nothing happens." (24.5 s), "It's a dud," (28.3 s), "the sword just snaps." (34.0 s) | one every 10-15 s : yes |
| Sentence length rhythm | 3-6 word punches (s.4, 5, 8, 13) between 12-25 word run-ons (s.12 = 22, s.14 = 25) | same rhythm as guide |
| Ending device | consequence + payoff on the last word, explosion image on the last 3 captions; no CTA, no end card | rule 19 |

### 4.3 Mapping to the guide template
hook (0.0-3.4) -> world rule (3.8-7.9) -> doubter (8.7-15.2) -> escalation 1 (15.8-25.2: plan, bomb rolled in, deflation) -> escalation 2 (25.8-31.7) -> escalation 3 (32.4-40.7) -> turn (41.3) -> reveal (42.4-53.7) -> payoff (54.2-58.5). The one structural difference: there is no "twist about the human motive"; the reveal is purely mechanical (what the object is), and the hook's promise ("made sure it wouldn't go off") is only paid off in the last second: the bomb does go off - the explanation (fuse wound like thread on a spool, "creeping around that tube") is the reason it LOOKS like a dud. The setup uses a sealed object seen from outside for 25 s (s.6-12) before the interior reveal, so the image of the interior (exploded view of the ball, f1351-f1600) is itself the reveal shot.

---
## 5. Sampled-frame design analysis (step 5)

Method: 30 full-res frames (1080x1920 PNG, `ffmpeg -ss (f-1)/30`) saved as /root/work/zoom/25_R-mWVMM-LAs_<frame>.png, at least one per verified shot (13 shots), extra frames in the three long takes (shot 2: f40, f100, f160, f225; shot 8: f620-f950; shot 11: f1200-f1610). Measures: caption bbox by white-pixel mask (script /root/work/zoom/cap.py), palette by PIL median-cut on a 135x240 copy (/root/work/zoom/pal.py, share of frame in %) plus getpixel samples, head width by cream-blob bbox (/root/work/zoom/head2.py; cream fill only, outline excluded, so true head width incl. outline is about +2 x outline), torso/limb widths by hue masks and scanlines (body2.py, meas.py), camera by motion_per_frame.csv (camera_speed in px/frame at 135 w; > 0.12 = moving).

### 5.0 What the picture is (asset type)
One hybrid look in all 13 shots: **flat 2D drawn bean characters (cream head, one-colour costume, thick near-black ink outline, stick limbs) composited into 3D game-engine sets** (PBR light, volumetric haze, DOF, bloom, cast shadows) with 3D props (bomb, fuse spool, hammer) and particle/CG VFX (lightning, sparks, fire, mushroom cloud). The caption layer is the only true overlay; there are no arrows, labels, logos, end card or illustration inserts. The characters are NOT lit by the set (their fill colours stay flat, skin #F6F0F5 in a blue night, no coloured rim), but they cast soft contact shadows on the ground (f13, f620) and take set DOF blur in the wides.

### 5.1 Caption typography measures (clean frames; the others are contaminated by white scene content)
| frame | word on screen | white-ink bbox x (px) | width % W | height px (ink, no outline) | bottom of ink y (baseline) | baseline % H | centre x % W | black outline run (px) |
|---|---|---|---|---|---|---|---|---|
| 13 | rolled | 435-644 | 19.4 | 54 (no descender) | 1376 | 71.7 | 50.0 | 7 |
| 40 | enemy | 418-663 | 22.8 | 53 (+descender y: bottom 1389) | 1376 baseline, 1389 descender | 71.7 | 50.0 | 7 |
| 100 | go off. | 417-659 | 22.5 | 69 (ascender+descender) | 1376 base | 71.7 | 49.8 | 8 |
| 160 | Samurai | 384-691 | 28.5 | 55 | 1376 | 71.7 | 49.8 | 7 |
| 225 | they attack | 327-751 | 39.4 | 67 | 1376 base | 71.7 | 49.9 | 7 |
| 620 | camp. | 429-648 | 20.4 | 53 | 1376 base | 71.7 | 49.9 | 7 |
| 700 | nearby | 415-668 | 23.5 | 66 | 1376 base | 71.7 | 50.1 | 7 |
| 800 | over, | 451-626 | 16.3 | 54 | 1376 base | 71.7 | 49.9 | 7 |
| 1090 | whole camp | 317-761 | 41.2 | 65 | 1376 base | 71.7 | 49.9 | 7 |
| 1360 | ball is | 431-651 | 20.5 | 55 | 1376 | 71.7 | 50.1 | 7 |
| 1410 | the fuze | 387-690 | 28.1 | 56 | 1376 | 71.7 | 49.9 | 7 |
| 1460 | on a spool. | 337-741 | 37.5 | 66 | 1376 base | 71.7 | 49.9 | 7 |
| 1570 | around | 410-667 | 23.9 | 53 | 1376 | 71.7 | 49.9 | 7 |

Summary: heavy rounded/grotesque sans (Montserrat/Arial-Black class, as the guide: exact face not identifiable), lower-case as spoken, punctuation kept, 1-3 words per caption (1-2 here; widest "whole camp" 41.2 % W), white fill #FFFFFF, black outline measured 5-6 px (a 280-px crop of f620 enlarged 4x: outline about 22 px = 5.5 px) plus a black drop shadow offset about +3 px down-right, tracking default 0 %, single line, centred at 49.7-50.1 % W, **ink height 53-55 px (2.8 % H) = cap/ascender height, baseline at y = 1376 = 71.7 % H in every clean frame (descenders reach 1389)**, x-height about 37 px (f620 crop). Identical to the guide's rule 12/13 (cap 54 px, baseline 71.7 % H). Hard swap, no animation; the caption is on top of every join and dissolve (f266-f275, f543-f548, f573-f578, f1736-f1742 all show an unbroken caption). Caption swaps 183, dwell median 0.30 s. Contaminated rows not shown: f320, f420, f500, f560, f585, f1150, f1200, f1260, f1330, f1520, f1610, f1650, f1700, f1760 (the white mask picked up faces/lightning/walls); all of these frames show the same caption style by eye.

### 5.2 Palette and grade per frame (PIL median-cut, 6 colours, % of frame; luma = Rec.709 on the 135x240 copy)
| frame | top colours (hex, share) | mean luma | p2 | p98 | mean sat | corner/centre luma |
|---|---|---|---|---|---|---|
| 13 | #383945 25 %, #2A2C3C 20 %, #5E463D 19 %, #3D4454 17 %, #635351 12 %, #868E92 8 % | 0.28 | 0.14 | 0.96 | 0.33 | 0.40 |
| 40 | #292D3E 27 %, #383741 20 %, #1C1F2F 18 %, #3C4358 17 % | 0.22 | 0.09 | 0.50 | 0.31 | 0.66 |
| 100 | #1F2740 26 %, #3E2F31 23 %, #5D4F56 19 %, #453C46 17 %, #9C877A 8 % | 0.26 | 0.12 | 0.84 | 0.38 | 0.44 |
| 160 | #3A3E4A 24 %, #252A3C 24 %, #505154 20 %, #535A65 15 %, #68738C 10 % | 0.28 | 0.12 | 0.46 | 0.24 | 0.68 |
| 225 | #262B3F 22 %, #65595A 21 %, #836F66 19 %, #504244 17 %, #363D53 13 %, #B5B6AD 7 % | 0.35 | 0.12 | 0.96 | 0.28 | 0.67 |
| 320 | #85665D 22 %, #96786D 22 %, #443740 21 %, #6F3435 17 %, #8D3933 10 %, #B4A798 8 % | 0.38 | 0.12 | 0.92 | 0.37 | 0.71 |
| 420 | #2F2A36 28 %, #967F71 21 %, #735A54 17 %, #962423 15 %, #632625 12 %, #C5C3AD 8 % | 0.35 | 0.12 | 0.98 | 0.41 | 0.70 |
| 500 | #896960 24 %, #4A3B43 20 %, #9A7D72 19 %, #7C2E2F 19 %, #95362F 9 %, #C0AC93 9 % | 0.39 | 0.13 | 0.84 | 0.39 | 0.67 |
| 560 | #1E1818 27 %, #422A1E 20 %, #593E2A 16 %, #9E713F 14 %, #784B29 13 %, #D7B77E 10 % | 0.29 | 0.07 | 0.91 | 0.48 | 0.77 |
| 585 | #303035 26 %, #3C424E 23 %, #5C6783 19 %, #474F64 13 %, #A3AAB2 7 % | 0.33 | 0.16 | 0.96 | 0.22 | 0.51 |
| 620 | #4E3027 23 %, #282F46 22 %, #3F4863 20 %, #6F4B3C 14 %, #C29C74 10 % | 0.31 | 0.14 | 0.81 | 0.45 | 0.41 |
| 700 | #3A4562 27 %, #2C3146 21 %, #553528 20 %, #74472E 18 %, #A89C93 8 % | 0.31 | 0.12 | 0.92 | 0.46 | 0.58 |
| 800 | #3D455F 26 %, #583528 20 %, #2A3045 20 %, #77472B 19 %, #B9977B 7 % | 0.31 | 0.12 | 0.90 | 0.48 | 0.77 |
| 900 | #3D4763 28 %, #2C3045 22 %, #54352A 20 %, #784C34 15 %, #BC9877 7 % | 0.31 | 0.11 | 0.90 | 0.48 | 0.66 |
| 950 | #262A3E 27 %, #52454D 23 %, #583121 16 %, #7A594A 16 %, #C2AC8D 8 % | 0.30 | 0.12 | 0.93 | 0.46 | 0.48 |
| 1020 | #20263B 22 %, #3D3A4A 21 %, #524B5B 20 %, #2C2733 16 %, #958F97 6 % | 0.25 | 0.12 | 0.93 | 0.36 | 0.31 |
| 1090 | #484451 26 %, #252533 19 %, #46302C 17 %, #5F5E6E 16 %, #B3ABA3 8 % | 0.29 | 0.09 | 0.93 | 0.36 | 0.41 |
| 1150 | #211F2A 22 %, #433131 22 %, #434A63 22 %, #794B30 14 %, #EDDCBC 12 % | 0.33 | 0.06 | 0.93 | 0.38 | 0.64 |
| 1200 | #2C2123 25 %, #3F3944 22 %, #504855 19 %, #222333 14 %, #9A9092 8 % | 0.24 | 0.11 | 0.92 | 0.33 | 0.52 |
| 1260 | #322121 23 %, #4F464F 20 %, #47383C 17 %, #232331 17 %, #9B908F 8 % | 0.25 | 0.12 | 0.91 | 0.36 | 0.53 |
| 1330 | #252D44 20 %, #61616B 19 %, #3F4153 17 %, #8A8F9A 15 %, #D4DEE8 12 % | 0.39 | 0.14 | 0.99 | 0.23 | 0.41 |
| 1360 | #1D253B 26 %, #393641 19 %, #3D3F50 18 %, #372E35 14 % | 0.21 | 0.12 | 0.39 | 0.36 | 0.65 |
| 1410 | #2B232A 25 %, #1C2339 20 %, #323139 18 %, #363D50 16 % | 0.20 | 0.11 | 0.43 | 0.37 | 0.48 |
| 1460 | #25202B 28 %, #393644 26 %, #1E2133 17 %, #F8E8DB 14 % | 0.29 | 0.11 | 0.94 | 0.33 | 0.37 |
| 1520 | #1B2239 21 %, #343A4A 20 %, #252434 18 %, #232D46 18 % | 0.20 | 0.12 | 0.53 | 0.39 | 0.44 |
| 1570 | #2E3342 25 %, #1D253C 23 %, #232331 17 %, #A77955 9 % | 0.22 | 0.12 | 0.70 | 0.42 | 0.32 |
| 1610 | #312628 26 %, #4C4E5A 25 %, #3C363B 15 %, #5C6B8C 12 %, #8192B4 11 % | 0.29 | 0.13 | 0.63 | 0.23 | 0.99 |
| 1650 | #748AB3 23 %, #2D2B35 22 %, #3D3D45 17 %, #52494C 16 % | 0.37 | 0.14 | 0.71 | 0.27 | 0.84 |
| 1700 | #586789 21 %, #6F7FA4 20 %, #343340 20 %, #604842 15 % | 0.36 | 0.12 | 0.66 | 0.30 | 1.02 |
| 1760 | #3E4256 30 %, #C1926B 23 %, #D2C4BE 18 %, #856358 12 %, #FBD999 8 % | 0.51 | 0.13 | 0.96 | 0.35 | 0.45 |

getpixel samples: hero skin #F6F0F5 (f225, cool near-white; captain skin #FFFAF3 warm, f320), outline/pupil #221C27 and #201D23 (near-black violet, not pure black), hero teal #73D2BD lit / #3A8B70 shaded (f225 / f13), night sky #232A42 (f225), moon #EDEBE7, parapet stone #60585D, dirt path #734D39 (f13), tent cloth #8B7475, captain robe #601F3E (shaded), blue-hour sky #51699B (f1650), blast orange #FA9C3E and roof stone #6A5F62 (f1760), armour gold #C88124 (f1650), fuse-spool wood #F4B166 (f1410), barrel black #000000 (f1090, the one pure-black).

Grade (all 30 frames): mean luma 0.20-0.51 (guide 0.33-0.56: 20 of 30 frames fall below 0.33 - the night wides, the dark bomb/fuse-spool shots; only the tent, the blue-hour and the final frames reach the guide band), saturation 0.22-0.48 (guide 0.37-0.66; 16 of 30 below 0.37), **p2 0.06-0.16 (all >= 0.05, lifted blacks as the guide)**, p98 0.39-0.99 (guide >= 0.84: 20 of 30 frames reach it; the 10 that do not are f40 0.50, f160 0.46, f620 0.81, the fuse-spool shots f1360 0.39, f1410 0.43, f1520 0.53, f1570 0.70, and the blue-hour frames f1610 0.63, f1650 0.71, f1700 0.66: highlights are muted in dark close props and in blue hour). Palette story: night blue-violet (#1F2740 ... #3D4763) is the base for f1-f270 and f576-f1628, warm interiors (tent/gate/lantern: #85665D, #96786D, #6F3435, #D7B77E) at f271-f589, orange fire/lantern accents (#9E713F, #C29C74) in the camp, and a final palette flip across the last dissolve: f1629-f1700 turns to blue-hour (#748AB3 23 %, #586789 21 %, mean luma 0.36) and the last shot f1760 to warm daylight/blast (#C1926B 23 %, #FBD999 8 %, luma 0.51, the brightest frame of the video). This follows the guide's rule 15 (palette flips with the beat), with the twist that the video ends in daylight although the story is "attack at sunrise".

Vignette (corner luma / centre luma; guide: interiors 0.33-0.42, none outdoors by day): strong in the night wides f13 0.40, f620 0.41, f1020 0.31, f1090 0.41, f1330 0.41, f1460 0.37, f1570 0.32; light in f1610 0.99, f1650 0.84, f1700 1.02 (daylight, none), f1760 0.45 (blast glow centre). 

### 5.3 Per-frame design blocks (30 frames, 13 shots)
Every block answers (A) set surface ink/paint and (B) body construction. Numbers: head width = cream fill blob % W (head2.py); torso % of head width (body2.py/meas.py, f225 and f900 measured by scanline); outline px by 3x crops. "[uncertain]" where not measured. Qualitative comments are from the full-res PNGs and the contact sheets.

Findings that hold for all 30 frames (measured once, cited per frame below):
- (A) Set: no ink line on any set edge (walls, tent poles, rocks, hills, banners, bomb); surfaces are lit 3D with PBR shading, bloom, haze and DOF (p2 0.06-0.16, vignette 0.31-0.41 corner/centre in night wides). The only drawn lines on the set are the white 4-7 px crack/slash marks with a thin black edge (f1330, f1610 area) and the posterised mushroom smoke (f1760). So "inked and painted" is carried by the characters, not the set. Geometry is clean (straight tent poles, round bomb); the wonky look comes from the characters standing in it.
- (B) Bodies: flat one-colour tube torsos, stick limbs 18-19 px (about 6 % of head width) with no elbow/knee joint detail, hands and feet as small black blobs/mittens, head about 1/3 of figure height (f225: head+topknot to feet about 1,088 px), outline 6-22 px varying thick-to-thin (about 5 % of head width, about twice the guide's 2.5 %).

| shot | frame | head width % W | palette (top 3, f5.2) | A: set surface | B: body | camera / overlay |
|---|---|---|---|---|---|---|
| 1 | 13 | 29.0 | #383945, #2A2C3C, #5E463D | dirt road and lantern post lit 3D, no ink on road edge; contact shadow under hero (soft, not inked) | hero torso narrow tube, outline about 7-9 px, stick legs mid-stride, arm swing bends at no visible elbow | cam median 1.05 px/f (moving); caption "rolled" baseline y=1376 |
| 2 | 40 | [uncertain] (ball fills foreground) | #292D3E, #383741, #1C1F2F | black iron bomb lit 3D, specular only; hills and camp lights far, haze | no body in frame (prop shot) | slow glide, cam median 0.09; caption "enemy" |
| 2 | 100 | small (camp wide) | #1F2740, #3E2F31, #5D4F56 | moon and camp in haze, DOF blur, no outlines | figures 9-12 % W heads, tiny sticks | slow glide; caption "go off." |
| 2 | 160 | [uncertain] | #3A3E4A, #252A3C, #505154 | stone parapet #60585D, wall texture painted-looking but a lit PBR map | no body / distant | caption "Samurai" 28.5 % W |
| 2 | 225 | 29.0 | #262B3F, #65595A, #836F66 | moon #EDEBE7 against sky #232A42; wall edge clean, no line | hero head outline 6-22 px varying (3x crop), torso 21/27/30/38/31 % of head width at shoulder/chest/waist/hip/hem, 279 px tall = 89 % of head width, limbs 18-19 px | caption "they attack" 39.4 % W; end of 11.6 s glide |
| 3 | 320 | captain 22.8, kid 19.6 | #85665D, #96786D, #443740 | tent cloth #8B7475 lit by lamps, carpet pattern painted texture but flat UV, no edge ink | captain tall robe #601F3E tube, kid bowing; both outline thick; heads ramp 22.8 vs 19.6 | camera move small; caption contaminated by white walls |
| 4 | 420 | captain 32.5, kid 30.0 | #2F2A36, #967F71, #735A54 | low-angle tent, red carpet 3D | captain hat and robe flat colour, sweat drop drawn 2D, outline about 8 px | hard cut at f374 into this shot |
| 5 | 500 | captain 22.4 | #896960, #4A3B43, #9A7D72 | tent interior, vignette corner/centre 0.67 | head to body ratio about 1:3, mittens for hands | shot starts at hard cut f474 |
| 6 | 560 | guard 21.6, hero 17.1 | #1E1818, #422A1E, #593E2A | warm lantern gate, sat 0.48 (highest of the video) | guard plaid armour flat pattern, hero small | dissolve f543 (len 6) |
| 7 | 585 | 19.1 | #303035, #3C424E, #5C6783 | night road, haze | hero stick legs, tube torso | dissolve f573 (len 6), hard cut f590 |
| 8 | 620 | [uncertain] | #4E3027, #282F46, #3F4863 | camp wide, corner/centre 0.41, DOF | 9-12 % W heads at the fire | start of the 12.7 s take, caption "camp." |
| 8 | 700 | [uncertain] | #3A4562, #2C3146, #553528 | camp wide, fire glow bloom | seated figures as flat tubes | caption "nearby" |
| 8 | 800 | 30.6 | #3D455F, #583528, #2A3045 | mound and tents lit 3D | head 30.6 % W (foreground figure) | caption "over," |
| 8 | 900 | 29.9 | #3D4763, #2C3045, #54352A | camp wide, no ink on tents | guard torso 53-77 % of head width, widest at hem (a bell/A-shape) | cam low |
| 8 | 950 | 32.9 | #262A3E, #52454D, #583121 | ground and mound lit | largest head of the take | end of take f969 |
| 9 | 1020 | 31.3 | #20263B, #3D3A4A, #524B5B | corner/centre 0.31 (strongest vignette) | single figure on a crate, stick legs | hard cut f970 |
| 10 | 1090 | leader 15.7, foreground 22-30 | #484451, #252533, #46302C | barrel pure #000000 (the only pure black), torch bloom | spear held straight, hands as blobs | caption "whole camp" 41.2 % W; hard cut f1064 |
| 10 | 1150 | 35.3 | #211F2A, #433131, #434A63 | torch flame #EDDCBC bloom, haze | largest head 35.3 % W, close figure | hard cut f1174 follows |
| 11 | 1200 | 19.9 | #2C2123, #3F3944, #504855 | hill and haze; lightning relight is an in-shot light change (not a join) | small figures | start of 15.2 s take |
| 11 | 1260 | 24.3 | #322121, #4F464F, #47383C | dark ground, PBR | head 24.3 % W | take continues |
| 11 | 1330 | [uncertain] | #252D44, #61616B, #8A8F9A | drawn white crack lines 4-7 px with black edge on the road (2D overlay on 3D ground); p98 0.99 (lightning flash) | no body | the lightning relight |
| 11 | 1360 | none | #1D253B, #393641, #3D3F50 | dark hill, p98 0.39 (dim) | prop shot | caption "ball is" |
| 11 | 1410 | none | #2B232A, #1C2339, #323139 | fuse spool #F4B166 wood lit 3D | prop | caption "the fuze" |
| 11 | 1460 | about 64 (close head) | #25202B, #393644, #F8E8DB | close head cream fill, outline thick | largest head of the video | caption "on a spool." 37.5 % W |
| 11 | 1520 | none | #1B2239, #343A4A, #252434 | fuse spool dark | prop | caption contaminated |
| 11 | 1570 | none | #2E3342, #1D253C, #A77955 | spool glow | prop | caption "around" |
| 11 | 1610 | none | #312628, #4C4E5A, #5C6B8C | blue-hour begins, cracks drawn white | prop | corner/centre 0.99 |
| 12 | 1650 | 12-14 | #748AB3, #2D2B35, #3D3D45 | blue-hour sky #51699B, gold armour #C88124, no ink on the set | small figures, antler helmet silhouette | hard cut f1629 |
| 12 | 1700 | [uncertain] | #586789, #6F7FA4, #343340 | blue-hour, no vignette (1.02) | small | fireball fill starts f1727 |
| 13 | 1760 | 14.4-15.9 | #3E4256, #C1926B, #D2C4BE | mushroom smoke posterised/painted bands, blast #FA9C3E, roof stone #6A5F62 | tiny figures | after the dissolve f1736-f1742; luma 0.51 |

Camera across the shots (motion_per_frame.csv camera_speed, px/frame at 135 w): shot 1 median 1.05; shot 2 median 0.09 (max 1.88); shot 5 median 1.26 (max 6.16); shot 10 max 3.84; shot 12 max 7.36; others low. Camera moving on 43.4 % of frames, still on 1.9 %.

## 6. NEW vs master guide
| # | finding | evidence | vs guide |
|---|---|---|---|
| 1 | Hard cuts dominate: 8 of 12 joins are 0-frame hard cuts, 4 are dissolves (len 6-10) | joins.verified.csv | guide expects about 85 % dissolves; here 33 % |
| 2 | Two very long takes: 12.667 s (f590-f969) and 15.167 s (f1174-f1628) = 28 s = 47 % of runtime; the first 11.6 s of the video is one camera glide | pacing.json | guide: shots 1.5-8.5 s |
| 3 | ASL 4.544 s, median 3.333 s, 13.2 shots/min, 2.03 joins per 10 s | pacing.json | slower than the guide's cut rate |
| 4 | Outline on the hero head 6-22 px varying, about 5 % of head width | f225 3x crop | guide 2.5 % |
| 5 | White crack lines drawn as 2D ink overlay on 3D ground, the only ink on the set | f1330, f1610 | new: set stays lit 3D; the ink look is in the characters |
| 6 | Hero torso is a tube that widens toward the hip (21 -> 38 % of head width), guard torso bell-shaped 53-77 % | f225, f900 | adds numbers to body rules |
| 7 | Music bed is 15-17 dB under the VO (mean gap 17.0, by integrated 15.1) and bass-weighted at 92.3 BPM; ducking depth 0.88 dB (constant) | audio.json | guide about 20 dB gap; no ducking matches |
| 8 | Hard cuts land on beats about 2x chance (lift 2.08, 5 of 12 within 2 f); captions and camera events show no beat sync (lift 0.26-0.9) | audio.json | adds sync numbers |
| 9 | Ending is a white-out dissolve through a fireball into daylight; palette flips to blue-hour at f1629 and warm daylight at f1760 | 5.2 | guide rule 15 confirmed, with an ending twist |
| 10 | Captions match exactly: ink 53-55 px, baseline y=1376 (71.7 % H), centre 49.7-50.1 % W, outline 5-6 px, 1-3 words, 3.1 swaps/s, dwell median 0.30 s | 5.1 | confirms the guide |
| 11 | Reveal ("So, what's in there?" 41.3 s) at 69.9 %; reveal 42.4 s = 71.8 %; last word at 58.50 s, 0.567 s before the end; 3.61 words/s | part 4 | adds timing |
| 12 | In-shot relight (lightning) in the 15 s take was an auto-detector false join | section 1 | confirms the known false-alarm pattern |

## 7. rea-video fields
Package: /root/work/out/25_R-mWVMM-LAs/ (copy in OUT/rea-video/). First run was deterministic with no VLM; after my review (apply-review --by sonnet-agent, 13/13 shots by contact sheet) the verdict became "3D render 100 %", confidence 0.775. The review looked at contact sheets only; descriptions are brief.

### VIDEO.md
| field | value (before my review -> after) | agree? |
|---|---|---|
| videomd, name, source (sha256 9da1ce55..., 59.067 s, 1080x1920, 30 fps, 9:16) | as measured | agree (size/fps/duration match ffprobe/pacing) |
| shots | 13 | disagree: I verify 12 joins = 13 shots, but its cut points differ: it misses hard cuts at f374 and f474 (hides them in its #2/#4), misses dissolves f266/f543/f573, and splits one real 15.2 s take (f1174-f1628) into its #10/#11 and a dissolve into #12/#13 |
| made_mix | live action 0.668 / cg_3d 0.332 -> cg_3d 100 % | before: disagree (nothing is live action); after: partly agree, true answer is hybrid 2D-drawn characters in 3D sets (no category for that) |
| confidence | 0.418 -> 0.775 | the 0.418 was honest, 0.775 is only my by-eye review |
| lang | en | agree |
| Verdict line | "live action 67 %, real material 39.5 s, audio voice + 29 SFX, text labels x120" -> "3D render 100 %, 75 subtitle lines, 24 SFX land on text" | disagree with live-action and "real material"; SFX count 29 vs my effects.wav candidates 11 (low reliability) |
| Made with | live action 67 % / 3D 33 % -> 3D 100 % | see made_mix |
| Remake | 6 3D shots -> 5 Seedance calls, 7 live-action shots | disagree: unsuitable; the style is a 2D-card-in-3D-engine composite, not video generation |
| Real material to collect | 7 shots | disagree: none |
| Next steps / Open questions / How to read | VLM not run; 15 open questions | resolved by review except cut placement |
| Map | list of 9 video/* files, shots/, stems/, sfx/, packaging/ | agree (all exist) |

### video/timeline.md, content.md, cast.md, sound.md, rhythm.md, look.md, packaging.md, remake.md, shots/01-13.md
| file | its content (short) | verdict |
|---|---|---|
| timeline.md | one line per shot with times 0-0.8, 0.8-12.4, 12.4-15.8, 15.8-19.2, 19.2-19.6, 19.6-32.3, 32.3-32.8, 32.8-35.4, 35.4-39.1, 39.1-53.0, 53.0-54.3, 54.3-57.6, 57.6-59.1; labels live action/3D; flags 15 | times partly wrong (see VIDEO.md shots): my cuts at 0.83 (f26), 8.83 (f266 dissolve), 12.43 (f374), 15.77 (f474), 18.07, 19.07, 19.63 (f590), 32.3 (f970)... Labels disagree before the review, agree (cg_3d) after |
| content.md | transcript and narrative line | transcript mostly agrees with the words.tsv; ASR errors exist (YouTube words used instead); narrative line agrees after review (hook, scene, info, turn, payoff) |
| cast.md | 49 tokens, no characters | disagree: after review has Hero, Captain, Guards, 3 scenes, 2 props |
| sound.md | voice, music "False", 29 SFX, beats | disagree on "music: False": a bass-weighted bed at 92.3 BPM exists (audio.json, music stem -29.4 LUFS); beats and SFX agree loosely; BPM 92.3 vs its beat chart consistent |
| rhythm.md | cut times, shot lengths, change curve | cut times disagree as above; shot-length curve not usable |
| look.md | camera/lighting for filmed shots (live-action assumption) | disagree: no real camera; virtual camera only, lighting is engine-made night/blue-hour |
| packaging.md | 75 subtitle lines, 1 styled text, 120 text labels with OCR garbage (C000000, 0000000, tiny-height red text) | disagree with garbage items (text_007, 008, 010, 043, 045 are OCR noise, set to label); the real layer is one caption style, 183 swaps (my count), 1-3 words |
| remake.md | generation units, Seedance calls, real material, acting | disagree: plan is for live action plus AI; the true remake is 2D bean cards in a 3D engine (three.js/Remotion) |
| shots/01-13.md | per-shot detail with deterministic inference | agree on durations roughly, disagree on labels before review; after review all cg_3d with my narrative roles |

### Status
All steps completed. Limits: SFX count from effects.wav is [uncertain] (reliability low, derived stem); key A minor is [uncertain] (0.572 vs D minor 0.413); view count not comparable (2 days old).
