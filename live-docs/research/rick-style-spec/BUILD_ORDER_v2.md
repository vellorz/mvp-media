# BUILD ORDER v2: how every video is built (Rick clone method). Dec 16 2026, ~03:40Z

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
| 5 | Sets: 330 reference sheets -> preset hub -> alib assets -> year markers/hero sign -> poster payoff | sets | 330 PASS; poster 4 corners in frame | 03 |
| 6 | Blocking + actions per beat (library or NEW move); author poses per A7: card swaps on exact frames, snaps or smooth 3-6 f arcs, holds | motion | rigcheck 0 faults; 1.5-2.5 pose changes/s; NEW moves have a preview sheet | 04 |
| 7 | Post-pass chain in the v10 order (07 table): faces/bodies -> camera (camkick, camrick) -> walkrig -> actpass -> listeners -> turnpass -> gestphrase -> posebeat -> seatbeat -> arm cleanup -> idlefloor -> snaphold -> headpass drift -> sets finish -> nofs -> headpass fit | chain | each pass prints OK | 04/05/07 |
| 8 | clipgate + framecheck + CAMPOP + SHADOWCARD (BLOCKING) | chain | 0 blocking faults | 07 |
| 9 | Cloud stills (FAST=0) + lookcheck 26/28 judgeable rows + apicheck | verifier | 26/28 PASS before render (Dec 1 rule) | 07 |
| 10 | Render: check PC status first; PC chain (WMI, hidden, GPU_FREE marker) when it is ON, the CLOUD recipe in section D when it is OFF; switch to the PC if it comes on | render | start guarantee: first frames within 10 min | 07/08 |
| 11 | Mix: genre step -> plan -> SFX EDL from the render -> sfxsync -> rickmix2 | sound | GAPCHECK, SFXDENSITY >= 18, -14 LUFS, VO/bed ~20 dB | 06 |
| 12 | Assemble (per-video ST/DISS/END; NOT the pilot defaults) -> captions -> mux with ffmpeg (asm7 drops audio) | assembly | 55-70 s; captions 567; AAC 320k | 05/07 |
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
