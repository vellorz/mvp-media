# SHOT_AUDIT: v8 pilot against Rick, shot by shot (2026-12-15)

Input: `/tmp/v8_pilot.mp4` (23.87 s, 1440x2560, 30 fps, with audio). Reference: the 24 Rick mp4s in `research/rick-style-spec/videos/` plus Rick #34 and #35 (frames in `/tmp/brg/reference/rick-new/34`, `/35`).
Contact sheets: `audit_S01.jpg` to `audit_S09.jpg` in this folder. Top row is ours (4 frames). Bottom row is the closest Rick shots, labelled with video number and time.
Scratch data and scripts: `/tmp/swarm_audit/` (`ours_diff.npy`, `rd/*.npy` per-frame difference for all 24 Rick videos, `grade.py`, `aud.py`, `stats.py`, frame strips `fb_S*.png` and `rfb_*.png`).

Tags: **[M]** = MEASURED (number from a tool, or seen directly in the listed frames). **[I]** = INFERRED (judgement, or cause guessed from the source code).

## 0. Shot map (from the frame-difference curve and frame-by-frame strips) [M]

| shot | time s | content | join out |
|---|---|---|---|
| S01 | 0.00-4.10 | customs booth (TOLLUR), wide shot of the officer; snap push 2.67-2.97 | foreground wipe by a crate panel ("LEIKFÖNG"), 4.10-4.43 (10 f) |
| S02 | 4.43-6.10 | two clerks at the customs desk; crash zoom 5.23-5.63 into a close-up | hard cut 6.10 |
| S03 | 6.10-10.40 | bowler-hat man laughing on a ship deck | hard cut 10.40 |
| S04 | 10.40-11.95 | clerk on the quay, arms crossed | dissolve 11.90-12.00 (about 4 f) |
| S05 | 11.95-13.50 | newspaper/print office, wide, character pulls a lever | hard cut 13.50 |
| S06 | 13.50-15.45 | insert: the BÓKATÍÐINDI 1944 list | blurred pull-out with a 3D paper flip, 15.43-15.73 |
| S07 | 15.50-17.10 | clerk holds up the list | full-frame "lined paper" slide wipe, 17.10-17.30 (6 f) |
| S08 | 17.30-19.90 | postman walks down a street of postboxes | dissolve 19.85-20.00 (about 5 f) |
| S09 | 20.00-23.87 | family on a sofa reading the list (payoff) | end |

Rhythm [M]: 9 shots in 23.9 s = 22.6 shots/min; median shot 1.9 s (ours by the shot map). Rick's target is 13-23 per minute with a median of 1.9-3.4 s (guide l.1), so the count is fine. What is wrong is the **join grammar**: in 24 s we use 3 hard cuts, 2 short dissolves, 1 crash zoom, 1 blurred flip and **2 full-frame foreground or slide wipes**. Rick picks one grammar per video (mostly dissolves, or mostly cuts with 3-4 dissolves) and allows at most 2 foreground wipes per **60 s**, made by an object planted earlier. "Full-frame slide wipes" are on his never list (guide section b). Ours is a sampler of transitions, and that alone reads as "not Rick".

---

## 1. GLOBAL TOP 15, ranked by how much each one hurts "reads as Rick"

| # | fault | where | tag | Rick reference | fix |
|---|---|---|---|---|---|
| 1 | **No captions at all.** Rick has a 1-3 word white heavy-sans caption with a black stroke, centred, baseline at 71.7 % H, on 100 % of frames, about 2.8 swaps per second. It is the single most recognisable feature of the format. | whole video | [M] every sampled frame (48 at 2 fps) has no caption | every Rick frame on every sheet ("grabs", "making soup?", "Never", "nobody") | Burn in captions to the spec in guide section d and l.4: about 72 px cap height at 2560, white #FFF, 4-6 px black stroke (at 1080), shadow +3 px, 1 word in 75 % of cards, hard swap 0-1 f before the word, never fades through a join. |
| 2 | **The sets read as photoreal game assets, not Rick's toon-painted world.** The galleons have dark, realistic rigging, the ocean is realistic, and the quay is a PBR hex paver tiled at a giant scale with thick dark purple joints. Rick's ships, decks and quays are chunky, simple, saturated stylised props (orange planks, toy cannons, a turquoise sea). | S01-S04 (10.4 s, 44 % of the video) | [M] visual; saturation below | #04 6.0/9.5 s, #15 1.0/12.0 s (audit_S01, S03) | Replace the galleon and ocean with stylised low-poly ships (rounded hull, flat saturated paint, 2-3 colour toon bands, chunky rigging), a flat painted sea with toon wave bands, and planked or cobbled ground with painted variation instead of a uniform hex tile. Set lines 2-3 px in the surface's own dark colour, never near-black purple (guide m.1). |
| 3 | **The grade is muddy and dusky.** In the harbour shots median saturation is 0.24-0.30 against Rick 0.51-0.63 in his ship and harbour shots, and the blacks are crushed (p2 0.01-0.03 against Rick 0.04-0.14). Rick's day scenes are high-key with a turquoise sky, sunlit orange wood and lifted blacks. | S01-S04 | [M] `grade.py`: ours t=1.5/4.8/8/11 sat 0.26/0.24/0.30/0.26, p2 0.03/0.03/0.01/0.02; Rick #04 sat 0.58-0.63, #15 0.51-0.63, p2 0.04-0.14 | #04, #15 | Daylight key from the sun, saturated sky #2f7eb7-ish, lift blacks to p2 ≥ 0.05, push set saturation to 0.45-0.6, and no dusk tint unless the story calls for it. |
| 4 | **The walk.** The postman walks side-on in a wide "compass" stride: the legs splay about 50-60° at the hip, the body bobs, the arms pump, and the long ground plane makes the whole cycle the subject of the shot. Rick's walks are rare and mostly hidden. When shown, the character faces or angles toward the camera, the legs are straight sticks with a small swing (about 15-25°), the body glides with almost no bob, and the camera (a push or follow) does the work. Our step cadence (about 8 f per step) is fine; amplitude, view and staging are wrong. | S08 17.3-19.9 | [M] frame strip `fb_S8.png`; cadence [I] read from the strip | #07 2.0-3.0 s (cowboy walks toward the camera with a crash push to the holster), #02 18.0-19.0 s (kid steps out of the cell, small steps) | Stage walks toward or away from the camera at about 30° off-axis. Use a leg swing of ±10-12° with no knee bend, body bob ≤ 1 % H, arms hanging or holding the prop (no pumping), and slide the body. Hide the feet behind the foreground (postbox, snow drift, counter) or cut the walk to under 1 s and let a camera push carry it. |
| 5 | **The body never holds; everything tweens continuously.** The S03 laugh is a continuous pendulum lean with every frame different for 30 f. The S04 clerk drifts, and the S05 lever arm sweeps continuously. Rick holds a body pose for 10-45 f (body still 51-83 % of the time) and changes pose in 1-3 f, while only the face keeps changing. | S03, S04, S05, S08 | [M] strips `fb_S3`, `fb_S4`, `fb_S5` show 0 body holds ≥ 6 f in the sampled second; Rick strip `rfb_e` (#04 9.0 s) shows the body held 30/30 f while the face swaps | #04 9.0 s, #13 6.0 s | Animate the body pose-to-pose: hold 10-40 f, snap 1-3 f with at most one in-between, no anticipation or overshoot, and no idle sway. Keep face swaps going at about 2 per second during holds. A laugh is a held lean of 15-30° with face swaps and a 2-f shake, not a sine sway. |
| 6 | **Characters are too small in frame.** Our head widths, estimated from the frames, are S01 about 11 % W, S02 wide about 7 %, S05 about 6 %, S08 about 15 % and S09 about 10-13 %, so our median is about 13 % of W. Rick's median is 21.7 % W, medium shots are 28-36 % and close-ups are 45-57 %. In #34 and #35 the hero is often big in frame, close to the lens, with foreground occlusion. | S01, S02, S05, S09 | [M] estimated from the 360 px frames on the sheets | #34 and #35 strip, #13 6 s, #02 18 s | Default to a medium shot with the head at 25-35 % W, a close-up for punch lines, and wides only for 1-2 s establishing shots, each with a push. Hook (S01) must open on a character at 25 %+ W, not a 7-11 % figure beside a booth. |
| 7 | **Music: a synthesized "toy" bed in the wrong key, register and timbre.** The mix has less low end (<250 Hz 32 % against Rick 46-51 %) and more top (>4 kHz 9.4 % against 3.5-4.2 %). It is busier (2.3 strong onsets/s against 0.5-1.5) and flatter (LRA 1.1 LU against 1.6-2.4). The spectrogram shows sustained tonal lines (reed or pad) and bright bell or brush hits. The generator in `/tmp/src_merged/music_rvk3.py` is numpy Karplus-Strong and additive synthesis in **G major, 6/8 at 92**, with accordion-reed, celesta and sleigh bells. Rick's beds are minor key, 92-100 BPM, bass-weighted, produced-sounding loops that ride the story by 11-15 dB without ducking. | whole video | [M] `aud.py`, ebur128 numbers; [I] that v8 used `music_rvk3.py` (same project, unverified) | #04, #13, #03, #22 (first 24 s) | Stop synthesizing the bed in numpy. Use a produced library or royalty-free loop (or a properly rendered sample-based track) in a minor key at 92-100 BPM: plucked or pizzicato plus a soft bass pulse, more than half the energy under 250 Hz and under 4 % above 4 kHz. Use no bells or brushes on top. Mix it 14.5-17 dB under the VO on average with 3-5 swells of +3 to +11 dB on physical events, no ducking, and music from 0.07 s. |
| 8 | **Transition sampler** (see section 0): 2 full-frame wipes in 24 s, a crash zoom with heavy motion blur, a blurred 3D paper flip, and dissolves of only 4-5 f. | 4.10, 5.23, 15.43, 17.10, 11.9, 19.85 | [M] | guide sections b and l.7 | Use one grammar. For this story, use dissolves of 6-11 f (eased) with a bridge shape where possible, plus hard cuts only on comic snaps. Delete the lined-paper slide wipe (17.10). Keep at most one object foreground wipe per minute, and only with an object planted earlier. Crash zooms are 9-25 f with no zoom blur. |
| 9 | **Floating white spheres around the S04 clerk.** About 8-10 white balls drift around the character (snow or particles at the wrong scale, or a leftover emitter). | S04 10.4-11.95 | [M] `z_11.0.png`, strip `fb_S4` | none; Rick snow (#10 30-36 s) is fine, flat and screen-wide | Remove the emitter, or replace it with small flat snowflakes over the whole frame at 0.3-0.6 % W. |
| 10 | **Dither and alpha-hash artefacts.** In the crate wipe the officer's face and body turn into a noisy stipple (4.13-4.20), and the bowler hat has a noisy dithered halo (8.0 s). They look like a broken dissolve or alpha-hashed card transparency. | 4.13-4.20, 8.0 | [M] `z_4.17.png`, `z_8.0.png` | none | Render character cards with alpha-blend, not alpha-hashed or dithered transparency, or raise the sample count; never fade cards via dither. |
| 11 | **The hook is static and silent-looking.** For the first 2.67 s a tiny officer stands still beside a booth while the camera barely drifts. A white streak smear appears on the booth at 0.3 s, and a red X graphic pops at 2.0 s (overlays are a Rick never). Rick's first frame has a character in action, a caption, and music from 0.07 s. | S01 0-2.67 | [M] strip `fb_S1` (camera-only motion for 30 f); first audio above -20 dB at 0.15-0.2 s and the 0.3 s smear seen in `z_0.3.png` | #04 0-3 s, #07 0-3 s, #24 0-9.5 s | Open on a medium shot or close-up of the officer mid-gesture (stamping, blocking the crate) with a push already moving. Remove the red X overlay; show the "forbidden" idea with an in-world prop (a stamp slam or a barrier dropping). |
| 12 | **Off-model head and hidden body in S07.** The clerk's head is a squarish loaf with brown side flaps under a striped cap. In the 15.5 s pull-out the card is visible at an oblique angle, and the face shifts off the head, which shows the flat card. The list covers the whole torso, with no visible mittens gripping it on the left. | S07, 15.43-15.73 | [M] `w1` strip, `z_16.3.png` | #10 40.5 s (certificate held below the face, the face stays readable), #23 39 s | Keep the head round or bean-shaped with the cap on top. Keep the card camera-facing (billboard) during any camera move; never show it off-axis. Hold documents at chest height below the chin, with both dark mittens visible on the edges. |
| 13 | **Sofa staging: three characters stand on or behind the sofa with stick legs over the cushions.** Nobody sits, and contact is unclear (they read as floating or clipping). The grey-haired character has hair that reads as a grey helmet. | S09 | [M] frames 20.3/21.5/22.5; floating [I] | #13 6 s (character sits, legs bent over the seat front, cat beside), #13 39 s | Use real seated poses: torso on the seat, knees bent 90° over the edge, feet on the floor, contact shadow. Use reaction cascades staggered by 2-7 f. Make the payoff a push to the list or a burst of 2-3 short shots (guide l.2). |
| 14 | **Props and inserts are photo-flat and blown out.** The S06 list insert is a white sheet at luma p98 1.00 with sat 0.15, flat on a black desk; the S06→S07 move blows the paper to white. Rick's document inserts are warm, textured, period-lettered papers in a lit set (certificate, pardon scroll) with the narrator's word appearing on them. | S06 13.5-15.45 | [M] `grade.py` t=14.5: luma 0.60, sat 0.15, p98 1.00 | #10 39-40.5 s, #16 18 s, #16 36 s | Use a warm parchment texture, a hand-lettered serif title, ink-blot detail and a coloured, lit environment around it. Keep highlights ≤ 0.95, and have a line or name light up or get circled on the spoken word (guide l.8). |
| 15 | **Narration pace slightly slow and late.** The syllable-peak proxy gives 3.92 per second against Rick 3.96-4.50 (median about 4.4), and voice-band energy first passes -20 dB at about 0.15 s. Rick's voice starts at about 0.07 s and runs about 3.7 words per second. | whole video | [I] proxy measure `aud.py` / syllable peaks; not a transcript | #04, #13, #03, #22 | Speed the VO up 8-12 % (time-stretch or re-read), start the first word at 0.05 s, and keep no gap over 0.8 s. |

Also seen, lower priority:
- (16) The S05 print office is dim green wallpaper with a tiny character and a long lever sweep: low read and no hero. [M] Rick refs: #09 9 s, #22 30 s.
- (17) Blur: heavy zoom or motion blur on the S02 crash zoom and the S06→S07 move. Rick uses motion blur on 13 % of moving assets, but no zoom blur. [M]
- (18) A white jagged "paper-cut" band hangs from the sky behind the S08 street. It looks like a skybox seam rather than mountains. [I]

---

## 2. Per shot

### S01 0.00-4.10 customs booth, officer (hook): sheet `audit_S01.jpg`
Rick refs: #04 6.0 s and 9.5 s (ship deck, uniformed officer and chef, medium shot), #15 1.0 s (harbour with sailors), #07 9.0 s.
1. [M] No caption (global #1).
2. [M] Officer head about 11 % W at 0.3 s and about 17 % after the push. Rick's hook opens on a medium shot or close-up (#04 6 s head about 20-25 % W). Fix: start on a medium shot.
3. [M] 0.0-2.67 s: only the camera drifts; the officer's body and face are still for 30+ f (strip `fb_S1`). Rick: face changes every 0.3-2 s and the body is in action from frame 1. Fix: stamping or blocking action plus a face swap within 10 f.
4. [M] Photoreal galleon and hex pavers with thick purple joints; sat 0.26, p2 0.03 (global #2, #3).
5. [M] White smear streak on the booth at 0.3 s; the crate hangs from a crane hook mid-frame, reading as floating [I]; red X overlay pops at 2.0 s (overlay = Rick never).
6. [M] Snap push 2.67-2.97 (10 f) is Rick-like (crash push 9-25 f). Keep it, but land it on a stressed word.
7. [M] Out: 10-f crate-panel foreground wipe with a dithered face mid-wipe (4.13-4.20). Fix: replace it with a 6-8 f dissolve, and if the wipe is kept, use opaque card rendering.

### S02 4.43-6.10 two clerks, crash zoom to close-up: `audit_S02.jpg`
Rick refs: #02 18.0 s and 19.6 s (medium shot, then a close-up smug face with a stopwatch), #05 6.0 s (three characters, medium shot), #12 18 s.
1. [M] Wide part: heads about 7 % W and dim (sat 0.24). Rick's two-shots sit at 15-25 % W.
2. [M] Crash zoom 5.23-5.63 (12 f) with strong motion blur and a 2-frame blur smear; Rick's pushes are clean (no zoom blur).
3. [M] Close-up face at about 40 % W with an open-mouth smirk: good, and the closest frame to Rick in the video. Its outline is slightly thinner than Rick's 12-18 px close-up line [I].
4. [M] Second character raises a paper/card in a continuous tween over about 20 f; Rick would snap it in 2-3 f and hold.
5. [M] Hex floor again; dark blue awning; set is empty (one crate). Rick: 20-30 props in a wide.

### S03 6.10-10.40 bowler-hat man laughing on ship: `audit_S03.jpg`
Rick refs: #03 15.0 s and 15.9 s (bowler-hat character in yellow coat, big lean, low lens, camera pulls back), #04 24 s and #15 12 s (stylised ship decks).
1. [M] 4.3 s single shot with continuous sway: in the 1 s strip every frame differs and there is no hold (global #5). Rick #03: held lean with a camera roll and pull-out; face swaps only.
2. [M] Dark grade: luma 0.26, p2 0.01. The ship is photoreal and black against an overcast-lilac sky; Rick #03 is a bright, high-sun railroad and #04 a saturated deck.
3. [M] Character about 18 % W, centred, frontal, flat; Rick #03 uses a low wide-angle near the head (45 %+ W) and then reveals.
4. [M] Dithered halo on the bowler hat (8.0 s).
5. [I] The laugh reads as "rocking": no laugh-face burst (^^, tears) and no 2-f shake. Rick laughs are face-swap bursts plus a held tilt.
6. [M] 4.3 s with only a slow drift; Rick long takes are packed with a camera beat every 1-2 s.

### S04 10.40-11.95 clerk on quay: `audit_S04.jpg`
Rick refs: #03 48 s (two-shot dissolve), #23 36 s (top-hat character, medium shot, warm mine set), #05 9 s (medium shot, dense street), #12 27 s.
1. [M] Floating white spheres around the character (global #9).
2. [M] Arms crossed are drawn as two stroke loops over the torso; the hands/card sit at the hip. It reads tangled. Rick: arms hang as noodles or hold a prop in front with clear mittens.
3. [M] Continuous lean drift, no holds. Faces swap at a good rate (smirk, then squint, then smirk), which is Rick-like.
4. [M] Sat 0.26, p2 0.02, giant hex tiles fill 40 % of the frame (an empty foreground). Rick fills the lower frame with props or a floor with painted variation and keeps the lower 30 % calm for captions.
5. [M] Out: a 4-f dissolve to S05. Rick median is 6-8 f with ease.

### S05 11.95-13.50 newspaper/print office: `audit_S05.jpg`
Rick refs: #03 30 s (newspapers / ticket booth, medium shot), #09 9 s (shop counter, character medium shot), #22 30 s, #11 30 s.
1. [M] Character head about 6 % W, bottom-right, behind a press; the hero is lost. Rick interiors put the character at 20-35 % W in front of dense props.
2. [M] Lever arm sweeps continuously across about 25 f, as a tween with no pose holds.
3. [M] Dim olive wallpaper, sat 0.58 but luma 0.33 with a dark ceiling; reads gloomy. Rick interiors are warm and well lit with bloom on emitters.
4. [M] 1.55 s wide with no camera beat.
5. [M] Out: hard cut to the insert, fine.

### S06 13.50-15.45 document insert: `audit_S06.jpg`
Rick refs: #10 39 s (Certificate of Death), #16 18 s (Pardons stall/paper), #16 36 s, #09 33 s (lottery number board).
1. [M] Paper is blown white (p98 1.00, sat 0.15) on a black desk; Rick inserts are warm parchment in a coloured lit setting (global #14).
2. [M] The listing is red and grey bars (placeholder lines), not readable period text. Rick's documents are readable and lettered ("S. HOLT 1849-1894").
3. [M] A dark mitten slides in from the right edge over the paper; hand scale and edge entry look odd [I].
4. [M] 2 s static angle with a slight drift; no word-synced prop event (a line lighting up or circled).
5. [M] Out: blurred pull-out with a 3D flip of the paper; the card head is visible obliquely (global #12).

### S07 15.50-17.10 clerk holds up the list: `audit_S07.jpg`
Rick refs: #10 40.5 s (certificate held below the face), #23 39 s (laughing rich man, medium shot), #09 3 s, #05 3 s.
1. [M] Head is a square loaf with brown side flaps; off-model against Rick's round heads.
2. [M] The paper hides the torso; no visible grip mittens on the left; legs are thin and long beneath. Rick holds props below the chin with both mittens.
3. [M] The body is held, with a slight sway, and the face swaps (neutral, raised brows, ^^). That is the closest timing to Rick in the video.
4. [M] Out: full-frame lined-paper slide wipe, 6 f (a Rick never; global #8).

### S08 17.30-19.90 postman walk: `audit_S08.jpg`
Rick refs: #07 2.5-3.0 s (walk toward the camera, crash push), #02 18.9 s (stepping out, small steps), #13 48 s.
1. [M] Walk staging and amplitude (global #4): wide splayed stride, side-on, arms swinging, the full leg cycle shown against an empty floor.
2. [M] Empty street: flat facade, 3 red postboxes on poles, a big bare grey pavement (lower 35 % of the frame). Rick streets are dense (signs, awnings, props, people). Sat 0.25.
3. [I] A white jagged band hangs from the sky (skybox seam).
4. [M] A small background character waves; there is a puff/dust cloud at about 18.9 s (good idea: a 2D FX puff), but it is grey and soft rather than a flat stepped-colour FX.
5. [M] Out: 5-f dissolve to S09 (short; use 6-10 f).

### S09 20.00-23.87 family on sofa (payoff): `audit_S09.jpg`
Rick refs: #13 6.0 s and 12.0 s (living room: character on a red couch, bright high-key pastel set, cat), #13 39 s (couch medium shot), #11 39 s.
1. [M] Three characters stand on or in front of the sofa with no seated pose; their sticks overlap the cushions (global #13).
2. [M] Characters at 10-13 % W; the coffee table fills the lower 30 % of the frame. Rick #13 frames the character at about 30 % W with the couch behind.
3. [M] Saturated red fleur-de-lis wallpaper (sat 0.72) is louder than the characters; Rick's living room is high-key pastel with accents.
4. [M] Camera static at first, then a slow push and a final pull-out 23.0-23.87. Rick payoff: 25-40 joins per minute in the last sentence, or one long reveal take; the video ends 0.35-0.9 s after the last word.
5. [M] Face swaps across the three characters are present (O-mouth, smile, squint): good. Keep them, and stagger them 2-7 f.

---

## 3. Audio (brief)

| measure | v8 | Rick #04 / #13 / #03 / #22 (first 24 s) | tag |
|---|---|---|---|
| integrated loudness | -14.1 LUFS | -14.1 / -14.0 / -13.2 / — | [M] |
| LRA | 1.1 LU | 2.4 / 1.6 / 1.7 | [M] |
| energy < 250 Hz | 32 % | 48 / 49 / 46 / 51 % | [M] |
| energy > 4 kHz | 9.4 % | 4.2 / 3.9 / 3.5 / 3.9 % | [M] |
| strong onsets per s | 2.3 | 0.5 / 1.5 / 1.1 / 0.9 | [M] |
| syllable peaks per s (pace proxy) | 3.92 | 4.29 / 4.50 / 4.50 / 3.96 | [I] proxy |
| music generator | numpy synthesis, G major 6/8, celesta, accordion, sleigh bells (`music_rvk3.py`) | minor, 92-100 BPM, bass-weighted produced loop (guide n) | [M] code / [I] that v8 used it |

Reading: the loudness target is met, so the problem is not level. It is timbre, key and register. Our bed is bright, tinkly and major, with synthetic plucks and bells; Rick's is dark, round and bass-led, so it sits under the voice. Our track is also busier with SFX and bell onsets (2.3/s, about twice Rick's), which reads as cluttered. The spectrogram (`/tmp/swarm_audit/spec.jpg`, ours on top, #04 below) shows our sustained tonal lines and sparse speech striations against Rick's dense syllables over a continuous low bed.

## 4. Method notes
- Shot boundaries: per-frame mean absolute difference at 90x160 grey (`ours_diff.npy`), checked by eye on 10-20 fps strips. The same metric on all 24 Rick videos (`rd/*.npy`) finds few hard cuts because Rick mostly dissolves (consistent with guide l.7). Rick shot counts come from the guide, not this detector.
- Grade: `grade.py` on 270x480 frames (mean luma, p2, p98, median HSV saturation, edge share).
- Head sizes are estimated from the 360 px frames on the sheets (±3 % W).
- Not done: a transcript-based words-per-second count (no whisper here); stem separation for the VO-to-music gap.
