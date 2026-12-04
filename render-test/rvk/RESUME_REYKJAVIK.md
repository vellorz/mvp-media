# RESUME: Reykjavik "Christmas book flood" (Wed Dec 9 video), PAUSED Dec 3 2026 ~22:10Z

Paused by owner (relayed 22:03Z): 80 % weekly usage, ship Stockholm first, pick Reykjavik back up after the Sunday refresh. GPU priority: never queue Reykjavik ahead of earlier videos.
Owner also said: use /anthropic-skills:grill-me for nuance questions, and give visual support (mock frames) when asking.

## Done
- Script gate all PASS (SCRIPT_GATE.md). VO final: audio/vo_final.wav 56.47 s, words.json; mix bed 11.0 dB / SCOOP +10 (pocket 10.9, 437 dip 24.0 dB at 41.36 s).
- Poster 0554 in poster/ (4096x6144); scene uses a 2048x3072 copy (tex/poster_reykjavik.png, rebuild with a resize).
- v1 scene (17 shots, END 1710) style round 1 = 5/28 (REFERENCE_SHEETS/style_frames_r1/LOOKCHECK.md). Round-2 fixes are in src_v2_paused/scene_rvk.py, but round 2 was killed: v1 is SUPERSEDED by the v2 redesign below (owner Lyon review 21:53Z).
- Cast: 6 new kinds generated (fishwife, postman, grandma, sailor, girl, teen) and straight legs regenerated for 10 kinds (cast.py LEGCURVE=10, F-walk knee flare 0.25). Textures: src_v2_paused/tex_cast_v2_new.tar (only the new files; extract into /root/cc/, older tex rebuilt by `SKIPEXIST=1 python3 cast.py`).

## Restore the cloud workdir
1. /root/cc/src <- src_v2_paused/*.py, cast.json, castx.sh; plus wed-salzburg/src and Stockholm sources for the shared engine (lib.py, motion_combos.json, dshadow, gags, maskbox_sth, maskmerge_sth, lc_mask, lookcheck.py from mvp-media a76lkz).
2. `tar xf tex_cast_v2_new.tar -C /root/cc`, then `SKIPEXIST=1 python3 cast.py` for the rest.
3. /root/cc/audio <- audio/; tex/poster_reykjavik.png <- resize of poster/0554.

## Next (v2, rules 472-477 from the Lyon review; text in research/rick-style-spec/new-analysis-11-lyon-owner-review/RULES_472-477_APPENDED.md)
1. Splice src_v2_paused/_rvk2_shots.py (28 shots R01-R28, drone design) into a new scene_rvk2.py with the CONNECTED town layout:
   - Rooms: A shop AX=0 (w 5.4, no back window); G print shop GX=12 (w 5.8); N living room NX=-12 (w 6.2, back window 'B' -1.6). Each front wall (y -3.2) gets a cut: A door x -1.7, G door x GX-1.9, N window at NX, z 0.9-2.3.
   - Lane V: VX=1.5, all V y shifted -6.15 (LANE_Y=-5.95). Host houses at VX-13.5, VX-1.5, VX+10.5 become facade cards with holes (new facRd/facRNd textures), no solid block. V ground box stops at y -3.25; stall y ~-3.85; tree y -4.6; EZY = 1.5-6.15.
   - Quay W: QUAY_TOP 0.42, fisherman at QY=-10.1.
   - Shot meta table drives SH, LENS (C1 32; C2/C6 28; others 30; R18 40), OUTDOOR, SUN_OF/SUNSPANS (V: R03 dusk, R06-09 day, R12-13 dusk, R20-22 day, R27-28 night; W: R04-05, R23-24), room maps (A R01,R02,R19; G R10,R11,R25,R26; N R14-R18), WHIP/WOUT, DRIFT 0 on drone-incoming shots, DOF, INKSC. Drone join: B's first camera key = A's last key, hard cut on matched pose. Relights R16 tree, R27 market. Key spots rx +-(w/2-0.25).
2. Update post_rvk / shotlist_rvk / music+mix cue points for 28 shots (VO timing unchanged).
3. Cast in scenes: >=14 featured, 24 extras, 40 props, no one in >35 % of shots (bookseller <=50 %), >=3 people per wide (rule 476). Use the 6 new kinds.
4. Measure and report to thread "Fold Lyon review into render rules": leg sagitta/splay/gap (473), drone-join share/velocity (474), scene lengths, still runs, pivots, tracking share (475), cast/prop counts (476), door/storey/street scale (477).
5. Cast + set reference sheets (329/330), limbcheck_v2 (470 limbs on ones), probes, style rounds to 26/28, owner's-eye pass.
6. PC render via the detached job chain (WMI), queued behind Stockholm and every earlier video; push to mvp-media claude/project-thread-tegld4; verifier handoff, Gate 2. Never schedule or post.

## v1 q1 lessons still apply
See project memory mvp-reykjavik-build.md (room() window bug, cylinder spin on object X only, _FURN names, blunt mountain gullies, sparks off faces, signcut).

## ALSO APPLY on resume: Antigravity T001 2D/3D findings (owner 23:09Z Dec 3, rules 481+; re-read the rulebook for the final text before building)
- Real 3D sets (rooms, lane, quay built as true geometry, not painted backdrops).
- Flat 2D character cards inside the 3D world that turn to face the camera, up to about 60 degrees.
- Hero props, rigid props and shiny props as 3D models (press, paper roll, crates, lamps, books); thin items (paper sheets, signs, tickets) stay cards.
- Props passing in front of characters (foreground occluders on tracking moves).
- Reflections (wet quay, shop windows, shiny props).
- Hero-prop close-ups (e.g. the Journal of Books, the paper roll, the gift book).
Fold these into the v2 shot table (_rvk2_shots.py) and the reference sheets before style rounds.

## Rule 488 (owner Dec 3, relayed 23:45Z): apicheck before Gate 2
Run apicheck on the 2K style frames AND the 2K master, in place of in-session verifier passes; check the rulebook for the final text first.
- Code: mvp-media branch claude/project-thread-r3q5v0 at 8b281f3, engine/cartoon-3d/render/apicheck/apicheck.py. Needs `pip install anthropic pillow` and env var MVP_CLAUDE_KEY (only a fresh session sees it). About $0.25 per run.
- Stills: `python3 engine/cartoon-3d/render/apicheck/apicheck.py --frames DIR --n 24 --rules lookcheck_rows.json --label reykjavik --out out/`
- Master: same with `--video MASTER.mp4` instead of `--frames DIR`.
- Fix or explain every blocking FAIL; keep REPORT.md in this build folder.

## Rules 481-487 + 489-492 now written (idjjf0 commit 8619145, relayed Dec 4 00:16Z)
481-487 = the Antigravity 2D/3D findings above (cards in the depth buffer, billboard limits, prop split, props in depth, backdrop per setting, shadow tier, optical DOF). 489-492 amend older rules (cards camera-facing and lit, set/backdrop, shadow mode per scene, distance-scaled ink). Guidance grade; owner rules win. Read the texts in research/rick-style-spec/new-analysis-12-antigravity-2d3d-mix/ before splicing scene_rvk2.py.

## OWNER APPROVED Dec 4 04:56Z: all Antigravity findings T001-T006 apply to this video. On resume read research/rick-style-spec/new-analysis-12-antigravity-2d3d-mix/README_FIRST.md and RENDER_SPEC_v2.0.md (rules through 515) first; take props from the shared prop library D:\AI\prop-lab (free CC0 sources OK if quality matches, log each in its licence log).
## Rule 516 (owner Dec 4 04:57Z): each video builds the props it needs from the current asset inventory first (prop-lab + existing builds); get new assets (free sources) only for gaps. Rules now run through 516.
