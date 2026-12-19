# BUILD ORDER v1: how every video is built (Rick clone method). Dec 16 2026

Owner, Dec 16 01:25Z: "an identical 100 % copy of Rick". The style must NOT drift between videos. Each video still gets its own actions and transitions, but only inside Rick's rules. The owner delegated the method to us: there is no separate playbook. This file IS the attack plan. It sits inside the existing doc set and points into it.

**Precedence** (highest first): owner's newest words > this BUILD ORDER > RULES_CONSOLIDATED (tkrtgf; rule 690 is on y5yn2m) with the retirement lists 572/572a/604/650-654 > RENDER_SPEC > master guide (evidence) > older task-prompt sections.

**Versioning:** append-only. A change means writing BUILD_ORDER_v2.md, keeping v1, adding a RESUME line and a gap-report entry. Every builder lists this file's sha256 with the other doc hashes (rule 330).

**Section appendices** (steps, exact commands, shas, gates, Rick targets, open faults): `build-order/v1/01..08_*.md`. The numbers below refer to them.

---

## A. LOCKED STYLE: identical in every video, never "creatively" changed

Changing a locked item needs a new Rick measurement plus a gap-report entry, or the owner's words.

1. **Format.** Vertical 9:16, 30 fps, 55-70 s, Blender 4.2 Cycles. Master 1440x2560 when rendered on the owner's PC; 1080x1920 with the blend's own look when the PC is off and the cloud renders it (08). One resolution per video. One full-quality file goes to every platform.
2. **Script.** Beat table 173-179: hook in line 1, doubter, one person with a goal, escalations, turn, reveal at 70-90 %, payoff on the poster. It is gated before VO (323-325, 533). Pace is 3.4-4.1 words/s, measured after rickvo (01).
3. **Narrator.** ElevenLabs Aq10mIsYczmkxnkgtcvX "MVP Narrator (Rick-style)" on eleven_v4 with the tag `[energetic, playful storytelling]`. One take at a time, every take through `rickvo.sh` (690). Drew is retired.
4. **Captions.** Poppins Bold, one word per card, two only if both are 7 characters or fewer (567), at Rick's measured position (01 S7). captions567.py currently breaks 567: fix it before use.
5. **Cast.** Only traced Rick characters, role-correct outfits, never recoloured into another role (547/548/604(i)). Rick BEAN bodies (691, bean16), face2 cards with the owner-approved flat hair (ygfz4h bbd03a69 or later; NOT bbe12c42), 3D hats, depth16 last, off-centre mouths (333). Mouths move only on spoken lines (635), blink band 636, no white rim (479), skin colour never regraded (355). Cast sheet beside Rick frames before the build (329/330) (02).
6. **Sets.** Rick's newest semi-real tier: painted surface detail, no ink on sets, warm key / cool fill, haze, painterly sky, DOF mostly off (650-657). One hub per video built from a scene-kit preset. Finish with rickfinish_post per MODE (day/interior/night; night EXTERIORS need their own MODE), then storyprop, fgdress, propclear. Poster payoff: the whole poster with its border in frame, inside the payoff scene, never "on your wall" (03).
7. **Body motion.** Rick bodies HOLD, and the camera does most of the moving. Limbs SNAP 2-6 f between holds of 5-15+ f (snap median 2 f, inner hold median 4 f). The head leads the arms by 1-2 f. Turns are a 1-frame drawing swap, and props are held in one hand. Walks are sampled per walk by walkrig (seed/build/MOOD/jitter, bob lognormal), never one canned cycle. snaphold is the last arm/torso pass and headpass fit runs last. clipgate (CLIP/FLOAT/AIR/GRIP/JUMP/BOB) BLOCKS the render (692) (04).
8. **Camera.** Run camkick (5kt6vs copy, KICKMAX), then camrick v16.1, then framecheck (blocking) and CAMPOP. Targets: push 30-44 %, pull 11-18, pan 19-30, tilt 12-20, roll 3-12, push p90 +80-145 %, 11-13 moves per 10 s, moving ~90 % of frames, no handheld. Lead head p50 .22 W; a pair at .27/.66 (05).
9. **Joins.** One join style per video (655). A cut needs an earning word (533). 2.0-3.6 joins per 10 s (564). Hard cuts land -3..+4 f from the next sentence; turn words get the cut 3-6 f early (630). Narrated time jumps get a 9 f dissolve on the time word (655). No push-in on both sides of a join (306). At most 2 foreground wipes per 60 s. No SFX on plain cuts (05).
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
| 6 | Blocking + actions per beat (library or NEW move) | motion | rigcheck 0 faults; NEW moves have a preview sheet | 04 |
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

## E. CLOUD SOURCE PACK (export during a PC-on window; needed for the cloud fallback)

A full rebuild is NOT reproducible from git (AT.2). Base blends, cast libraries and packed textures live on the PC. Before shutdown the build thread must export a **cloud source pack** for future videos: the base blends with all images packed, the cast tar, face2cards/bodycards, the asset-lib blends and the kit snapshots, with sha256s. Put them in the git LFS or release assets of mvp-media, or in /mnt/project-files only if they fit under the 10 GB limit. Then a cloud session proves it with one cloud smoke build of a single shot from that pack. Without this pack, Thursday's run cannot build new videos.

## F. AI VIDEO ROUTE: NOT in production

The owner rejected raw AI clips on Dec 16 (morphing, texture bleed, face changes, join stutter). The tools stay documented as OPTIONAL appendices (keypose, posekey, facelock, KFLOCK plates, charmask, rickretime, post2d, leadtrack, facedrift). Production use needs ALL of:
- T187/T188 showing Rick's motion is AI, or that AI adds something Blender can't.
- One composited Rick-speed test shot that the owner passes by eye.
- No risk to the Blender video.

## G. Open faults to fix BEFORE Thursday's run (from the Dec 16 sweep; owners in brackets)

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

Sources: build-order/v1/01-08 (8-agent sweep of the repos at 5kt6vs a4ef81c, alpiq3 e965f76, ygfz4h, yzrarr a0f8bcd, ajqd7l 326862e, 7vfm7p, f0d9k3, tkrtgf b033b0e, plus project memory). Cross-checks pending: Codex T189 (motion/camera numbers vs Rick #34/#35) and T190 (cloud render code review), Antigravity T191 (locked list vs Rick) and T192 (cloud 1080 vs PC 2K by eye).
