# 23_TRUkQ1wbV2E "How Mine Salting Worked" - thorough analysis (Ricks Clips)

6,749,044 views, published 2026-11-13, 1080x1920, 30 fps, 1832 frames = 61.067 s. Analysis only; no footage copied. Every number below comes from a tool run in this session: ffmpeg (scene detector, frame extraction), OpenCV/numpy frame-diff and the supplied /root/work/tools/pacing.py (+ audio.py when stems exist), PIL pixel reads on full-res PNGs (/root/work/zoom/p23/), and looking at every-frame jpgs / contact sheets. Frame n = time (n-1)/30 s. STATUS: see section 0.

## 0. Status of this report
- All steps complete (sections 1-6 plus section 7 'rea-video fields'). Stems appeared 03:26 UTC, VIDEO.md package 03:31 UTC (about 11 min after the first check; no timeout).

## 1. Verified joins (Step 1)
Detectors: auto candidates (20), ffmpeg `select=gt(scene,0.25)` (15 hits, frames 277, 322, 484, 645, 737, 825, 867, 1020, 1071, 1296, 1361, 1388, 1537, 1614, 1643), my own frame-difference scan of all 1832 every-frame jpgs (135x240 mean abs diff; spikes >3x median at 61, 277, 322, 484, 645, 737, 825, 867, 931, 1021, 1071, 1296, 1361, 1388, 1537, 1614, 1640-1643), and a visual pass over all 26 sheets3 plus every-frame strips at each join. Dissolve extents were pinned with an alpha-fit (solve F = (1-a)A + aB against the frames either side): 567-573 a=.13/.22/.37/.51/.66/.78/.89, 1005-1009 a=.10/.20/.37/.61/.80, 1038-1043 a=.12/.25/.43/.60/.75/.88.

Result: **22 verified joins** = 19 hard cuts (len 0, two of them hidden wipes) + 3 dissolves (7, 5, 6 f; median 6 f). Detector bookkeeping: 20 auto candidates -> 17 kept (source=auto; most re-timed because the auto start was 1-7 frames early or its blend length wrong), **3 rejected** as false alarms (27, 1599, 1690); **5 added** (61, 1556, 1641 by my scan = source `added`; 1071 and 1296 found only by the ffmpeg detector = source `ffmpeg`). CSV: auto 17, ffmpeg 2, added 3.

| auto candidate | verdict | evidence |
|---|---|---|
| 27 (16 f) | REJECTED false alarm | f19-60 is a single continuous take (shotgun being loaded/raised, spotlight); frame diff rises smoothly 19-30 and 50-56 (camera move + muzzle flash), no scene change; the real cut is f61 (diff 72.0), which the detector missed entirely |
| 276 (2 f) | accepted, re-timed to hard cut at f277 (detector 1 f early) | ffmpeg scene t=9.2 s (f277), diff 44.7 |
| 315 (8 f) | re-timed: real join is the 0-frame hard cut at f322 (detector 7 f early) | f309-321 same shot (sheriff with shotgun, salting caption); diff 68.0 at f322; ffmpeg t=10.7 |
| 483 (2) | accepted, hard cut f484 | diff 75.8 |
| 565 (8) | accepted, shape-matched dissolve f567-573 (7 f) | alpha-fit above; round gold dish -> round glow ring at same screen spot |
| 644 (2) | accepted, hard cut f645 | diff 78.2 |
| 736 (2) | accepted, hard cut f737 | diff 58.1 |
| 824 (2) | accepted, hard cut f825 | diff 49.1 |
| 866 (2) | accepted, hard cut f867 | diff 44.0 |
| 930 (4) | accepted, hard cut f931 (blend length 4 wrong: f926-930 are a fast pan blur, then cut) | diff 56.1 |
| 1001 (10) | accepted, dissolve f1005-1009 (5 f) (detector 4 f early, 5 f too long) | alpha-fit |
| 1037 (6) | accepted, dissolve f1038-1043 (6 f) | alpha-fit; nugget blob -> expert's round head |
| 1360 (2) | accepted, hard cut f1361 | diff 63.9 |
| 1387 (6) | accepted, hard cut f1388 (blend length wrong) | diff 63.8 |
| 1536 (2) | accepted, hard cut f1537 | diff 47.5 |
| 1599 (10) | REJECTED | f1595-1601: the dynamite lies on the floor and the exposure/hot-spot relights from bright yellow to brown while the camera tumbles; same objects both sides (blend_err 12.6 = not a mix) |
| 1613 (2) | accepted, hard cut f1614 | diff 51.2 |
| 1642 (2) | accepted as hard cut f1643 (detector 1 f early); in addition f1641 added | diff 89.4 at 1643; 1641 diff 37.9 |
| 1674 (6) | accepted but re-timed: it is the end of the dust-cloud wipe; join pinned at f1672 | see 1672 |
| 1690 (2) | REJECTED | a grey-hatted character enters from the left edge (object entrance), background continuous |

Added (detector missed): f61 hard cut (diff 72, gold nugget bridges bottom-centre); f1071 and f1296 (ffmpeg only; both hard cuts, auto missed them); f1556 0-frame cut hidden behind the foreground timber pole (pole in the left third persists across the cut, dynamite at same height); f1641 2-frame insert (shot 21 = f1641-1642, 0.067 s: empty tunnel after the crash zoom on the face); f1672 wipe hidden behind the foreground dust cloud (flat orange f1672-1678, yellow ruler line emerges f1679; exact frame the set swaps is under the dust [uncertain +-3 f]).
Not joins (in-shot moves, checked): f61-130 camera follows the bullet then pans (shot 2); f1209-1222 lateral truck from rich man to the teal miner (parallax visible, diff 22-24 sustained); f367-390 and f1377-1386 pans; f1596 relight.
Join types in this video: hard cut 15 plain + 2 object-matched (867, 1537) + 1 motion-blur cut (931) + 1 insert pair; 2 hidden wipes (1556 pole, 1672 dust); 3 dissolves. Dissolves = 14% of joins (guide says ~85%): see section 6.

joins.verified.csv (as written):
```
start_frame,len_f,type,bridge,source
61,0,hard cut,gold muzzle-flash/nugget at bottom centre f60 -> gold nugget at bottom centre f61 (match on gold blob),added
277,0,hard cut,none (new wide; hero head near centre both sides),auto
322,0,hard cut,none (interior tunnel -> sunny exterior),auto
484,0,hard cut,none (outdoor newspaper -> assay office interior),auto
567,7,shape-matched dissolve,round gold dish -> round glass-like ring/porthole glow at same spot (round to round),auto
645,0,hard cut,same character continues (rich man; action continuity car -> mine mouth),auto
737,0,hard cut,none (group at mine mouth -> expert in side tunnel),auto
825,0,hard cut,none (close face/pan on floor -> wide bucket/pan scene),auto
867,0,hard cut,gold pan (round) at centre -> gold pan fills frame (object match),auto
931,0,hard cut,round pan basin filling frame in fast pan blur f930 -> round basin held low-left f931,auto
1005,5,dissolve,gold on blade -> gold-flecked pebble wall (colour/texture bridge only),auto
1038,6,shape-matched dissolve,gold nugget blob at (0.4;0.45) -> expert's round head at same spot,auto
1071,0,hard cut,none (expert alone -> rich man + expert wider),ffmpeg
1296,0,hard cut,none (two men by wall -> three men with suitcase),ffmpeg
1361,0,hard cut,none (interior -> mine mouth exterior),auto
1388,0,hard cut,none (runner head mid-frame -> rich man standing),auto
1537,0,hard cut,dynamite stick held at chest f1536 -> dynamite close-up at same screen spot f1537 (object match),auto
1556,0,wipe hidden behind foreground pole (0-frame),yellow timber pole stays in foreground across the cut + dynamite at same height,added
1614,0,hard cut,none (dynamite on floor -> rich man in tunnel),auto
1641,0,hard cut,none (face fills frame f1640 -> empty tunnel; 2-frame insert),added
1643,0,hard cut,glowing tunnel mouth -> mine entrance exterior,auto
1672,0,wipe hidden behind foreground dust cloud,expanding dust cloud fills frame f1672 and the next scene clears out of it,auto
```

## 2. Pacing (Step 2; pacing.py on joins.verified.csv)
| stat | value |
|---|---|
| frames / duration | 1832 / 61.067 s |
| verified joins | 22 (3.60 per 10 s; 19 hard cut, 3 dissolve, dissolve len median 6 f) |
| shots | 23 (22.6 per min) |
| ASL / median / mode (0.5 s bin) | 2.655 s / 2.133 s / 1.0 s |
| min / max | 0.067 s (shot 21) / 7.5 s (shot 14; shot 2 is 7.2 s) |
| P10 / P90 | 0.900 s / 5.393 s |
| share <1 s / <2 s / >4 s | 21.7 % / 43.5 % / 21.7 % |

Per section:
| section | window s | joins | cuts/min | shots starting (n, ASL, median, max) |
|---|---|---|---|---|
| hook_0-3s | [0, 3.0] | 1 | 20.0 | 2, 4.6, 4.6, 7.2 |
| 3-15s | [3.0, 15.0] | 2 | 10.0 | 2, 3.45, 3.45, 5.4 |
| body | [15.0, 55.1] | 18 | 26.93 | 18, 2.2, 2.033, 7.5 |
| payoff | [55.1, 61.15] | 1 | 9.92 | 1, 5.367, 5.367, 5.367 |
(Hook 0-3 s contains only the f61 join at 2.0 s; "payoff" is the last sentence from 55.1 s.)

Captions: 180 swaps (2.95 per s), dwell mean 0.338 s / median 0.333 / P10 0.133 / P90 0.567 / max 1.433 s, caption on-screen 99.9 % of frames. Words per caption: 1 word 120, 2 words 39, 3 words 10, 0-word (swap without new word onset) 10 -> mean 1.27. Caption swap minus word onset: median -1 frame (caption appears 1 f before the word), mean -0.86, 81 % within +-3 f, P10/P90 -4/+2 f.

Cut rate vs visual-change rate:
| measure | value |
|---|---|
| cut rate | 22 joins / 61.067 s = 21.6 per min (one per 2.78 s) |
| camera events (move onsets + speed bursts) | 86 |
| object events (residual-motion peaks) | 101 |
| text pops (caption swaps) | 180 |
| visual changes per min without captions | 205.3 (mean gap 0.292 s) |
| visual changes per min incl. captions | 382.2 |
| camera moving share of frames | 73.5 % (speed median 0.489, P90 3.141 px/f @135 px wide) |
| still frames | 0.4 %, longest still run 2 f, runs >15 f: 0 |

Narration alignment:
| measure | value |
|---|---|
| words (incl. 2 [music] tokens) / sentences / phrases | 233 / 21 / 38 |
| cuts per sentence / per phrase | 1.05 / 0.58 |
| sentences with 0 cuts | 8 of 21; max cuts in one sentence 5 (the last-but-one, "So, he just lights it, tosses it down the tunnel like a firecracker, and runs.") |
| join midpoint within 3 f of a word onset | 63.6 % |
| within 3 f / 6 f of a phrase onset | 31.8 % / 54.5 % |
| within 6 f of a sentence onset | 31.8 % |
| last word start / video end after it | 60.700 s / 0.367 s |
Per-join offsets (negative = join before the word):
| join (first frame) | len | mid s | to word onset (f) | to phrase onset (f) | to sentence onset (f) |
|---|---|---|---|---|---|
| 61 | 0 | 2.0 | -6.0 | 38.1 | 38.1 |
| 277 | 0 | 9.2 | -3.0 | -3.0 | -3.0 |
| 322 | 0 | 10.7 | 0.0 | 0.0 | 0.0 |
| 484 | 0 | 16.1 | 0.0 | 0.0 | 0.0 |
| 567 | 7 | 18.983 | 3.5 | -5.5 | -5.5 |
| 645 | 0 | 21.467 | -2.0 | 55.0 | 55.0 |
| 737 | 0 | 24.533 | 2.0 | -4.0 | -37.0 |
| 825 | 0 | 27.467 | 1.0 | 1.0 | -44.0 |
| 867 | 0 | 28.867 | -2.0 | -5.0 | 52.0 |
| 931 | 0 | 31.0 | 0.0 | -12.0 | -12.0 |
| 1005 | 5 | 33.55 | 1.5 | 1.5 | 1.5 |
| 1038 | 6 | 34.667 | 4.0 | 28.0 | -32.0 |
| 1071 | 0 | 35.667 | 1.0 | -2.0 | 46.0 |
| 1296 | 0 | 43.167 | 4.0 | 4.0 | -5.0 |
| 1361 | 0 | 45.333 | -4.0 | 23.0 | -25.0 |
| 1388 | 0 | 46.233 | 2.0 | -4.0 | -52.0 |
| 1537 | 0 | 51.2 | 0.0 | 0.0 | 0.0 |
| 1556 | 0 | 51.833 | 2.0 | 8.0 | -19.0 |
| 1614 | 0 | 53.767 | -11.0 | 13.0 | 40.0 |
| 1641 | 0 | 54.667 | -8.0 | 13.0 | 13.0 |
| 1643 | 0 | 54.733 | -10.0 | 11.0 | 11.0 |
| 1672 | 0 | 55.7 | -3.0 | 15.0 | -18.0 |

Pacing curve (deciles of the runtime):
| t (s) | joins | cuts/min | cam events | object events | caption swaps | changes/s (no captions) | changes/s (all) | cam speed | obj motion |
|---|---|---|---|---|---|---|---|---|---|
| 0.0-6.11 | 1 | 9.8 | 9 | 8 | 19 | 2.95 | 6.06 | 1.819 | 1.331 |
| 6.11-12.21 | 2 | 19.7 | 6 | 8 | 17 | 2.62 | 5.4 | 0.448 | 0.654 |
| 12.21-18.32 | 1 | 9.8 | 7 | 12 | 21 | 3.28 | 6.71 | 1.195 | 1.137 |
| 18.32-24.43 | 2 | 19.7 | 10 | 8 | 22 | 3.28 | 6.88 | 1.587 | 0.788 |
| 24.43-30.53 | 3 | 29.5 | 7 | 10 | 17 | 3.28 | 6.06 | 0.907 | 0.97 |
| 30.53-36.64 | 4 | 39.3 | 10 | 8 | 16 | 3.6 | 6.22 | 1.037 | 0.946 |
| 36.64-42.75 | 0 | 0.0 | 5 | 8 | 13 | 2.13 | 4.26 | 0.903 | 0.302 |
| 42.75-48.85 | 3 | 29.5 | 8 | 14 | 21 | 4.09 | 7.53 | 0.564 | 0.632 |
| 48.85-54.96 | 5 | 49.1 | 13 | 15 | 14 | 5.4 | 7.7 | 1.554 | 1.74 |
| 54.96-61.07 | 1 | 9.8 | 11 | 10 | 20 | 3.6 | 6.88 | 1.227 | 0.483 |
The cut rate peaks 48.85-54.96 s (49 cuts/min, 5 joins in the dynamite sequence) and has a zero-join decile 36.6-42.75 s (the 7.5 s two-shot). Hook decile is calm (1 join).

Full shot list (frame range 1-based inclusive, time (n-1)/30; cam/obj = median of motion_per_frame.csv in the range):
| # | start f | end f | start s | end s | dur s | join in | cam speed med (px/f @135w) | obj motion med | content | asset |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 60 | 0.000 | 2.000 | 2.000 | - | 0.16 | 1.45 | Close-up of sheriff-type hero firing a double-barrel shotgun loaded with a gold nugget; dark spotlit interior, muzzle flash at f59-60 | CG 3D prop + 2D character |
| 2 | 61 | 276 | 2.000 | 9.200 | 7.200 | hard cut | 0.06 | 0.14 | ONE continuous 7.2 s take: gold bullet POV flies to the rock wall (f61-96), bullet hole + candle, camera pans (f114-131) to the buddy sitting on a crate eating a sandwich, then pushes in; no join inside (checked every frame, max frame-diff 21.8 outside the join) | 3D set, 2D characters |
| 3 | 277 | 321 | 9.200 | 10.700 | 1.500 | hard cut | 0.39 | 0.23 | Wide tunnel with rails, hero small in centre, shotgun | 3D set + 2D character |
| 4 | 322 | 483 | 10.700 | 16.100 | 5.400 | hard cut | 0.66 | 1.10 | Sunny exterior: mine cart, rock pile; camera pans/pushes (f367-390 sustained move); hero small at cart | 3D set + 2D character |
| 5 | 484 | 570 | 16.100 | 18.983 | 2.883 | hard cut | 0.11 | 0.17 | Newspaper 'THE HOPEFUL HERALD - MILLIONAIRE DUE TO-MORROW' held up by the two miners; ends with the assay-office counter shot (f484 cut) | 3D set + 2D characters + in-world doc |
| 6 | 571 | 644 | 18.983 | 21.467 | 2.483 | dissolve 7 f | 0.85 | 0.42 | Assay office counter: 100-dollar bill and gold dust dish; dissolve (f567-573) to roadside; rich man arrives in a white car | 3D set + 2D characters |
| 7 | 645 | 736 | 21.467 | 24.533 | 3.067 | hard cut | 1.51 | 0.72 | Rich man bangs head on the mine beam; mine mouth 'SURE THING MINE EST. 1899', rails | 3D set + 2D characters |
| 8 | 737 | 824 | 24.533 | 27.467 | 2.933 | hard cut | 0.52 | 0.51 | Expert (bowler hat, glasses) in side tunnel; pan down to the gold pan on the floor | 3D set + 2D character |
| 9 | 825 | 866 | 27.467 | 28.867 | 1.400 | hard cut | 0.64 | 0.58 | Expert swirls gold pan over a wooden tub, lantern, crates | 3D set + 2D character |
| 10 | 867 | 930 | 28.867 | 31.000 | 2.133 | hard cut | 0.76 | 1.02 | Extreme close-up of the gold pan; swirl; fast pan blur f926-930 | 3D hero prop |
| 11 | 931 | 1006 | 31.000 | 33.550 | 2.550 | hard cut | 1.55 | 0.99 | Expert with magnifying glass; whip/pan to tunnel floor with golden flake on rail; every flake flat | 3D set + 2D character + 3D props |
| 12 | 1007 | 1040 | 33.550 | 34.667 | 1.117 | dissolve 5 f | 0.15 | 0.05 | Macro pebble/rock-face texture wall with gold nugget; gold sparkle flash f1020-1021 | 3D macro texture |
| 13 | 1041 | 1070 | 34.667 | 35.667 | 1.000 | dissolve 6 f | 0.30 | 0.37 | Nugget dissolves into the expert's head; expert accuses (mouth changes every 1-3 f) | 2D character in 3D set |
| 14 | 1071 | 1295 | 35.667 | 43.167 | 7.500 | hard cut | 0.11 | 0.20 | 7.5 s wide-medium two-shot, rich man (top hat) laughs at 'Why would anyone shoot gold into a wall?', buddy nods; lateral truck f1209-1222 to teal man + sheriff-type partner at the calendar wall (no join; background changes by parallax) | 3D set + 2D characters |
| 15 | 1296 | 1360 | 43.167 | 45.333 | 2.167 | hard cut | 0.09 | 0.33 | Rich man pays: suitcase of cash, two miners grab money (cash particles) | 3D set + 2D characters + 3D props |
| 16 | 1361 | 1387 | 45.333 | 46.233 | 0.900 | hard cut | 1.21 | 1.84 | Two miners run out of Sure Thing Mine with cash, camera whip-tracks left (f1361-1387) | 3D set + 2D characters |
| 17 | 1388 | 1536 | 46.233 | 51.200 | 4.967 | hard cut | 0.30 | 0.42 | Rich man alone, opens coat to show dynamite sticks, pulls one out; slow push-in to extreme CU (head 34% -> 54% W) | 3D set + 2D character |
| 18 | 1537 | 1555 | 51.200 | 51.833 | 0.633 | hard cut | 2.51 | 1.66 | Dynamite stick close-up beside timber pole, match lights fuse, sparks (0.63 s) | 3D hero prop + particles |
| 19 | 1556 | 1613 | 51.833 | 53.767 | 1.933 | hard cut | 3.16 | 4.33 | Foreground pole passes, rich man seen large then smaller while tossing dynamite down tunnel; camera follows dynamite into mine cart and tumbles to the floor (f1556-1613) | 3D set + 2D character + 3D prop |
| 20 | 1614 | 1640 | 53.767 | 54.667 | 0.900 | hard cut | 0.23 | 0.41 | Rich man in tunnel, winks, eyes widen, crash push-in (head 2x in 4 frames f1636-1640) | 3D set + 2D character |
| 21 | 1641 | 1642 | 54.667 | 54.733 | 0.067 | hard cut | 0.14 | 1.52 | 2-frame insert: empty tunnel with red cart | 3D set |
| 22 | 1643 | 1671 | 54.733 | 55.700 | 0.967 | hard cut | 2.65 | 1.02 | Mine exterior, rich man tiny at mouth, explosion f1651-1657, he flies out, dust | 3D set + 2D character + FX |
| 23 | 1672 | 1832 | 55.700 | 61.067 | 5.367 | hard cut | 0.82 | 0.37 | Dust cloud wipe (f1672-1678), clears onto golden gold-vein tunnel with ground ruler tape; rich man (now grey-toned) enters, then a 5.4 s settle; end frame shows '10 FT' chalk arrow, pickaxe and hat | 3D set + 2D character + in-world text |

## 3. Audio (Step 3; audio.py on rea-video stems original.wav / vocals.wav / music.wav; OUT/audio.json)
Reliability note: stems are a source separation; the "music" stem = music + SFX + VO bleed ([uncertain] +-2 dB on all gap/duck numbers). effects.wav appeared with the package (after the first audio.py run); audio.json was re-run with --sfx; the table's SFX-candidate rows are heuristic candidates from the music stem, the SFX stem is treated after the table. Music described by attributes only.

| item | value |
|---|---|
| mix loudness | **-14.1 LUFS** integrated, LRA 2.7 LU, true peak -1.7 dBTP (guide: -14, LRA <= 3.2, TP -2: matches) |
| VO stem | -14.37 LUFS integrated; VO active 95.6 % of the time; VO 3 s level range -17.8 to -12.8 LUFS |
| music stem | -27.45 LUFS integrated (bed typically -31 to -32 LUFS, swells to -21...-24 LUFS) |
| music-to-VO gap (dB, 3 s windows) | mean 14.6, **median 15.9**, min 5.4, max 18.7, std 3.4; integrated-level gap 13.1 dB (guide ~20 dB: this video's bed is ~5-7 dB louder than the guide, mostly because SFX/hits live in the music stem) |
| gap over time | 8.6 (1.5 s) 6.5 7.9 10.9 16.1 14.1 | 7.4 8.0 (7.5-8.5 s) | 13-18 from 9.5 s to 24.5 s | 12.6-13.2 (25.5-27.5 s) | 15-18 (28.5-42 s) | **10.1-10.6 (44.5-46.5 s)** | 15-18 (47.5-50.5 s) | 13.5-13.8 (51.5-53.5 s) | **7.6-8.5 (54.5-55.5 s)** | 17-18 (57.5-59.5 s) |
| ducking | duck depth 0.93 dB (music 33.98 dB while VO vs 33.05 dB in VO gaps), envelope correlation VO vs music 0.006 -> **no sidechain ducking**, constant bed (guide: none) |
| music level stability | std 3.49 dB, range 12.5 dB, max step 7.0 dB per 0.5 s: the bed itself is steady; the level bumps are events (below) |
| BPM | 99.4 (beat tracker and tempogram agree); per 10 s: 99.4, 99.4, 99.4, 103.4 (30-40 s, tracker wobble), 99.4, 99.4, 99.4 -> **no BPM change**; half/double 49.7 / 198.8 ambiguity inherent; 102 beats, inter-beat std 40 ms |
| key / mode | A minor (score 0.779) vs F major 0.732 -> [uncertain] (relative major/minor ambiguity) |
| genre / sub-genre | [uncertain] light cartoon-comedy production bed, mid-tempo, percussive:harmonic energy 0.91, centroid 1.72 kHz, spectral flatness 0.0098 (tonal); energy share sub<60 Hz 18.8 %, bass 60-250 37 %, low-mid 26 %, mid 14 %, high 4 % (bass-heavy). Instrumentation [uncertain] (not measurable); "plucked/pizzicato + soft pulse" of the guide cannot be confirmed from numbers |
| onsets | 171 total (2.8 per s), 35 strong (5.7 per 10 s) |
| structure (agglomerative) | 0.12-1.97 s (-30.4 dB, 4.3 onsets/s), 1.97-4.39 (-29.3), **4.39-43.93 long body** (-34.3, 2.6/s), 43.93-55.4 (-31.8, 3.3/s), 55.4-56.0 (-29.6), 56.0-61.1 (-35.7). Sections do not match sentence boundaries; they follow action |
| loop | most likely 16 beats = 9.66 s (similarity 1.89; 32 beats 1.81) [heuristic] |
| opening first 3 s | first music onset 0.093 s (VO first sound 0.12 s); music level rises from -38.3 dB (0-0.25 s) to -32.3 (0.25-0.5), -30.8, -28.8 (1-2 s), -26.4 (2-3 s) - the first 3 s are the loudest part of the bed (3 s LUFS -20.7 at 2.5 s) = shotgun blast + gold flash at f56-61 (1.83-2.0 s) is inside the music stem; no intro, starts at frame 0 |
| drops / breaks / silences | breaks: none; music silence share (< -12 dB rel) 0.8 %; no silence moments; no drop |
| impacts | low impacts (heuristic): 0 detected. Level bumps coincide with story events: 7.5-8.5 s (-21.9/-22.5 LUFS, gap 7.4-8.0; coincides with the gold sparkle effect on the bullet hole starting at f237 (7.9 s) and the buddy's question; effects.wav has its loudest second here (-9.2 dB peak at s 7) so it is an SFX hit), 25.5-27.5 s (-27 LUFS; shot 8/9 expert smashing the wall), 43.5-46.5 s (-27.7 to -23.8; cash payout and bolting), 54.5-56.5 s (-21.6 to -25.0; explosion f1651-1657 = 54.7-54.9 s and dust). These are SFX-in-bed events [uncertain: assigned by timing + picture, not by listening] |
| risers (heuristic, end time) | 6.39, 17.11, 43.61, 45.40, 47.51, 49.46, 51.08, 54.66 s (8; 43.61-54.66 cluster = build into the explosion) [heuristic] |
| whoosh / noise bursts (heuristic) | 45.86, 51.62 s (51.62 = dynamite whip into fuse close-up f1537-1540 region [uncertain]) |
| SFX candidates off-grid | 10.75, 26.33, 34.04, 41.94 s (0.65 per 10 s) [heuristic]; layered SFX density is low (< 1 per 10 s off-grid; 5.7 strong onsets per 10 s incl. beat hits) |
| stingers | none identified [uncertain] |
| loop/transition points | 9.66 s loop; section boundaries at 1.97, 4.39, 43.93, 55.4, 56.01 s |

Sync (lift = hit share / chance share from 200 random shifts, tolerance +-2 f):
| pair | hit share | chance | lift | median |offset| f |
|---|---|---|---|---|
| join mid -> beat | 18.2 % | 22.1 % | 0.82 | 5.3 |
| join start -> beat | 18.2 % | 22.5 % | 0.81 | 4.9 |
| join mid -> strong onset | 4.5 % | 8.2 % | 0.56 | 20.6 |
| join mid -> any onset | 27.3 % | 37.0 % | 0.74 | 3.4 |
| join mid -> SFX candidate | 4.5 % | 0.9 % | 5.13 | 115 (n=1 hit; not meaningful) |
| camera event -> beat | 24.4 % | 22.7 % | 1.08 | 4.3 |
| camera event -> strong onset | 5.8 % | 7.8 % | 0.75 | 24.9 |
| object event -> strong onset | 10.9 % | 7.8 % | 1.40 | 25.2 |
| caption swap -> beat | 21.7 % | 22.3 % | 0.97 | 4.3 |
| caption swap -> strong onset | 7.2 % | 7.6 % | 0.95 | 20.5 |
Reading: **cuts, camera moves and captions are NOT synced to the music beat** (lift 0.6-1.1 = chance); cuts follow narration (63.6 % of join midpoints within 3 f of a word onset) not the bed. Only object events show weak hit sync (lift 1.4). Mix summary: VO-led, constant 99 BPM bed, SFX embedded in the bed bus at story events.

Per-shot audio line (VO words in the shot; music LUFS and VO LUFS and gap from the 3 s windows nearest the shot middle; strong music onsets / SFX candidates / riser ends inside the shot):
| # | time s | VO words in shot | music LUFS (3 s window at shot mid) | VO LUFS | gap dB | strong music onsets / SFX-whoosh candidates / riser ends in shot |
|---|---|---|---|---|---|---|
| 1 | 0.00-2.00 | He loaded the shotgun with gold and fired | -22.4 | -13.8 | 8.6 | onset 0.09 |
| 2 | 2.00-9.20 | it into the walls of the mine. His buddy just watches the gold vanish into the rock. So, we're shooting gol... | -31.8 | -15.6 | 16.1 | onset 2.53; onset 3.18; onset 3.79; onset 4.67; onset 6.78; onset 7.38; onset 7.94; onset 9.10; riser-end 6.39 |
| 3 | 9.20-10.70 | it's called salting. | -28.1 | -15.1 | 13.1 | onset 9.78 |
| 4 | 10.70-16.10 | He's dug this mine for 10 years and found nothing but rock. And tomorrow, a rich guy is coming to buy it. | -29.9 | -12.8 | 17.1 | onset 10.75; onset 11.59; onset 12.07; onset 12.79; sfx/whoosh 10.75 |
| 5 | 16.10-18.98 | So, he spent his last 100 bucks on gold dust instead. Next | -31.8 | -14.5 | 17.3 | onset 18.79; riser-end 17.11 |
| 6 | 18.98-21.47 | morning, the rich guy rolls up in a white suit and | -31.1 | -13.7 | 17.4 | none |
| 7 | 21.47-24.53 | bangs his head on the first beam. But he's brought an expert, and the | -31.9 | -14.4 | 17.5 | onset 22.99 |
| 8 | 24.53-27.47 | expert isn't stupid. He smashes a chunk of wall, | -27.6 | -15.0 | 12.6 | onset 26.33; onset 26.47; onset 26.91; sfx/whoosh 26.33 |
| 9 | 27.47-28.87 | swirls it in a pan, and gold | -31.9 | -14.6 | 17.3 | onset 28.75 |
| 10 | 28.87-31.00 | flakes spin to the bottom. But under his | -31.7 | -14.6 | 17.1 | none |
| 11 | 31.00-33.55 | magnifying glass, every flake is flat. | -31.8 | -16.7 | 15.1 | none |
| 12 | 33.55-34.67 | Somebody shot this gold | -30.2 | -13.9 | 16.3 | onset 34.04; sfx/whoosh 34.04 |
| 13 | 34.67-35.67 | into the wall, but | -30.7 | -13.9 | 16.8 | none |
| 14 | 35.67-43.17 | the rich guy just laughs. Why would anyone shoot gold into a wall? That's insane. And his buddy nods. Compl... | -31.9 | -14.3 | 17.5 | onset 37.13; onset 37.24; onset 37.99; onset 40.38; onset 41.59; onset 41.94; onset 42.19; onset 42.79; sfx/whoosh 41.94 |
| 15 | 43.17-45.33 | the rich guy pays up. And while those two bolt | -23.8 | -13.7 | 10.1 | onset 44.51; onset 45.14; riser-end 43.61 |
| 16 | 45.33-46.23 | with the money, he | -23.8 | -13.5 | 10.3 | onset 45.49; sfx/whoosh 45.86; riser-end 45.40 |
| 17 | 46.23-51.20 | stays behind and pulls a stick of dynamite out of his suit. He's never mined a day in his life. | -29.9 | -13.6 | 16.3 | onset 47.25; onset 47.97; riser-end 47.51; riser-end 49.46; riser-end 51.08 |
| 18 | 51.20-51.83 | So, he just lights | -28.3 | -14.5 | 13.8 | sfx/whoosh 51.62 |
| 19 | 51.83-53.77 | it, tosses it down the tunnel like a firecracker, | -28.2 | -14.7 | 13.5 | onset 52.29 |
| 20 | 53.77-54.67 | and runs. | -21.6 | -14.0 | 7.6 | riser-end 54.66 |
| 21 | 54.67-54.73 |  | -21.6 | -14.0 | 7.6 | none |
| 22 | 54.73-55.70 | And when the dust clears, | -22.0 | -13.6 | 8.5 | none |
| 23 | 55.70-61.07 | there's a vein of real gold as thick as your arm, 10 ft past where the last guy gave up. | -32.0 | -14.8 | 17.2 | none |

SFX stem (stems/effects.wav = rea-video's SFX guess, present): integrated -24.21 LUFS, active 26.8 % of the time (audio.json re-run with --sfx), 72 onsets (librosa onset detect on the stem). Loudest seconds (peak dB re full scale): s7 -9.2, s55 -12.4, s2 -12.7, s8 -14.1, s1 -15.2, s45 -15.5, s54 -16.9, s12 -17.1, s9 -20.3, s44 -20.5; median per-second peak -39.8 dB. Seconds with SFX 10 dB above the median: 1-2 (shotgun blast/flash f56-61), 7-9 (gold sparkle on the bullet hole f237+), 12 (cart 'NELLIE' tipping, f~360), 43-47 (cash payout and bolt), 51-52 (fuse/match sparks f1537-1555), 54-55 (explosion f1651-1657). So SFX are sparse (5-6 clusters), each tied to a story prop event, and sit in the bed bus. rea-video lists 29 labelled hits (ding / pop / click) at 1.5, 3.7, 4.9, 5.5, 6.2, 7.9, 9.1, 10.2, 12.0, 13.5, 14.3, 14.9, 16.9, 26.2, 31.5, 39.9, 43.3, 46.6, 47.2, 48.6, 49.2, 51.4, 52.1, 53.5, 54.2, 57.2, 57.7, 59.4, 60.0 s; their "lands on a text pop" pairing is a timing coincidence with the caption swaps (caption swaps occur 2.95 per s) and the types are inferred from the waveform, not listened to [uncertain, low reliability]. Reliability of the effects stem: it is a source-separation residual (contains VO bleed and bed transients) so only the loud clusters above are trusted.

SFX inside each shot (rea-video hits / effects-stem onsets in the shot):
| shot | rea-video SFX hits (s, type) | effects.wav onsets |
|---|---|---|
| 1 | 1.5 ding | 3 |
| 2 | 3.7 pop, 4.9 ding, 5.5 pop, 6.2 ding, 7.9 ding, 9.1 pop | 8 |
| 3 | 10.2 click | 0 |
| 4 | 12.0 ding, 13.5 pop, 14.3 pop, 14.9 ding | 8 |
| 5 | 16.9 ding | 1 |
| 6 | none | 0 |
| 7 | none | 0 |
| 8 | 26.2 ding | 2 |
| 9 | none | 0 |
| 10 | none | 0 |
| 11 | 31.5 ding | 0 |
| 12 | none | 0 |
| 13 | none | 0 |
| 14 | 39.9 ding | 2 |
| 15 | 43.3 ding | 11 |
| 16 | none | 3 |
| 17 | 46.6 pop, 47.2 ding, 48.6 pop, 49.2 ding | 15 |
| 18 | 51.4 pop | 2 |
| 19 | 52.1 pop, 53.5 ding | 4 |
| 20 | 54.2 ding | 3 |
| 21 | none | 0 |
| 22 | none | 2 |
| 23 | 57.2 pop, 57.7 ding, 59.4 ding, 60.0 pop | 8 |

## 4. Transcript / script (Step 4)
Source: YouTube auto captions (words.tsv, 0.1 s resolution, so word starts are +-0.05 s and start-to-start gaps include word length). No mis-hearing needed fixing: on-screen captions match the transcript (checked on frames throughout, e.g. "salting.", "Completely insane.", "10 ft" read from the screen chalk text "10 FT"). "[music]" tokens at 3.27 s and 52.4 s are caption artefacts, not words.

| t start (s) | words | sentence | story role | % runtime |
|---|---|---|---|---|
| 0.00 | 15 | He loaded the shotgun with gold and fired it into the walls of the mine. | HOOK (strange act + odd object, oddity in sentence 1) | 0 |
| 3.27 | 11 | His buddy just watches the gold vanish into the rock. | hook continuation / witness | 5.4 |
| 6.60 | 8 | So, we're shooting gold into a gold mine? | DOUBTER #1 (buddy, quoted question, no quote marks) | 10.8 |
| 9.10 | 5 | You see, it's called salting. | WORLD RULE (pivot "You see,") | 14.9 |
| 10.70 | 12 | He's dug this mine for 10 years and found nothing but rock. | world rule / motive (number 10) | 17.5 |
| 13.90 | 10 | And tomorrow, a rich guy is coming to buy it. | stakes / time marker | 22.8 |
| 16.10 | 11 | So, he spent his last 100 bucks on gold dust instead. | ESCALATION 1 (number 100) | 26.4 |
| 18.80 | 19 | Next morning, the rich guy rolls up in a white suit and bangs his head on the first beam. | ESCALATION 2 (time marker "Next morning") + comic beat | 30.8 |
| 23.30 | 10 | But he's brought an expert, and the expert isn't stupid. | ESCALATION 3 (threat) | 38.2 |
| 26.00 | 18 | He smashes a chunk of wall, swirls it in a pan, and gold flakes spin to the bottom. | escalation 3 action | 42.6 |
| 30.60 | 9 | But under his magnifying glass, every flake is flat. | TURN #1 (detection) | 50.1 |
| 33.60 | 13 | Somebody shot this gold into the wall, but the rich guy just laughs. | TURN #2 (accusation + unexpected laugh) | 55.0 |
| 37.20 | 8 | Why would anyone shoot gold into a wall? | DOUBTER #2 (rich guy, quoted) | 60.9 |
| 39.50 | 2 | That's insane. | quoted punch | 64.7 |
| 40.50 | 4 | And his buddy nods. | beat | 66.3 |
| 41.60 | 2 | Completely insane. | DOUBTER #3 quoted punch (buddy) | 68.1 |
| 43.00 | 6 | So, the rich guy pays up. | con succeeds (fake payoff) | 70.4 |
| 44.50 | 21 | And while those two bolt with the money, he stays behind and pulls a stick of dynamite out of his suit. | REVEAL of the twist (rich guy is the real miner/gambler) | 72.9 |
| 49.10 | 8 | He's never mined a day in his life. | reveal gag (explains why he lights it carelessly) | 80.4 |
| 51.20 | 16 | So, he just lights it, tosses it down the tunnel like a firecracker, and runs. | ESCALATION/ action | 83.8 |
| 55.10 | 25 | And when the dust clears, there's a vein of real gold as thick as your arm, 10 ft past where the last guy gave up. | PAYOFF (real gold 10 ft further) | 90.2 |

Metrics:
| item | value |
|---|---|
| word count | 231 words (233 tokens incl. 2 [music]) |
| words/s | 3.78 over 0-61.07 s (3.81 start-to-last-start); per 10 s: 3.7, 3.9, 4.0, 3.4, 3.6, 4.1 |
| first word | t = 0.00 s ("He"); 12 words spoken in first 3 s |
| hook length / type | 15 words, concrete strange act + odd object ("loaded the shotgun with gold ... fired it into the walls of the mine"); no warning clause, no doubter inside the hook (doubter arrives at 6.6 s) |
| reveal position | twist (dynamite, rich guy was not a mark) 44.5 s = 72.9 %; "real gold" payoff 55.1 s = 90.2 % (guide: reveal 50-85 %; the payoff-reveal is later than the guide window) |
| longest pause | cannot be resolved: words.tsv is 0.1 s quantised; largest start-to-start gaps 0.8 s ("insane." 39.7, "firecracker," 53.4), none >0.8 s; gaps >0.5 s: 15 (6.0, 10.0, 14.0, 25.4, 31.0, 33.0, 36.6, 39.7, 41.0, 41.6, 42.3, 47.9, 53.4, 54.4, 55.6); true silences [uncertain] until audio.json |
| quoted lines | 3 voiced character lines without quote marks in captions (6.6, 37.2+39.5, 41.6) |
| numbers spoken | 10 (years), 100 (bucks), 10 (ft); plus "first beam", "a stick"; in-world numbers: 1909 calendar, 1899 mine sign, $20.67 board, 100-dollar bill |
| sentences / words per sentence | 21 / mean 11.0 (range 2-25) |
| last word | "up." starts 60.70 s; video ends 61.067 s -> 0.367 s after (guide <=1.2 s) |
| pivot words | "You see," 9.1 s; "So," x4; "But" x2; "And" x3 |
| time markers | "tomorrow", "Next morning" |
Roles not names: "the rich guy", "his buddy", "the expert", "the last guy".

## 5. Sampled-frame design analysis (Step 5)
Full-res PNGs (1080x1920) at 29 mid-shot frames covering all 23 shots (shot 2: f100; 14: f1120+f1250; 17: f1420+f1470; 23: f1700+f1780+f1820; shot 4: f360+f440): /root/work/zoom/p23/23_fNNNN.png (scratch, not copied). Measured with PIL/OpenCV (script /root/work/zoom/23T_meas.py). Caption measure rules: white (>=240) pixels with dark neighbours in the 62-78 % H band.

### 5.1 Caption typography (all frames)
- Caption cap/body height: capital + ascender words ("So", "Ten", "feet") 52-53 px @1920 (2.7-2.8 % H); lowercase-only words 39-40 px x-height; (guide cap 53-55: agrees).
- Baseline row 1375-1376 = **71.6-71.7 % H** in 24 of 29 frames (72.3 % where a comma descends, f610/f1820 ascender/comma shift = measurement of descender, not a move).
- Stem (letter stroke) 12-16 px, median 14; white fill #FFFFFF; black outline ~6-9 px (medians 6.0-9.0, noisy where background is dark; outline px_med null where background merges); heavy rounded geometric sans, sentence case, punctuation kept, "10 ft" speech -> caption shows on-screen text digits.
- Width 9.8-78 % W (short words ~10-25 %, "Completely insane." 66 % W = f1250). Single centred line always; 1.27 words per caption; hard swap 1 frame before word onset (median).
- Caption sits over every join, never fades, stays on top of dust/FX (f1660, f1545).
- Tracking about 0 %, leading n/a, shadow +2-3 px black offset visible as soft dark halo; no emphasis colour; no animation.

### 5.2 Per-frame table (measured)
| frame | caption: width %W / cap-body px / baseline %H / stem px | palette (hex, % of non-caption area) | grade luma / p2 / p98 / sat | corner:centre luma | edge density |
|---|---|---|---|---|---|
| 30 | 50.5 / 52 / 71.6 / 13.0 | #160d0e(29) #30251d(17) #2d1610(16) #563f30(13) #7b6045(12) #412a1d(12) | 0.177 / 0.037 / 0.559 / 0.482 | 0.71 | 0.013 |
| 100 | 18.3 / 39 / 71.6 / 14.5 | #46281c(25) #945c38(22) #cd925c(15) #ae7a54(14) #c1804a(14) #e6ae6d(11) | 0.422 / 0.101 / 0.741 / 0.592 | 0.59 | 0.081 |
| 200 | 50.5 / 53 / 71.7 / 13.0 | #37241f(24) #be8242(21) #a06c3a(19) #885830(16) #6d4427(13) #d3af75(7) | 0.369 / 0.095 / 0.852 / 0.58 | 0.48 | 0.067 |
| 300 | 25.4 / 40 / 71.7 / 13.0 | #2c1912(25) #5c3218(21) #955b28(18) #714622(15) #864a1b(15) #c29261(6) | 0.269 / 0.05 / 0.918 / 0.68 | 0.47 | 0.043 |
| 360 | 22.9 / 40 / 71.7 / 13.5 | #b38053(22) #d8ae7a(20) #69483d(17) #be9b6a(16) #57789f(14) #e7c18b(10) | 0.522 / 0.073 / 0.782 / 0.512 | 0.99 | 0.096 |
| 440 | 28.1 / 39 / 71.6 / 14.0 | #bf9c70(21) #5f4535(19) #b2865d(16) #897867(16) #d2b182(15) #f5e8c7(12) | 0.56 / 0.108 / 0.978 / 0.39 | 0.63 | 0.093 |
| 520 | 20.2 / 40 / 71.7 / 14.0 | #9b7a59(20) #623019(20) #3a2420(19) #8a5f3c(18) #734121(14) #d1c0a4(8) | 0.344 / 0.059 / 0.961 / 0.578 | 0.73 | 0.077 |
| 610 | 78.3 / 65 / 72.3 / 15.0 | #b0917a(23) #6490bd(20) #504244(19) #b9a79b(16) #767c85(13) #ded4c2(9) | 0.511 / 0.097 / 0.982 / 0.344 | 0.62 | 0.08 |
| 690 | 56.6 / 40 / 71.7 / 14.5 | #383136(24) #ac8b77(19) #c6a78a(19) #8a6d5b(18) #e4d4bd(10) #725143(10) | 0.474 / 0.098 / 0.978 / 0.303 | 1.77 | 0.053 |
| 770 | 24.9 / 40 / 71.7 / 12.0 | #c79166(21) #503325(19) #73523d(18) #8a5a39(17) #a37351(17) #e0b793(7) | 0.429 / 0.106 / 0.919 / 0.496 | 0.78 | 0.065 |
| 845 | 18.4 / 40 / 71.7 / 14.0 | #683d21(25) #402518(22) #754e34(16) #8e531f(15) #9b6735(13) #cfad82(10) | 0.349 / 0.089 / 0.949 / 0.614 | 0.52 | 0.041 |
| 900 | 25.4 / 40 / 71.7 / 15.0 | #72503a(27) #422f27(20) #a18566(16) #7c604d(14) #5b4b46(12) #c2aa90(11) | 0.378 / 0.099 / 0.813 / 0.401 | 0.8 | 0.068 |
| 970 | 18.6 / 40 / 71.7 / 15.0 | #110601(24) #4c2d19(23) #200e05(23) #2c190c(14) #42230f(11) #775028(5) | 0.133 / 0.014 / 0.533 / 0.771 | 0.72 | 0.016 |
| 1020 | 15.1 / 52 / 71.7 / 15.0 | #3f1909(25) #6e3616(20) #8c542b(16) #b6773c(16) #a5622c(13) #d39956(10) | 0.327 / 0.052 / 0.744 / 0.774 | 0.82 | 0.15 |
| 1056 | 72.0 / 51 / 71.7 / 14.0 | #9c6b48(20) #654738(19) #b68764(19) #472e29(18) #7d4f31(16) #d2b6a2(9) | 0.392 / 0.093 / 0.898 / 0.484 | 0.52 | 0.101 |
| 1120 | 50.4 / 157 / 71.9 / None | #734023(20) #ae7f56(19) #c4a07d(18) #482b1f(18) #835531(15) #ecdfd0(10) | 0.43 / 0.082 / 0.969 / 0.528 | 0.52 | 0.064 |
| 1250 | 66.1 / 40 / 71.7 / 14.0 | #5e3118(26) #3a1e13(21) #7e5330(16) #63422b(15) #78441e(14) #aea079(8) | 0.283 / 0.02 / 0.923 / 0.642 | 0.93 | 0.03 |
| 1330 | 9.8 / 39 / 71.7 / 12.0 | #6c3b1d(27) #472719(20) #704b32(16) #844c23(15) #92673d(11) #ddc9ad(11) | 0.331 / 0.068 / 0.92 / 0.622 | 0.55 | 0.061 |
| 1375 | 67.8 / 40 / 71.7 / 15.0 | #3b312f(24) #8e6e5a(19) #a08771(18) #b9a07f(15) #b08d70(15) #d9ceb2(9) | 0.469 / 0.065 / 0.978 / 0.344 | 0.82 | 0.068 |
| 1420 | 70.4 / 53 / 71.7 / 12.0 | #845532(22) #764524(21) #432317(19) #9b6d46(15) #782f1d(12) #e2c8aa(11) | 0.355 / 0.044 / 0.916 / 0.611 | 0.7 | 0.056 |
| 1470 | 25.4 / 48 / 71.7 / 14.0 | #613720(24) #86542c(22) #3f261d(17) #f8e6d0(15) #733d1d(15) #b08e70(7) | 0.37 / 0.058 / 0.928 / 0.564 | 0.37 | 0.053 |
| 1545 | 23.1 / 53 / 71.7 / 15.0 | #341f12(23) #281610(19) #542c16(19) #7b421a(16) #402010(13) #b07530(10) | 0.198 / 0.059 / 0.583 / 0.698 | 0.98 | 0.027 |
| 1585 | 47.3 / 51 / 71.6 / 14.0 | #513222(22) #44271a(22) #321f18(19) #583829(19) #805534(10) #562716(8) | 0.213 / 0.067 / 0.497 / 0.58 | 0.61 | 0.021 |
| 1627 | 31.7 / 39 / 71.6 / 14.0 | #3d271a(23) #1b100e(21) #100809(18) #795035(16) #281712(12) #cdb5a2(10) | 0.202 / 0.009 / 0.873 / 0.545 | 0.12 | 0.022 |
| 1642 | 31.7 / 39 / 71.6 / 14.0 | #110809(26) #362318(22) #6b442c(17) #291810(16) #986c49(10) #482c1b(9) | 0.175 / 0.012 / 0.592 / 0.589 | 0.26 | 0.02 |
| 1660 | 42.7 / 186 / 71.7 / None | #b99576(22) #4b3833(20) #ac896e(19) #a17c65(16) #907161(16) #d3b28e(8) | 0.486 / 0.063 / 0.923 / 0.347 | 0.91 | 0.051 |
| 1700 | 20.0 / 39 / 71.6 / 14.0 | #452411(23) #754014(22) #8a531d(17) #a45f1a(14) #bd7b2a(13) #e3bb6c(11) | 0.345 / 0.068 / 0.803 / 0.769 | 0.41 | 0.071 |
| 1780 | 18.6 / 53 / 71.7 / 13.5 | #824614(25) #472512(22) #9d6322(15) #ba7521(14) #ce9a44(13) #eacf91(11) | 0.381 / 0.068 / 0.941 / 0.739 | 0.61 | 0.079 |
| 1820 | 16.1 / 52 / 72.3 / 16.0 | #402418(20) #733d18(19) #301b16(19) #a25f1f(17) #512814(15) #d8aa60(10) | 0.274 / 0.072 / 0.787 / 0.68 | 0.37 | 0.05 |
(palette from a 270x480 median-cut quantise of the frame excluding the caption band; luma = mean of RGB/255; edge density = Canny share; head-blob/other numbers are in the prose below.)

### 5.3 Per-shot notes (composition, character, lighting, camera, overlays, asset type)
- Shot 1 f30 (dark, mean luma 0.18, p98 0.56, vignette 0.71): extreme CU of a 3D shotgun (metal glossy, specular streaks; nugget on muzzle), character's round head blob at left out of focus (DOF); focal point lower-left third; low key warm spotlight cone in f56-60; haze/vignette strong; camera static-to-slow push (local cam speed 0.98). Asset: 3D prop + 2D character. Caption "with" at baseline 71.6 %.
- Shot 2 f100: extreme close wall with bullet hole (flat gold splash shapes with black ink crack lines 5-6 px), candle with black ink hook at 1/3; rock faces are large faceted planes with painted speckle texture; vignette 0.59; camera follows bullet (swoop f61-96) then pan; asset 3D set. Same take at f200: buddy sitting on log in centre-left, crates/kettle/candle box foreground-left (depth FG blurred crates "CANDLES 40 LBS", "TIMBERLINE POWDER CO."), lantern at top-left; head ~20 % W (blob 19.7 %); sandwich prop.
- Shot 3 f300: hero (sheriff, brown hat with headlamp) centre, tunnel with rails vanishing lines, head ~25-33 % W (visual est.), shotgun diagonal along the left, strong centre symmetry; warm key from right; corners 0.47 of centre.
- Shot 4 f360 / f440: sunny wide exterior, sky #57789f (blue, only cool-cool frame with corner:centre 0.99 = no vignette); hero small at cart (head 11 % W); f440 newspaper held up (in-world doc "THE HOPEFUL HERALD", headline readable in CU), two heads 25 % W, flag, steam, background cliffs with trees = depth layers FG rail/rock pile (soft), MG chars, BG cliff.
- Shot 5 f520: assay office interior, low-angle counter, sheriff head 37 % W right, clerk with green visor left, wood-plank floor lines as leading lines to the bill + dish; ceiling tin tiles; warm interior #623019/#3a2420; pot/furnace glow.
- Shot 6 f610: wide roadside, cool sky #6490bd, white car (round fenders/headlamp), rich man in car (head 22.6 % W blob), three more heads; parallax waterfall/forest BG; the join before it carries a round-to-round bridge (dish -> ring).
- Shot 7 f690: low rails leading lines, "SURE THING MINE EST. 1899" hanging sign (in-world serif, engraved look), rich man head 17.6 % W, bunting; cool-warm balance; corners 1.77 of centre (bright edge: sky).
- Shot 8 f770: expert CU-MS, bowler hat/glasses, rock wall with candle and bullet hole (continuity gag), pan on floor foreground; head ~21 % W (visual estimate; the auto head-blob picked the candle); strong vertical thirds; shading from window right.
- Shot 9 f845: expert (head blob 31 % W) squatting over wooden tub with pan, lantern right, floor light pool (spot cone) - dense props (barrel, boxes, wall calendar).
- Shot 10 f900: macro 3D pan filling frame with swirl, gold flake, white pebble; glossy metal; foreground black hand-blobs at both edges; DOF; head blob 12 % W is the pebble/hand [not a head].
- Shot 11 f970: magnifying-glass sequence; very dark (luma 0.13, sat 0.77), gold flakes on rail glowing, lens ring (gold) swings in f951-960; no character in frame; focal gold flakes lower-left third.
- Shot 12 f1020: macro pebble field (high edge density 0.15) with gold star sparkle at centre; texture of hundreds of faceted painted pebbles with a black hairline crack drawn across (ink wobble); 
- Shot 13 f1056: expert MS head 33.1 % W, bowler hat; rock wall faces with planes; yellow beam left; lip-sync mouth shapes change every 1-3 f in f1045-1056.
- Shot 14 f1120: rich man head 34.5 % W (blob 373x249 px), hat 1/4 above, centred slightly left of the thirds; expert at far left small (head ~13 % W) = depth by scale; plank wall right as dark vertical mass; floor light pool + body shadow; no vignette beyond 0.52; f1250: teal miner head ~29.5 % W (319 px) + sheriff partner at right (~25 % W), calendar on plank wall (in-world "HOPEFUL MERCANTILE CO. 1909 SEPTEMBER" at x 390-510, y 270-440); symmetrical two-shot, thirds; f1330 (shot 15): rich man left, suitcase of cash, miners small, hanging lantern top-right.
- Shot 16 f1375: heads ~20.6 / 21.1 % W; skewed ("dutch") sign text diagonal top-left; rails lead bottom-left; cash particles above heads.
- Shot 17 f1420: rich man head ~20 % W with hat, coat opened showing rows of dynamite sticks (lining drawn flat, red lining with white edge), barrel+lantern+suitcase left, cash on floor; f1470: head 19.4 % W blob (head+hat tilted), crop at 44 %; the push-in continues to head ~54 % W; haze/vignette 0.37.
- Shot 18 f1545: macro dynamite stick right of a timber post, match flame upper-left; sparks as flat orange streaks with motion smear; camera whips fast (local cam speed 3.13); dark/warm.
- Shot 19 f1585: dynamite upright in a red mine cart "NELLIE", tunnel with chalk marks ("'07", "'08", "'09"), lanterns; camera tumbles/rolls (local cam speed 3.69), shallow DOF; dust/sparks particles.
- Shot 20 f1627: rich man centred in a timber frame (frame within frame), winking, tunnel with lantern; strong vignette (corner:centre 0.12 = very dark corners), rail leading lines.
- Shot 21 f1642: empty tunnel, red cart distant, symmetric vanishing point; 2 f.
- Shot 22 f1660: exterior, rich man tiny at lower centre (head 16.5 % W) in rubble, sign knocked, dust billows from the left; explosion f1651-1657 white-orange flare.
- Shot 23 f1700: gold vein tunnel, rich man in grey tonality (the white suit is graded to grey because key light is orange-gold: "colour-tinted by scene"), head 20 % W, vein as luminous white-gold ribbon, ruler tape on floor (in-world scale), lantern; f1780: head 30.7 % W, closer; f1820: wide, head 18 % W, pickaxe + brown hat props, chalk "10 FT" with arrow at bottom (in-world text, hand-lettered, underlined), foreground rubble; caption 72.3 % baseline.
Camera across shots: from motion_per_frame.csv the camera moves in 73.5 % of frames; fastest in the whip/tumble shots (18, 19: 3.1-3.7 px/f local) and slowest in the 7.5 s two-shot (0.1-0.2 px/f at f1250-1330: static locked two-shot with only character animation) and the hook is moving (1.0).

### 5.4 Priority A - how the SET is made to look inked and painted (measured examples)
1. Ink on set edges is thin and faint, not black: f100 rock seam: width FWHM 2-3 px (median 2) at 1080 w, colour #8e5d32 on wall #986737 (about 7 % darker than the wall), so it reads as a brown pencil crack not a black outline; hand wobble: straight-fit residual std 2.65 px, max 13 px over 540 px of line (slope -0.068 px/px) - lines drift/jitter. Cracks in f1020 pebble wall are black hairlines (~2-3 px) with variable width.
2. Painted/grain texture: the rock face in f100 carries a fleck/speckle layer: 584 flecks in a 350x400 px patch, median fleck area 10 px^2 (P90 74), 11 % coverage, fleck colour #9d5e26 on ground #bb7b41 -> a stipple/terrazzo grain that is baked texture, not geometry. Planks (f1250, f1420) have dark inked gaps and grain streaks; beanie knit has drawn vertical hatch lines (f1250).
3. Shading painted vs lit: rock/wood surfaces are lit by real-looking light cones (f56-60 spot, floor light pools f845, f1120 body cast shadow, volumetric dust f1680) - so shading is rendered light, with the painted element being textures + ink; hero characters are flat-lit cream (#f8f8f8) with only a tint from the scene (f1700 grey-gold).
4. Geometry wonky vs perfect: rock walls are large angular facets with hand-bent seams (f100, f1056); mine timbers are straight but planks vary in width and gap; the sign (f1375) is rotated and slightly warped; low-poly rocks (f1700) with painted flat colours. Characters are the wonky layer (see B).
5. Flat backdrop vs 3D: sets are true 3D - parallax and a free camera (shot 2 swoop, shot 19 tumble, f1209-1222 truck with background parallax); backdrops at distance are textured planes (cliffs f440/f610).
6. Gloss: CG gloss present on hero props (shotgun metal f30, gold pan f900, magnifier ring f954-960, nugget sparkle f1020, dynamite wrapper) - the "painted" look is lost on these; ink lines are absent on props, present as black cracks only.
7. Grade: mean luma 0.13-0.56; p2 0.01-0.11 (lifted only in daylight; dark mine frames f970 p2 0.014, f1627 p2 0.009 are crushed - differs from guide rule 14), p98 0.5-0.98; saturation 0.30-0.77 (gold frames 0.77); vignette corner:centre 0.12-0.99, daylight no vignette.

### 5.5 Priority B - how BODIES are built (measured)
Rich man (f1120, 1080 px width): head 373x249 px (34.5 % W; blob wider than tall = flattened oval, w:h 1.5), hat on top ~1/4 head height. Torso 217-233 px at shoulder/hip/hem = **58-62 % of head width**, straight-sided bean with full round bottom (corner radius ~ half torso width), no shoulder shelf, no hip flare; arms 20-26 px thick tubes (6 % of head width), legs constant 21-23 px (5.9 % head width) from hem to foot over ~540 px (no taper), total figure ~ 1350 px incl. hat, head:body (head height 249 : torso+legs ~ 1090) ~1:4.4 (long stick legs, torso is short - 1:2 would apply to the bean only). Outline: black/dark plum (#180000 to #2d1a2a) 8-14 px on the head (2.1-3.8 % of head width), 8-12 px on arms/legs edges. Elbows bend: arms drawn as 2-segment tubes with a visible elbow (right arm to hip f1120; hand on hip f1470); knees: legs are straight stick lines with slight bend, feet are short angled strokes (no shoe volume); hands are round blobs (mitten balls) without fingers; line of action: slight contrapposto/lean in f1120 (hip toward left, head tilt), crouch/lean in f1700-1780.
Teal miner (f1250): head 319 px (29.5 % W), torso 307 px = **96 % of head width** (fat bean, bottom round), legs 20 px (6.3 % head width), arms ~19-20 px; collar triangle + button + yellow hem stripe, painted gradient highlight on shirt.
Sheriff-type partner (f1250): head ~25 % W, torso narrower than head (~70 %), hat brim wide ellipse, plaid shirt with painted shading, suspenders. Expert (bowler, f1056): head 33 % W, torso ~65 %.
Faces: oval or dot eyes, small mouth; mouth viseme shapes change nearly every frame in lip-sync passages (f1045-1056: closed line, wide teeth, o, open smile, grin, flat, each 1-2 f); teeth-grid grimace (f1250) as a held pose; closed arc eyes + curled mustache for rich man.
Costume: one flat colour block + 1-2 cues (top hat/red rose/black buttons; yellow knit beanie/teal shirt; wide brown hat with headlamp/plaid).
Scale/outline relation vs set lines: character outline 8-14 px vs set seam 2-3 px = 4-5x.
Head width by shot: CU/MS 29-37 % W (f845 31 %, f1056 33 %, f1120 34.5 %, f1250 29.5 %, f1780 30.7 %), mid 17-25 %, wide 3-13 %. Matches guide ranges (MS 30-39 %).

## 6. NEW vs master guide (Step 6)
1. **Joins are mostly 0-frame hard cuts**: 19 of 22 (86 %) vs guide "~85 % cross-dissolves, hard cut 0-2 per video"; only 3 dissolves (5-7 f; shorter than guide 4-14, median 6 f vs 9). The auto detector would have reported most hard cuts as 2-8 f blends and mis-timed 12 of 20 (section 1). Evidence: joins.verified.csv, alpha-fit on 567-573, 1005-1009, 1038-1043.
2. **Hidden wipes**: f1556 hard cut behind a foreground timber pole, f1672 dust-cloud wipe (flat dust f1672-1678 hides the set swap). Guide lists foreground wipe 2-4 f of FG object; here the FG object (dust) covers 7 f.
3. **Object-matched hard cuts** replace dissolve bridges: f61 (gold nugget same spot), f867 (pan round), f931, f1537 (dynamite same screen spot), 1643 (tunnel glow -> mine mouth). Dissolve bridges that remain are round-to-round (dish -> ring f567; nugget -> head f1038): guide rule 6 holds for dissolves.
4. **2-frame insert shot** (f1641-1642, 0.067 s) after a crash zoom (head 2x in 4 f, f1636-1640): shortest shot, not in the guide.
5. **Long locked takes with a free camera**: 7.2 s (shot 2) and 7.5 s (shot 14) single takes containing pans/trucks and no join (guide: shots 1.5-8.5 s, OK) but shot 14 has median camera speed 0.1-0.2 px/f at f1250-1330 (almost still two-shot), longest still run in the video only 2 f (character animation continues) - camera "never stops" rule satisfied by object motion, not camera.
6. **Cut rate**: 3.6 joins/10 s, 22.6 shots/min (guide primaries 3.0 joins/10 s, 18-22 takes/min): faster; ASL 2.66 s, median 2.13 s; 21.7 % of shots < 1 s and 21.7 % > 4 s (bimodal: fast dynamite montage vs long dialogue takes). Cut density peaks in the dynamite sequence (5 joins in 6.1 s) and is zero in the dialogue (36.6-42.75 s).
7. **Captions**: 1.27 words/caption, 66 % single-word, dwell 0.338 s median 0.333 (10 f), 2.95 swaps/s (guide 2.7/s, 1-3 words): same family, a little faster; caption lead median 1 f before the word (guide 0-3 f) and 81 % within +-3 f. Baseline 71.6-71.7 % H and cap 52-53 px match the guide exactly.
8. **Narration** 3.78 w/s (guide 3.4-4.1), 231 words (~225 template), first word at 0.00 s, ends 0.367 s after the last word starts (<=1.2): confirmed.
9. **Reveal late**: "vein of real gold" at 90.2 % (guide 50-85 %); the structural twist (dynamite, rich guy was never a miner) at 72.9 %. Payoff lands on the last word "up." exactly at the closing 0.37 s with the "10 FT" chalk text in world (in-world fact prop as guide says).
10. **Three-way doubter structure**: 3 quoted lines (6.6 buddy, 37.2 rich guy "That's insane", 41.6 buddy "Completely insane") - repeat-gag doubter (guide: one doubter line); a deliberately fake-out "pays up" beat before the reveal.
11. **Character building**: bodies are beans narrower than head for tall characters (58-62 % head width) but ~96 % for the short teal miner; leg tubes 20-23 px (6 % head width) constant, outline 8-14 px (guide 6-10 px in MS at ~2-2.5 % head width; here 2.1-3.8 %: thicker). Lip-sync with visemes every 1-3 f happens on spoken exposition by an on-screen character (f1045-1056 expert while narrator says "Somebody shot this gold into the wall"), not only on quoted lines.
12. **Dark crushed shots**: p2 0.009-0.014 in f970 and f1627 (guide rule 14 p2 >= 0.05); mean luma 0.13-0.2 in dynamite/magnifier shots (guide 0.33-0.56). Dusty-gold payoff saturation 0.77 (guide 0.37-0.66).
13. **Set surface inking is faint**: set lines 2-3 px, ~7 % darker than the surface, with stipple grain 11 % coverage; guide says "set lines 2-4 px": agrees; the new detail is the colour (not black) and hand wobble (residual std 2.65 px).
14. **Object-POV and tumble shots** (bullet flight f61-96, dynamite tumble f1586-1612, magnifier swing f944-960, whip f926-930): free-moving 3D camera at up to 3.7 px/f local speed; guide lists no orbit-with-tumble; it also says "no handheld", and these are CG-smooth.
15. **Pacing of change events** (camera 86, object 101, captions 180 in 61 s): 205 visual changes/min without captions (mean gap 0.29 s): a measure for our target.

## 7. rea-video fields (decompose package + review)
Workflow done: `rea-video memory` (no preferences/corrections stored), `rea-video summary`, read VIDEO.md, video/timeline.md, content.md, cast.md, sound.md, rhythm.md, look.md, packaging.md, remake.md and shots/*.md (read 1, 2, 3, 9, 13, 17, 21, 23, 25 in full, the rest by their header/frames fields), storyboard.jpg, audio.png (via audio.json), `rea-video review` -> viewed contact sheets of shots #1-14 and #16 and re-checked #15, #17-25 with my own every-frame montages of the same frames -> filled review_answers.json for all 25 shots (label_probs, evidence, description, narrative role+point, split_suggestion on #21 and #23, performance for 19 shots, replication prompts), top-level aspects, story (summary, hook, 4 highlights), cast (5 characters, 4 scenes, 7 props), packaging text kinds (80 items) -> `rea-video apply-review ... --by sonnet-agent --lang en` (merged 25/25, 7 shots flipped live_action -> cg_3d) -> `rea-video summary` again (saved OUT/rea-video/summary.txt). breakdown.json was not read directly.

**Overall disagreement**: rea-video (tools only) calls the video "live action 98 %"; after my review the fused verdict is still "live action 75 % + 3D render 25 %" because the merge follows the tool noise/texture evidence on the live-vs-AI axis. **I disagree with both**: every frame is a rendered 3D set with 2D flat cartoon characters composited on top (see sections 5.4/5.5); the YouTube transcode and bright textured CG fool the photographic-noise test. Correct label for all 25 shots: cg_3d (set, props) + anim_2d (characters), 0 % live action. 18 of the 25 shots remain "disputed" in the package for this reason.

### 7.1 VIDEO.md (front matter + headings)
| field | rea-video value (after review) | agree? |
|---|---|---|
| videomd / name / description | videomd 1; name 23-trukq1wbv2e; "Made with (inferred): live action 75 %, 3D render 25 %" | no (see above) |
| source | file 23_TRUkQ1wbV2E.mp4, sha256 b1a3d820...5170b, duration 61.067 s, 1080x1920, 30 fps, 9:16 | yes (matches probe) |
| shots | 25 | no: 23 verified shots; rea-video over-splits at 0.87 s (in-shot zoom), 7.93 s (sparkle effect), 34.0 s (sparkle flash), under-splits at f1556, f1641, f1643 (see 7.3); one join hidden (f1672 wipe) is correctly at the shot start 55.7 |
| lang | en | yes |
| made_mix | live_action 0.7478, cg_3d 0.2522 (tools-only run: 0.9814 / 0.0186) | no |
| confidence | 0.73 (tools-only 0.688) | n/a |
| readers | tools, agent | yes |
| open_questions | 18 (7 before review) | the disputes are caused by the live/CG mislabel |
| generator | rea-video 0.1.0 | n/a |
| Verdict | "Mixed production: live action 75 % + 3D render 25 %; overlays: styled text, text labels, subtitles, title; real material used: live footage (45.7 s); audio: voice + 29 sound effects; packaging: 30 subtitle lines, styled text x6, text labels x126, 22 sound effects land on text / sticker pops" | partly: overlays and voice yes; "real material / live footage" no; "text labels x126" mostly in-world set text (crates, signs, calendar) read by OCR, not overlays; the true overlay is one caption track |
| Narrative | #01-03 grab attention -> #04 turn -> #05 set the scene -> #06-07 add information -> #08 set the scene -> #09-10 add information -> #11-12 show evidence -> #13-17 turn -> #18 deliver the conclusion -> #19 set the mood -> #20 turn -> #21 show evidence -> #22-23 set the mood -> #24-25 deliver the conclusion | yes, it is my own review input; matches my story mapping (hook 0-3 s, doubter 6.6 s, world rule 9.1 s, escalation, turn, fake payoff 43 s, reveal 44.5 s, payoff 55.1 s) |
| Made with (by duration) | live action 75 %, 3D render 25 % | no |
| Remake | 8 3D shots -> 5 generation units, 5 Seedance 2.0 calls; live action 17 shots -> 4 scenes, 6 camera setups | no: nothing here is live action; a remake is 3D set + 2D characters, not a shoot |
| Real material to collect | 17 shots (75 %) | no: [n/a] no real material; all assets are creator-rendered |
| Next steps | remake / AI shots hints | n/a |
| Open questions | VLM not run (before review), low-confidence shots 1, 2, 9, 21, 23; "no AI listened to the soundtrack: real voice vs TTS inferred from waveform" | for audio: unverified; I did not listen either, so voice real/TTS stays [uncertain] (the guide says VO is a TTS narrator class; unproven here) |
| Map | 9 files + folders (timeline, content, cast, sound, rhythm, look, packaging, remake, shots/*.md, breakdown.json, shots/, storyboard.jpg, stems/, sfx/, packaging/, audio.png) | n/a |
| How to read | key legend (story, seen, act, camera, overlay, made~, material~, remake, flag) | n/a |

### 7.2 Per-file fields
**video/timeline.md** (one line per shot: camera, transition, overlay, made~, material~, remake, flag). Values: camera "smooth move" for all 25 (agree: always moving); transitions listed only for #14 "dissolve 0.1 s" (verified 0-frame hard / dissolve start f1005: actual dissolve 5 f = 0.17 s, partly agree), #16 "dissolve 0.5 s" (verified 6 f = 0.2 s: partly), #25 "blur 0.7 s" (= the dust wipe 7 f cover + 12 f clear; agree it is a blur/cover); the 19 hard cuts are not listed as transitions (the tool lists only 3 transitions; truth 22 joins). Overlay column: subtitle everywhere (agree), "styled text / text / title" = in-world set text mis-read as overlay (disagree). made~: live action 45-88 % (disagree), material~ "user's real material" (disagree), remake "reshoot S1-S4" (disagree), flags: low confidence on 1, 2, 9, 21, 23 (n/a after my review).
**video/content.md**: Narrative line table (12 rows, filled by my review: agree, it is mine); Script table: 15 lines from the local ASR (disagree on punctuation/timing: ASR merges sentences, writes "last1 hundred", "mindd", cuts lines at wrong places: 0.1-6.9 s, 6.9-10.6 s ...; correct transcript is section 4; 233 vs rea word handling the same); Delivery per line: rate 3.0-4.5 w/s "fast", "wide pitch movement" (agree rate: my 3.4-4.1 w/s per 10 s), lines 6.9-10.6 s flagged with my quoted-question delivery note; "lower than this speaker's other lines" on 35.9-37.6 (plausibly the rich guy's laugh; [uncertain] no listening).
**video/cast.md**: 5 characters A-E, 4 scenes S1-S4, 7 props, style line (all written by my review; agree). Face-detector shot list (#1, #13, #17-#20, #23) was replaced.
**video/sound.md**: loudness -16.8 dBFS, peak -2.5 dBFS (rea's measure: dBFS not LUFS; my -14.1 LUFS / -1.7 dBTP agrees in kind); "sound runs across cuts, laid in post as one bed (background changes 6.9 dB at cuts vs 6.6 dB within shots)" (agree: cuts are not audio edits); Sources: "live footage (location sound + music added in post)" (disagree: a produced cartoon, voice-over + bed + SFX); Voice: 74 % of the duration (mine 95.6 % active in 3 s windows; the tool counts speech segments), pitch ~198.6 Hz, "human recording 73 % / TTS 20 % / native model dialogue 7 %" ([uncertain], not listened); Music: "No sustained music bed detected" (**disagree**: audio.py finds a constant ~99.4 BPM bed from 0.09 s to the end, -27.45 LUFS stem; rea's detector missed it because the bed is quiet and separated with bleed); Sound effects: 27 hits / 16 distinct (before review 27, after 29 hits / 18 distinct): types ding/pop/click, all timed on caption pops (low reliability, see section 3); Separated stems list (original, vocals, music, effects). beat-synced "False" (agree: lift 0.97-1.08).
**video/rhythm.md**: "Key frames per shot" with first/change frames for 25 shots (e.g. #3 2.0-7.9 s frames @60...@237). The listed cuts match my joins at @276 (my 277), @321 (322), @482/483, @569 (my dissolve end), @644, @736, @824, @866, @929/930, @1004, @1020, @1038, @1070, @1295, @1360, @1386, @1536, @1593 (no join), @1612, @1639-1641 (my 1641), @1670 (my 1672); rea cut frames are 0-based, mine 1-based; @26 (0.867 s), @237, @1019 are not joins. Agree on 20 of 25.
**video/look.md**: Framing "medium close-up 64 %, medium shot 36 %" (partly: my head widths 29-37 % W in MS, CU shots exist: macro props); Camera "moving camera (gimbal/handheld pan) 100 %, typical move push-in" (partly: camera is virtual; moving in 99.6 % of frames; push-in is the typical move, agree); Lighting "soft frontal light (flat light)... ratio 1.2:1, warm 3000-4000 K" (disagree: key is motivated spot/lantern with strong ratio; measured corner:centre 0.12-0.99); Grade "vivid, high saturation... warm" (agree: sat 0.30-0.77, hue warm); Editing "23.6 cuts per min, 2.69 s average live-action shot; 4 set-ups; 2 jump cuts, 0 punch-ins; inserts 25 %; 33 % of cuts land in pauses" (the 23.6 includes 3 false splits: mine 21.6 joins/min, ASL 2.66 s; "0 punch-ins" disagree: crash zoom f1636-1640 and push-ins); Format "handheld product shots (unboxing/selling/POV)" (disagree) + image readers line "Vertical 9:16 narrated cartoon short" (agree); Shooting plan / Gear / Per-item measurements (6 rows: shot size, camera support, soft/hard, colour temperature, colour grade, format; measured; disagree where it assumes a physical shoot: gear list of desk lights is irrelevant here).
**video/packaging.md**: 30 subtitle lines (bottom, 1 row, white text, black outline, line height 5.1 % ~98 px, entrance hard in x24, slide in x1, type-on x1) - agree: caption track is white heavy sans with black outline, hard swap (the slide/type-on cases are OCR artefacts; mine: 100 % hard swap); styled text x6 ("TIMBERLINE POW", "IOPEFUL MERCAN", "1909 SBEPPEH", "BUYER!", "SURETHING MIN", "SUE METINE") = in-world set text (crates, calendar, sign), OCR mis-spelled: disagree on kind; text label x126 (3 follow an object) = mostly the caption words plus crate/sign texts; counters x2 ("100", "'08") = the 100-dollar bill and the chalk year marks on tunnel walls (in-world); SFX hits on text label x12 / subtitle x10; exports packaging/subtitles.srt, overlays.ass, timeline.json; 120-row text timeline (time, kind, text, style, in/out, sfx). My review set 50 of the first 80 items to kind "scene" (in-world) and 30 to "subtitle". My measures (section 5.1): cap 52-53 px @1920, stem 12-16 px, outline 6-9 px, baseline 71.6-71.7 % H, 1.27 words per caption, dwell 0.338 s.
**video/remake.md**: Step by step (9 steps), generation units G1-G5 (#1-2 0.0-2.0 s, #5 9.2-10.7, #9 21.5-24.5, #20-21 46.2-53.1, #23-24 53.8-55.7; Seedance 2.0 drafts), Shooting scenes S1-S4 with lighting/setups, Real material list (live footage 45.7 s), "Acting and emotion" table (19 rows from my performance answers: agree), Edit (3 transitions), Subtitles, Sound effects (29), packaging. Agree only with the acting table and narrative; disagree with "tabletop/unboxing/product", the shooting plan and real-material list: the remake route should be 3D set + 2D character layer per this report.
**video/shots/NN.md** (25 files): front matter (time, camera, overlays, inferred.made, p, alternatives, decided_by, real_material, flags, keyframes, frames), "Visible on screen" (camera/lighting, text on objects, text tracks, and my [sonnet-agent review] evidence lines + acting line), "How it was made" (inference now "fused_agent", disputed flag), "Basis" (noise sigma 0.16-1.21, 33-144 colours, flat blocks 1-15 %, temporal noise 0.9-2.3, "no 24 fps duplicates (94 %)": the YouTube transcode statement is correct but irrelevant to CG), "Remake" and "Shot description". Per shot verdicts: #1-2, 5, 9, 20, 21, 23, 24 flipped to cg_3d (7); the other 18 stay tool-decided "live action" while I labelled all cg_3d/anim_2d: disagree on those 18.
**storyboard.jpg / audio.png**: storyboard shows 25 tiles; audio.png waveform + beat chart: beats agree with audio.json (99.4 BPM).
**report.md** headings: What makes it work, At a glance (Picture live action 17 / 3D 8; Packaging subtitle/text/styled/title; Sound: voice human recording, 18 distinct effects (29 hits)), Content and structure, Shot list, Cast/scenes/props, Camera and lighting, Packaging layer, Sound, Open questions, Part two Remake plan (Shoot, Acting and emotion, Edit), Appendix (Shot by shot, Metadata clues, Notes). Same agree/disagree pattern as above.

### 7.3 Shot map rea-video (25) -> verified (23)
| rea # | s | verified shot | note |
|---|---|---|---|
| 1, 2 | 0-0.87, 0.87-2.0 | 1 (f1-60) | false split at f27 (zoom onto the gun; auto candidate 27 rejected) |
| 3, 4 | 2.0-7.93, 7.93-9.2 | 2 (f61-276) | false split at f238 (sparkle effect) |
| 5 | 9.2-10.7 | 3 | |
| 6 | 10.7-16.1 | 4 | |
| 7 | 16.1-19.0 | 5 + first 2 f of the dissolve | |
| 8 | 19.0-21.47 | 6 | |
| 9 | 21.47-24.53 | 7 | |
| 10 | 24.53-27.47 | 8 | |
| 11 | 27.47-28.87 | 9 | |
| 12 | 28.87-31.0 | 10 | |
| 13 | 31.0-33.47 | 11 | |
| 14, 15 | 33.47-34.0, 34.0-34.63 | 12 | false split at f1020 (sparkle flash) |
| 16 | 34.63-35.67 | 13 | |
| 17 | 35.67-43.17 | 14 | |
| 18 | 43.17-45.33 | 15 | |
| 19 | 45.33-46.23 | 16 | |
| 20 | 46.23-51.2 | 17 | |
| 21 | 51.2-53.13 | 18 + 19 (to f1593) | hides join f1556 (split_suggestion filed) |
| 22 | 53.13-53.77 | 19 (tail f1594-1613) | false split f1593 (same tumble take) |
| 23 | 53.77-54.73 | 20 + 21 | hides joins f1641 and f1643 start (split_suggestion filed) |
| 24 | 54.73-55.7 | 22 | |
| 25 | 55.7-61.07 | 23 | |
