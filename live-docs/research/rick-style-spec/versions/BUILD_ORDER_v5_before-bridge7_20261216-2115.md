# BUILD ORDER v5: how every video is built (Rick clone method). Dec 16 2026 (v4 + H7 full-v1 re-score + section J owner review 20:42Z)

> **v5 (Dec 16 ~20:55Z, gap-ranking thread)**: v4 plus H7 (full v1 re-score, missing from v4) and section J (owner's Dec 16 20:42Z review of v1 ranked by distance from Rick, each with a NEVER-AGAIN gate). Where v5 and v4 differ, v5 wins. v4 is kept unchanged. Section J is updated in place as Codex/Antigravity answers land (T196-T205); each update is noted in its last line.

> **v4 (Dec 16 ~13:45Z, playbook thread, from the lead thread's first full 60 s Reykjavik cloud run)**: v3 plus section I (finish-order, grip, faceclear gate, cloud multi-container render, assembly). Section I overrides the "Sessions" bullet of section D. Where v4 and v3 differ, v4 wins. v3 is kept unchanged.

> **v3 (Dec 16 ~14:30Z, thread "Find the biggest gaps to Rick's style")**: v2 plus section H (ranked gaps from scoring the full Reykjavik render vs Rick) and stricter gates in steps 5, 6, 8, 9, 11, 12. Where v3 and v2 differ, v3 wins. v2 is kept unchanged.


v2 changes vs v1 (v1 kept unchanged beside this file): Rick's method is settled by Antigravity T187 + Codex T188 (held Blender poses, 1-frame card swaps, smooth rigged limbs, NO AI); AI video is RETIRED as a method; body-motion, camera, cast, set targets corrected by Codex T189 and Antigravity T191; cloud 1080 master confirmed by Antigravity T192; cloud driver review Codex T190. Evidence: mvp-bridge outbox T187-T192, gap BB.3.

Owner, Dec 16 01:25Z: "an identical 100 % copy of Rick". The style must NOT drift between videos. Each video still gets its own actions and transitions, but only inside Rick's rules. The owner delegated the method to us: there is no separate playbook. This file IS the attack plan. It sits inside the existing doc set and points into it.

**Precedence** (highest first): owner's newest words > this BUILD ORDER > RULES_CONSOLIDATED (tkrtgf; rule 690 is on y5yn2m) with the retirement lists 572/572a/604/650-654 > RENDER_SPEC > master guide (evidence) > older task-prompt sections.

**Versioning:** append-only. A change means writing BUILD_ORDER_v2.md, keeping v1, adding a RESUME line and a gap-report entry. Every builder lists this file's sha256 with the other doc hashes (rule 330).

**Section appendices** (steps, exact commands, shas, gates, Rick targets, open faults): `build-order/v1/01..08_*.md`. The numbers below refer to them. Where an appendix number disagrees with this file, THIS FILE wins (v2 corrections).

---

## A. LOCKED STYLE: identical in every video, never "creatively" changed

Changing a locked item needs a new Rick measurement plus a gap-report entry, or the owner's words.

1. **Format.** Vertical 9:16, 30 fps, 55-70 s, Blender 4.2 Cycles. Master 1440x2560 when rendered on the owner's PC; 1080x1920 with the blend's own look when the PC is off and the cloud renders it (08). One resolution per video. One full-quality file goes to every platform.
2. **Script.** Beat table 173-179: hook in line 1, doubter, one person with a goal, escalations, turn, reveal at 70-90 %, payoff on the poster. It is gated before VO (323-325, 533). Pace is 3.4-4.1 words/s, measured after rickvo (01).
3. **Narrator.** ElevenLabs Aq10mIsYczmkxnkgtcvX "MVP Narrator (Rick-style)" on eleven_v4 with the tag `[energetic, playful storytelling]`. One take at a time, every take through `rickvo.sh` (690). Drew is retired.
4. **Captions.** Poppins Bold, one word per card, two only if both are 7 characters or fewer (567), at Rick's measured position (01 S7). captions567.py currently breaks 567: fix it before use.
5. **Cast.** Only traced Rick characters, role-correct outfits, never recoloured into another role (547/548/604(i)). Rick BEAN bodies (691, bean16), face2 cards with the owner-approved flat hair (ygfz4h bbd03a69 or later; NOT bbe12c42), 3D hats, depth16 last. Mouths: off-centre at 3/4 (333), CENTRED on front views (T191: 34/f_007, 35/f_006, 35/f_018). Characters take the scene's light: shading by key/night colour, bright edge rims where the set has a strong back light, and real cast shadows on ground/objects (T191, seen in 9+/12 stills; INFERRED 85 %). Mouths move only on spoken lines (635), blink band 636, no white rim (479), skin colour never regraded (355). Cast sheet beside Rick frames before the build (329/330) (02).
6. **Sets.** Rick's newest semi-real tier: painted surface detail, no ink on sets, warm key / cool fill, haze, painterly sky, DOF mostly off (650-657). A main hub from a scene-kit preset PLUS cutaway locations whenever the narration moves (T191: Rick #34 uses several locations; the v1 'one hub' wording is withdrawn). Foreground occluders close to the lens in front of subjects (railings, sandbags, cones, car frames) in many shots, and Rick's accents where he uses them: highlight bloom/star glints and 2D comic cues (sweat drops, impact marks) (T191). Finish with rickfinish_post per MODE (day/interior/night; night EXTERIORS need their own MODE), then storyprop, fgdress, propclear. Poster payoff: the whole poster with its border in frame, inside the payoff scene, never "on your wall" (03).
7. **Body motion (Rick's actual method, T187 MEASURED on #34/#35 at native 30 fps; T188).** Rick renders a 3D Blender scene at 30 fps with 2D swapped face cards and a rigged stick-limb body. NOTHING morphs; outlines and text are pixel-stable.
   - Faces/expressions: discrete 1-frame card swaps (eyes, brows, mouth, sweat), each held 2-16 f. A talking mouth swaps every 1-3 f (~7-11 mouth poses/s). A listener's face holds 9-16 f. Blinks and reactions can run ~11 swaps/s for half a second.
   - Turns: the head/body drawing swaps to the new facing in 1 frame, with no in-between (T187 35 f270; T105 15/15). Holds around a turn are usually 6+ f, but 3-8 f is allowed (T189).
   - Body: two kinds of motion, both used. (a) Comedic or emphatic beats SNAP in 1 frame (arm slam 34 f1051-1052) between holds of 5-16 f. (b) Reaches, brush strokes, hand-to-wheel and arm lowers are SMOOTH, articulated, on ones at 30 fps over 3-6 f (reach ~4, lift ~6, lower ~5), then hold. The camera keeps moving every frame through the holds.
   - Pose density: ~1.5-2.5 authored pose changes/s in ordinary action. Major pose arrivals are 10-20 f apart: 2-6 f of motion, then a 6-16 f hold. Rapid clusters use 2-7 f holds, and narration rests use 15+ f holds. No procedural idle noise.
   - Head leads arms by 1-2 f in reactions.
   - Props: small props in one hand. Large tools and weapons (saw, rifle) use TWO hands (T191 34/f_001, f_021).
   - Walks: on ones at 30 fps, rigged legs, never canned. Each walk is sampled by walkrig (seed/build/MOOD/jitter). Step ~12 f for a pedestrian, 9-10 f for a suited walker, ~8 f brisk, ~14-16 f for a heavy carry. Bob per walker is .04-.37 HW peak-to-peak (#24 first bounce ~.33, suited #12 .05-.10). The low point sits -1..+3 f around the widest stride. Do NOT refit every walk to .45 HW (T189). A carry bob of up to .10-.15 HW is allowed. snaphold is the last arm/torso pass and headpass fit runs last. clipgate (CLIP/FLOAT/AIR/GRIP/JUMP/BOB) BLOCKS the render (692) (04).
8. **Camera.** Run camkick (5kt6vs copy, KICKMAX), then camrick v16.1, then framecheck (blocking) and CAMPOP. Targets per Codex probe (T091/T112/T189 MEASURED): push 30-44 %, pull 11-18, pan 19-32, tilt 12-22, roll 3-12. Push p50 +17-21 %. Push p90 differs per video (+58 % to +300 %), so there is NO per-video floor; mid-shot pushes p90 ~+150 %, shot-start ~+67 %. ~94 % of pushes start mid-shot. Dives ~0.85 per 10 s, ~23 f, mid-shot, ending 14+ f before the cut (0/21 Rick dives end within 3 f of a cut). ~10 moves per 10 s; move p10/50/90 = 7/15/36 f; holds (6 f or longer) p50 15 f, p90 ~36 f, ~27 % of frames still on this probe. Whips 0-3 per video. No handheld. Lead head MEDIAN .22 W (p10 .10, p90 .38, max ~.66): it is a median, not a floor. Pair heads at .27/.66, midpoint .48 (05).
9. **Joins.** Median shot length ~1.3-2.25 s on the T156/T157 samples (guidance; population median unknown). One join style per video (655). A cut needs an earning word (533). 2.0-3.6 joins per 10 s (564). Hard cuts land -3..+4 f from the next sentence; turn words get the cut 3-6 f early (630). Narrated time jumps get a 9 f dissolve on the time word (655). No push-in on both sides of a join (306). At most 2 foreground wipes per 60 s. No SFX on plain cuts (05).
10. **Music.** The v2b recipe (06): minor produced library cues (CC0), 2-3 cues held 15-30 s each, swapping on narration turns. A drop-out before the punchline. Bed in stereo, VO ~20 dB over the bed, 3 dB duck, -14 LUFS. GAPCHECK: no bed gap of 1 s or more. Never chart songs.
11. **SFX.** A thud or click on every visible contact at 0 f (pops, hands on objects, put-downs, footsteps, paper, doors). 20-30 per minute (SFXDENSITY warns below 18). Few whooshes (06).

## B. CREATIVE PER VIDEO: decided fresh each time, inside the locked rules

- The story, the poster, the city and era, the people and the one goal: trend-led, sourced facts.
- The set build for a NEW city: nearest scene-kit preset plus SCENE_RECIPE v2, from 2+ Rick reference frames per set, through the 330 reference sheet. New assets go through alib calibration.
- Which Rick characters play which roles, and which faces/expressions per beat (14+ per video, 4+ per featured character).
- Each beat's action: chosen from the motion library (lib.combo). The library is a floor, not a fence (366). A NEW move is built from 2+ Rick frames, labelled INFERRED if needed, and previewed beside Rick. It never holds the render, and it is named NEW at Gate 2.
- The shot plan from this narration: where the cuts fall, the framings (~3 per sentence), which camera moves inside the budget (4 push : 1.5 pull : 2 pan : 1.5 tilt; a pull reveal about every 3rd-4th shot; a DIVE into the named thing, ending more than 3 f before the cut).
- The join style (dissolve-led or cut-led), which time words get dissolves, and where the 0-2 foreground wipes go.
- The genre step: Rick music mode 1 (quirky pizzicato/marimba, ~110-125 BPM) or mode 2 (doc suspense strings, 90-120) per block, plus the cue picks and swap points.
- The SFX contact list for this render.

## C. THE ATTACK PLAN (every video, in this order)

| # | Step | Owner/tool | Gate (must PASS to continue) | Appendix |
|---|---|---|---|---|
| 0 | Re-read docs from disk, list sha256 of this file + RESUME + RULES + RENDER_SPEC + guide + gap report | builder | hashes listed in STATE.md | 07 |
| 1 | Story + beat table + SCRIPT_GATE.md | script | 173-179, 323-325, 533 all rows PASS before VO | 01 |
| 2 | ONE VO take -> rickvo.sh -> Whisper words -> pace check (retime with rubberband if needed) | VO | 3.4-4.1 w/s; words json saved | 01 |
| 3 | Shot plan from words (shotplan.py), with the move budget and join style | camera | earning word per cut; 2.0-3.6 joins/10 s | 05 |
| 4 | Cast: Rick-traced roles, cards in the fixed load order; owner YES/NO sheet ONLY for new faces/costumes | cast | 329/330 sheet PASS, face QA | 02 |
| 5 | Sets: 330 reference sheets -> preset hub -> alib assets -> year markers/hero sign -> poster payoff | sets | 330 PASS; poster 4 corners in frame; **blockprobe BLOCKING**: no untextured primitive over 1 % of any shot frame (detailpass / alib swap; identity paint kept, H1); every exterior has a cloud sky (H2); no ink shells on sets | 03 |
| 6 | Blocking + actions per beat (library or NEW move); author poses per A7: card swaps on exact frames, snaps or smooth 3-6 f arcs, holds | motion | rigcheck 0 faults; 1.5-2.5 pose changes/s; NEW moves have a preview sheet; **staging sheet (H3)**: >= 60 % of character shots show a task verb with a prop in hand, >= 35 % low camera, >= 40 % 3/4 or profile, >= 40 % medium/close, >= 35 % with a foreground occluder; no story prop parked untouched in front | 04 |
| 7 | Post-pass chain in the v10 order (07 table): faces/bodies -> camera (camkick, camrick) -> walkrig -> actpass -> listeners -> turnpass -> gestphrase -> posebeat -> seatbeat -> arm cleanup -> idlefloor -> snaphold -> headpass drift -> sets finish -> nofs -> headpass fit | chain | each pass prints OK | 04/05/07 |
| 8 | clipgate + framecheck + CAMPOP + SHADOWCARD (BLOCKING) | chain | 0 blocking faults; **torso-over-face check** (no body/torso pixels inside the head disc, every 2nd frame; S02 Dec 16 fault passed headseat) | 07 |
| 9 | Cloud stills (FAST=0) + lookcheck 26/28 judgeable rows + apicheck | verifier | 26/28 PASS before render (Dec 1 rule); **set-pixel detail on stills** (H1 numbers): edge >= .07, 32 px tile colour std >= 13 per shot | 07 |
| 10 | Render: check PC status first; PC chain (WMI, hidden, GPU_FREE marker) when it is ON, the CLOUD recipe in section D when it is OFF; switch to the PC if it comes on | render | start guarantee: first frames within 10 min | 07/08 |
| 11 | Mix: genre step -> plan -> SFX EDL from the render -> sfxsync -> rickmix2 | sound | GAPCHECK, SFXDENSITY >= 18, -14 LUFS, VO/bed ~20 dB; **bed level range p5-p95 8-14.5 dB** and **strong onsets 6.5-8 per 10 s** (gap-audit audscore; Reykjavik v2c 5.5 dB / 13.6 FAIL) | 06 |
| 12 | Assemble (per-video ST/DISS/END; NOT the pilot defaults) -> captions -> mux with ffmpeg (asm7 drops audio) | assembly | 55-70 s; captions 567; AAC 320k; **caption stroke ~3.8-4.6 px at 540 wide** (pilot 7.5 = 2x Rick) | 05/07 |
| 13 | Verifier swarm on the finished render + owner's-eye pass; re-render only for render-level criticals (365) | verifiers | criticals closed | 07 |
| 14 | Gate 2: the owner approves THIS video -> schedule (YT 4 PM, TikTok 6 PM, IG/FB 7 PM CT, Pinterest last) | coordinator | owner's yes in words | 07 |
| 15 | Doc loop: rules backup + gap-report entry + guide addendum version + change report + memory | builder | append/version only | 07 |

## D. RENDERING: owner's PC when it is ON, cloud when it is OFF (owner Dec 16 02:34Z)

The owner turns his PC on at certain times. Before every render or heavy build step, check `remote_control_status` / `list_devices`. If the PC is reachable, use the PC chain (section 07: WMI hidden launch, GPU cap 170 W, D: >= 200 GB, GPU_FREE markers, render start guarantee) at the 1440x2560 master. If it is off, render in the cloud as below. If the PC comes on during a cloud render, move the remaining chunks to the PC (cloud frames already done stay valid; render the PC chunks at the SAME resolution as the cloud chunks so concat works, or re-render the whole video on the PC if time allows). Never wait idle for the PC.

Cloud fallback:

Measured Dec 16 (08): cloud CPU Cycles on 4 cores gives the correct look. On busy shots it takes 47 s/frame at 1440x2560 and 26 s/frame at 1080x1920; simple shots take 12-16 s/frame. That is 7x slower than the PC. One Blender process per container (10-11 GB RAM). EEVEE is not viable.

- **Default:** 1080x1920 with the blend's own samples and look. Render ~200-frame chunks cut on shot boundaries, each as a background task of 2 h or less (resumable: the driver skips existing frames). Use `cloudbench/cloudrender.py` (handoff/2026-12-16_playbook/cloudbench/). Encode each chunk to x264 crf 14 inside its session, and share ONLY the mp4s via /mnt/project-files. Then concat with stream copy and mux the mix.
- **Sessions:** the owner's cap is 3 workers at once, so the default is ONE builder thread per video. It renders its own chunks one after another (~8-13 h per video at 1080; simple shots run faster). Each chunk is a background task of 2 h or less. After each turn the builder sets a send_later wake (~2 h) to check, encode, push and launch the next chunk, so the container never sits idle. Posting is 3 or more days after the run, so this fits. Use 2-3 sessions per video only when a video is late. Start rendering as soon as gates 8-9 pass, and never queue renders behind stills work.
- **Post passes also run in the cloud** (Blender CPU; the PC chain took ~60-75 min per 3 blends). Smoke-test 2 frames of every blend (day/interior/night) before committing.
- **Never** move PNG or EXR frames off a container. Do not use the 10 GB project store for frames.
- **1080 is confirmed** as the cloud master (Antigravity T192, 88 %): identical to 2K at phone size; only 2x crops show softer thin limbs/text. Do not use reduced bounces (darker, grainier contact shadows). Plan no post-zoom above 1x on cloud renders.
- **Driver fixes before a full video (Codex T190, P0):** render per SHOT into its own directory, keeping the 6 f dissolve handles; validate frames (no zero-byte or stale frames) on resume; set the camera AFTER frame_set; leave authored hide flags alone; write a manifest (blend, shot, source first/last, editorial in/out, handle, transition, chunk id, build hash); assemble from that manifest with per-join dissolves (stream-copy concat alone can't dissolve). A proposed replacement is `handoff/2026-12-16_playbook/cloudbench/cloudrender_v2_T190_UNTESTED.py` (static review only): smoke-test it on 2 frames per blend before use.

## E. CLOUD SOURCE PACK (export during a PC-on window; needed for the cloud fallback)

A full rebuild is NOT reproducible from git (AT.2). Base blends, cast libraries and packed textures live on the PC. Before shutdown the build thread must export a **cloud source pack** for future videos: the base blends with all images packed, the cast tar, face2cards/bodycards, the asset-lib blends and the kit snapshots, with sha256s. Put them in the git LFS or release assets of mvp-media, or in /mnt/project-files only if they fit under the 10 GB limit. Then a cloud session proves it with one cloud smoke build of a single shot from that pack. Without this pack, Thursday's run cannot build new videos.

## F. AI VIDEO: RETIRED as a method (Dec 16 2026)

Antigravity T187 (frame forensic, #34/#35 at native 30 fps, 12 strips): zero AI artefacts. Faces are 1-frame card swaps, body snaps are 1 frame, and walks/reaches are smooth rigged 30 fps motion. Text and outlines are pixel-stable. Codex T188 independently picks route A (deterministic Blender, held poses + articulated transitions + explicit face swaps + separate camera); full AI clips are the weakest on consistency, at 4-60 h per video on the 3070. The owner rejected our raw AI clips. So Wan/LTX/ComfyUI generation is no longer a method for any part of a video (characters, in-betweens, or backgrounds). The tools stay archived for reference only. Reviving them needs new Rick evidence plus the owner's words.

(Historic v1 text follows.)
### v1: AI VIDEO ROUTE: NOT in production

The owner rejected raw AI clips on Dec 16 (morphing, texture bleed, face changes, join stutter). The tools stay documented as OPTIONAL appendices (keypose, posekey, facelock, KFLOCK plates, charmask, rickretime, post2d, leadtrack, facedrift). Production use needs ALL of:
- T187/T188 showing Rick's motion is AI, or that AI adds something Blender can't.
- One composited Rick-speed test shot that the owner passes by eye.
- No risk to the Blender video.

## G. Open faults to fix BEFORE Thursday's run (from the Dec 16 sweep; owners in brackets)

v2 status: 2 (flat hair) is being relinked by the faces thread. 3 is handled by an ffmpeg concat + mux in the build thread. 4 is FIXED (5kt6vs d5ba7a2f). 6: the sets thread is making a 4th night blend. 1: chain_rvk7r is being written by the build thread. New from v2:
13. The motion stack must honour A7's two kinds of motion: smooth 3-6 f arcs for reaches/strokes/lowers, not only cubic-out snaps (snaphold). Check snaphold doesn't snap a reach that Rick does smoothly [motion].
14. The prop rule needs two hands for large tools/weapons; heldprop TWOHAND exists, so use it by prop size, not walk state [motion].
15. Lead-head .22 W as a floor (camrick SIZE) contradicts Rick's median-only rule; 47 % of Rick's lead heads are smaller [camera].
16. Turn MINHOLD can drop to 3 f [motion].
17. Front-view mouths must be centred; check face2 cards [faces].
18. Character lighting, rims and cast shadows on the 2D cards must match the scene (T191) [faces/sets].

1. The v10 chain covers S04-S12 only. The full-video chain (`chain_rvk7r.bat`) is not in the repo [build thread].
2. chain_rvk7n archives faces bbe12c42, older than the approved flat hair bbd03a69 [build/faces].
3. asm7.py is hard-wired to the pilot (ST/DISS/END, /tmp) and ignores audio [build].
4. captions567 puts up to 3 words per card and encodes AAC 192k (567 and S4 broken) [build].
5. camrick DIVE runs into the cut (Rick: 0/21 dives end within 3 f of a cut, T145) [camera].
6. Night exteriors get the interior finish MODE [sets].
7. No coded check yet for rule 306 (no push-in on both sides of a join) or rule 327 (year markers) [camera/sets].
8. Walk bob refit to Rick #24 (~.45 HW at the widest stride), free-arm swing in walks, foot slide [motion/capture].
9. 3/4 heads don't foreshorten (eye spacing 93 % vs Rick ~75 %) [faces].
10. Music T180 items: 150-250 ms duck release, drop-out timing, crisp final cadence [music].
11. lib.rigcheck is not in the chain; limbread is WARN only [build].
12. PC_JOB_CHAIN.md still says `start /B`. Use WMI (mvp-pc-chain-detach) [docs].

Sources: build-order/v1/01-08 (8-agent sweep of the repos at 5kt6vs a4ef81c, alpiq3 e965f76, ygfz4h, yzrarr a0f8bcd, ajqd7l 326862e, 7vfm7p, f0d9k3, tkrtgf b033b0e, plus project memory). Cross-checks DONE (mvp-bridge outbox): T187, T188, T189, T190, T191, T192.


## H. Ranked gaps vs Rick and fixes (Dec 16, thread "Find the biggest gaps to Rick's style")
Evidence folder: handoff/2026-12-16_gaps/ (GAPS_RANKED.md, SCORING.md, research/set_surfaces.md, research/staging_census.md, S04_sets_sky_A_vs_D.jpg). Scored on the Reykjavik cloud render (32 s of 60 s at the time) against Rick 21-25 + #34/#35. A blind which-is-Rick judge (12 pairs, fresh-context Claude) picked Rick 12/12 at top confidence; visual tells: STAGING 4, SETS 3, LIGHT 3, CAMERA 1, RENDER 1.
- **H1 Sets (score 3/10, gap #1).** The Reykjavik blends are built from untextured primitives (blockprobe on pack_7r day: S02 toyshop/road/sky, S04 hut/quay/water/sky, S06-S08 quay/edge/awning). Set-pixel detail is 0.4-0.8x Rick (edges .037 vs .074 median, tile colour std 9.3 vs 15.5; MEASURED, 63 Rick frames). NOT grain: our flat-region noise equals Rick's, so do NOT raise samples/denoise to fix it. FIX (tested on S04, make_D.py/make_E.py): detailpass with scanned CC0 textures on ground/wood/metal (concrete_pavers 1.5 m, concrete_floor_worn_001, weathered_planks, rusty_metal_02), OVERLAY (0.2-0.45) on painted walls so identity paint stays (never swap the barrier stripes, signs, booths). S04 edge .045 -> .080 (Rick .074-.09). Props: 3-5 near, 6-10 mid, 10-20 far silhouettes per frame (INFERRED); no single flat surface over ~30 % of the frame.
- **H2 Light/sky (4/10).** Flat gradient skies, no clouds/haze/glare, blacks crushed (p2 .06-.09 vs Rick .13-.16). FIX (tested S04): camera-ray-only HDRI sky (Poly Haven kloofendal_48d_partly_cloudy_puresky, saturation 1.3) behind the existing world light, flat sky planes hidden. DO NOT use a world Volume Scatter for haze: at density .003 it blacked out the sky and killed the sun (S04 test). Haze = mist pass/compositor or local volume boxes only (to test).
- **H3 Staging (4/10).** Eye-judged census, Rick n=42 vs ours n=12: task verb with a prop 69 % vs 8 %; low camera 45 % vs 8 %; 3/4 or profile 52 % vs 8 %; medium/close 48 % vs 17 %; foreground occluder 40 % vs 8 %; 2D comic cue (mostly sweat drops) 36 % vs 8 %; story prop parked untouched on the floor 0 % vs 42 % (the FISKUR crate). Shot plans must assign each character beat a physical verb + prop and a camera height/facing from this mix.
- **H4 Sound (6/10).** Bed level range too flat and about twice Rick's sharp hits (see step 11 gate).
- **H5 Faces/bodies (6/10).** Expressions milder than Rick's (sweat, gritted, wide-eye beats); outfit detail lower. Torso-over-face fault in S02 (step 8 gate).
- **H6 Captions (6/10).** Stroke twice Rick's (step 12 gate).
- In band, keep: camera movement share (cam_moving .35, fast .044), joins, VO pitch/pace (VO 0.95 kHz brighter than Rick: optional low shelf +2-3 dB, test before changing rickvo).


## I. FULL-VIDEO CLOUD RUN LESSONS (Dec 16 2026, first full 60 s Reykjavik built + rendered in the cloud; code on mvp-media claude/project-thread-5kt6vs render-test/rvk7)

These are MEASURED on the real run, not inferred. Each is a blocking step or a hard order rule.

1. **Night finish order.** On a nofs-finished night blend, rickfinish cuts the inksh_mix image feed and every frame renders blown-out white. Run `nightxcomp.py` AFTER rickfinish on every night blend, then render 1 test frame and check its brightness (mean < 170 of 255 and < 20 % pixels above 240) before committing the shot.
2. **restcards needs `CASTJSON` UNSET.** If it is set, restcards finds 0 kids and silently skips them. Unset it in the shell before the call and check the log count of kids > 0.
3. **Grips are keyed LAST.** Hands are keyed in world space under `_lean`. Any later pass that moves the body (restage, camera passes, headseat FIX) makes the hand drift off a held prop. So re-key every grip as the final motion step (`s21grip.py` pattern, motion's `restpost.sh`), and beatpose must re-sort fcurves after inserting keys.
4. **New blocking gate `faceclear.py`.** No character's arm may be drawn across another character's face (QA found it in S02). Run with FIX=0 to probe; FIX=1 slides the arm toward its own shoulder side; repeat until 0. It ignores arm visibility, so a hidden arm (e.g. behind a held book) can false-flag: confirm any flag on a still. headseat and clipgate do NOT catch torso-over-face or arm-over-face, so faceclear is required in addition to them.
5. **Cloud render = many containers, one Blender each.** A 15 GB container holds exactly ONE Blender render. Never start a second heavy Blender (bake, pass, probe on a blend) beside a render: OOM kills the render. Measured speed at PCT 75, SPP 16, 1080x1920: ~75-100 s/f night exterior, ~120-150 s/f interior, ~90-200 s/f across the video. So split each shot into ~60-frame ranges and spread them over worker threads with `cloud_worker.sh BLEND "SHOT[:a-b],..." WORKER_ID`, with the ranges listed in `ASSIGN.md`. Each worker runs one range as a background task of 2 h or less, holds its turn with foreground checks of 10 min or less, re-runs the same command when the 2 h window ends (it resumes; delete zero-byte frames first), and reports when `done.txt` is written. Only mp4s go to /mnt/project-files. This replaces "one builder thread per video" in section D whenever the run is time-critical. The owner's PC still comes first whenever it is ON.
6. **Assembly.** `asm_full.py` does ONE final encode of the whole video and fills any missing range with black when `FORCE=1`. Use FORCE=1 only for a review cut, never for the post master. The post master needs every range present.
7. **First frame check per worker.** Each worker opens its first frame, checks brightness and framing against the approved look, and tells the lead before carrying on.

### H7. Full v1 re-score (Dec 16 ~16:45Z, all 60 s)
rickcheck: 4 FAIL (p2 .082 crushed blacks, texture 7.7, hard cuts 4.0/10 s, dark frames 4 %); captions now IN band (stroke 4.6, centre .702: H6 closed), heads in band. Blind judge with captions on both sides: 0/12 undecidable; tells SETS 5, STAGING 4, LIGHT 1, RENDER 1, CAMERA 1; faces and bodies never a tell. Ranking stands: sets > staging > light/sky.
New method items from the full-video fault sweep (research/full_v1_fault_sweep.md):
- Held paper/books/journals stay at chest height and never cover the face card (22 s, 26-28 s, 38 s faults; same cause as the 10 s arm). Add to the step 8 face-cover check: any prop pixels inside the head disc on the camera view = fault.
- Night/day continuity: a "night" narration beat never cuts or dissolves into a daylit set (30-33 s).
- Snow/particles only in scenes whose light matches the weather; big white spheres read as artefacts (blind judge, 3 pairs). Rick's weather = small soft flakes with haze.
- framecheck: no accidental head crop at the top/side edge (44-48 s); bodies cut by the frame edge only when deliberate.
- Joins: 4.0 hard cuts per 10 s measured on v1, above the 2.0-3.6 joins band; recount at step 3.


## J. OWNER REVIEW Dec 16 20:42Z (v1), ranked by distance from Rick, with NEVER-AGAIN gates
Ranking = how far from Rick x how often it shows (global faults first). Domain threads fix v4 tonight (handoff/2026-12-16_full/v4/V4_PLAN.md); these rules make sure no future video repeats them.
1. **Arm sockets** (every character, 2 s, 53 s): arms leave the body from a visible rectangular slot/ink box. Rick: thin limb lines start just under the head ON the bean outline, with no socket, box or gap. GATE: armroot check (faces thread) on every shot; zero ink rectangles or gaps where a limb meets the body. MEASURED/eye (research/arm_junction.md, Rick #12 #24 #34 #35): Rick's arm = ONE flat near-black ink line, 1.0-1.3x the torso outline width, no fill/rim/shading, branching out of the bean OUTLINE 10-20 % of torso height below the head (hanging arm merges with the outline, zero gap; raised arm leaves the top corner as one curve); round pen-tip ends. Ours = flat-capped 3D tube curves with their own outline pass, 2.5-4x too thick -> two rails with a torso-colour slit, square shoulder ends, a boxed rectangle across the torso. BUILD: arms as flat black emission lines, no outline pass, round caps, root on the outline. (AG T196 = second measurer.)
2. **Hands through held props / props over faces** (10, 22, 26-28, 37-38, 53 s): Rick's hands grip the prop's EDGE (fingers on the outside), held at chest height; the face stays clear. GATE: prop-hand intersection (no hand/arm mesh inside a prop volume, every 2nd frame) + face-cover (no prop pixels inside the head disc). Rick study, 12 moments (research/hands_props_ink.md): hand dots ONLY on the prop's outer edge (overlap <= half a dot), draw order body > arm > prop > hand dot, prop top edge at/below the chin in 11/12, face covered only on a reading beat by a prop >= 1.2x head width with the eyes clear; one-hand carries at the hip, long props beside the head. Ours: kids' hand blobs mid-page (38, 53 s), papers narrower than the head over the mouth (22, 26-27 s). (AG T199 = second measurer.)
3. **Ink thickness on kids** (37, 53 s): kid outlines read as thick as adults' on a smaller body. MEASURED (face-card edge ink at 1080 wide, research/hands_props_ink.md): Rick ink ≈ 0.6·sqrt(head width px), never > 12 px (kids 81-174 px heads: 4-10 px; adults 214-461 px: 6-12 px); same ink on head, torso and hat. Ours: adults 1.8-2.0x, kids 2.4-3.0x Rick (kids 17.5-20 px, thicker than our adults: backwards). RULE: ink_px = clamp(0.6*sqrt(headW_px), 4, 13) per character. GATE: ink/head width <= 6 % for heads < 200 px and <= 4 % for heads > 300 px.
4. **Face and body-outline glitches** (36, 37, 43, 46 s): card or ink pops for single frames. Rick: swaps are clean 1-frame card swaps; outlines never flicker. GATE: frame-to-frame ink diff on character masks; any 1-2 frame spike that is not a planned card swap = fault.
5. **Light too bright** (46 s, all interiors): MEASURED (handoff/2026-12-16_gaps/light/LIGHT_FINDINGS.md): not overall luma (ours .46 = Rick .47) but blown white planes (clipped p90 .153 vs .108; S15 ceiling), bright floors (top-bottom luma +.06 vs Rick +.16) and saturation +35 % (.47 vs .34). GATE per shot on stills: clipped share (L>.96) <= .06 outside sky/bulbs; top-bottom luma >= +.05; video saturation median .34-.42. Fix: dark ceilings (multiply ~.3), floors darker than walls, highlights not on large planes.
6. **Motion not Rick** (18 s pull, 32 s kids): see section A7 + capture thread; pulls need anticipation, weight shift and follow-through over 3-6 f; listeners hold 9-16 f then react, kids don't loop idles. Evidence pending Codex T201, AG T204.
7. **Props appearing out of nowhere** (21 s paper from the press): Rick never pops a prop in; it is visible before the hand reaches it (or enters with a hand). GATE: no prop visibility toggle on screen unless occluded or off-frame.
8. **Floating/levitating props** (13 s crate): GATE: every prop's lowest point within 1 cm of a surface or a hand (contact probe, every 2nd frame).
9. **Ending must be the poster payoff** (56 s): the last 2-3 s show the WHOLE poster with its border inside the payoff scene (03); never end on a character close-up. GATE: final 60 f poster corners all in frame.
10. **Loudness uneven** (owner): GATE: short-term loudness (3 s) stays within Rick's swing; no section > +3 LU over the video's integrated level except on hit SFX (music thread: mix v2d, loudcheck from Codex T198).
Plus gap-ranking top three (section H): sets surfaces/density, staging, sky/light.

- J updated Dec 16 ~21:00Z: items 1-3 filled with cloud measurements (arm junction, hands on props, ink formula).
- J/H updated Dec 16 ~21:05Z: SECOND MEASURER (Antigravity) confirms section H ranking. T193 blind pairs 12/12 picked Rick; tells SETS 6, STAGING 4, LIGHT 2 (grey mounds, flat window fills, floating orbs, hovering FISKUR crate, gradient skies, stiff standing, lone front-facing figures). T195 staging: Rick active task verb 8/8 vs ours 0/4; Rick 3/4 or profile 5/8 vs ours front 4/4; foreground occluder 5/8 vs 1/4. Rules now two-measurer: (a) body angled toward its task, never square to camera when working; (b) hands on a prop or the set in every working beat; (c) shoot through a foreground object and vary camera height. Gates step 6/8 unchanged, now rated "two measurers agree".
- J item 9 updated Dec 16 ~21:15Z from AG T200 (7 Rick endings measured, outbox 20261216-1500_T200_*_R1.md): Rick never cuts to a full-frame poster (0/7); sign endings (12/24/35) clear every foreground character by -1.25 to -1.75 s (push past until the man exits, or hard cut to the sign scene), then hold the UNOBSTRUCTED sign 1.0-1.75 s with the camera easing to static for the last 0.5-0.75 s; final 1-2 word caption stays on through -0.25 s, clear of the poster. GATE 9 now: last 1.25 s = no character at equal or larger scale than the poster and none overlapping its border; camera speed in the last 0.5 s < 10 % of the shot's peak; whole poster with border in frame.
