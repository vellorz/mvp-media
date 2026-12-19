# Gap audit vs Rick, Dec 6 2026 (thread "Close every gap to Rick's style")
THE THREE CORE FINDINGS (carried from earlier docs): scene-time shape, bed level/swing, sets and bodies. This audit re-measures all three on our CURRENT videos and finds sets are now the largest gap.

Method: one tool (scripts/vstats.py) over every frame of 24 Rick videos (01-25 minus 20) and our sth8 (2K), ldn30 (2K), ams2v2, lyn3, rvk3v3 (v3 animatic), all scaled to 540x960. Rick range = p10 / median / p90 across the 24. Evidence labels: MEASURED, MEASURED-small-n, INFERRED (visual read of sheets). Sheets in sheets/ (Rick frames are private reference: never in the public repo).

| # | Gap | Rick | Ours | Label | Proposed fix |
|---|---|---|---|---|---|
| G1 | Sets are flat boxes with procedural grit; Rick's are stylised-realistic 3D: PBR stone/brick/plaster/planks/roof tiles with normal maps, real 3D grass and trees, HDRI cloud sky, warm sun, DOF | sheets shots_22/24/10, env_compare_1 | all 5 videos | INFERRED (consistent on every sheet) | kit/rickenv.py + kit/rickify.py (CC0 Poly Haven); test renders kit/street_t7, room_t2; PC before/after gapkit1 |
| G2 | Surface noise: our grit is noisier than Rick's surfaces (non-edge mean abs Laplacian) | 3.6 / 4.6 / 5.7 | sth8 6.3, ldn30 10.3, ams2v2 10.3, lyn3 7.7 | MEASURED | drop lib._paint grit when PBR textures are used; detail comes from real texture + DOF |
| G3 | Highlights never reach white | p98 luma 0.98 / 1.00 / 1.00 | 0.96, 0.97, 0.96, 0.96, rvk3v3 0.71 | MEASURED | grade: AgX Base Contrast/Punchy, sat 1.15-1.2, heads and sky/cloud whites allowed to clip |
| G4 | Too dark / too grey | luma 0.51/0.61/0.69; colourfulness 54/73/84 | rvk3v3 0.41 / 41; lyn3 0.28 / 31; sth8 colourfulness 42 | MEASURED | brighter key (sun 8-9 W/m2 warm), saturated sky, warm/cool contrast |
| G5 | Empty / featureless frames (edge density < 0.02) | 3.0 % median, max 7.1 % | sth8 14.7 %, rvk3v3 14.8 % | MEASURED | gate: <= 5 % of frames below 0.02 edge density; every frame shows a subject (never a wall, blur blob or flash card) |
| G6 | Dark frames (luma < 0.25) | 0 % median, p90 1.6 % | rvk3v3 9.2 %, lyn3 33 % | MEASURED | night scenes lit like Rick #10 (deep saturated blue + warm windows), never murky |
| G7 | Cut rate too high | joins 2.0-3.6 per 10 s (median 3.0, dissolves incl., 10 videos verified) | rvk3v3 4.5 scenes/10 s; sth8 ~6 hard-cut events/10 s | MEASURED | 2.5-3.5 joins per 10 s; the narration sets the scene (beat table) |
| G8 | Camera moves too much and too fast | camera moving 16/27/41 % of frames; fast (>1.25 % frame width per frame) 1/5/12 % | sth8 62 % / 27 %; rvk3v3 46 % / 11 % | MEASURED | most shots a slow drift/push; 1-3 fast moves per video on story hits; amends kinetic rules 384-396 |
| G9 | Scene vs narration | 187 shots: p10 1.1 s, median 2.8 s, p90 6.8 s; 10 words per shot; joins 35 % sentence onset, 16 % clause, 37 % key-noun onset, 12 % mid-word; sentence < 2 s: no cut 90 %; > 5 s: one cut is the mode | rvk3v3 scenes unrelated to words (owner) | MEASURED (joins), INFERRED (picture literal) | beat table per VO phrase; picture shows the noun being spoken; long sentence splits on its 2nd noun |
| G10 | Abstract lines get empty or unrelated frames | diegetic signs/props (DAYS SINCE LAST CRASH 0, TARGET FIXATION sign, death certificate, IOU papers), cutaway diagram, character reaction, POV | rvk3v3 22 s / 42 s blank, sth8 26 s / 52 s blank | INFERRED | map every abstract line to one of the four devices |
| G11 | Captions placement/style drift | centre y 0.703 H (24/24 videos), x-height 0.028-0.034 H, crisp black stroke 3.8-4.6 px @540 (7-9 px @1080), one word, no box | sth8 centre 0.671 + soft halo; ams2v2 0.630; lyn3 two words, 0.50 W wide, 7.6 px stroke; rvk3v3 none | MEASURED | caption spec: centre 0.703, one word, x-height 0.03 H, stroke 8 px @1080 crisp, no halo/box |
| G12 | Characters small in frame | medium shots head width 18-33 % W; full-body subject 0.29-0.49 of frame height | rvk3v3 heads ~12-14 % W in mediums | MEASURED-small-n | subject-size gate (T012 will firm the numbers) |
| G13 | Arms: hanging hand / root heights | hand 0.33 body H (just below torso bottom), never < 0.30; root 0.66-0.70, never above head bottom; root-to-hand 0.35 body H | rvk3v3 hands at the feet, roots over heads (owner) | MEASURED-small-n | gate in probe4 (Reykjavik thread) |
| G14 | Ink colour | older videos plum-dark (50,25,37), newest neutral dark (38,39,25) | ours plum (47-50, 28-33, 34-42) | MEASURED | no gap |
| G15 | Loudness | -14.0 to -15.1 LUFS, LRA 1.7-3.2 | -14.0/-14.1, LRA 2.4-3.5 | MEASURED | LRA slightly wide on sth8/lyn3 (3.4-3.5): compress VO 1 dB more |
Audio stems (VO vs bed gap, bed swing, SFX density): data/audio_stats.csv when demucs finishes.

## Update Dec 6 ~11:40Z (new measurements and fixes)
- **G11 corrected**: the 0.028-0.034 H figure is whole-word white-fill height. Rick's fill **x-height is 0.0205 H** (20 of 24 videos 0.0198-0.0208; ours sth8 0.0189, ldn30 0.0182, ams2v2 0.0214, lyn3 0.0208, so size is close). Real caption gaps: centre y (sth8 0.671, ams2v2 0.630 vs Rick 0.703), font shape (Montserrat Black ~10 % wider per glyph), soft halo, two-word cards. **Font fit**: Poppins Bold (OFL) best of 25 candidate weights on n/o/a/d/N ratios (error 0.028) and by eye (double-storey a, single-storey g, straight-tail y). Fix module kit/captions_rick.py (centre 0.703, x-height 0.0205 H, stroke 0.0072 W, no shadow, no box; one word per card, two only if <= 7 chars together). Self-check with scripts/captions.py + capxh.py: ours 0.705 / word height 0.030 / stroke 4.6 px / x-height 0.0208 = inside Rick's ranges. Sheet sheets/caption_fonts.jpg.
- **G12 measured wider** (scripts/heads.py auto head detector, precision checked on sheet, recall ~20 %, same bias both sides): biggest head width per frame Rick p25/p50/p75/p90 = 0.146/0.219/0.287/0.354 W (243 frames, 24 videos); ours sth8 0.134/0.157/0.188/0.238, ldn30 0.109/0.167/0.194/0.229, ams2v2 0.134/0.162/0.191/0.196. Head centre y: Rick median 0.444 H, ours 0.49-0.51 (heads sit lower, cameras higher). Gap = we lack Rick's close and medium-close frames (his top quarter of frames have heads >= 0.29 W; ours almost never).
- **G16 grade (fix found)**: kit test street with AgX Punchy came out luma 0.42, p98 0.86, head white 0.82 (the same grey-head / low-white problem as rvk3v3). Switching the view transform to **Standard + Medium High Contrast**, card emission 0.6, sat 1.05-1.1 gives luma 0.60, p98 1.00, p2 0.11, colourfulness 76, head white 0.99 = Rick medians (0.61 / 1.00 / 0.16 / 73). sat 1.15 overshoots colourfulness (94). Stills kit/street_g2.png (fixed) vs street_sign.png (AgX).
- **G10 kit**: kit/signs.py diegetic marquee/plank signs (bevelled board, extruded OFL text, bulbs, posts); test kit/street_sign.png carries the story's key phrase in the world.
- **G17 head colour** (heads.py, heads >= 60 px wide, median of the inner 2/3 of the face disc): Rick (253, 244, 243) near-white with a faint pink, 222 heads; ours sth8 (254, 233, 218) cream-warm, ldn30 (226, 219, 219) grey, ams2v2 (215, 196, 184) dark beige, rvk3v3 (196, 195, 194) grey. Fix: face card base colour ~ (253, 244, 243) display value after grade, checked by heads.py on stills; the G16 grade switch already lifts grey heads to 0.99.
- **G2 fix found (surfaces)**: photo-scanned cobbles at 1 m tile made the kit street busier than Rick (edge 0.174, texture 8.1 vs Rick median 0.063 / 4.6). Rick's grounds are big smooth slabs or asphalt with thin dark joints and only low-frequency colour drift. New kit/rickenv.slab() (procedural big slabs 1.1 m, joint 1.2 %, bump 0.15, overlay noise 6 %) + camera at 0.8 m, pitch ~1 deg up: street_g5 edge 0.067, texture 4.0, luma 0.69, p98 1.0, colourfulness 77 = inside Rick's band (luma at his p90; exposure -0.3 next). Rule shape: Rick-band texture/edge gate on style frames (non-edge Laplacian 3.6-5.7, edge 0.047-0.093 @540, jpeg q60), PBR scans only on walls/roofs seen at distance, big calm shapes near the lens.
- **Interior test** (kit/test_room.py): AgX version room_t2 luma 0.32, p98 0.78, colourfulness 36 (the lyn3/rvk3v3 murk). Standard + MHC, saturated painted wall (tint 1.25/0.75/0.45), plain rug, fill x3, camera 1.0 m level -> room_g2 edge 0.049, texture 5.5, luma 0.57, p98 1.0, colourfulness 85 (all inside or at the edge of Rick's band). Caution seen: strong front fill + card emission 0.5 washes the face features out; keep card emission <= 0.35 indoors and gate face-feature contrast (eyes/mouth stay ink-dark).
- **G18 graphic devices and shot mix** (40 random Rick stills, seed 11, one reader, INFERRED small-n; sheets/rick_random40.jpg): readable diegetic text in ~25 % of frames (wall signs DEVELOPMENT ROOM / PHOTOGRAPHS / PRIZE CLAIMS, ALL ABOARD placard, WINNER scoreboard, labelled diagram CLERKS / EVERYONE ELSE, road signs); insert shots with no character ~20 % (red button, stopwatch, lamp, letter close-up, road, a cloud); face close-ups ~25 % (head > 0.25 W, some cropped by the frame edge); top-down diagram/map views ~5 %; strong single-colour light moods (deep blue night, orange-red sunset) common. Ours: few readable signs, almost no inserts without characters, almost no close-ups. Fix: beat table assigns each phrase one of character medium / face close-up / prop insert / sign or diagram, aiming at roughly Rick's mix (feeds P7, P9).
- **G19 sound (MEASURED, 10 Rick tracks vs our 5, demucs htdemucs two-stem + scripts/audio_stats.py, data/audio_stats.csv)**:
  - VO above bed (speech frames, median dB): Rick 20.0 (p10-p90 17.4-21.4). Ours sth8 18.7, lyn3 17.6, ldn30 16.0, ams2v2 12.2, **rvk3v3 8.7**. Our beds sit 1-11 dB too loud against the voice; the rule-460 "pocket 11 dB" uses a different meter, so gate on this probe instead.
  - Bed bass share (< 250 Hz): Rick 0.60 (0.27-0.67); ours ams2v2 0.38, rvk3v3 0.38, lyn3 0.18 (thin), sth8 0.68, ldn30 0.49. Sub < 100 Hz Rick 0.29.
  - Bed air (> 4 kHz): Rick 0.02 (p10 0.01); ours 0.003-0.006 except sth8 0.034: our beds and SFX lack top-end sparkle. Bed centroid Rick 2257 Hz, ours 1718-1974 (darker).
  - Bed swing (p5-p95 of 1 s levels): Rick 8.1-14.5 dB; ours fine except lyn3 19.0, ams2v2 15.2.
  - Strong transient hits (SFX proxy): Rick 6.5-8.0 per 10 s; rvk3v3 10.1 (busy), ams2v2/ldn30/lyn3 5.2-5.6 (sparse).
  - Tempo (bed): Rick median 111 BPM (99-135); ours 92-99.
- **G20 Rick's style is drifting (MEASURED, videos numbered oldest first; 21-25 = Nov 8-17 2026, 1.1-10.1 M views)**: newest five vs 01-19 medians: luma 0.527 vs 0.655, colourfulness 54 vs 76, sat 0.42 vs 0.48, p2 0.13 vs 0.17, edge density 0.090 vs 0.060, texture 5.4 vs 4.5, fast camera 8 % vs 4.6 %, blank frames 1 % vs 3 %; p98 still ~0.99. Joins: older videos are almost all dissolves (median 8 f, 4-16 f; e.g. 03 12 dissolves/2 hard, 10 17/0, 22 18/0) while 23 (19 hard/3 dissolves), 24 (13/6), 25 (8/4), 21 (8/11) cut hard. So Rick NOW = darker, denser detail, less candy colour, harder cuts, a bit more fast camera; whites still clip. Decision for owner: target the 24-video band or the newest-5 style (recommend: gate on the 24-video band, aim at the newest-5 medians). scripts/rick_bands_newest5.json; rickcheck.py prints both.
- **G21 depth of field (MEASURED proxy, every 2nd 1 fps still)**: p90 |Laplacian| of the top band (y 40-300 @960) / centre band (y 380-620): Rick 01-19 p25/p50/p75 0.10/0.28/0.59, newest five 0.06/0.34/0.63 (background ~1/3 as sharp as the subject zone). Ours: sth8 0.20/0.48/1.36, lyn3 0.30/0.51/0.73, rvk3v3 0.34/0.63/1.00 (backgrounds too sharp: little DOF); ldn30 0.19 and ams2v2 0.11 medians are in or below range. Fix: DOF on every shot with a subject, focus on the speaking character, f-stop so the background reads ~0.3 of subject sharpness; gate with this ratio (proxy, guidance).
- **G22 camera move type (MEASURED, scripts/camtype.py: affine fit of Farneback flow every 3rd frame at 240 px; "moving" here = any global drift > 0.5 px per 3 frames, so it includes slow drifts the G8 threshold ignores)**: Rick p10/p50/p90 drifting 0.63/0.80/0.90 of frames (his camera is almost never locked), pan/tilt-led 0.43/0.52/0.62, push/pull-led 0.13/0.21/0.35, roll-led 0.01/0.03/0.07. Ours: mix broadly matches (sth8 0.94/0.67/0.21/0.05, rvk3v3 0.90/0.65/0.17/0.07); roll/orbit a bit high on ams2v2 0.08, ldn30 0.07, rvk3v3 0.07 (Rick median 0.03); lyn3 too locked (0.48 drifting, push-led 55 %). Takeaway: keep a slow drift on nearly every shot (Rick's "moving hold"), lead with pans/tilts, pushes ~a quarter, little roll. Small gap; folds into P6.
- **G23 head outline weight (MEASURED small-n: dark run beyond the head's right edge at its centre row / head width, heads >= 70 px)**: Rick p25/p50/p75 0.023/0.054/0.066 (177 heads); sth8 0.052/0.059/0.073 (ok), ldn30 0.071 median (heavy), ams2v2 0.079 (heavy), rvk3v3 0.031 (light, n=4). Target ink on the head ring ~5.5 % of head width (about 1 px per 18 px of head).
- **PC 2K check (gapkit1, 0e91775, 12:38Z)**: the first kit (photo cobbles + AgX, as pushed at 97a45d6) rendered on the 3070 at 1440x2560 measures street edge 0.155, texture 8.3, luma 0.41, p98 0.86; room texture 7.3, luma 0.32, p98 0.78: the same faults the cloud test showed at 540x960, so cloud 540 tests predict the 2K look. The rickify before/after of rvk3d.blend did not come back (step failed; log requested). rickify v2 (430d59a) now defaults to Standard + MHC, sat 1.08, calm near surfaces.

## G24 (Dec 6 ~14:30Z) Face dynamics: ours are metronomic, Rick's are on ones and clustered
- Evidence: faces/FACES_DYNAMICS.md. Every frame of 24 videos was tracked: 3,772 face frames. 856 frames were hand-labelled; the blink detector agrees with the hand labels on 13 of 14 blinks.
- Blinks:
  - Rick: 0.51 per s, clustered; 42 % of 1.5 s holds have none; doubles 3-8 f apart; closed 1-3 f with half-lid in-betweens.
  - Ours: one every 34-42 f, 2 f, no in-betweens.
- Talk:
  - Rick: mouth height animated on ones (changes on 73 % of frames), peaks every 6 f, opens in 1-2 f.
  - Ours: 3 shapes x 3 f cycle.
- Swaps: Rick hides a third of them under a blink and gives a third one in-between frame; ours pop.
- Holds: Rick holds faces up to 2.4 s with no change; rule 502 forbids holds over 1 s. Rule 502 is owner taste, so it goes to the owner.
- Proposed PF1-PF6 await owner approval. Second measurer: Antigravity T014.

## G25 (Dec 6 ~15:10Z) Machine-tagging the music + SFX stems: helps with instruments, not with SFX types (INFERRED)
- Method: PANNs Cnn14 AudioSet tagger (CC-BY 4.0 model) on the demucs no-vocals stems; 10 Rick videos (01 03 07 10 12 14 18 21 22 24) and ours (ams2v2 ldn30 lyn3 rvk3v3 sth8). 1 s windows, 0.5 s hop. Scripts: scripts/audiotag.py, scripts/audsum.py; data: data/audtag/.
- Instruments (mean window score; low absolute values, so ranks only):
  - Rick: organ / Hammond / keyboard (10, 14, 22, 24), plucked guitar (01, 03, 07), mallets (marimba, glockenspiel, vibraphone: 01, 12, 21), bells (10).
  - Ours: guitar / plucked leads every mix and is 2-3x Rick's level in rvk3v3 (0.13) and sth8 (0.10). We have little organ and few mallets.
  - Inferred: add organ/keys and mallet colour to beds; lean less on solo guitar.
- Non-music event tags per 10 s:
  - Rick 0.9-6.4 (median 3.3).
  - Ours: sth8 4.5 and ldn30 4.0 are in range; ams2v2 2.0 is low; lyn3 0.2 and rvk3v3 0.5 are far under.
  - rvk4 (new mix) is being tagged now.
- SFX types are NOT settled. The most common Rick tag, "Animal / Dog / Horse clip-clop", fires at times with no animal on screen (21 at 9, 13.5, 17.5 s; 24 at 14.5, 15.5 s: cars, a sign, people). It is most likely woodblock or pizzicato percussion, or character yelps, mislabelled. Plausible real foley: thunk / door / slam (24), glass / clink (01, 03, 22), bicycle bell (10), smash (22).
- This item stays [uncertain] for types. A human listen is still the only way to settle it, so it is no rule.
- G25 note (15:35Z): a 1-frame pop detector (scripts/popframes.py) was tried for FX counts. By eye, 0 of 12 sampled hits were FX: they were caption word swaps and small motions. Discarded. The FX layer goes to Antigravity T015 (hand scan of 8 videos, bridge 499a439).

## G26 (Dec 6 ~16:00Z) Colour from shot to shot (MEASURED, scripts/shotcolour.py, 4 fps, shots split at histogram cuts)
Each shot's median luma, saturation and sat-weighted hue are compared across the shots of one video.

| metric | Rick p10 / p50 / p90 (24) | Rick newest five | rvk4 | rvk3v3 | sth8 | ldn30 | lyn3 | ams2v2 |
|---|---|---|---|---|---|---|---|---|
| luma SD across shots | .088 / .116 / .147 | .126 | **.172** | .140 | .128 | .107 | **.178** | .089 |
| luma step between neighbouring shots | .066 / .100 / .156 | .106 | **.177** | .107 | .132 | **.050** | **.049** | **.056** |
| hue step | 19 / 49 / 106 deg | 62 | 49 | 58 | 50 | 34 | 55 | 41 |
| saturation SD | .064 / .102 / .137 | .065 | .112 | .137 | .148 | .121 | .121 | .081 |
| chroma | .18 / .28 / .35 | .175 | .27 | .23 | .18 | .29 | .23 | .32 |

Readings:
- rvk4 jumps in brightness between shots more than any Rick video, likely from dark interiors cut against bright exteriors. Pull the darkest and brightest shots toward each other, to a luma step of about 0.10.
- ldn30, lyn3 and ams2v2 change too little between shots.
- Rick's newest videos hold saturation steadier (SD .065) at lower chroma (.175): one calmer palette per video, with the hue changing between scenes.
- Guidance only. It folds into rule 561 (grade) as a check line once the owner approves.

## G27 (Dec 6 ~14:55Z) gapkit3: rickify v3 on the real rvk4.blend (PC 3070, 9 shot-mid stills at 720x1280, before/after)
Medians, before -> after:

| measure | before | after | Rick band |
|---|---|---|---|
| luma | 0.36 | 0.45 | .51-.69 |
| p2 | 0.085 | 0.149 | — |
| p98 | 0.99 | 0.99 | — |
| colourfulness | 56 | 77 | 54-84; 3 shots overshoot at 102-118 |
| texture | 8.1 | 9.9 | 3.6-5.7 |
| edges | 0.048 | 0.069 | — |

Seen by eye (results/gapkit3/before_after_sheet.jpg):
- (a) The street keyword map swapped the hex ground for PHOTO cobbles, so texture went up, the same fault as G2.
- (b) The policeman's blue uniform turned grey: a set keyword hit a costume material.
- (c) The warm payoff shop went over-saturated.

Fixed in rickify v4 (tkrtgf, this commit):
- Every material on a CHR / SHC / FX / CAST collection object is protected.
- cobble / street / lane / pave / square now become the calm slab (rickenv.slab), tinted from the old colour.
- Tested in a cloud Blender scene: the ground became a slab, and a "police_post" coat was protected.

Lesson for every retrofit: protect characters by collection, not by name; never photo-texture a near ground; gate colourfulness per shot (<= 90).

Side effect: rvk4.blend's compositor File Output wrote D:\AI\MVP-render\rvk3\fgmask\fg_<frame>.png for the 9 frames. These are masks, so the content is likely unchanged, but the Reykjavik thread has been told.

## G28 (Dec 6 ~15:50Z) Antigravity T012 folded: character size on screen and talking-hand zones (MEASURED by Antigravity, one measurer)
Source: private copy handoff/claude-antigravity-bridge/outbox_copies/20261206-0435_T012_size-hand-zones_R1.md (PC commit 0d9d2f5, not yet on mvp-bridge main).

| measure | Rick (T012) | ours rvk4c (probe4_rvk4c.json, 21 shots) | gap |
|---|---|---|---|
| character height / frame H, median | 0.34 (30 shots, 18 videos) | 0.35 (per-shot median of the tallest character) | none |
| shots with the subject under 0.15 H | 7/30 = 23 % (wide establishing / scale beats, then a cut or zoom to 0.40-0.60) | 0/19 character shots (smallest median 0.23) | small: we never go tiny |
| shots at 0.40-0.60+ | about 40 % | 8/21 = 38 % | none |
| lowest talking hand | hip or higher, 40/40; down-at-side ends at the hip | lowest hand centre 0.39 of crown height (median over shots); the rig's hip row sits at about 0.37-0.38 | none: the hanging hand already ends at the hip |
| gesture lands on a meaning word | 15/15 (verb, noun or stress), INFERRED 90 % | not measured; rvk4 hand beats are placed from the narration beat table | unknown: add a word-gesture probe |

The earlier "hanging hand at about 0.33 of body height" (testchar.py placeholder, environment tests only) sits below Rick's hip. It is superseded by T012: hand at the hip, never on the thigh. The live rig (ARM3) is already at the hip.

Proposed (held for the owner, numbered PT1-PT3):
- PT1 Size band: the main character's median height is 0.33-0.56 of frame height. About 1 shot in 5 may be a tiny scale/establishing beat under 0.15 H, but only briefly, and the next shot or a zoom lands at 0.35 or more. A narration beat about a person is never held below 0.15.
- PT2 Hands: talking and idle hands stay at the hip or higher. A hand on the thigh, knee or foot fails (probe4 HAND_LOW gate).
- PT3 Gestures land on the meaning word (verb, noun or stressed word), within +-3 frames of the word start.
Tool change (no rule needed): probe4.py gains HAND_LOW (a hand below 0.36 of crown height while not walking or sitting).

## G29 (Dec 6 ~16:15Z) Rules 573-578 tested on the real rig (cloud Blender 4.2, lib src_v4, Rick cast choirman = oldrail)
Test: faces/face_rig_test.mp4 (before | after, 6 s), faces/talkfaces.jpg. Code: mvp-media tkrtgf gap-audit/kit (fd23d1c).
Faults the test found in the OLD rig (present in every build so far):
1. Talking swapped the whole face. talkA-D are old-style whole faces (big dot eyes, flat bar brows, no traced features), so every talk run changed the speaker's eyes and brows on every mouth key. Rick: eyes and brows stay still while the mouth talks (rule 575). rvk4 S07 fisherman lipsync used these cards.
2. A character with no talk drawings (teacher and most Rick-cast kinds; only choirman, organbuilder and a few others have talkA-D) fell back to its FIRST face on every mouth key, so lipsync flashed "angry_teeth".
3. With only 4 drawings the new talk plan repeated a level on half the frames (49 % change; Rick 62-81 %).
Fixes (kit, no new rule; they implement approved 573-575):
- talkfaces.py makes per-expression talk mouths E_t1..E_t5 from Rick's own traces (eyes, brows, hair, facial hair kept; mouth replaced by 5 opening sizes up to ~13 % of head width), every angle incl. 3/4 traces. 80 cards for 2 expressions in 15 s.
- lib_faces_patch.apply registers them; lipsync uses the held expression's own set (6 levels incl. rest), else the old cards; no talk cards at all -> keeps the held face and prints LIPSYNC_SKIP.
- talk_plan nudges repeats: 4 levels -> 70 % change, peaks every 3 f; 6 levels -> 77 %, every 4 f (Rick 62-81 %, 4 f).
- Blinks: irregular (2 in 6 s here), 2-3 f closed, none during talk; the smile swap at f80 went under a blink (574).
Builder steps: after cast.py, run `python3 talkfaces.py <kind> <expressions that talk>` for every speaking character; then `import lib_faces_patch as LF; LF.apply(L)` before the first char().

## G30 (Dec 6 ~16:50Z) Head motion: Rick vs ours (MEASURED, one tool; result: no rig change)
Method: scripts/headrel.py. Head box motion per frame minus the global image shift (phase correlation with the head blanked), on the face tracks (faces/data/*v2.json; ours re-tracked with facetrack2).
| | still share (relative motion < 1 % head width/f) | longest still run | median speed (head widths/f) |
|---|---|---|---|
| Rick, 81 tracks / 24 videos (p10 / p50 / p90) | .15 / .58 / .95 | 2 / 16 / 46 f | .001 / .009 / .026 |
| Reykjavik v4 + Stockholm sth8 (9 tracks) | .00 / .21 / .89 | 0 / 4 / 33 f | .002 / .022 / .036 |
| Amsterdam ams2v2 + London ldn30 (8 tracks) | .58 / 1.0 / 1.0 | 19 / 35 / 69 f | .001 / .002 / .007 |
Rig check (cloud Blender, the src_v4 alive layer, one talker and one listener, 10 s, no camera move): the head is still on 67-74 % of frames, longest still 39-59 f. That is already inside Rick's range.
Reading: the rendered gap is camera parallax, not the alive layer. When the camera moves, a head shifts against its background. sth8 and rvk4 move the camera on 46-62 % of frames, against Rick's 16-41 %. So the fix is the approved camera band (566, P6), not calmer heads. The older ams/ldn builds were frozen (no alive layer), and the alive layer fixed that. No new rule; an alive-layer "hold envelope" patch was tried and dropped because the rig did not need it.

## G31 (Dec 6 ~17:25Z) gapkit4: rickify v4 (RK_SLAB=1) on rvk4c.blend (PC 3070, 9 stills 720x1280), then v5 in the cloud
Medians, before -> after (results/gapkit4, sheet before_after_sheet.jpg):
| measure | before | after v4 | Rick band |
|---|---|---|---|
| luma | 0.36 | 0.52 | .51-.69 (newest five ~.53): now inside |
| p2 | .085 | .150 | — |
| colourfulness | 56 | 77 | 54-84; 3 warm shots overshoot (113, 104, 121) |
| texture | 8.1 | 7.9 | 3.6-5.7: still out |
| edges | .049 | .051 | — |
Seen by eye: the slab street works (1580 hexes -> calm slabs) and the costumes stayed intact (v4 protection holds). Still busy: (a) roadslush -> photo asphalt_02 raised a road shot to texture 12.0; (b) every wood surface -> photo brown_planks_05 (busy floor lines; the payoff shop's back panels went orange, colourfulness 121); (c) the blue facade's own fabric-like texture is untouched by the retrofit (needs a set-level fix in the next build).
v5 fix (tkrtgf, cloud-tested on a wood room + road, results/rickify5_calm_test.jpg): roads become one calm surface (rickenv.slab 4 m, faint seams), wood becomes smooth long planks with thin joints (rickify.planks), both tinted from the material's own colour at a capped saturation. Wood room texture 11.9 -> 5.35, road 18.0 -> 4.2, both inside Rick's band. RK_WOOD=0 restores v4.
Next PC check: gapkit5 = the same chain with v5 (queue only when the GPU is free).
- G31 follow-up (17:55Z): gapkit5 (rickify v5 on rvk4c, PC): texture median 8.1 -> 7.0 (road shot 12.0 -> 7.0, shop 5.5 -> 4.2), shop colourfulness 121 -> 95, luma 0.51. Still out: shots whose busy part is a painted facade card (1580 tex 11.3, 0064 8.1) or a dense wallpaper (0953 9.3, 1397 8.0, colourfulness 113). rickify v6 (tkrtgf 3dd295e) calms fac*/wp_* images (mix toward the image mean 0.65/0.45, wallpaper motifs 2x bigger); cloud test keeps luma, grain contrast down ~40 %. gapkit6 queued on the PC. Build-level lesson for any set: painted facade cards and wallpapers must be calm (big motifs, low contrast); Rick's walls read as flat paint or big clean siding.
- Rule 581 probe: kit/gestureword.py (tkrtgf 58c3373) lists each hand arrival and whether a meaning word starts within +-3 f.

## G32 (Dec 6 ~18:05Z) Open sky and deep views (MEASURED proxy, scripts/skyshare.py, 1 fps, 24 Rick videos vs our 6)
Proxy: a pixel counts as sky when it sits in the top 60 % of the frame, is smooth, and is blue, pale or warm-haze. A frame "shows sky" when sky covers 5 % of it or more.
| | frames showing sky (p10 / p50 / p90) | sky share of frame (median) |
|---|---|---|
| Rick | .51 / .76 / .87 | .13 (.05-.17) |
| ours | ams .54, ldn .65, lyn .41, rvk3v3 .53, sth8 .40, rvk4 .67 | .005-.092 |
Caveat: blue walls and pale ceilings can pass as sky, so our numbers are upper bounds; rvk4's blue facades inflate its .67.
Seen side by side (sheet rick vs rvk4, 6+6 frames): Rick's frames are mostly OUTDOOR deep views. They have a horizon, a road or a field running away, real 3D props (cars, trees, grass, rock), layered foreground, mid and background, and warm golden or sunset light. Ours are mostly flat walls (wallpaper, facade) filling the frame behind the character, plus box props.
PROPOSED PO1 (held for the owner): about 3 shots in 4 show open space with sky or a long view (sky >= 5 % of the frame, horizon or vanishing lines); interiors stay at about a quarter of shots and still show depth (a window or doorway to outside, or a room seen corner to corner). A flat wall filling the frame behind a character is avoided except for brief close-ups.

## G33 (Dec 6 ~18:15Z) Light warmth: highlights vs shadows (MEASURED proxy, scripts/warmth.py, 1 fps)
(R-B)/(R+B) of bright pixels (luma p80-97) and shadows (p5-25); split = hi - lo (positive = warm key light over cooler shadows).
Rick 24: hi .04 (-.06..19), lo .005 (-.25..35), split +.10 (-.19..35); newest five split median ~.00.
Ours: ams -.20, ldn +.16, lyn -.06, rvk3v3 -.14, sth8 -.05, rvk4 -.06. All inside Rick's band; our shadows run a little warmer than our highlights (orange ambient), while Rick's 24-video median keeps the key warmer. The newest-five target is ~0, so the difference is small. No rule. Guidance: on day exteriors, keep sky-fill shadows cool and the sun warm (the rickify HDRI sky already moves that way).

## G34 (Dec 6 ~18:30Z) Antigravity T011 folded: narration sync, camera vs cards, arm proportions (MEASURED by Antigravity, one measurer; mvp-bridge outbox 20261206-0945_T011_*_R1.md)
A. Narration to picture (8 videos, 167 scenes): picture matches the words 97.6 % (0 NO). Scene length min 0.4, p10 1.0, median 2.6, mean 2.9, p90 5.9, max 10 s; 1.08 scenes per sentence. Cuts: 45 % at a sentence boundary, 19 % at a clause, 36 % mid-clause straight onto the key noun/verb reveal. Scenes over 5.5 s (21) never hold still: continuous camera move + 2-4 word-timed action beats. Abstract lines (numbers, dates, "that night", "everyone") are 100 % made concrete: a sign/UI/counter, a sky or lighting swap, a literal crowd. Action beats land on their word (e.g. "flips" f1350, "crushed" f1515).
  vs ours: consistent with approved 564/565/P7 (joins 2.0-3.6/10 s = mean scene 2.8-5 s). New detail worth using: mid-clause cuts onto the reveal word; long scenes need 2-4 word-timed beats.
B. Camera vs 2D cards (10 moving-camera scenes): card angle to the lens median ~5 deg (0-10), max ~25; never edge-on. Cards billboard on BOTH yaw and pitch (heads stay round in 45-70 deg cranes/dives); turned looks come from redrawn 3/4/side/back drawings on a lens-facing card; moves past ~60 deg cut or dissolve to a dedicated sprite (top-down POV).
  vs ours: probe4 rvk4c max card angle <= 9 deg (yaw). Our billboard is LOCKED_TRACK lock Z (yaw only), so on steep cranes/dives our heads foreshorten (squash); Rick's stay round. Kit item: pitch-follow on high/low camera shots.
C. Arm proportions (12 standing characters, 10 videos; feet 0, head top 1): neck base .69 (.68-.72), arm root .64 (.63-.68, always below the neck, 0/12 on the head), relaxed hand .39 (.35-.41), hand on hip .45, belly .48, pointing .62, wave .77, relaxed arm length .28 H, longest reach 1.09x relaxed.
  vs ours (probe4_rvk4c, 21 shots): root .62, lowest hand .39 = match. But our hands never reach far: the longest root-to-hand distance in any shot is 0.78 of the rest length, while Rick points and waves at 0.85-1.09x (nearly straight arms). Our gestures stay bent and close to the body.
PROPOSED (held for the owner):
- PA1 Reach: pointing, waving, presenting and reaching arms extend to 0.90-1.05x of the relaxed arm length (nearly straight, the soft C curve stays); never past 1.10x. Probe: probe4 worst_len per shot >= 0.9 when the beat has a point/wave/reach, and <= 1.10 always.
- PC1 Pitch billboard: when the camera looks down or up more than ~20 deg at a character, the card also tilts toward the lens (full-axis), so heads stay round (Rick H/W .88-.95 in 45-70 deg cranes).
- PN1 Long scenes: a scene over 5.5 s carries a continuous camera move and 2-4 action beats on its key words; cuts may land mid-clause on the reveal word.
- G31 final (18:10Z): gapkit7 (rickify v7, edge-preserving facade blur): lit windows crisp and warm again (results/gapkit7/facades_v7.jpg); texture median 6.63, luma .51, colourfulness 76. Series on rvk4c: 8.1 (as built) -> 7.9 (v4) -> 7.0 (v5) -> 6.65 (v6) -> 6.63 (v7). Rick 3.6-5.7 (newest five ~5.4). The rest sits in set design: dense wallpaper (0953, 8.05), siding plus speckled painted windows (1580, 7.4). Retrofit stops here, since returns are small. The fix belongs at build time: calm wallpapers with big motifs, flat-painted facades with clean windows, and calm planks and roads (rickify v7 functions planks()/calm_image() can be called by set builders directly).

## G35 (Dec 6 ~18:50Z) Antigravity T013 folded: surfaces, graphics, sound layering (MEASURED by Antigravity, one measurer; bridge outbox 20261206-1145_T013_textures-graphics-sound_R1.md)
Rick (12 videos x 3 frames for surfaces; 33 videos for graphics; 8 x 15 s middle windows for sound):
- Ground: tiled 42 %, painted 42 %, flat 17 %, photo PBR 0 %. Walls: painted 53 %, tiled 28 %, flat 17 %; 81 % carry dark-shade or black detail lines (planks, bricks, frames). Sky: gradient 10/10, painted clouds 8/10, photo sky 0/10. Whole-frame grain 0/36. Soft gradient shading 35/36, selective speculars on glass/metal/liquid 28/36. Prop/set outlines 1-3 px at 1080 W (3-5 px in close-ups); broad walls/terrain often unlined.
- Captions 33/33 (1-2 words, 72-78 % from the top: agrees with our .703 centre). Non-caption graphics median 4 per video (0-8), triggered by numbers, dates, place pairs or mechanisms (INFERRED 90 %); cut/pop in 0.1-0.2 s, hold 1.5-7.5 s; 12/33 use true 2D HUD/split-screen overlays.
- SFX: median 5.0 discrete events per 10 s (4.0-5.3), 59/59 on a picture event, 50/59 also on a key word (verb/noun); only 9/59 on bare cuts. Ambience bed under the music 8/8, switching cleanly at location/time cuts. Music: instant track swaps at tone/time cuts (5/8 windows); full silence only on physical shock beats (2 cases).
Ours vs Rick:
- Sound is the biggest new gap. rvk3/rvk4 event list (music_patch3.py): 97 events incl. 15 join whooshes = 13.5 events per 10 s (77 groups at 6 f) vs Rick 5.0; every join gets a whoosh (Rick ~15 % of events on cuts). This matches G23/G25: strong onsets 9.2/10 s (Rick 6.5-8) yet AudioSet foley 2.4/10 s (Rick 3.3) = many small, unrecognisable sounds; Rick has fewer, clearer, nameable ones. No continuous ambience bed (wind gusts are events only). One music track for the whole video with 396a dips, no track swaps.
- Surfaces agree with the calm painted direction of rickify v5-v7 (photo PBR 0 % in Rick); the remaining PBR mappings in rickify MAP (plaster, roof tiles) go against it. rickify v4-v7 also let the camera see a PHOTO HDRI sky wherever a set has no sky card (Rick 0/10 photo skies).
- No whole-frame grain in our grade (checked lib/scene_rvk4/gradetest): matches Rick. Graphics: rvk4 has ~4 diegetic devices (1943 board, X stamps, OK stamp, Journal) = Rick's median, but no 2D overlay/HUD/split-screen (Rick 12/33).
Proposed (held for the owner): PS1 SFX density, PS2 ambience bed, PS3 music swaps, PM1 painted sky / no photo surfaces near the lens. Next: rickify v8 painted camera sky; a sound pass on rvk4 (cut events to ~5/10 s, nameable foley, ambience bed).

## G36 (Dec 6 ~18:55Z) Rule 583 reach built and tested (cloud Blender 4.2, lib src_v4, choirman)
kit/reach583.py apply(L) (tkrtgf 7158e76): extended keys (hand outward of the shoulder edge, above the waist) pushed along root->hand to 0.97 L0 from the root the key slides to; anything past 1.10 pulled in. Test (point_out, reach, wave_a, throw): visible root->hand 0.72-0.78 -> 0.97-0.98 L0, soft C curve kept, armcheck 0 faults. Sheet results/reach583/before_after_sheet.jpg (top before, bottom after).
Probe lesson: probe4's worst_len measures the hand CARD object (_h3{sx}_hand), whose origin sits ~0.15 m back along the hand axis, so it under-reads a straight arm by ~0.3 L0 (and under-counts STRETCH). probe4_handlow now also prints reach / reach_over from the hand-rotation empty _hr3{sx} (the hose end = the visible hand). Gate for 583: reach >= 0.90 on point/wave/reach shots, reach_over = 0.
- G35 follow-up (19:05Z): rickify v8 (tkrtgf 19afc6e) paints the camera sky (gradient + flat painted clouds, HDRI still lights); toy test results/painted_sky_test.jpg (before / v7 photo sky / v8). gapkit8 on rvk4c asked of the PC session.
- G36 follow-up (18:50Z, Reykjavik thread, probe4_handlow on rvk4c + rvk5q): visible reach (hr3) 0.92-1.10 per shot on 19/21 shots, so the T011 '0.78x max' came from the old hand-card measure; rvk4's extended arms already sit near rule 583's band. S24 (kid running, reach .76) and S26 (startle recoil) carry hand_low 2 each: walk/run and recoil poses, not talk/idle, so 580/583 are read by eye there. reach583 stays the default for new builds (POSE3 point_out/reach/throw/wave targets measured 0.72-0.78 from the slid root in the clean rig test).
- G35 gapkit8 (19:00Z, PC, rickify v8 on rvk4c, 9 stills): the sets carry their own sky cards in most shots, so the painted camera sky shows only above short cards (1122: blue top band over the purple dusk card; it should take the card's palette at dusk). Texture median 6.67 (v7 6.63). Two retrofit faults seen: the 0514 crate went grey stone-like (wood keyword miss: crate -> slab/plaster path) and the slab ground reads near-white under snow light (1726/0064, low contrast). Next: paint_sky reads the set's sky-card colours when present; crate/box names into the wood list; slab ground value capped at ~0.75.

## G37 (Dec 6 ~19:30Z) Antigravity T014 folded: second blind measurer on face dynamics (24 clips, 1,562 frames, MEASURED)
Agreement with my G24 read (rules 573-578):
- Blink closed frames: 2 f 72 %, 1 f 25 %, longer 3 % (mine 1-3 f, 2 most common): AGREE. Half-lid in-betweens on 56 % of blinks (mine: present, not counted): AGREE.
- Talk: 6/6 clips tweened on ones, opening 1-7 f (median 2.5 f), peak-to-peak 2-17 f (typical 4-9, median 6.5) (mine: opens 1-2 f, peaks every 4-6 f, 3-10): AGREE within a frame; rule 575 stands.
- Feature slide on small turns 8-10 f (mine 8-12): AGREE. Longest hold 2.37 s (mine 2.4 s): AGREE.
Differences:
- Blink rate 0.76/s of open-eye face time (mine 0.51/s). T014's clips were chosen for activity (talk, shock, laugh), mine ran over all face frames, so the band is 0.5-0.8/s; busier beats sit at the top.
- Swap styles: under a blink/eye-close 48 %, hard pop 35 %, visible in-between 17 % (mine about a third each). Rule 574 currently says "about a third each"; a two-measurer mean is ~45 / 33 / 22. Proposed PF2a (held for the owner): 574 weights become about half under a blink, a third hard pop, a sixth to a fifth one in-between; shock/reaction swaps pop.
Grade: 573, 575, 576, 577 now have two independent measurers in agreement (guidance -> rule grade by the >= 2-measurer test where the numbers overlap).

## G38 (Dec 6 ~19:45Z) Sound prototype for PS1/PS2 (kit, tkrtgf d136877)
- kit/sfxthin.py on the rvk3/4 event list + VO words: 72 sound groups (12.6 per 10 s) -> 31 kept (5.43 per 10 s, Rick 4.0-5.3), 94 % on a key word (Rick 85 %), 0 bare join whooshes, longest silence between SFX 3.3 s. Keep list results/sound_proto/rvk_sfx_keep.json.
- kit/ambience.py: procedural beds (wind, harbour, room, street, night), instant 20 ms switches at location/time cuts; rvk plan 19 segments from the 23 scenes. Preview (raised +18 dB to hear) results/sound_proto/rvk_ambience_bed_preview.mp3. Mixing it needs the rvk4 stems (on the PC): sfx.wav rebuilt from the keep list, bed + ambience 8-12 dB under the music, then the gap-thread demucs measure (rule 571) and the AudioSet foley count.
- Not yet done: louder, nameable foley for the kept events (G25: Rick's foley count 3.3/10 s vs ours 2.4), music cue swaps (PS3).
- G35 rickify v9 (991aec7): seating/bench props excluded from the street->slab keyword (the gapkit8 'grey crate' was Poly Haven modular_street_seating timber); slab base value capped at 0.42 linear. Dusk sky palette still open (paint_sky uses day colours; dusk/night sets should keep their own sky cards or pass colours).
- G38 follow-up (19:35Z, PC mix by the Reykjavik thread, tegld4 98ea666f, copied to results/sound_proto/pc): thinned SFX (31 groups) + ambience bed 10 dB under the bed, mix 19/0. vs v4b: VO over bed 20.3 vs 19.7 dB (Rick 17.4-21.4), strong onsets 8.4 vs 9.24 per 10 s (Rick 6.5-8, nearly in), hi4k .030 vs .019 (Rick ~.02: ambience adds air; trim wind/air 2-3 dB), low250 .70, AudioSet foley 1.3 vs 1.0 per 10 s (Rick 3.3; new tags come only from the ambience). Lesson: thinning fixes density, but Rick's foley is louder and nameable (door, clink, slam, crunch); our synthetic hits are not recognised as foley. Next: CC0 foley recordings for the kept events (rule 480), each ~+10 dB over the bed for 100-300 ms, then re-measure.
- G38 (19:55Z): our rvk SFX are real Mixkit recordings, but mk() lowpasses every one at 4-9 kHz and gains sit at 0.3-0.45, so they lose the transient and air that make a sound nameable (tagger foley 1.3 vs Rick 3.3). proto v2 asked of the PC: kept events lowpass 12 kHz, +5 dB, ambience -2 dB. CC0 foley bank (OpenGameArt: Kenney RPG, rubberduck wood/metal, book flips, paper, applause, crowd; licences logged) at sound_bank_cc0/ for picks Mixkit lacks. Rules 586-589 approved 19:46Z.
- G38 closed (19:55Z): proto v2 (12 kHz, +5 dB) and v3 (CC0 picks) both measured worse or equal to v1 (foley 0.3 / 0.8 vs 1.3; onsets 9.9 / 9.2 vs 8.4; hi4k .042 / .038 vs .030). The AudioSet foley count moves without pattern at 0.3-1.3 per 10 s under a constant bed: treat it as noise, not a gate. Ducking the bed under hits was not tested (owner's standing no-pumping/ducking rule). v1 = reference recipe for rules 586/587: sfxthin keep list + ambience 10 dB under the bed. Gates: strong onsets 6.5-8, hi4k ~.02-.03, VO over bed 17.4-21.4.

## G39 (Dec 6 ~20:05Z) Music harmony and tempo: ours are 3-5 chord loops, Rick's beds move (MEASURED, one tool; scripts/harm.py, keyseg.py, cues.py on demucs no_vocals stems; 10 Rick, 6 ours)
- Distinct chords per video (triad templates on half-second harmonic chroma, 1.5 s median filter): Rick 8-15 (median 11). Ours rvk3v3 3, rvk4 5, ams2v2 8, ldn30 8, lyn3 9, sth8 12. Ground truth check: music_rvk3.py's PROG is G-G-D-G-C-G-D-G (3 chords) and the tool reads 3 on rvk3v3, so the tool counts real chords; rvk4's 5 includes SFX leakage.
- Chord changes per 10 s: Rick 4.8-8.9 (median 8.0); ours 4.4-7.7 (rvk4 5.5, ldn30 4.5, lyn3 4.4). Rick's harmony moves about every 1.2 s.
- Tempo steadiness (share of 5 s windows within 4 % of the median beat): Rick 0.05-0.65 (median 0.26); ours 0.56-0.98. Our beds are one metronomic loop; Rick's tempo reading wanders (cue swaps, tempo/feel changes, syncopation). Tempo: Rick 103-136 (median 108), ours 92-99 (already in P10/rule 570 band).
- Cue swaps: chroma+MFCC novelty peaks find T013's swaps in 01 (29.1 s, top peak) and 22 (29.7 s, 2nd), not in 07: guidance only. SFX in the stem limit any absolute count.
Caveat: SFX sit in the same stem; Rick has fewer SFX than us, so leakage would raise OUR counts, which makes the gap a lower bound.
Proposed (held for the owner): PMu1 harmony: a bed uses 8-15 distinct chords per video (harm.py), changing about every 1-2 s, not one 3-chord loop; PMu2: at least one music cue swap (new key, tempo or instrument set) per video on a tone/time cut (makes rule 588 measurable: keyseg.py tempo-steady share <= 0.65).
- Staging probe (20:15Z, scripts/staging.py heads per frame at 2 fps, 24 Rick + 6 ours): the head finder misses most Rick heads (0 heads on 55-99 % of frames, 18/19 ~0 %), so cast-count-per-frame is NOT measurable with it; no finding. Needs a learned detector or Antigravity (T016 covers characters per shot).
- G39 follow-up (20:20Z): kit/harmony.py plans beds for rules 590-591 (phrases with secondary dominants and a borrowed iv, cue swaps on given cut times: B = relative minor +12 % tempo, C = key a step up -12 %). Synth test (plucked arpeggio + bass): 12 distinct chords, 7.4 changes/10 s; the old G-C-D loop on the same synth reads 3 chords and tempo-steady 1.00. With two swaps (19 s, 41.4 s) keyseg reads 0.68: the beat tracker is noisy on synthetic beds, so 591's 0.65 line is a soft check; the build's own cue list proves the swap.

## G40 (Dec 6 ~20:30Z) Props and set dressing census, round 1 (INFERRED, one reader, 48 frames; props/PROPS_CENSUS_R1.md)
- Rick has two prop/set families: INKED sets and props (25/38 frames in videos 01-19) and SEMI-REAL 3D with no ink on sets or props, characters still inked (9/10 frames in the newest five). Ours is a hybrid: Poly Haven semi-real props plus an ink hull on every mesh. Owner decision needed (aim newest five = no prop ink).
- Story props: big clean inserts (~1 frame in 6), readable designed text on props/signs in ~half the frames, vehicles as recurring heroes with saturated paint and chrome, dense back-wall dressing indoors, practical lights in ~1/3 of frames, crowds as repeated cards.
- T018 (Antigravity) asked for a measured second pass.
- G40/G31 gapkit9 (20:25Z, rickify v9 + RK_NOPROPINK on rvk4c): texture median 6.26 (v7 6.63, Rick 3.6-5.7), edges .046. Faults: the bench still went grey (v9 sent its materials to the generic cobblestone PBR; v10 skips Poly Haven model materials entirely); the warm wood floor came out pale grey planks (image-textured wood had no flat colour, fell back to grey; v10 tints from the texture's mean colour, cloud check (150,90,45) sRGB -> linear .305/.102/.026); the prop-ink effect is not visible and the chain log shows no RK_ env, so the flag probably was not set (v10 prints RK_ENV + hidden-hull count). gapkit10 asked.

## G41 (Dec 6 ~20:35Z) Antigravity T015 folded: the FX layer (MEASURED, one measurer, 8 videos, 14,944 frames, 86 events; outbox 20261206-1335_T015_fx-layer_R1.md)
Rick: 1.72 FX per 10 s (0.67-3.20); newest five 0.96-3.20. Types: dust puff 16 %, sweat drop 14 %, cracks/lightning/aura 14 %, sparks 13 %, smoke 7 %, glow 6 %, explosion 5 %, tears 3.5 %, impact star 3.5 %; median hold 0.93 s. 3D volumetric/particle 55 % (all dust, smoke, sparks, explosions, cracks) animated on ONES; 2D flat 45 % = the emotion marks (sweat, tears, vein, zzz, shock/speed lines), dark-outlined, popping on in 1 frame and held on the temple (4-5 % of frame width). Triggers: impact 50 %, emotion 33 %, narration word 17 %. Emotion FX on ~19 % of featured faces. 1-frame smears: 2 events in 8 videos (extreme strikes only).
Ours (rvk3/4 rbr shots): every FX is a flat 2D inked card stepped on TWOS (rule 422, fxcard), including dust and smoke; ~12 FX calls in 57 s (several are prop sprites: sheets, books, wrapping); no sweat/tears/vein marks.
Proposed (held for the owner): PX1 impact FX (dust, smoke, sparks, explosions, cracks) are 3D volumetric or particle effects animated on ones; 2D flat FX only for emotion marks (sweat drop, tears, rage vein, zzz, shock/speed lines), popping on in 1 frame and held ~1 s on the temple; about 1-3 FX per 10 s, half on impacts; emotion marks on about 1 featured face in 5; 1-frame smears at most 1 per video on extreme strikes (amends 422's "everything flat on twos").
- G41 kit (20:45Z): kit/fx3d.py dust_puff / smoke / sparks: lumpy soft-shaded sphere clusters (out in ~6 f, linger, shrink away) and emissive streak sparks with gravity, keyed on ones, noink, no shadow. Cloud strip results/fx3d/fx3d_test_strip.jpg (frames 4/8/14/24/40). Waiting on the PX1 card.
- gapkit10 (20:50Z, rickify v10 + RK_NOPROPINK on rvk4c): RK_ENV confirmed, 657 prop/set ink hulls hidden, character ink kept. Bench is wood again, the wood floor stays warm, painted sky on. Texture median 6.26, edges .042 (Rick 3.6-5.7 / .047-.093). Sets now read like Rick's newest five (semi-real props, inked characters). Remaining texture excess sits in the fleur wallpaper and facade cards (set-level). Sheet results/gapkit10_sheet.jpg (top as built, bottom v10).

## G42 Props round 2 (Dec 6 ~20:50Z; props/PROPS_R2.md; one reader, guidance until T018)
Rick (98 frames, videos 02 12 23 25) vs ours rvk4c (24): prop inserts 17 % vs 0; hero prop visible ~40 % vs books 25 % never close; LIT practical light sources in frame ~57 % vs ~13 %; 2D decals on 3D surfaces ~21 % vs ~4 %; designed text ~45 % (story-driven) vs 46 %. Biggest gaps: practical lighting and hero-prop inserts. Proposals PP1-PP3 in PROPOSED_RULES.md.

## G43 (Dec 6 ~21:00Z) Narration flow: Rick's voice almost never stops (MEASURED, one tool; scripts/gaps.py on demucs vocals of FINAL mixes, 10 Rick vs 6 ours, two silence thresholds)
- Deep pauses >= 250 ms per video: Rick 0-1 (strict, 22 dB under p90) / 1-4 (loose, 16 dB); ours rvk4 25/29, rvk3v3 24/27, lyn3 19/22, sth8 12/23, ams2v2 7/13, ldn30 2/9. Silent share of speech span: Rick 1-5 %, ours 6-19 % (rvk 18-19 %).
- Pace from YouTube word timings (24 Rick videos, scripts/vostats.py): 3.4-4.15 w/s (median ~3.76); ours rvk 3.57. So Rick reads at a calm natural rate with almost no dead air; we sped the take 1.19x and kept every gap, giving fast articulation (~4.35 w/s while speaking) with stops.
- Rule 453's breath count (30-65 dips >= 150 ms, VO-band p75-10 dB detector) still holds: those are dips, not silences. The gap is the number of real silences of 250-560 ms.
- Kit votight.py: shortens each pause in the RAW take (end-of-sentence 0.22 s, others 0.15 s, 12 ms crossfades), then rubberband to the target length. rvk take B: 67.2 s raw -> 58.6 s tight -> tempo 1.055 (was 1.19) -> 56.5 s; pauses >= 250 ms 26 -> 1. Samples results/vo/rvk_vo_now_20s.mp3 vs rvk_vo_tight_20s.mp3.

## G44 (Dec 6 ~21:00Z) Narration pitch and level evenness (MEASURED, one tool; scripts/pitch.py: librosa pyin + RMS on demucs vocals of final mixes, first 60 s)
- Pitch: median F0 Rick 201-236 Hz, ours 188-241; p5-p95 span Rick 15.0-17.5 st, ours 12.9-17.5 (rvk 17.3-17.5). No pitch gap for rvk (ams/sth a bit flat).
- LEVEL EVENNESS (std of voiced-frame RMS dB): Rick 2.7-3.5 (one outlier 5.3); ours rvk4 6.0, rvk3v3 7.0, sth8 5.9, lyn3 5.2, ams/ldn 3.5. Our narration swings about twice as much in loudness.
- Fix tested: acompressor thr -28 dB ratio 6 attack 3 ms release 60 ms makeup 9 dB + limiter 0.9 on the tightened take: 6.96 -> 3.0 (Rick median ~3.2). kit/votight.py --comp. Proposed PV2.

## G45 (Dec 6 ~21:15Z) Character drawing at render: ink, outline weight, hair, faces (MEASURED, one tool; scripts/charmeas_side.py + hair.py on auto-found heads >= 45 px @540: Rick newest five 38 heads, older 19, ours gapkit renders 80 heads from rvk4c; sheet characters/heads_rick_vs_ours.jpg)
- OUTLINE WEIGHT (dark run at the head SIDES / head width): Rick newest 0.057, older 0.059; ours 0.098 (1.7x). Cause: the card's drawn outline (cast OUT=23 on a 1024 head) PLUS the scene compositor ring (scene_rvk4 ID-mask dilate + translate, ink (0.027,0.011,0.036) linear) stack into one thick line.
- INK COLOUR at render: Rick (36,25,30) near-neutral warm dark (sat ~0.3); ours (46,20,55) saturated violet. Card K=(50,28,42) and the comp ring colour both lean purple, and the grade pushes them further.
- HAIR: Rick hair median (51,38,41), p25-p75 (41,34,35)-(68,51,48): dark brown/black-brown, varied per character, with a soft highlight; ours (53,24,65) violet for EVERY character (traced hair pieces are filled with K, the ink colour; hue spread 0).
- FACES: dark share inside the face Rick 0.135 vs ours 0.085: Rick's eyes are mostly OPEN solid black dots/ovals; our stills show mostly half-lid/line eyes (expression choice; T016 measures frequency). Stroke width per head width is the same (0.052).
- HEAD FILL: Rick L 97 (slightly off-white, faint warm shading on newest five); ours L 100 clipped flat white.
- Next: real cloud rig test of the fix; Antigravity T019 (characters) is the second measurer.

## G46 (Dec 6 ~21:15Z) Colour placement, shadow tint and frame gradients (MEASURED, one tool; scripts/colstats.py, Lab at 270x480, 0.5 fps; Rick 01-19 558 frames, newest five 155; ours rvk4c, sth8, ldn30, lyn3, ams2v2 previews + gapkit10 after stills; data results/colstats_g46.json)
- CHROMA BY HEIGHT (median Lab chroma, top / middle / bottom third): Rick older 28 / 26 / 27, newest 18 / 14 / 17: colour is spread evenly, the ground is as colourful as the top. Ours gapkit10 33 / 28 / 11, rvk4c 26 / 19 / 14, ldn30 26 / 24 / 9: saturated walls and skies over GREY floors (the rickify slab cap made rvk floors grey; ams2v2 is the exception, 20 / 22 / 33).
- FRAME TOP FALLOFF (mean L of the top 3 % rows minus the rows at 27-30 %): Rick older -9, newest -14 (deeper sky at the zenith, ceilings and upper walls fall off); ours rvk4c +0.6, gapkit10 +4.4 (flat or brighter at the top); sth8 -11.5 and ldn30 -17 do have it. A soft multiplicative top falloff (22 % at the edge, gone by 32 % H) moves gapkit10 to -6.7.
- SHADOW TINT (mean Lab a/b of pixels L < 35): Rick older a 13 b -7 (cool magenta), newest a 5.5 b +1 (near neutral); highlights warm in both (b +8 to +10). Ours gapkit10 a 16 b +7 (ORANGE shadows: warm wood/brick in shade), rvk4c a 9 b 0.
- UPPER-FRAME CLUTTER (L std after removing row means in the top 30 %): Rick 11-12, ours 13-18 (rvk4c 15, gapkit10 14.7): busy wallpaper/facades up top.
- Hue families per frame (12 x 30 deg bins > 3 % of the frame): Rick 3-4, ours 2-4: no gap.

## G47 (Dec 6 ~21:12Z) Clothing finish on the torso (MEASURED small-n, scripts/torso.py: patch below each auto-found head, Rick newest 36 / older 19 / ours 77)
- Shading (low-frequency L std): Rick 6.8-7.3, ours 7.7: no gap.
- Clothing chroma: Rick newest 24.6, older 19.3; ours 31.4: our outfits are about 1.3-1.6x more saturated.
- Fine detail (Laplacian on a 64 px patch): Rick newest 29 (knit, stitching, printed patterns, plaid), older 8.8; ours 15: the newest five draw finer fabric detail than we do. Pattern amplitude (high-frequency L std) Rick newest 13.6 vs ours 10.9.
- Guidance only until T019/T020; candidate fix: outfit base colours x0.8 saturation and a fabric detail layer (stitch lines, knit/plaid micro-pattern) on Rick-outfit torsos.

## G48 Expression choice and cadence (T016 fold, Dec 6 21:30Z; Antigravity, 8 Rick videos 21-25/03/10/12, one measurer = guidance)
- Rick main character: 9.6 changes per 10 s of readable face (median video 10.9, range 5.7-14.1); 78 % inside a shot, 22 % on a cut (+-2 f); longest hold per video 1.6-4.7 s (median 2.65 s); 4-12 distinct faces per video on the main character (median 8.5), 12-16 across the cast.
- Inside-shot gaps (parsed from T016 logs, 89): p10 7, p25 9, p50 18, p75 33, p90 48 f; 22 % are 3-8 f flash reactions.
- Family share of readable main time: happy 39 %, neutral/deadpan 19 %, sad/worried 18 %, angry/annoyed 9 %, shock/scared 9 %, other 6 %.
- Side characters react mid-shot in 39 % of shots with a readable side face.
- OURS (rvk3/rvk4 shots3 faces() keys, same family map): gaps p10 10, p50 19, p90 40 (cadence matches); flashes <= 8 f under 10 % (Rick 22 %); family by keys happy 47 %, neutral 3 % (Rick 19), angry 2 % (Rick 9), other 27 % (Rick 6: we lean on determined/skeptical/squint/look_up); bookseller 13 distinct faces (Rick main median 8.5, max 12).
- GAP: too few neutral/deadpan rests and annoyed/angry beats, too many "thinking" faces; too few quick 3-8 f flash reactions. Cadence itself is fine. Rule 577's 2.5 s hold cap is a little tight (Rick holds up to 4.7 s once or twice a video).
- Kit: faces_rick.expr_plan(f0, f1, mood, seed, names) (Rick gap sampler + family weights) and mix_report(seq_by_char) prints our mix beside Rick's. Proposal PE1.

## G49 Surface finish: solid vs gradient vs textured (Dec 6 21:35Z; scripts/finish.py + headshade.py, one tool on Rick 01-19, 21-25 and ours, 540x960)
- Surface tiles (20 px, edge/outline tiles and caption band skipped): Rick flat 17-18 %, smooth gradient 73 %, textured 9-10 %; ours rvk4c 19/71/10, sth8 15/78/8 -> the MIX of solid vs gradient vs textured already matches. Rick is mostly smooth shaded gradients, not flat fills and not textured.
- Fine grain inside surfaces (hf50): Rick 0.18-0.20, ours 0.27-0.30 (about 1.5x); rickify gapkit10/12 after 0.20 = Rick (calm slabs/planks work).
- Gradient steepness (slope50, L per 100 px): Rick 11-12 (bottom third 10), ours 14-16 (bottom 14-21): our lighting falloffs are harsher; Rick's shading ramps are gentle and long.
- After rickify the bottom third is TOO flat: 46 % flat tiles (Rick 20-23 %): the calm slab removed the light falloff with it. Ground needs a gentle light ramp (key pool, vignette of light), not one solid colour.
- HEADS (G49b, heads.py masks): Rick head fill L 96.5-97, never clipped (clip 0-1 %), soft ramp across the head (spread p95-p5 8.6-9.4 L, plane slope ~7 L per head width). Ours rvk4c L 100, 85 % clipped, spread 4.3, slope 2.7 (flat white); sth8 (AgX) L 93 spread 7.2 slope 4.0; gapkit10/12 L 100 clipped 90 %. So Rick's faces are shaded cream, ours are flat paper white under the Standard grade. Light areas in general: Rick 25 % flat / 55 % gradient, ours 45-61 % flat.
- Kit: rickify v15 RK_HEADRAMP=1 (head cards x 0.92 fill, -20 % ramp from the lit upper corner; RK_HEADFILL, RK_HEADK); test = gapkit14/15. Feeds PC2(d) and a new PC2(e) face shading ramp.

## G50 Sky palettes (Dec 6 21:40Z; smooth sky tops in Rick 01-25 at 0.5 fps, median sRGB, one measurer)
- Day (n 186): zenith (42,70,162) deep saturated blue, band at 25-31 % H (86,104,159). Dusk (n 38, videos 02-19): (193,145,114) over (202,162,122), peach-orange, low contrast. Night (n 32): plum-black (32,23,31) over (74,61,63) (fits 397e chromatic black). 63 frames greyish/overcast (110,128,117).
- Ours: rickify paint_sky default zenith lin (0.13,0.36,0.85) = sRGB ~(100,160,238): lighter and more cyan than Rick's deep zenith; horizon (206,231,250) pale. Not changed by default until a render test; rickify v17 RK_SKYPAL=day|dusk|night gives the Rick presets (test with the next gapkit).

## G46 follow-up: gapkit14 (rickify v14 RK_COLOUR, Dec 6 21:47Z, colstats.py)
Bottom chroma 9.2 (before) -> 15.8 (v12) -> 17.0 (v14; Rick 17-27, PASS low edge). Top falloff -16.4 before / +4.4 v10 / -5.9 v12 / -12.7 v14 (Rick -9/-14, PASS). Shadow a/b 12.4/+0.2 (Rick 3-14 / -7..+2, PASS). Still off: top-third chroma 32 (Rick older 28, newest 18), so 599's "bottom within 6 of top" fails by ~9 -> gapkit17 tests grade sat 0.98 (RK_SAT, v18), ground sat 0.55 and the Rick day sky palette (RK_SKYPAL=day).

## G45/G49 follow-up: gapkit18 (rickify v18.1 full: CHARINK+COLOUR+HEADRAMP, SKYPAL day, sat 0.98; Dec 6 22:20Z)
- Characters (charmeas_side/hair/headshade): ink (39,29,34) vs Rick (36,25,30) PASS (before (46,22,55)); head fill L 96.9 clip 1 % slope 7.4 PASS (Rick 96.5-97, 7); spread 12.2 (Rick 9; HEADK 0.20 -> 0.15); hair (58,46,47) brown/neutral vs Rick (51,38,41) PASS (before (52,19,65) violet); outline 0.0855 HW vs Rick 0.057 (before 0.119) still thick -> gapkit19 RK_RING=0.
- Side effect: card dark desaturation (luminance 0.06-0.16) greyed navy clothes (police uniform) -> v19 RK_DESAT_LO/HI, gapkit19 0.0/0.02.
- Colour: Cbot 17.0, Ctop 28.6 (gap 11.6, rule 599 wants <= 6), shadows a 9.1 b +1.6 PASS, topgrad -28.7 OVERSHOOT (Rick -9/-14): Rick day sky palette is already dark at the zenith, so topfall must drop to ~0.12 with RK_SKYPAL=day (gapkit19).
- Sheet characters/char_gk18_sheet.jpg. PC2 carded 22:20Z.

## G51 Broken face traces (owner 22:17Z: "3 eyes", Dec 6 22:35Z)
- Cause: rick_face_traces.json (Dec 5 auto/hand traces of Rick frames) - angry_squint's left eye was traced as a long slanted zig-zag chain (an edge/hat merged into the eye) that reads as 2 extra eyes; it is baked into every kind's *_h_angry_squint*.png (15 kinds, 8 angles). Drawing all 60 traces found 7 more: squint and side_eye left eye = blobs, stray marks/hat arcs on happy, open_smile, shock, wink_grin, whistle. Only one face card was visible in the blend (Reykjavik thread face243, tegld4 ab9f5c4c).
- Fix: kit/facefix.py (tkrtgf 8ec229e) drops the bad polygons and mirrors the clean eye; textures must be regenerated with cast.py. Sheets characters/face_traces_all60_before_g51.png, g51_faces_fixed.jpg.
- Lesson: every traced face is drawn on a contact sheet and eyeballed before textures are baked (auto-trace score 0.975 did not catch it).
## gapkit19 (v19 RING 0, DESAT 0/0.02, TOPAMT .12, HEADK .15)
- Police uniform blue again (characters/police_before_gk18_gk19.jpg); ink (40,29,34) PASS, head L 97.3 clip 8 % slope 6.1 PASS, hair (53,36,37) PASS; outline still 0.0855 -> it is lib.ink's hull on head discs, not the comp ring -> v20 RK_CHARHULL (gapkit20 at 0.65). Colour: Cbot 17, Ctop 30, topgrad -20 (still over -14; the Rick day palette alone darkens the top), shadows PASS.
- Visible in the crop: the police officer's arm is a thin stick across his body with the hand at shin height holding a box: a pose/arm-length fault (rules 583, owner Dec 6 arms) for T021 / the rig.

## G52 Outfits traced from angled frames (owner 22:35Z Dec 6; first pass, my eye on the 19 source frames, guidance)
- Sheet characters/outfit_sources_19.jpg (each rick_outfits.json 'src' frame). Bodies clearly turned 3/4 or side in the source: office, oldrail, railman, glassesguy, bandana (action, half cut), suitguy, blondbun; headband unclear. Front or near-front: police, boater, tophat, bunmum, brownbob, cateye, greyglasses, blackglasses, pigtails, lavkid, capboy.
- Why it looks off: cast.py draws the traced u,v details straight onto our FRONT torso card (centre line, lapels, tie, open-coat edge stay where the turned body had them), and our 3/4 card (turn_top) then cylinder-warps that already-turned drawing a second time.
- Fix plan: (1) Antigravity T022 measures Rick's angle grammar (views, centre-line u per view, near/far panel widths, what vanishes, turn timing) and finds a FRONT, 3/4 and side frame for each of the 19 characters. (2) Re-trace the 7-8 angled outfits from front frames for the front card; trace the 3/4 card from Rick's own 3/4 frame (mirrored for the other side) instead of the warp where he has one. (3) Gate: a cast sheet of front + 3/4 cards beside the Rick frames of the same view.

## G53 Rick's body angles (Antigravity T022 Part A, MEASURED: 12 videos incl. newest five, 329 observations, 55+ characters; file characters/20261206-1655_T022_angles-outfits_R1.md)
- Body views: 3/4 52 %, front 41 %, slight 5 %, back 1.5 %, side/3/4-back <1 %. On 88 % of angled bodies the HEAD stays front (0-15 deg) while the torso turns 30-65 deg.
- No cylinder warp: patterns, stripes, belts, armour bands stay flat and straight; the torso does NOT narrow on 3/4 (same-character 3/4 width 1.05x front).
- Centre line u (placket/tie/buttons): front 0.50; slight 0.33-0.44 / 0.55-0.63; 3/4 median 0.28 / 0.72 (0.10-0.34 / 0.63-0.84); side <= 0.08 / >= 0.92; back seam 0.49. Near:far panel 2:1 to 8:1 on 3/4. Far pockets vanish, near pockets stay full size; both lapels until ~60 deg; buckles slide to u; belts straight (0-5 % sag).
- Shading: 3/4/side dark band 20-35 % of torso width on the BACK (away) side; front/back symmetric soft edges 10-15 %. 3/4 silhouette: convex belly/chest on the facing side, flatter back.
- Feet: 3/4/side both feet point the facing way (8/9); front plain ends or symmetric splay.
- Turns: 1-2 f hard swap or 3-4 f rotation, driven by action, not camera.
- OURS: turn_top cylinder-warps the front card (narrows, bends belts, squashes patterns) and 7 outfits were traced from angled frames onto the front card (G52); our bodies are mostly front.
## G54 Rick's character drawing (Antigravity T019 Part A, MEASURED, 66 characters, 10 videos; characters/20261206-1805_T019_characters-exact_R1.md)
- Line: constant width, no taper; colour ~(38,22,30) (10-43, 8-27, 20-35). Weights (head widths): head 0.031, torso 0.023, arms 0.034, legs 0.040, hand dot 0.088, clothing details 0.009.
- Head W:H 1.04; lit centre (251-253, 243-247, 239-244), soft directional shading, bounce-tinted. No nose (0/66). Blush only ~2 % of shots. Eyes: 65 % half-lid + hanging filled pupil, no white; 18 % wide white eyes with ring; 17 % dots/arcs. Eye line 0.43 HH from the head top.
- Proportions standing: head:torso:legs newest five 1 : 1.14 : 1.21 (total 3.42 HH); older 1 : 1.22 : 1.31 (3.63 HH). The old "2.9-3.35" figure was total height, not legs.
- To compare on ours (T019 Part B pending): blush on our police and others in most shots (Rick ~2 %), clothing detail lines (ours heavier?), torso vs head line weights, leg length.

## G55 gapkit21 outline check (Dec 7 01:30Z)
- charmeas_side median 0.118 HW for gapkit21 was a MEASURER artifact: of 6 detected "heads", one is the back of a head (hair edge read as outline, 0.17), one a defocused close-up (bowtie man S05, 0.14), one the hat lady (0.17). Sheet characters/heads_gk19_vs_gk21.jpg.
- Clean front heads measured at Rick's 540x960 scale: gapkit19 (EGG_IN shrink 28, RK_RING=0) 0.059 / 0.058 / 0.050; gapkit21 (shrink 18) 0.048 / 0.040. Rick 0.057 (newest), rule 603 band 0.05-0.065.
- So gapkit19 already sat in Rick's band once the comp ring was off; shrink 18 overshoots thin. Next build: EGG_IN shrink ~26 (linear interp to 0.057), keep OUT 15 / BOUT 11 pending body check.
- Always measure our outline at 540x960 and on front, in-focus heads only (median of mixed heads is unreliable).
- Confirmed visually in the same sheet: bowtie man angry_squint now one clean eye pair (G51 fix), police blush gone, faces unclipped.

## G56 faceless heads (owner Dec 7 01:45Z: "a couple of characters had heads with no faces")
- Probe kit/backhead.py on rvk4c (v4c animatic): the back-of-head card (*_d_back) shows while the FRONT torso card is visible: S02_girl 80 f, S02_kid 86 f (opening shot, ~1.0-1.75 s + 0-2 s; arms, shirt front and legs all face us, so the hairline-only back card reads as a blank face). Legit uses: S02_girl/S03_shopkeeper/S17_fisherman on the 3/4-back torso (4-10 f).
- Our back card = the front hair cap with the face removed; no back torso card exists (only btop, btopqL, btopqbL).
- Rick (#04 f349-351, f394; #03 f1422): a blank back of head appears ONLY on a back-drawn body (coat seam, no front buttons, arms behind), hat/hair drawn from behind; when the body faces us the face is drawn (front or 3/4). Sheet characters/backhead_ours_vs_rick.jpg.
- Proposal PB1 (card): back-of-head only with a back or 3/4-back torso; a front-facing body always shows a face (look-away = 3/4 or profile face, eyes toward the target); back card hair drawn from behind (hair mass lower, bun centred); gate backhead.py = 0 frames, plus scan for featureless heads in the preview.

## G57 T023 fold (Antigravity owner-eye critique + T022 Part B + T019 Part B), Dec 7 02:10Z
- Bridge outbox 20261206-1935_T023_unblock_R1.md (41 KB) + T020 R1 (colour, by eye). Top owner-eye faults in gapkit21: (1) faces: S02 blank faces (= G56), bowtie angry_squint still mixes a dot eye with a half-lid eye, postman/oldrail only ONE brow (regression of owner rule "both brows"), giant solid-black oval mouths (Rick: 0.024 HW stroke or teeth grid); (2) heads/torsos read flat (by eye; our headshade says L 97.3 with 13 % clip, so partly measurer disagreement); (3) angled outfits on front bodies; (4) S? f1122 stippled alpha-noise on all characters (render/motion-blur fault); (5) hands hollow C-hooks / 4-claw fingers vs Rick 92 % solid dot mittens 0.088 HW; arms/legs ~25-35 % thinner than T019 (arm .034, leg .040 HW); (6) ink neutral black vs warm (38,22,30); (7) cheap primitive props (cone tree, slab cabinets); (8) flat floors vs noisy walls; (9) contact/cool shadows; (10) clouds, clipped whites.
- T022 Part B: 8 outfits traced from angled bodies: office, oldrail, railman (3/4-R), glassesguy, bandana, blondbun, capboy (3/4-L), boater (slight-L u .435). Antigravity's suggested front frames were right for railman/boater only (others empty or wrong character), so front frames picked by hand.
- RE-TRACED (kit/outfits_g57.json + merge_outfits_g57.py): railman from #03 t55.5 front; boater bowtie re-centred (#05 t24.5); office from #12 t5.0-5.5 front (tie + lanyard + landscape badge centred); oldrail front built centred from #03 t16.6 plus a per-view 3/4-L trace (Rick draws him 3/4-L with head front; closure u ~0.22). Sheet characters/g57_front_retraces.jpg. glassesguy/bandana/blondbun/capboy torsos are plain (angle error only in hair tops: glassesguy hair fragments, oldrail grey sideburn slab) -> next.
- Open from T023: one-brow faces, mixed-eye bowtie face, black-oval mouth choice, hands (solid mittens), limb widths vs rule 331, f1122 stipple, props finish.

## G58 face/hair sheet audit (Dec 7 02:20Z, rvk4d_out15 textures, kinds choirman/gent/postman/teacher)
- 'proud' (worn at f0733 postman, f1726 fisherman) had ONE brow: the Dec 5 brow fix had copied polys instead of mirroring for faces off its list. Reykjavik thread mirrored proud + smug_grin (backup .bak_g57brows); wink_grin/sad_tilt/ouch need hand placement. kit/browfix2.py = guarded auto-mirror (only when the other side is empty), dry-run first.
- Every choirman face carried a grey hexagon slab: the oldrail outfit 'top' (hair patch Rick draws under the BOWLER, #03 t16.6) with no hat on our kind. Patch moved to the viewer-right temple and smoothed (tkrtgf 27a629c); needs hat3d bowler3d, else drop the patch.
- f1122 stipple = preview sampling (motion blur shutter 0.5 + HASHED alpha cards at 48 spp + denoise), not the cards; stills need MB off on cards.
- Several recipe faces have no brows (surprise, wink, worried, stunned, grin on some kinds); Rick also draws browless wide-eye faces, so left as is pending T019 brow-pairing data.

## G59 limb width and hands (Dec 7 04:45Z, one measurer, full-res run widths normalised to the head width from heads.py)
- Rick: #13 t6.0 glassesguy (HW 332 px) arm 17-20 px = 0.054-0.060, legs 18-19 px = 0.055-0.057; #05 t24.5 boater legs 0.058; #03 t16.6 oldrail at a 200 px head: legs ~13-15 px (0.065-0.075), arm ~13 px; hands solid dark balls 0.09-0.15 HW (T019 0.088).
- Ours gapkit21 f0953 (kid, girl) at a 200 px head: legs ~6 px (0.03), arms ~3-6 px (0.017-0.03), open hands = 0.075 dot + 4 spiky claw fingers. scripts/limbs.py median legs 0.037 (gk19/21) vs Rick 0.051 (noisy p25-p75 0.026-0.062 from floor texture; the clean-frame reads above are the evidence).
- So ours are about HALF Rick's. Rule 438a (legs 5.6-7 %) is not met by the rvk build; rule 551's arm stroke 3.7 % (Rick spot checks 3.4-3.9 %) disagrees with these reads (the earlier spot checks likely measured a core, not the whole dark stroke). T019's 0.034/0.040 is also low; T023 by eye said ours too thin. Sheet characters/limbs_rick_vs_ours.jpg.
- Proposal PL1 (card): arms and legs 0.055-0.065 HW whole stroke (amends 551's 3.7 %, enforces 438a); hands solid dark mittens 0.09-0.12 HW; open fingers only when the hand grips or presents a prop (no empty spiky claw); gate: limb sheet at a 200 px head beside Rick #13 t6.0.

## G61 character movement (Dec 7 05:45Z, owner's #1 target "ours look like slop")
Probe scripts/charmotion.py (tkrtgf 0fb4ccd): biggest head tracked at 15 fps, camera removed by phase correlation; speed in head widths/s.
| source | still <0.15 | slow 0.15-1 | active 1-4 | big >4 |
|---|---|---|---|---|
| Rick #21 / 22 / 23 / 24 / 25 / 12 / 03 / 13 | 43/28/21/15/20/22/21/28 % (med ~22) | 28-46 % (~40) | 19-40 % (~24) | 8-18 % (~13) |
| ours rvk4c | 11 % | 61 % | 25 % | 4 % |
Rick is bimodal: still holds (face changes only) and big whole-body moves. Ours is a constant slow drift. Cause: lib.alive (sine breath/sway on every channel every frame, idle kicks every 16-48 f, pendulum arms, fidgets every 30-70 f at p .65) and lean clamped to +-4 deg.
By eye, 2 fps timed sheets of #25, #21, #13 vs ours (v4c): Rick acts nearly every narrated physical verb literally, on the word (within ~0.5 s): #25 rolled = lunge, sneaks = crouch, dives = body in the air, creeps = tiptoe, picks it up = bend to the floor, shakes, whacks = sword up, takes a swing = full lunge, lifts a hammer over his head (16 of ~17 verbs). #13 push = crouched, measures = bent over, looks at the couch = body tilted 40-60 deg. #21: verbs of vehicles/props are acted by the vehicle/prop, of people by a pose (limping holding neck, points). Ours: upright, arms down, feet together for nearly every verb ("sat down" shows them standing in front of the sofa; "reads" shows the fisherman standing by the poster). Clearly acted: ~5 of ~17.
Prototype (/root/g61, research still): 5 new leg cards drawn like cast.run_legs (crouch, lunge, sneak, wide, squat) + the existing split rig's lean pivot at 25-75 deg + whole-body drop. Reads like Rick with no other new art. Sheet characters/g61_poses_rick_vs_ours.jpg. Fixes needed before use: kneel card, arms reaching to the floor on a bend, squat legs hidden by the torso.
actburst.py (global residual flow) is too noisy (parallax) and is not a gate.
G61 timing (10 fps strips around 12 verbs, #25 and #21, auto-caption word times): the action's key pose lands -0.2..+0.3 s from the verb word (picks: reach down at -0.1, lift at +0.3; swing: lunge at 0.0; dives: jump at +0.2-0.4; shakes 0..+0.3; whacks: sword up +0.2). A cut often lands 0.2-0.4 s BEFORE the verb (sneaks, whacks), so the new shot opens on the anticipation and the action hits on the word. Some shots open already in the pose and let a prop carry the verb (rolled: lunge held, then the bomb rolls in an insert).

## G62 T018 fold (Antigravity, props and set dressing, 12 videos, 270 shots; bridge outbox 20261206-2015_T018_props-2d-3d_R1.md), Dec 7 06:20Z
Confirms rules 592-596. Newest 5 (#21-25): props, sets and vehicles have 0 px ink (91.8 % SEMI-REAL shots, 8.2 % MIXED where only character-held 2D gear is inked 3.5 px at 1080). This is the "characters-only ink" of rule 592. The older inked cohort (#04/07/09/11/17, 2-4.5 px prop ink) is NOT our target (owner 13:35Z Dec 6: aim at the newest five).
Guidance numbers, newest 5:
- ~91 % of props are 3D meshes. 2D cards only for flat print (money, papers, posters, cards), worn gear and foliage/banners.
- Median 5 named props per shot. Prop width ~1.0 head width at the median, p90 ~3.8.
- Inserts 2.4 per video (rule 594 band 2-4 holds).
- Practical lights: median 2 per shot, mean 3.1 (rule 595 "~half of shots lit" is a floor; the newest five sit above it).
- Vehicles 3.6 per video.
- Readable designed text in 36 % of shots overall, genre-bound: modern/office/crime 48-100 %, historical/battle 3-8 %.
- Fonts by shot count: sans > slab serif > script/hand > western > pixel.
- Our rvk (1940s town, books) is a modern-civic genre, so expect text in roughly half the shots: signs, book covers, the Journal, the 1943/1944 boards. That needs a count on the next build.
No new rule proposed; the bands above go into the props checklist as guidance (two measurers would be needed for a rule).

## G63 places per video: Rick plays a story in a few sets and returns to one hub (Dec 7 06:35Z, by eye on 1-2 fps timed sheets + T018 shot logs)
| video | distinct places | hub set (share of runtime) | shots |
|---|---|---|---|
| #25 bomb | ~6 (field, camp, wall, tent, gate, parapet) | enemy camp ~45 % (s11-s18 + s19-s25, 8+ shots in a row) | 26 |
| #24 tree | ~5 (tree by the road, sheriff/town, garage, cruiser, night car) | the tree and road ~55-60 %, revisited 4 times | 28 |
| #22 rockets | ~5 (fort yard, workshop, field army, rocket rack, sky) | fort wall yard ~60 % | 30 |
| #13 couch | ~6 (house front, living room, kitchen, bedrooms, peephole) | living room ~50 % | ~25 |
| #21 dashcam | ~10 (car interior, highway, roadside, lawn, office, pool, driveway) | car + highway ~45 % | 21 |
| ours rvk4c | ~12 places / ~20 set dressings | largest (bookshop or print shop) ~15 % | 21 |
Rick shows the hub from many angles (wide, close, over the shoulder, top, insert) and cuts back to it. The same 3D set carries most of the story. Inside the hub, joins are cheap cuts between angles; that is why rickcheck's palette-jump "hard cut" count is low for Rick (0.5-2.6 per 10 s) while his shot count is 4-4.5 per 10 s. Ours jumps palette on nearly every join (4.2 per 10 s), because almost every shot is a new place. Proposed PL2.

## G64 Rick's action grammar (Dec 7 06:40Z; owner 06:00Z "develop an understanding of how Rick does his movements")
- #25 pick-up traced at 30 fps and rebuilt pose for pose. It took 8 rounds; r8 was sent to the owner as characters/g61_pickup_r8_vs_rick.mp4, with kit tkrtgf gap-audit/kit/pick25.
- 31 more verbs were traced at 10 fps around their caption word times, across 22 videos (motion/G64_action_traces.md).
- A grammar of four modes, timing, body recipes and camera coupling is in motion/G64_ACTION_GRAMMAR.md.
- Blind test on 5 untraced verbs (motion/G64_blind_test.md): 2 right, 1 mostly right, and 2 with the right shape but timing or camera misses (contact median +0.25 s; end pose on the end-state word; aftermath camera goes to the payoff).
- Our gap: v4c and rvk6 act about 6-17 of 22 verbs. They do it with generic upright poses and constant drift, with no wind-up/contact/overshoot phrasing, no snaps hidden in camera moves, and no knee-based lowering.
- Proposed PG1-PG4.

## G76a Caption timing and motion (Dec 7 ~10:35Z, /root/g61/cap/capt.py)
Rick #06, #11, #25 (10-25 s): caption word swaps land on the YouTube ASR word start, median 0 / 0 / -1 f (most within -3..+2 f). Fill width over the first 6 frames of a word is constant (no pop, scale-in, bounce or fade): a hard swap on the word. Our kit/captions_rick.py already swaps hard with no animation, so no gap; keep word times from the VO alignment, not shifted.
