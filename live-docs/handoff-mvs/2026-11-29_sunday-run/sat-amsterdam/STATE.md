# Amsterdam (Sinterklaas steamboat, poster 0200) - STATE
Updated 2026-12-04 05:00Z by thread "Build Amsterdam Sinterklaas video". Posts Sun Dec 6 (moved from Sat Dec 5 by owner). Not scheduled; Gate 2 needs the owner.

## Doc hashes read for this build (from research/rick-style-spec/RESUME.md, last entry 2026-12-02 7:10 AM CT)
- Guide v1.53 sha256 7d8a812a339e5fa6fb123c4ea79a321db808e8362dc386eabad7f1f96a8305f7
- Gap report (entry AE) sha256 383adbcb0db38f8a3dd3976cef735c1fd6624c669796723e91ac7c179165c988
- RULES_CONSOLIDATED.md (through 448) sha256 eb4e219863d962fba137c167a7e5fc637f4b4bbc21227cb767e9e51542201b9e (mvp-media claude/project-thread-idjjf0 455227e)
- Task prompts section AW: sunday 91e37b9a843eebf43540341abaf4c63963c7edd8ba68cc6db124857fb81d3fd7, thursday b092463ef361f2e0d4ecde2a51c8c8e47135097482cbd40907a5fdb67f238d6e
- Lookcheck checker: mvp-media claude/project-thread-a76lkz 3fa403b (+ lookcheck_mask overlay)

## Current round
ON HOLD (owner Dec 3 22:03Z via coordinator: weekly usage 80 %, the one video before Sunday's refresh is Stockholm; no Amsterdam rework until the owner decides and budget allows).
ams3 PC re-render DONE (clips pushed a58a196, render-test/ams3/clips). Master v3 post: half a done (/root/ams/final/a3.mp4, 970 f); half b running when put on hold (cloud only, /root/ams/final/post4.sh).

## Owner's Lyon notes (Dec 3 21:53Z) applied to Amsterdam: fails 3 of 4
- Bowed legs: pass (straight tubes), but legs mostly stand still, not expressive.
- Long/still scenes: FAIL. 18 shots, avg 3.6 s; S04 5.4, S16 5.3, S17 5.1, S10 4.9, S18 4.6, S08 4.3, S14 4.3 s. Kinetic v2: move 67 % (Rick 85), fast 8.7 % (12-25), longest still 3.2 s.
- Drone camera instead of cuts: FAIL. 14 of 17 joins are hard cuts (only whip into S04, portal S08, whip inside S16 carry the camera).
- Same few people: FAIL. Teacher in 7 shots, same two friends in S05/S14/S15, most scenes 2-5 people, few props.
Rules 472-477 (research/rick-style-spec/new-analysis-11-lyon-owner-review/RULES_472-477_APPENDED.md) now set the targets: drone joins >=75 %, scenes 1.5-2.5 s, >=14 people / 24 extras / 40 props, human-scale city, straight standing legs. Rework = new shot list with drone-style continuous camera, shorter shots (~2 s), crowds/props, expressive legs, then full re-render (~1 day build + ~6 h PC).

## OWNER DECISION (Dec 3 22:07Z, "The others should do a full rebuild")
Amsterdam gets a FULL REBUILD under rules 472-478 (not v3 as is). Stay paused until after Sunday's usage refresh (Stockholm has priority). v3 is superseded; keep it only as reference.

## Next step (resume, after Sunday's refresh)
Full rebuild: re-read RESUME/rulebook (472-478 + Lyon owner-review pack research/rick-style-spec/new-analysis-11-lyon-owner-review/), new shot list (drone joins >=75 %, scenes 1.5-2.5 s, >=14 people / 24 extras / 40 props, human-scale city, straight standing legs, expressive free limbs), same VO/mix unless a rule says otherwise, style frames to the lookcheck target, PC chain render (PC_JOB_CHAIN.md, PortableGit push), post, all checks, Gate 2.

ALSO APPLY (owner Dec 3 23:09Z, "make sure the videos being designed now pick these findings up"): Antigravity T001 2D/3D findings, rules 481+ (read the latest rulebook when resuming): real 3D sets; flat 2D character cards inside the 3D world that turn to face the camera up to ~60 deg; hero, rigid and shiny props in 3D, thin items as cards; props passing in front of characters; reflections; hero-prop close-ups.

OWNER APPROVED Dec 4 04:56Z: fold ALL Antigravity findings T001-T006 into the rebuild. On resume read research/rick-style-spec/new-analysis-12-antigravity-2d3d-mix/README_FIRST.md and RENDER_SPEC_v2.0.md (rules through 515); build props or use free CC0 sources via the shared prop library D:\AI\prop-lab (licence log) when quality matches.

RULE 516 (owner Dec 4 04:57Z): each video builds the props it needs from the current asset inventory first; new assets (built or free sources) only for gaps. Rules now run through 516.

RULES 481-487 + 489-492 (idjjf0 8619145, guidance grade, owner rules win; texts research/rick-style-spec/new-analysis-12-antigravity-2d3d-mix/): cards in the depth buffer, billboard limits, prop split, props in depth, backdrop per setting, shadow tier, optical DOF; amendments: cards camera-facing and lit, set/backdrop, shadow mode per scene, distance-scaled ink.

RULE 488 (owner Dec 3): before Gate 2 run apicheck on the 2K style frames (--frames DIR) AND the 2K master instead of in-session verifier passes: `python3 engine/cartoon-3d/render/apicheck/apicheck.py --video MASTER.mp4 --n 24 --rules lookcheck_rows.json --label amsterdam --out out/` (mvp-media claude/project-thread-r3q5v0 8b281f3; pip install anthropic pillow; env MVP_CLAUDE_KEY, fresh session only; ~$0.25/run). Fix or explain every blocking FAIL; keep REPORT.md in this build folder.

## Old next step (superseded)
Owner decides: (a) v3 to Gate 2 as is, or (b) rework to the Lyon notes. For (a): if the cloud container still has /root/ams, run post4.sh (half b + concat + mux; drop the a3 line if a3.mp4 has 970 f), then lookcheck --stage gate2, flashcheck, kineticcheck, verifier recheck rows 13/17, eyepass S10/S16, hand off to the run lead. If the container is gone: rebuild the clip set = render-test/ams2/clips minus S10/S11/S16 + render-test/ams3/clips, and post_ams.py from mvp-media (source is in the cloud /root/cc/src only; copy to the repo before any container loss).

## Master v2 results (cloud /root/ams/final/ams2v2_2k.mp4, 1941 f; small preview ams2/ams2v2_small.mp4 here)
- lookcheck gate2 21/28 (FAIL 1, 7, 10, 19, 23, 27, 28). flashcheck PASS. propcheck PASS 0. kineticcheck 4 LOW (move 66.8 %, burst 8.7 %, p90 14.7, longest still 3.23 s; guidance).
- Fresh verifier 7/10: FAIL 11 (S01 no warm rim), 13 (S16 horse purple blob; kids' shadows read as starting on the cobbles), 17 (S11 soot ~50 f).
- Owner's-eye pass: S10 horse floats 27-31.5 s + jumps at 911->912 (old ridge_hop); S16 lamp cap behind the saint's mitre ~54.5 s.

## v3 fixes (blend sha 2f150d3f5344a050ff2f30e1e3dea04751caf28bb2156ed4058bf7975b47a762, mvp-media hipiwl 7a9f6d5 render-test/ams3)
- S10 ridge_hop rewritten: hooves land on ridges (36 contact frames), max 0.21 m/f, keys every frame.
- S11 soot puffs 12 f each with gaps.
- S16 + S10 horses: directional sun twin, blob removed (stills checked); C2_lamp3 hidden 1597-1648 only.
- propcheck on v3 blend PASS 0. Kids' S16 shadows checked: leg shadows do start at the feet on the deck, body shadow falls on the cobbles beyond the deck edge (geometry, not a fault).

## Where things are
- Style frames: final round r18 = 21/28 (owner said render Dec 2 01:26Z even below 26/28). Frames + LOOKCHECK in REFERENCE_SHEETS/style_frames_r18/; page https://claude.ai/artifact/6RXwPz37AEYrTJMCCfKrnK (v4).
- Render package: mvp-media claude/project-thread-hipiwl render-test/ams2 (package 49b7bfa, scripts ba7314d, blend sha 98f0e4506f056a385d968488c2743e08e72c1a30ee787b8782165c284192caf0). PC render DONE Dec 2: 12 shots GPU path (A/B vs CPU reference passed), 6 shots (S08 S11 S14 S15 S17 S18) CPU reference path; clips pushed 32ac2a8 (42 mp4). PC frames D:\AI\MVP-render\ams2\frames. GPU handed to Stockholm.
- Cloud post (grade + captions + mix /root/cc/audio/mix.wav) running into /root/ams/final/ams2_2k.mp4 (cloud container, not durable until copied here).
- Source: cloud /root/cc/src (scene_ams.py, shots_ams.py, cast_ams.py, lib.py, post_ams.py, stills_ams.py); style tools /root/ams/sty/tools.

## Open faults (all known, none hidden)
0. Not fixed in v3 (cost vs time before Dec 6): row 11 S01 rim; S16 sky banding / cloud edge / white spire in the sea; dad's dark box prop 52-53.5 s; caption scrim reads as a floating shadow; calendar "5" ~0.4 s; S15 whistle steam ~1 s; row 23 chroma bleed; row 27 temporal grain; kinetic LOWs.
1. Lookcheck row 7 outline width: 6 of 19 shots out of band (S01 shadow 6, S02 lit 10, S06 1/2.5, S09 shadow 3, S15a shadow 41, S16b lit 9).
2. Row 10 torso falloff: 12 of 19 shots outside 10-15 % (S01 8.0, S02 8.7, S04 23.8, S05 17.4, S06 8.2, S07 15.2, S09 5.7, S10 0.9, S12 25.6, S14 6.2, S15a 3.8, S16b 28.1).
3. Row 16: S06 fg blur 14.5 px at f/2.0 (band 6-14); video uses f/2.2, NOT re-measured.
4. Row 19 skin: S10 saint G/R 0.757 B/R 0.542 (moonlit, blue); S13 teach 0.971/0.909 (pale).
5. Row 28 legs: S01 16.7, S06 16.0, S17b mum 28.7 px per 200 px head (band 12-15; mum's skirt edge counted).
6. Row 6 passes on video; row 23 fails on Cr chroma bleed only (GOP fixed with -g 15).
7. All video checks ran on master v2 (above); rerun on v3.
8. Minor (r13 verifier): faint doubled lines inside friendB's trouser legs on zoom (S14).
9. GPU vs CPU path A/B: S18 p99.9 22 of 255 on GPU (visually identical); those 6 shots were rendered on the CPU path, so no effect on the master.
10. VO tempo deviation (FINDINGS F1): take E time-stretched 1.05 to reach 3.43 w/s; run lead noted it.

## PAUSED (owner Dec 6 2026 10:19Z, via coordinator)
Owner: pause Amsterdam; the Reykjavik thread is fixing Rick-style faults first; Amsterdam rebuilds on those fixes later.
- Stopped: the first ams4 full build (cloud, shots stage). No PC job was launched for ams4, so the GPU is free.
- Saved: mvp-media claude/project-thread-hipiwl 72ca5c5 render-test/ams4/ (sources, cast.json with the saint, licences, README with the prep steps).
- Kept: SHOTLIST_V4.md (25 scenes, saint option A decided). Resume = re-read the Reykjavik fixes, port ams4 onto the fixed engine, then build, armcheck, gate sheet, preview.
