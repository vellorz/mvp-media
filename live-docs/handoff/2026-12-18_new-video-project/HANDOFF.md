# HANDOFF: Rick-style cartoon video project (Dec 18 2026)

Written for a fresh project that carries on the video work from "Etsy Social Media Marketing". Only live rules are included. History and retired rules are left out on purpose. If a memory note or old doc contradicts this file, BUILD_ORDER_v5 and the owner's latest words win.

## 1. Where things are
Style docs (project files): /mnt/project-files/modern-vista-social/research/rick-style-spec/
- BUILD_ORDER_v5.md sha256 192d2f27 (57 KB). Newest vN wins. Sections: A locked style, B creative per video, C 15-step attack plan with gates, D render (PC or cloud), E cloud source pack, F AI video retired, G old faults, H ranked gaps, I cloud lessons, J owner review of Dec 16 with never-again gates.
- RESUME.md sha ca592650 (its last lines hold the newest hashes and thread pointers).
- rick-master-guide.md v2.100 sha b1770649. 05_gap-report.md latest entry BC.13 sha e8b6ac17. Both have checksummed older copies. Append and version only.
- Rulebook: mvp-media engine/cartoon-3d/RULES_CONSOLIDATED.md (branch claude/project-thread-1e8kd9 c840b04 holds rules 1-558; rules 559-691 are listed in RESUME.md and the gap report). RENDER_SPEC_v1.5.md and DEFAULT_BUILD steps live beside it.
- Rick reference videos: research/rick-style-spec/videos (01-25) and mvp-bridge reference/rick-new/full. Channel https://www.youtube.com/@RicksClips3000.
- Gap kit and scoring: handoff/2026-12-16_gaps/ (SCORING.md, kit/, RESUME_gap_thread.md, GAPS_RANKED.md, research/).

Repos (GitHub): vellorz/mvp-media (default branch main holds only a thin top level; work is on claude/project-thread-* branches). artemiyzakorchemnyy/mvp-bridge (Claude <-> Codex/Antigravity task bridge, scripts/resume-bridge.ps1 restarts it). vellorz/vellorz.
Branch map (all on vellorz/mvp-media):
| Area | Branch | Notes |
|---|---|---|
| Full Reykjavik build, cloud render code, chains | claude/project-thread-5kt6vs | tip b54eed9; render-test/rvk7/ has cloud_worker.sh, pcrender_cloud.py, pack_7r blends, asm_full.py, captions567, s27end.py |
| Faces, bodies, ink, headseat, nogloss | claude/project-thread-ygfz4h | v4ink b730401f, facefront, idclose 3a39738f, bodycards16c |
| Motion capture + generator | claude/project-thread-f0d9k3 | motion-capture/, reviewfix_motion 9a8c1d6 (HOLDSNAP), 149-span catalogue, resume order in memory note mvp-motion-capture-dec15 |
| Asset library | claude/project-thread-ajqd7l | asset-lib/, alib.place API |
| Camera | claude/project-thread-alpiq3 | camrick v16.1, camkick |
| Motion post-passes | claude/project-thread-7vfm7p | sitfix, eyeline, leverfix |
| Narrator tools | claude/project-thread-y5yn2m | tools/narrator, rickvo.sh |
| Sets | yzrarr (v5sets c2960726), tkrtgf (rule 604 bb14941) | |
| Music/SFX | files in handoff/2026-12-15_music/full/ | mix_full_v2f.wav, rickmix2, loudcheck from bridge T198 |
Cloud source pack and the full v4/v5 blends: 5kt6vs render-test/rvk7/pack_7r/ (blobless sparse clone only; the main .git is about 30 GB; never `git commit -a` after deleting part files).
Narrator: handoff/2026-12-09_narrator/rickvo.sh.
Reykjavik deliverables: handoff/2026-12-16_full/final/ (v5b = last approved, posted Dec 17). Project file storage was at 9.5/10 GB; clean before adding anything big and never store frames there.

## 2. Locked style in one paragraph (details: BUILD_ORDER A)
Blender 4.2 Cycles 3D world with flat 2D face cards swapped on single frames (talking mouth every 1-3 f, holds 2-16 f), Rick bean bodies with thin round-capped stick limbs rooted on the body outline (no slots or sockets), ink 0.6*sqrt(head width px) capped at 12 px, kids thinner (x.37, adults x.45). Body motion: comedic beats snap in 1 f, reaches and strokes move smoothly over 3-6 f, 1.5-2.5 pose changes per second, no procedural idle noise. Semi-real sets with no ink, warm key and cool fill, painterly skies, foreground occluders, several locations per video. Camera moves through holds (push, pull, pan, tilt, dives that end more than 3 f before a cut). About 2 shots per sentence, one join style per video, hard cuts on earning words, dissolves only for time or place jumps. Captions Poppins Bold one word per card (rule 567, stroke about 8 px at 1080). Music minor CC0 cues swapped on narration turns, VO about 20 dB over the bed, SFX on every contact, -14 LUFS.
AI-generated video clips are retired as a method (owner rejected them Dec 16). Rick is Blender 3D at 30 fps.

## 3. Build method
Follow BUILD_ORDER_v5 section C steps 0-15 in order, each with its gate. In short: re-read docs and list hashes, script gate, one VO take through rickvo.sh, shot plan from words, cast sheet (new faces/costumes need an owner yes/no sheet), sets with 330 reference sheets and blockprobe, blocking and actions, post-pass chain, clipgate/framecheck/torso-over-face/faceclear gates, stills with lookcheck 26/28 and apicheck, render, mix, assemble, verifier swarm, Gate 2, doc loop. Before any render, check the PC; if it is on, use it.

## 4. Open faults (from the Dec 17 v5b state, ranked by distance from Rick)
1. Sets: orbs, grey mounds, flat yellow windows, slabs, identical books and cloned crates make the blind test separable 12/12 (sets is the top tell). Local colour variance is 41 % lower than Rick, props per frame 6 vs 12, foreground occluders 33 % vs 78 %. Fix = detailpass, more mid and far props, coherent low-contrast surface detail (BUILD_ORDER H and BC.10-13).
2. Staging: Rick has a task verb with a prop in 69 % of shots (ours 8 %), 3/4 or profile >= 45 %, most shots hold the cast still and move one character. Use the staging checker (bridge work/T205) at step 3.
3. Light: day shadows too dark (raise background albedo to >= 0.25, then world fill x1.4-1.6, neutral-warm shadows). Interiors should reach p50 0.36-0.40 in the render itself (v4b needed a post gamma lift). Clamp hot sources, fill about 1/4 key, run lumaclass per shot. Exposure is the wrong knob.
4. Sky and night recipe: cloud sky on every exterior; night exteriors need MODE=night and nightxcomp (rickfinish after nofs blows night frames white).
5. Motion: S10 hand pop near 22 s (f678), S09 lever too high, S06 arm over chin, pull anticipation and follow-through, kids that loop idles. Thursday drop-in: capture reviewfix_motion HOLDSNAP on all shots (fixed 39 slides and 70 pops).
6. Faces and bodies: torso gloss streak removed (nogloss), kid ink widths (v4ink), 3/4 heads do not foreshorten enough (eye spacing 93 % vs Rick about 75 %).
7. Audio: mix_full_v2f passed loudness; keep the bed range p5-p95 8-14.5 dB and 6.5-8 strong onsets per 10 s; 150-250 ms duck release and drop-out timing from Codex T180 are still open.
8. Process: asm_full uses hard cuts by default (DISS is opt-in, dissolves only on time or place jumps). Remaining minor: snow on a sunny harbour, ghost crossfade 25 s, edge crops, rule 306 and rule 327 have no coded check yet.
Never-again gates from the owner's Dec 16 review are in BUILD_ORDER section J: armroot, prop-hand intersection, ink thickness, ink spike diff, light clipping, no prop pop-in, contact probe, final 60 f poster corners, short-term loudness.

## 5. Next steps (in order)
1. Owner says go. First thread re-reads BUILD_ORDER_v5 and RESUME.md, lists hashes, checks PC status and D: free space.
2. Pick the next story (trend-led, sourced facts, a poster from the shop) and run steps 1-3 of the attack plan.
3. Fix the weakest areas (sets, staging, light) on a short test shot first, scored against Rick with the gap kit, before spending a full render.
4. Build and render with the full gated chain. Run the verifier swarm and owner's-eye pass, then hand the finished video and a draft post text to the owner for Gate 2.
5. After Gate 2, the scheduling thread in "Etsy Social Media Marketing" posts it (YouTube 4 PM, TikTok 6 PM, Instagram and Facebook 7 PM CT, Pinterest last). Copy the approved file into mvp-media uploads/ and the project files.
6. Doc loop after every render and review.

## 6. Environment facts
- PC: DESKTOP-J4S6HTO (RTX 3070), reached through Remote Control. Never call it asleep; "parked" means idle. C: is full: never write there. D: only, above 200 GB free. GPU capped at 170 W (resets on reboot; check). Jobs run as detached hidden chains via WMI; a parked session must never stall the GPU. Render start guarantee applies.
- Bridge: mvp-bridge has two workers, Codex (ChatGPT) and Antigravity, for second-measurer research and blind judging. Codex task ids are allocated by one thread only.
- Cloud fallback render numbers: 1080x1920 busy shots 24-28 s/f, simple 12-16 s/f, one Blender per container (10-11 GB), about 60 f ranges across worker threads (cloud_worker.sh, ASSIGN.md), 2 h background tasks plus send_later wakes, x264 crf 14, push only mp4s.
- Hermes is context only; do not edit it live.
- Stills are shared as an Artifact page.

## 7. What stays in the old project
Posting and scheduling (Buffer, Metricool, YouTube API, Pinterest in Chrome on the PC), weekly research runs, shop and SEO work, scheduled triggers (currently disabled).
