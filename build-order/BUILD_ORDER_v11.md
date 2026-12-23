<!-- BUILD ORDER v11 = v10 unchanged (sha256 eba2de37) + section V11 at the end. READ V11, THEN V10; V11 wins where they differ. -->
<!-- BUILD ORDER v10 = v9 unchanged (sha256 3e2304c2) + section V10 at the end. READ SECTION V10 FIRST; it wins where they differ. -->
# BUILD ORDER v8 (= v7 sha b57d8b00 incl. section L audio + more of video 3 adopted: Rick-envelope camera check, every-frame collision check, hook dead-rest limit, notes-to-checks loop, lamp/finishing pass, mute test). Dec 19 2026.

> **v8 (Dec 19 2026, thread "Analyze three workflow videos and skill", owner: "adopt video 3 where applicable")**: v7 plus rules 706-712. Video 3's checks that failed Rick are ADAPTED (recalibrated on 35 Rick videos), not dropped. Steps 5, 8, 9, 9b, 13 and 15 gain gates; section M lists every video-3 item and its fate. Section L (audio, rules 702-705, 703 binding) is carried over unchanged. Where v8 and v7 differ, v8 wins. v7 is kept unchanged.
Was: BUILD ORDER v7 (= v6 sha f643fae2 + hook motion gate, check calibration, blind verifiers, lock-approved, from the workflow-video research). Dec 19 2026.

> **v7 (Dec 19 2026, thread "Analyze three workflow videos and skill")**: v6 plus step 9b (hook motion preview gate, rule 696), extra gates in steps 6, 13 and 15 (rules 697-701) and section K (workflow-video verdicts). Evidence: mvp-bridge claude/project-thread-mqwli3 research/yt-workflow-2026-12-18/ (FINDINGS.md, tests_pc/, tests_cloud/, crosscheck/). Where v7 and v6 differ, v7 wins. v6 is kept unchanged.
Was: BUILD ORDER v6 (= v5 sha 192d2f27 + step 0b story uniqueness gate + humour rows H1-H12 in step 1). Dec 19 2026. Was: BUILD ORDER v5: how every video is built (Rick clone method). Dec 16 2026 (v4 + H7 full-v1 re-score + section J owner review 20:42Z)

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
| 0b | **STORY UNIQUENESS GATE (permanent, before any scripting)**: story card, Tier 1 cloud search, Tier 2 PC search (yt-dlp ytsearch + browser for TikTok/IG/FB/Pinterest), verdict file STORY_GATE/<story>.md, USED_STORIES.md / REJECTED.md | story | verdict PASS (no SIMILAR hit: same protagonist-type + act + reveal in a video <= 90 s on any of 5 platforms; Rick told it = reject); 15 search rows; dated before SCRIPT_GATE.md; PC off = story stays CANDIDATE, no VO | research/story-uniqueness-and-humour/STORY_UNIQUENESS_GATE.md |
| 1 | Story + beat table + SCRIPT_GATE.md | script | 173-179, 323-325, 533 and humour rows H1-H12 (SCRIPT_HUMOUR_RULES.md) all rows PASS before VO | 01 |
| 2 | ONE VO take -> rickvo.sh -> Whisper words -> pace check (retime with rubberband if needed) | VO | 3.4-4.1 w/s; words json saved | 01 |
| 3 | Shot plan from words (shotplan.py), with the move budget and join style | camera | earning word per cut; 2.0-3.6 joins/10 s | 05 |
| 4 | Cast: Rick-traced roles, cards in the fixed load order; owner YES/NO sheet ONLY for new faces/costumes | cast | 329/330 sheet PASS, face QA | 02 |
| 5 | Sets: 330 reference sheets -> preset hub -> alib assets -> year markers/hero sign -> poster payoff | sets | 330 PASS; poster 4 corners in frame; **blockprobe BLOCKING**: no untextured primitive over 1 % of any shot frame (detailpass / alib swap; identity paint kept, H1); every exterior has a cloud sky (H2); no ink shells on sets ; **lamps are real lights (warm pool + real shadow) and every set gets the shared finishing pass: motes only inside light beams, haze only by distance (rule 711)** | 03 |
| 6 | Blocking + actions per beat (library or NEW move); author poses per A7: card swaps on exact frames, snaps or smooth 3-6 f arcs, holds | motion | rigcheck 0 faults; 1.5-2.5 pose changes/s; NEW moves have a preview sheet; **staging sheet (H3)**: >= 60 % of character shots show a task verb with a prop in hand, >= 35 % low camera, >= 40 % 3/4 or profile, >= 40 % medium/close, >= 35 % with a foreground occluder; no story prop parked untouched in front ; **every turn/gesture has a reason in the scene; pose checked before curves (rule 700)** | 04 |
| 7 | Post-pass chain in the v10 order (07 table): faces/bodies -> camera (camkick, camrick) -> walkrig -> actpass -> listeners -> turnpass -> gestphrase -> posebeat -> seatbeat -> arm cleanup -> idlefloor -> snaphold -> headpass drift -> sets finish -> nofs -> headpass fit | chain | each pass prints OK | 04/05/07 |
| 8 | clipgate + framecheck + CAMPOP + SHADOWCARD (BLOCKING) | chain | 0 blocking faults; **torso-over-face check** (no body/torso pixels inside the head disc, every 2nd frame; S02 Dec 16 fault passed headseat) ; **blcollide.py every frame (rule 708)**: movers (held props, hands) vs set pieces and other bodies, bodies vs bodies, intended contacts listed in --ignore with a reason; 0 unlisted hits | 07 |
| 9 | Cloud stills (FAST=0) + lookcheck 26/28 judgeable rows + apicheck | verifier | 26/28 PASS before render (Dec 1 rule); **set-pixel detail on stills** (H1 numbers): edge >= .07, 32 px tile colour std >= 13 per shot ; **mute test (rule 712)**: each still/shot read with no sound tells in 1 s what happens and what is at stake; **NOTES.md** (rule 709): every owner note checked against the stills, result written per note | 07 |
| 9b | **HOOK MOTION PREVIEW (rule 696)**: render the first 8.1 s at preview quality (cloud or PC, any samples) and run `hookgate.py` (mvp-bridge research/yt-workflow-2026-12-18/tools/) | motion + camera | first-3 s picture-change mean >= 8.3 (Rick p10 of 35; Rick median 13.3; Reykjavik Dec 17 = 3.3) AND camera still % in 0-8.1 s <= 54 (Rick max; median 29; Reykjavik 62) AND longest dead camera rest <= 15 f (Rick max; Reykjavik 19; rule 707). Rick passes 31/35 (89 %; Codex T227 re-derived). FAIL = add ACTING (protagonist doing a physical task from frame 0, reactions, >= 3 eased camera beats in 0-3 s), never shake/zoom jolts (697) | K |
| 10 | Render: check PC status first; PC chain (WMI, hidden, GPU_FREE marker) when it is ON, the CLOUD recipe in section D when it is OFF; switch to the PC if it comes on | render | start guarantee: first frames within 10 min | 07/08 |
| 11 | Mix: genre step -> plan -> SFX EDL from the render -> sfxsync -> rickmix2 | sound | GAPCHECK, SFXDENSITY >= 18, -14 LUFS, VO/bed ~20 dB; **bed level range p5-p95 8-14.5 dB** and **strong onsets 6.5-8 per 10 s** (gap-audit audscore; Reykjavik v2c 5.5 dB / 13.6 FAIL) | 06 |
| 12 | Assemble (per-video ST/DISS/END; NOT the pilot defaults) -> captions -> mux with ffmpeg (asm7 drops audio) | assembly | 55-70 s; captions 567; AAC 320k; **caption stroke ~3.8-4.6 px at 540 wide** (pilot 7.5 = 2x Rick) | 05/07 |
| 13 | Verifier swarm on the finished render + owner's-eye pass; re-render only for render-level criticals (365) | verifiers | criticals closed ; verifier prompts carry only render + Rick frames + rule text, no builder notes (699); hookgate re-run on the final (696); every failing number fixed at its cause and looked at on a 0.5 s strip beside Rick (697) ; **rickcam.py (rule 706)**: every whole-video camera/motion/grade metric inside Rick min..max of 35 (10 % margin), warnings outside p10..p90 reviewed by eye | 07 |
| 14 | Gate 2: the owner approves THIS video -> schedule (YT 4 PM, TikTok 6 PM, IG/FB 7 PM CT, Pinterest last) | coordinator | owner's yes in words | 07 |
| 15 | Doc loop: rules backup + gap-report entry + guide addendum version + change report + memory | builder | append/version only ; any NEW automatic check is run on >= 7 Rick videos first and its Rick pass rate written in its header (698); approved shots/sets LOCKED with sha, fixes touch only named objects (701) ; **mistake-to-check loop (rule 709)**: each new owner note goes into NOTES.md and, if measurable, becomes a coded check calibrated on Rick (698) and a section J never-again line | 07 |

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
- J updated Dec 16 ~21:15Z, 7 bridge answers (outbox 20261216-*_T19x/T20x_R1.md):
  * Light (T197 codex, 49 Rick frames; T202 AG census): per-class targets mean luma D .51 / I .37 / N .25; pixels >90 % luma D 2.6 % / I 1.0 % / N 0.2 %; shadow <25 % luma D 11 % / I 40 % / N 62 %. Rick = ONE directional hard key (side/45 deg or window) + fill ~1/4, warm key vs cool slate shadows, motivated practicals that actually emit, deep shadow pockets, crisp cast+contact shadows, painted clouds + horizon haze outdoors. Ours: front/ceiling floods, monochrome warm or cool, lifted muddy shadows, unlit windows/candles. GATE 5 adds: per-class luma and >90 % share within Rick's range; interior shadow share >= 25 %.
  * Loudness (T198 codex, loudcheck.py in bridge work/T198): Rick 3 s short-term -16.1..-12.0 LUFS, central 80 % within 2.0 LU; integrated -14.1; true peak ~-2 dBTP. GATE 10 = loudcheck exit 0.
  * Hands/props/pulls (T199 AG, 12 shots): mitten OVER the prop edge 11/12 (only a wide sheet facing camera covers the hand); props rigid, never bend; lever/pull = 2 f snap onto handle, 2 f pull, 6-10 f hold, 2-4 f release; saw ~8 f half-stroke; machine output = whole rigid card sliding out of a slot lip over ~10 f or a 2 f burst, NEVER a fade/pop. Gates 2 and 7 use these numbers (owner 18 s pull, 21 s paper pop).
  * Sets (T194 codex numeric + T203 AG): strong edges equal to Rick; our local colour variance -41 %, weak-edge density -16 %, bare area 55 % vs 30 %; props per frame 6 vs 12 (MID 1 vs 4, FAR 2 vs 4); fg edge occluder 33 % vs 78 %. Fix = low-contrast coherent variation (seams, joints, weathering, grain) + mid/far dressing; NOT global sharpening. Dressing checklists (10 interior / 10 street types) in T203.
  * Staging over time (T204 AG, 29 Rick shots): ~2.1 shots per sentence (mean 2.07 s); camera height eye 72 % / high 17 % / low 10 %; facing 3/4 45 %, front 28 %, back 0 %; 62 % of shots have ZERO characters moving, 31 % one, 7 % two+ -> freeze the cast, move the camera or one hero prop; fg occluder 48 %; every narrated noun/verb on screen within 0.5 s. CORRECTION: the cloud census "low camera 45 %" disagrees with T204 (10 %) -> low-camera rule downgraded to [uncertain]; use eye height by default.
- H/J updated Dec 16 ~21:17Z: full v3 rickcheck = same 4 FAIL as v1 (tex 8.0, p2 .082, hard cuts 4.2/10 s, dark frames 4.5 %). TEXTURE cause found (handoff/2026-12-16_gaps/research/texture_fail_v3.md): NOT samples (16 vs 64 spp identical) and only partly encode; it is fine 1-3 px grey grain in scanned sea, snow, facade and ship textures, where Rick has larger-scale colour variation (agrees with T194). Step 6 gate: scale scans up 2-3x / soften bump ~50 % / calm sea normals / smooth snow; rickcheck tex <= 5.7 on a 1080 test frame per set.
- J item 4 (face/body glitches) updated Dec 16 ~21:21Z: ROOT CAUSE for several owner "face glitching" notes = assembly dissolves. asm_full.py DISS (7 joins x 6 f) overlays two shots' faces/bodies as see-through ghosts (v3 at ~5.9, 17.8, 38.9, 42.1, 50.3 s; strip handoff/2026-12-16_gaps/research/v3_dissolve_ghosts.jpg). GATE 4b: dissolves only on a narrated time jump (655, 9 f), max 1-2 per video, and no face/body may overlap another across the dissolve (check the mid-frame); every other join = hard cut or camera move. GATE 4c: no 1-3 f exposure dip at joins or light ramps (v3 ~30.0 s night room flicker): per-frame luma must not drop > 15 % and recover within 3 f.
- Hard-cut rate note: automatic cut detectors undercount Rick badly (#12 visibly ~35 cuts, detectors 1-16), so "hard cuts per 10 s" FAIL is weak evidence; what IS clear: ours 85 % of cuts change the whole palette (new location/light each shot) vs Rick ~50 % median; Rick strings 3-6 shots in one location (#12 office) or moves the camera continuously through one connected set (#34 first 6 s: chop -> tilt to blimp -> drop -> crane to wide = 1 take). Step 3 plan: group beats by location, >= 3 consecutive shots per location, location changes <= ~2.5 per 10 s.
- J items 1, 3, 6 updated Dec 16 ~21:22Z (bridge T196, T201, T205, T206, T208):
  * Arms (AG T196, 8 shots, 12+ chars of #34/#35): zero slots/sockets/sleeves; arm = uniform round-capped near-black stroke ~1.7 % of body height (torso outline ~1.0 %, head outline ~1.4 %), root capped 15-30 px (at 1080) INSIDE the upper chest fill, crossing over a closed, unbroken torso outline; near arm in front of torso, far arm behind, swapping as yaw passes profile. Two measurers agree on: no slots, round caps, closed torso outline, outline scales with body height. They differ on arm/outline ratio (cloud 1-1.3x, AG 1.6-1.8x): use ~1.5x [guidance].
  * Pull (AG T206 on #35 18.4-20.1 s): pulling arm stays <= 0.32 body height long with 140-155 deg elbow; never stretch the arm to reach; step or lean in instead (ours stretched to ~0.7 body height). Walk-pull: torso leans 8-10 deg; standing pull: feet planted, 0-5 deg torso shift, 2 f hand snap, ~5 f smooth pull, 6 f hold; free arm bent 100-150 deg, never hanging straight.
  * Kids (AG T206 on #06; codex T201 on #34/#35): groups never move together; one acts over 4-5 f while the others hold >= 18 f and react 2-3 f later; background figures hold with ZERO idle bounce (0 px over 12 f); face swaps every 4-8 f carry the life; standing legs straight 165-180 deg (no bow legs); startle hop 0.08-0.12 HW; walk bounce 0.12-0.16 HW at ~11 f per step.
  * Cadence (codex T208, frame-diff in boxes): Rick 11.5 % held transitions vs ours 25.5 %; 1 f bursts 10 % vs ours 36 %. WEAK: Rick windows include camera motion, which hides holds; use only as "sustain primary pulls/walks >= 20 f; don't chop them into snaps".
  * Staging checker (codex T205, bridge work/T205 staging_check.py, 3 tests pass): use it at step 3 with targets re-set by T204: low camera <= 20 % (not 35 %), 3/4-or-profile >= 45 %, task-with-prop >= 60 %, fg occluder >= 40 %, parked props 0.
- CORRECTION Dec 16 ~21:55Z (texture): test renders show rickcheck tex barely moves when set scans are softened (8.98 -> 8.34) and does not move when paving is calmed (8.95, though it looks closer to Rick). tex is NOT a usable set gate. Replace the "rickcheck tex <= 5.7" step 6 gate with codex T212 setcheck (weak edges, colour variance, smooth area) + blind look. Ground recipe: ~2.5x larger paving, bump ~0.3, joints half contrast, edge density >= .05 (handoff/2026-12-16_gaps/research/texture_fail_v3.md + S04_ground_calm_A_vs_B.jpg).
- J/H updated Dec 16 ~21:50Z (bridge T209-T212):
  * CORRECTION to gate 4b (AG T209, #12/#24/#35): Rick DOES dissolve. In #12, 40 % of transitions are dissolves; in #35, 22 %; in #24, none. He dissolves for time skips/montages and jumps to a non-adjacent set. He uses camera moves through "portals" (doorways, car window, aerial to street) for neighbouring spaces, and hard cuts for action ping-pong. Gate 4b is now: dissolve only on a time skip or a non-adjacent location jump, and the two shots' faces/bodies must not overlap at the mid-frame (our v3 ghosts failed this, not the dissolve itself). Locations: 7-12 location visits across 4-6 reusable sets, 1-2 hero hubs revisited 2-3x, 2.3-3.7 shots per visit (1-2 for travel/reaction beats, 3-8 for hubs).
  * Blacks (codex T210, per-class luma CDF): our p2 FAIL comes from dark AREAS, not ink (ink is < 0.5 % of our dark pixels). DAY: our shadows are too dark across the board (p10 .10 vs Rick .24, p25 .20 vs .35, p50 .32 vs .49) -> raise day fill/sky bounce. NIGHT: far too dark (p50 .08 vs .18, p90 .25 vs .50) -> lift night ambient about 1 stop, brighten moon/practicals. INTERIOR: p10-p90 already match Rick; only the extremes differ. This overrides AG T202's eye-judged "lifted muddy shadows" for day and night. Interior over-brightness remains a highlight problem (blown >90 % share), not a shadow one.
  * Texture (AG T211): our macro sizes already match Rick (planks ~.45 HW, stones .45-.75 HW, slabs .6-1 HW). The gap is micro-grain under .05 HW (scan speckle on facades, wallpaper, plaza) and sea wavelets under .15 HW. Rules: no speckle maps; broad tonal patches .2-.6 HW; dark seams .03-.06 HW; water as a smooth gradient with .5-1 HW reflections; flat white snow gets .5-1.5 HW soft blue-grey variation.
  * setcheck (codex T212, bridge work/T212/setcheck.py, Rick bands from 40 frames): the combined gate rejects 4/6 real Rick frames, so use it per metric as a diagnostic only, not as a release gate. Our worst frames are 14 s, 26 s and 50 s (tex / RGB variance high) and 20 s and 44 s (too smooth, under Rick's weak-edge p10).
- J/H updated Dec 16 ~22:15Z (bridge T213-T215):
  * Skies/night (AG T213, 8 Rick frames). DAY sky: medium cobalt/steel-blue at the top, fading to milky cream at the horizon. Our v3 sky top is a steep dark navy, darker than the brick. Soft white clouds with blue-grey undersides cover 15-75 % of open sky (ours 0 %). Distant buildings and hills get pale lavender haze (ours: hard white outlined hill card). Day shadows are cool blue-violet at ~25-35 % brightness, not brown-grey. NIGHT: sky top slate-navy, brightening to a misty horizon band; unlit ground stays mid-dark, never crushed. Every night shot has motivated practicals. Brightness order: lamp/headlight cores > lit windows > faces > lit road > unlit facades/sky top. Cool rim light on hats and heads.
  * GATE 4b tool (codex T214 joincheck.py, PC bridge work/T214): ghost score at each dissolve mid-frame = shared dark endpoint edges / edge union in the central 60 %. FAIL > 0.35 (Rick max .346 over 15 dissolves). Exposure-dip FAIL = > 15 % drop that recovers within 3 f with no cut. Run it on every assembled cut.
  * GATE 5 tool (codex T215 lumaclass.py, PC bridge work/T215): pass an explicit shot class list (auto-classify misses day frames). The class-mean bands are broad, so also hold p50 within +-.08 of Rick's per-class p50 (D .49, I .38, N .18) and use T210 p10/p25 for day.
- Section I/J lessons from the capture thread, Dec 16 ~22:25Z (v4 motion pass reviewfix_motion.py, mvp-media f0d9k3 9b97f89):
  1. Upstream FAST keyframe inserts leave fcurve key arrays UNSORTED. Blender then evaluates the keys out of order, and later insert/REPLACE calls hit the wrong keys. Every keying pass must call fc.update() before it inserts, or pin values per frame.
  2. Held props use the draw order body > arm > prop > hand dot. The prop is moved toward the camera, in front of every arm point and scale-compensated, and the mittens sit on its outer edges. The armclear FIX must not run after this step.
  3. Ensemble beats: a slide becomes a 3 f snap plus a hold. Characters react 2-3 f apart, never on the same frame. The head NOISE idle bounce is muted on any character that is not acting.
  4. Set scale must allow Rick reach. A prop handle must be reachable with the arm <= 0.32 body height, so place the handle at shoulder or chest height of the character using it. v4 18 s: the lever knob sits at ~1.7 m on a 1.1 m printer, giving 0.75 reach. GATE (step 5): every grip target is within 0.32 BH of the shoulder at its key pose.
- J items 1, 3, 4 DEFAULT CODE (faces thread, Dec 16 ~22:55Z; gap AU.35/AU.35a). Every build runs, after all motion/sets/camera passes, mvp-media ygfz4h gap-audit/kit/face2/:
  (a) `headseat.py` CHECK as the LAST gate before render (v3 S11 head re-floated after the rest chain; FIX re-seats it).
  (b) `facefront.py` (FF_SHOTS = the blend's shots): face card >= .02 m in front of the torso card in camera depth. Otherwise the torso veils the face, which caused the 36/37 s "glitch". FF_MAX .15.
  (c) `v4ink.py` LAST, DEFAULT = **b730401f**: arms id 14 with no band ring or cut-out (no sockets), legs the same (no bottom-outline notches), arm bevel x.85, ink adults x.30, kids x.24 (kids = kind or |scale| < .85). Widths from AG T250 + Codex T251 (both measurers): arm stroke 1.7 % > torso outline 1.0 % of body height, head 1.4 %. Gate: Codex inkgauge.py (bridge work/T251) PASS bands head .98-1.82 / torso .70-1.30 / arm 1.19-2.21 % body h. The v4 Reykjavik render shipped the older widths (15658738/80506adc) for consistency across cuts.
  Open: torso specular strip + cylinder gradient (Rick flat), jagged torso alpha (S17/S25), arm roots 12-15 % inside the torso width (AG T250).
- Step 3 (shot list) updated Dec 16 ~22:40Z (AG T216 on 16 sentences of #34/#35 + codex T217):
  * Prop use: 56 % of sentences use a prop on screen; 63 % have one in hand. Hands are empty and idle in <= 25 %, and only in wide or establishing shots.
  * Reactions and cues: a second character reacts in 56 %. A drawn or kinetic comic cue (sweat drop, steam, motion arc, sparks, shatter, sign stack) appears in 44 %.
  * Opening: the video opens mid-action on the premise prop within 0-3.5 s.
  * SHOT-LIST RULE: every sentence gets 1 concrete verb + 1 prop on screen within 0.5 s. Medium and close beats need a prop or a gesture.
  * GATE (step 3, before any build): run codex T217 staging_plan.py (PC bridge work\T217, `python staging_plan.py PLAN.json --fps 30`). It enforces 14 Rick gates from T204/T209/T216:
    - 3.5-6 shots per 10 s; 7-12 location visits; 2.3-3.7 shots per visit
    - eye camera >= 60 %; low <= 20 %; 3/4 or profile >= 45 %; back 0
    - prop used >= 60 %
    - no character moving in >= 50 % of shots; 2 or more moving in <= 10 %
    - foreground occluder >= 40 %
    - dissolves only with a reason and <= 40 %; no two consecutive wides
    Add per-sentence fields: reacting 2nd character (target >= 50 %) and comic cue (>= 40 %).
  - J item 3 add (AU.35b, AG T252): v4ink dfb72a7b V4MATTE=1 = char card specular 0 (Rick 0/9 shine strips). Painted bean16 gloss streak removal (BEAN16GLOSS=0 + bodycards regen) awaits the owner's card.
  - J item 4 add (AU.35c): idclose.py (ygfz4h 3a39738f) after v4ink on every build: IndexOB pin-holes made ink speckles on faces (43 s).
  - J item 3 add (Dec 17 01:15Z, OWNER CARD 01:05Z 'Yes, remove the streak'): body cards = render-test/rvk3/bodycards16c (ygfz4h 20dd4534; BEAN16GLOSS default 0, diffuse side gradient kept). Built blends: blender -b X.blend -P nogloss.py -- SAVE (before v4ink/idclose). Card dirs for restcards/new builds: bodycards16c, not 16b.
- Section I (v4 lessons from the lead thread), added Dec 17 ~02:30Z:
  1. JOINS: hard cuts by default. asm_full DISS is opt-in, per join. A dissolve is allowed only on a time or place jump (AG T209), and never with a face over a face at the mid-frame. Gate: codex T214 joincheck.py (ghost <= .35, no exposure dip) on every assembled cut.
  2. FACES: run idclose.py (ygfz4h 3a39738f) after v4ink on every build. It is the v4c default; it fixes the IndexOB pin-hole ink speckles on faces.
  3. FRAME STATE: every pass that calls scene.frame_set() must restore the original frame before saving the blend. Otherwise drivers and shapes are saved at the wrong frame, and characters render as ink smears.
  4. PACKING: never `git commit -a` after deleting part files (0a2e05e wiped the v3 packs). Pack through a blobless sparse clone (`git clone --filter=blob:none --sparse`), add only the named files, and check `git show --stat` before pushing.
  5. PC CHAINS: one job per chain script. A PowerShell variable collision ($b vs $B; PowerShell is case-insensitive) broke every job after the first. Use unique, descriptive variable names.
  6. RENDER DRIVER: on the PC GPU use pcrender_pc.py (5e01f8997), 17-30 s/f. pcrender_cloud.py forces CPU and runs ~175 s/f on the PC, so it is for cloud containers only.
- Gate list additions, Dec 17 ~02:30Z:
  * Step 5 (light): codex T215 lumaclass.py with an explicit D/I/N shot list. Hold per-class p50 within +-.08 of Rick (D .49, I .38, N .18).
  * Step 12 (assembly): T214 joincheck.py.
  * Step 3 (plan): T217 staging_plan.py.
- Sets updates (bridge T218/T219), Dec 17 ~02:30Z:
  * PROPS (AG T218): ours are 1-3 pristine primitives with 0 % or 5-8 % pillow bevels. Rick builds 5-10+ sub-part assemblies with tight 1-2 % chamfers, fasteners, stencil decals and 2-3 wear cues (rust drips, chipped edges, stains, bent flaps). Rick props carry NO character-style ink outline (ours: mailboxes ~0.4x char outline -> remove). Rules: hero prop >= 5 parts; bevel 1-2 % of width; 2-3 wear cues per close/medium prop; no prop outline.
  * BARE AREA (codex T219, bare_area.py): the eye-judged 55 % vs 30 % does NOT hold (median bare 22 % ours vs 23 % Rick). The real difference is that our empty areas are single big patches: largest connected bare region 10.5 % vs Rick 5.9 %. v3 20 s and 44 s exceed Rick's p90. Gate: bare <= 40 % and largest region <= 18 %. Break big floors and walls with mid-depth props, rugs, shadows or decals, rather than adding props everywhere.
- Light, day shadows, Dec 17 ~02:45Z (this thread's S04 test renders; handoff/2026-12-16_gaps/research/day_shadows_S04.md): raising world strength x2-3.5 leaves p10 at .11-.12 (Rick .24) and blows highlights (>90 % share 4 % -> 9-14 %). The dark tail is dark background ALBEDO (the galleon hull holds 88 % of the darkest 10 % of pixels), not missing fill. GATE step 6: background/mid-ground albedo luma >= .25. Add depth haze to far objects (15-35 % toward a pale sky colour at 20-60 m). Do NOT raise world fill to fix day shadows.
- Dec 17 ~02:55Z full v4 scored (handoff/2026-12-16_gaps/research/v4_scorecard.md):
  - rickcheck: 5 FAIL. Luma newly fails because interiors were darkened by 0.1-0.2 p50; several are now below Rick's interior .38.
  - Caption stroke regressed to 5.5 px (band 3.8-4.6).
  - Dissolve ghosts are gone; the ending passes gate 9.
  - LESSON: fix blown highlights by clamping the hot sources and surfaces, not by darkening the whole interior. GATE step 5: per-class p50 within +-.08 of Rick AND share of pixels >.90 within Rick's band (T215 lumaclass).
- Ergonomics (AG T220, 9 Rick frames):
  - Standing grips sit at 0.46-0.62 BH. Wall or overhead controls go up to 0.72-0.74 BH and are never above the head.
  - Shoulder-to-grip horizontal reach is 0.02-0.24 BH (median .17); only seated driving reaches .35.
  - Desks and counters sit at 0.39-0.48 BH; countertop machines at 0.64-0.71 BH. Giant machines put the operator on a platform so the rail is at ~0.52 BH.
  - Our 18 s: grip at 1.25 BH, table at .79 BH.
  - GATE step 5: grip height <= .74 BH, reach <= .25 BH, work surface .39-.48 BH. Replaces the earlier ".32 BH" wording; that was arm length.
- Kids ensembles (AG T222, #06/#13/#18):
  - At most 1/3 of kids move their body at once; idle bounce is 0.
  - Body reactions are staggered by 4-16 f and blinks by 4-8 f.
  - Kids stand in a tight, overlapping cluster at staggered depths, angled 15-45 deg toward each other or a shared prop, never spread out facing front.
  - Kid heads are .75-1.05x adult HW. Leg poses vary (A-stance, crouch), and at least one kid holds a prop.
  - Ours at 32 s: three figures spread across the room, all facing front, stiff parallel legs, no props.
- Dec 17 ~03:05Z, two decisions for Thursday:
  * INTERIOR EXPOSURE (render side, NOT a post grade). v4 over-darkened interiors, so the lead made v4b with a post Y-gamma lift. For future builds: target interior frame p50 luma .36-.40 (Rick T197/T210 .38) and pixels >.90 <= ~3 % in the render itself.
    - Clamp the hot sources first: ceiling/lamp emission, blown wallpaper or sofa albedo <= .8, and a per-light Max Bounces or light-path clamp.
    - Then set exposure or fill to reach p50 .36-.40. Prefer more fill (world or soft area lights at ~1/4 of the key) to more key or film exposure.
    - Check on one mid-frame per interior shot with T215 lumaclass.py before the full render.
    - A post grade is a last-resort review patch only.
  * CAPTION STROKE: KEEP rule 567 (.0072 W, 8 px at 1080). Measured at 1080 with bounded dark runs (handoff/2026-12-16_gaps/kit/stroke.py), v3 and v4 both give a median of 8 px (.0074 W), the same as Rick #35 (8 px). Rick #12 measures ~5 px and #24/#34 are lower; their strokes are softer and part of the stroke is lost to compression. A side-by-side crop (research/caption_stroke_ours_vs_rick.png) reads alike, including the soft drop shadow. The rickcheck cap_stroke_px540 value (v3 4.6, v4 5.5) runs the stroke into dark backgrounds below the glyphs, so it rose when v4 interiors got darker. Treat it as a weak metric and ignore it for gating.
- Dec 17 ~03:15Z, bridge T221 + T225:
  * DAY FILL (codex T221; 10 day frames of ours vs Rick, sun/shadow split):
    - Shadow luma .215 vs Rick .318; sun .517 vs .588.
    - Linear shadow/sun ratio .20 vs .28, which implies fill/sun .25 vs Rick .39.
    - About 56 % of the gap is fill; the rest is material/exposure.
    - Rick's day shadows are NEUTRAL-WARM (Lab b* +12.4), not blue. Ours are +4.7.
    - This overrides AG T213's eye-judged "cool violet day shadows". Keep day fill neutral to slightly warm.
    - Combined with this thread's S04 test (world x2 leaves p10 unchanged because of dark background albedo), the Thursday day recipe is:
      1. Fix dark mid/background albedo first (>= .25).
      2. Then world/sky fill x~1.4-1.6 at the same sun, or world x1.42 with sun x0.90.
      3. Check p25/p50 vs Rick (.35/.49) and >.90 share <= ~3 %.
  * BLIND v4 (AG T225, 12 frames): still 12/12 separable. Tells: sets 6, staging 2, light 2, characters 2; captions now match Rick 12/12 (were a tell in T193). Top remaining tells:
    1. Placeholder set items:
       - floating white orbs/spheres (2, 33, 53 s)
       - smooth beige/white mounds (2, 23, 38 s)
       - flat yellow window fills (23, 53 s)
       - untextured red booth (8, 43 s)
       - 3-cone Christmas tree + 2D gift decals (33 s)
       - blank brown monolith slabs behind the poster (58 s)
    2. Glossy plastic torso streak + stiff arms-down idle (13, 43 s). Owner already approved streak removal: bodycards16c / nogloss.py must be in the Thursday build.
    3. Flat front-facing lineups, sofa/table clipping (28 s), and cloned identical books (38 s).
    4. Crushed dark corner (18 s) and blown white desk/hat/boxes (48 s).
    5. Cloned props: SILD/FISKUR 4-oval crates, 3x identical 1944 charts.
    GATE step 6 adds:
    - no unexplained floating spheres;
    - no mound/slab primitives without texture or purpose;
    - windows show an interior or reflection, never a flat colour;
    - no prop cloned more than 2x in one frame.
- Dec 17 ~05:30Z, bridge T223 + T224:
  * LOUDNESS (codex T224, mix_full_v2f, T198 loudcheck):
    - PASS. Integrated -14.0 LUFS, true peak -2.9 dBTP, LRA 1.2.
    - All 3 s windows sit in Rick's band (-16.1..-12.0). The central 80 % spans 1.09 LU (Rick <= 2.0). No 1 s window is more than +3 LU over integrated.
    - The ending is borderline: 56.5-59.5 s measures -16.09 LUFS because the VO stops and only the low bed is left. Optional fix: +0.5 dB from 56.25 s.
    - The owner's "too loud / too quiet" note is answered for v2f.
    - GATE 10: loudcheck exit 0, and the last 3 s window >= -15.6 LUFS.
  * POP DETECTOR (codex T223): BLOCKED (the Codex host timed out; partial work\T223\popcheck.py does not run). Codex saw the S10 hand repositioning at 22.40-22.60 s of v3 (local frames 12-18) and a cut at 23.0 s. Re-queued as T226.

## K. WORKFLOW-VIDEO VERDICTS (Dec 19 2026; full table: mvp-bridge research/yt-workflow-2026-12-18/FINDINGS.md)
Three YouTube workflow videos on cloning RicksClips with Claude (WinkLore wE_JCZjTvrY, Mr Quad 3vUAv0Hx8js, Elves Work JtFWx0ZAYkw) and WinkLore's free skill (github WinkLore/ricksclips-style-shorts deb6f0e, MIT, code reviewed safe) were scored claim by claim against measured Rick data and tested on 35 Rick videos plus our Dec 17 Reykjavik final.
1. **Biggest supported finding: our opening is stiller than any Rick opening.** WinkLore's still-frame meter (quieto) reproduces on Rick (35 openings: 0.5 s p10/median 4.06/12.00 vs WinkLore's 4.17/12.04). Reykjavik 0-3.7 s scores 1.3-4.3 per window vs Rick median 12.7; camera still 62 % vs Rick max 54 %. After 3.7 s we are inside Rick's range. -> step 9b, rule 696.
2. **WinkLore's checks fail Rick himself as written** (quieto pass rule 2/35 openings, 0/35 videos; smooth_camera 0/35): their camera rule "one bell, no shakes, one 1-f accent" conflicts with Rick's compound takes, impact shakes and crash zooms (guide x.2). Not adopted as gates. -> rule 698 (calibrate every check on Rick).
3. **Metric gaming** (v3: Claude passed the motion check by adding shakes): fix the cause, never the number; pair every number with a look. -> rule 697.
4. Blind reviewer (v3) -> rule 699. Lock approved work, re-render only what changed (v1) -> rule 701. Turn/gesture needs a reason; check poses before curves (v3) -> rule 700.
5. Script/humour lessons were folded by the story thread (v6 step 1, H1-H12, rules 692-695).
6. Ignored (conflict with Rick or our locked rules): handheld drift, 1.5 s expression limit, music ducking 15 dB, ~3 SFX/s, grade from a favourite frame, WinkLore STYLE_NUMBERS (L50 >= 52, still 9-17 %), cylinder-wrapped clothes, free-voice drafts, 38-46 s retention-auditor length. Logged unverified: view/retention numbers, four-scale framing shares, crowd face variety.
7. Light check (labstats, 35 Rick): Reykjavik L50 38.0 vs Rick 48.4, chroma p90 39.8 vs 48.3, shadow area 34 % vs 23 %: confirms open fault 3 (light) and its rank; no new number.

## L. Audio amendment (Dec 19 2026, thread "Test ElevenLabs SFX and music"; appended, nothing above changed)
- Item 10 (Music): source is ElevenLabs Music (rule 702). Per cue 2 takes, KEYCHECK every take (>= 2/3 windows minor) before the mix; CC0 FreePD only as fallback. Log the licence line.
- Item 11 (SFX): mixer per rule 704 (peak 6 dB under VO, Haas 6 ms x0.3, auto-cap to >= 8.5 dB under VO in 400 ms), LP ~6 kHz (rule 705). Source: CC0 or ElevenLabs SFX (rule 703 proposed; owner OK pending). Code: mvp-bridge claude/project-thread-3laqh6 work/sfxtest-2026-12-19/round2/code/exp3.py.
- Step 11 gate adds: KEYCHECK PASS on every music take used; SFX event distance to Rick reported (Reykjavik v2f baseline 9.40; target <= 6.5).

## M. VIDEO 3 ADOPTION PASS (Dec 19 2026, owner: "adopt video 3 where applicable"; evidence mvp-bridge claude/project-thread-mqwli3 research/yt-workflow-2026-12-18/ tests_pc/checks_v8/)
| Video 3 item | Fate | How / evidence |
|---|---|---|
| Still-frame meter (quieto) | ADOPTED, recalibrated | hookgate.py (696, 707) and rickcam.py share-below-p10 metric (706). Rick thresholds from 35 videos agree with WinkLore's within 6 % |
| Smooth-camera test | ADAPTED (was IGNORED) | its raw rule fails Rick 35/35; rickcam.py keeps every metric (shakes, sudden zooms, multi-peak moves, moves, still %, dead rest) as per-minute counts inside Rick's min..max envelope. Rick 7/7 (cloud) + 5/5 (PC) pass; our Reykjavik final passes with no warnings |
| Dead camera <= 13 f | ADAPTED | hook only, <= 15 f (Rick max of 35 openings; Reykjavik 19 = FAIL, rule 707). Whole video: <= 74 f (Rick max) |
| Collision check every frame | ADOPTED (Blender port) | blcollide.py (708). First run, S10 v4c, 7 pairs: 2 intended mounts (lever pivot, screw through platen) -> --ignore; journal through printer torso f608, hands into press bed 582-588/654-668, journal into bed f640 = likely real faults [INFERRED] |
| Numbered notes list checked before showing; every mistake becomes a check | ADOPTED | NOTES.md per video + loop into section J (709) |
| "Ask what they do differently", not tweaks | ADOPTED | rule 710: after 2 failed tweak rounds, measure the difference against Rick frames before the next change |
| Lamps as real lights, shared finishing pass (motes in light, haze by distance) | ADOPTED | rule 711; agrees with guide (motivated volumetric cones; aerial haze in far shots) and fault 3 |
| Story-object photo check, reason for every turn, poses before curves, blind reviewer, lock approved work, metric gaming | ADOPTED in v7 | rules 697-701 |
| 1-second mute test (skill GATE row 24a) | ADOPTED | rule 712 |
| Gags anchored to words, fit script to voice | ADOPTED in v6 | H11, H12 |
| Crowd = one extra copied | PROPOSED [INFERRED], needs owner OK | v3 says Rick's uniformed extras are one character copied; not measured by us. Would also cut cast work |
| Face shade that moves with scene lights | TEST PROPOSED [INFERRED], needs owner OK | guide: faces keep bright highlights in dark shots; a moving shadow side is not measured on Rick. One still test before any adoption |
| Colour grade from a favourite frame (LUT) | ADAPTED | replaced by Rick's measured grade envelope in rickcam.py (L50, chroma p90, shadow area, highlights); Reykjavik passes the envelope, darker than Rick median (fault 3) |
| One bell per camera move, no shakes, one 1-f zoom accent | NOT ADOPTED (contradicts Rick) | Rick: compound takes, impact shakes, crash zooms (guide x.2); covered instead by rickcam's envelope |
| ~3 SFX per second; music ~20 LU under voice | NOT ADOPTED (contradicts Rick) | audio section L and rules 702-705 |
| Cylinder-wrapped clothes | NOT APPLICABLE | our bean bodies are 3D in Blender |
| STYLE_NUMBERS colour/still targets (L50 >= 52, still 9-17 %) | NOT ADOPTED (contradicts Rick) | Rick L50 median 48.4, still median 31-33 % |
- Update Dec 19 ~02:40Z (owner chose "test both on stills first"): crowd extras = one copied outfit with different faces MATCHES Rick (#22, #34) -> ADOPTED, rule 713, checked on the step-4 cast sheet; moving face shade does NOT match Rick (#04 46 s face even beside a lantern) -> REJECTED, rule 714. Evidence: mvp-bridge research/yt-workflow-2026-12-18/still_tests/.

## N. v9 = v8 + ALL SKILL TECHNICAL METHODS (Dec 19 2026 ~03:00Z, owner: "adopt all the technical things, such as characters have a body that rotates around its axis")
Rules 715-722 (RULES_ADDENDUM_715-722_2026-12-19.md). Gates: step 4 cast sheet shows door-turn body + camera-facing head (715, 716); step 8 still shows card-shaped + contact shadows, lamp halo and motes (717, 719); step 9 preview has a motivated body turn per multi-character scene and uses the action timing curve (715, 721); step 9b collision check on the SAME direction/.blend before the full render (718); Remotion path also runs blackdetect (722). Section M row "Cylinder-wrapped clothes: NOT APPLICABLE" is superseded by 715 (Blender bodies turn on their own axis; card bodies use the wrapped texture). Rick-contradicting items stay out (list in the addendum).
Samples (owner request): A = our Blender style + adoptions (PC, mvp-bridge research/yt-workflow-2026-12-18/sampleA/); B = skill style (Remotion) + our rules (sampleB/: hookgate PASS 13.8 / 37 % / 11 f; rickcam PASS, warns dark L50 20.8, C90 64.4, shadow 66 %, sudden zooms 16/min; collisions none in 450 f).
- Sample A final (Dec 19 08:45Z): hookgate PASS; rickcam FAIL (no crash zooms, too quiet: slow poster push). Gap BE.5.
- Dec 19 08:50Z: rule 716 REVISED (owner): head and face turn with the body (front/3-4/profile/back face views swapped by body yaw); camera-facing-only head dropped. Turned face2 views + profile/back cards are a to-do before the next video.
- Dec 19 09:00Z: 715/716 CLARIFIED by owner: the turn is 2D (flat card, sliding outfit texture, door narrowing, face card swaps); no 3D mesh rotation. Sample A's mesh yaw is wrong.

---
## V10. HOW A VIDEO IS BUILT NOW (lead, 2026-12-22, from the Lisbon run). Where this section and anything above differ, this section wins.
Status: written the night version 2 went to the owner. The owner has not commented on version 2 yet; their comments are added below as V10.6. Paths: MR = /mnt/project-files/mock-run-2026-12-19/.

### V10.1 Before anything is animated
| # | Step | Passes when |
|---|---|---|
| P1 | Script, story gate, one voice take, as in section C | as before |
| P2 | **Word times**: `lead/vo/wordsnap.py` on every new take (19 of 233 words were off in Lisbon) | 0 words off |
| P3 | **Idea pass** (MR/IDEA_PASS.md): each line gets a visual idea that is ours, at least one loose object with a consequence, one first-person moment, one thought picture where something is missing | ideacheck, no idea repeated back to back |
| P4 | **Mannerisms**: pick or invent one per line, by METHOD.md (track M), aimed at the person the line is about | 1 line in 3 may stay quiet |
| P5 | **Scene plan, every shot** (model: MR/plans_v2/SCENE_PLANS_v2.md): who stands how, what each hand does and when, face per word, where each head looks, what the camera shows, how the shot joins the next, frame numbers from the words | no blank cell; no building without it (owner, Dec 22) |
| P6 | **Plan checks**: scenepace, viewcheck, cutrate, bgdwell, beatcheck, and the zoom count over the WHOLE video | inside Rick's range: no view over 7 s (6 s if it starts in the first 15 s), 7+ views in the first 15 s, about 0-4 plain cuts a minute, at most 34 fast zooms (aim under 27) |

### V10.2 Building a scene group (one builder per place, 2-5 shots)
Order on every blend: `bl_facedir` > `bl_act` (faces, looks) > `bl_limbs` > `bl_queue` (crowds) > `bl_stance` > `bl_sideface` > `recard` > `bl_headseat` > `legfix.sh` > `limbfix.sh` > `bl_armrest` > `worn.py` (hats) > `foliage_pass.py` (outdoors) > light pass > `shadowfix.py` > camera > `embed_inputs.py` LAST.
Commands: MR/characters/v2/HOW_TO_RUN.md, motion/LIMBFIX_README.md. Scenes posed by hand on every frame skip limbfix and bl_armrest and run only the checks.
Rules that the owner's notes turned into law:
- On an angled body the far arm is hidden and the near arm is whole and in front. Arms are as thick as legs (.06 head widths).
- No two people stand alike. A door, lid, key or prop moves only while a hand holds it. Nothing appears from nowhere.
- A small action still moves the hips, the chest and the feet. When pushing, the legs are braced behind.
- Only the person a line is about looks at the action; people further back look elsewhere.
- No black line or finger above the mouth: it reads as a nose.
- No plain green balls for plants.

### V10.3 Release, shot by shot
1. Checks: `limbchecks.sh` (armlayer, armjump, movecheck, gripcheck, footlevel, selfmove, insertcheck, walkbounce), facedir, headjoin, propbirth, passthrough, standcheck, foliagecheck, stancevary, facefit, gazecheck, shadowfeet, seencheck, talkcheck. Nothing measured = NOT RUN, never a pass.
2. A moving preview with EVERY frame. The checker (never the builder) goes through all frames against the plan and against the owner's own words, and writes verify_v2/Sxx.md.
3. Render released shots only: PC or cloud pieces (render/cloud_farm). The checker looks at the finished clip again.
4. Join with the join tool (blends and whips, captions, sound; it refuses a clip without sound). Then the full-cut checks, all joins looked at, and sound re-synced to the final contacts.
5. The lead watches the whole cut with a fresh eye before the owner gets it. In Lisbon this still found a fault that three checks and two viewers had passed.

### V10.4 What goes to the owner
The video, a note-by-note list (done / not done / does a script catch it), and every fault we know of, written BEFORE the owner watches. A new complaint gets its own row in OWNER_ISSUE_CHECKS.md the same day, and a check that fails on the version they watched.

### V10.5 Running it
- 720x1280 at 4 samples for every version until the owner approves the acting; the 1440 render needs their OK.
- All threads share one 5-hour limit. Push every 20 minutes, keep released shots queued, and carry on by itself after the limit.
- A thread may send 120 messages a day. Put decisions on WORKBOARD.md and in the plan; send a message only to the thread that must act now.
- Time in Lisbon version 2: 02:31Z notes, 03:53Z first scene released, 07:34Z first full cut, 08:06Z passed. 75 minutes of that was the usage limit.

### V10.6 NOT READY FOR BATCHES YET (be honest about these)
1. The order in V10.2 is a list of separate scripts from several branches. It needs one command, one branch and one fixed version of each script.
2. The checks run as warnings. After the owner's verdict on version 2, those that agree with the owner become hard stops.
3. Most scene checks read the 3D scene, so they cannot be proven on Rick's videos. Some of their limits were set by eye.
4. "Does it look robotic", "is the face convincing", "does the lock look good" still need eyes. The same goes for sound: nobody on our side can listen.
5. Fast zooms: 36.5 a minute in version 2, Rick's highest is 34.2.
6. 2D people inside a tight 3D space (car, tram) is studied but not built.
7. The open rows of MR/PIPELINE_LESSONS.md.

## V11. SEARCH PROOF AND SUPPORTING DETAIL (Dec 22 2026, owner's message of 19:13Z, Parts 2, 7 and 8)
First issue, written while the final Lisbon video and the new mock-run videos are being made. A second update follows when both are finished. Files: vellorz/mvp-media branch claude/project-thread-fsb6xs, engine/searchproof/.

### V11.1 Step 0 in its new order. All of it before any voice take
| # | Step | Passes when |
|---|---|---|
| 0a | **Place check** against engine/searchproof/POSTED_PLACES.md and the shop list | never posted, poster exists |
| 0b | Story uniqueness gate, unchanged: "no SIMILAR hit: same protagonist-type + act + reveal in a video <= 90 s on any of 5 platforms; Rick told it = reject" | PASS file written |
| 0c | **Search evidence gate** (engine/searchproof/SEARCH_EVIDENCE_GATE.md, tool searchproof.py) | every row passes; what could not be read says NOT RUN |
| 0d | **Evidence shown to the owner** for every idea, rejected ones in one line | posted in the thread with links |

- Stories start from dated news and anniversaries, then a true story in one of our places is found for it. Not the other way round.
- Bring at least 4 ideas per video. On Dec 22, four of the first six were already told as Shorts or in many videos.
- YouTube, Google suggestions, Wikipedia and Google's daily trends now work from the cloud. TikTok and Instagram do not: they need the PC browser. Until they are checked the idea is CANDIDATE: script and sets yes, voice no.
- The first line, the title and the first caption words use the phrase people really type (for the balloon story "eclipse", not "Nantes").

### V11.2 Every action is supported (owner: "treat the idea behind it as a standard for every future render")
1. In the scene plan (V10.1 P5) each action gets a column "what it needs": the clothing, the prop, the handle, the thing that reacts. He rolls up sleeves: he has sleeves, they fold, they stay rolled in later shots.
2. If an object on that list isn't in the scene file, the shot isn't built.
3. Each shot gets one small detail of its own that nobody asked for: a mark that stays (flour, soot), a prop that behaves, somebody who reacts. It never covers a face or the poster, clips, or slows the shot.
4. Marks and clothes carry on from shot to shot until the story removes them.
Model: MR/plans_v3/FINAL_PLAN.md, sections A2 and B (column NEW).

### V11.3 New checks from the owner's Dec 22 notes: NOT PROVEN YET
Rows 56-65 in MR/OWNER_ISSUE_CHECKS.md: hipover, propprop, handinprop, curbfeet, gripzone, restarms, action needs, prop state, waivers need a name and frames, wear continuity. Until a row there says proven, treat it as a list for the eyes and don't report it as a passed check.

### V11.4 Characters speak their own lines (owner Dec 22 22:14Z; first voices approved Dec 23 00:50Z)
Every quoted line in the script is spoken by that character in their own voice; the narrator says the rest. Tools and steps: mock-run-2026-12-19/audio/character_voices/ (listen_test.md, RESUME_voices.md, APPROVED.md).
1. List every quoted line with its scene: place, light, the face and gesture on screen, the mood.
2. Cast from that scene first, then the type of person. Dry and close, narrator's pace and level. Never an echo, never a dark tone unless the scene is dark. Rejected by the owner: a solemn monk with chapel echo at a sunny shop door.
3. Many takes (creative_design_voice, the real line in the preview text), then cast json -> fitvoices.py -> castvo.py -> checkvoices.py. checkvoices.py FAILS if the narrator still speaks a quoted line.
4. Listening test (listen_test.md): a model that hears audio judges one clip at a time, with a known bad voice and the narrator as controls. Pass = no fault, 8 or more on two listens.
5. New voices go to the owner in the scene, one version only. Into a final only after their yes. No yes = the narrator-only mix.

V11.4 point 5, changed by the owner Dec 23 00:51Z: character voices are now the normal way for spoken dialogue in every video, at least as good as the approved Lisbon two, fitting the scene and stereotypical. A voice that passes point 4 goes into the mix without a separate yes; the owner hears it with the finished video. A line that does not pass stays with the narrator.
