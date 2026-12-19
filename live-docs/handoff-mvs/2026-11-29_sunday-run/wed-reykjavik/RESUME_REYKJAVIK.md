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

## RESUMED Dec 4 2026 ~19:00Z (owner: next video up = Reykjavik; quality must beat Stockholm sth8; longer renders OK; tokens low, so checkpoint often)
- rvk3 = full rebuild on the Stockholm sth8 engine. Code: mvp-media claude/project-thread-tegld4 render-test/rvk3/src (scene_rvk3.py + rbr/sets3 shots3 devices3 relight3). Cloud workdir /root/cc. Build: `OUTBLEND=/root/cc/r3/b0.blend blender -b --python src/scene_rvk3.py`.
- 27 distinct scenes (rule 532, owner 19:11Z), mean 2.1 s; 14 sets (lane L, toy shop Y, book shop A, harbour W incl. boat/customs/market, print G, road D, living room N, cabin F, modern street M, farm kitchen K, customs office O, modern hallway H, glass-hall promenade P). SHOTLIST_V3.md still shows the earlier 16-shot draft; the shot table in scene_rvk3.py `_ST` is current.
- Props: 76 Poly Haven CC0 models in /root/cc/ph (tools/phget.py); licences still to log in ASSETS_LICENSES.md.
- Cast: cast.json library 'all' for 13 featured kinds plus new boyF and girlF (castall*.sh, SKIPEXIST).
- Next: full build, then stills/lookcheck rounds, propcheck per frame (518), the 9 sth8 animatic checks, PC preview animatic for owner, then 2K.

## CHECKPOINT Dec 4 ~20:05Z (rvk3 r1)
- Cast libraries complete (15 kinds incl. teen, boyF, girlF). Test build t0 OK; stills r0 found: giant boat (pinnace scaled on wrong axis), giant toy shelf, solid bookshop block hiding the window/poster, S01 drone through roofs, S14 day sky at night, cramped S15/S21, crowd blocking S17 podium, S26 wave off-frame.
- Fixed in fdbb0edf (mvp-media tegld4 render-test/rvk3/src). Build r3/b1.blend + probes + stills r3/st1 running in cloud /root/cc.
- New tools: tools/camprobe.py (what each camera's rays hit), tools/phsize.py (world size of every imported prop: run after every build, catches wrong-axis scaling), tools/bbox.py.
- SHOTLIST_V4.md (27 scenes, mean 2.12 s, rule 532 table) and ASSETS_LICENSES.md written.
- Next: review st1, iterate, then propcheck/limbcheck, music+mix retime, pack + PC preview animatic.

## CHECKPOINT Dec 4 ~23:30Z
- Build b1 + patch_r1 (room N wall) = rvk3.blend (SHA b3a70165, tegld4 c34ba9a4); patch_r2/r3 = rvk3b.blend (SHA dc5e4465, 5a2b7b60). Mix audio/mix_rvk3.wav -14.0 LUFS.
- PC: RC card posted for chain_rvk3p (full preview from rvk3); then launch chain_rvk3p2 (S17 S24 S26 S27 from rvk3b) via WMI. Then assemble animatic (sth8 anim/assemble.py method) with mix_rvk3.wav.

## ANIMATIC Dec 5 ~01:10Z
rvk3_animatic.mp4 (57.3 s, 1720 f, 50 % / 6 spp PC preview from rvk3b, clips tegld4 123a3e08, cut by src/assemble3.py at the _ST frames, audio mix_rvk3.wav). Sent to owner; NO 2K before his OK. Known to fix before 2K: S14 snow reads too bright for night, S01 mid-dive framing, S03 foreground shelf, S22 ramp too dark, S17 crowd mostly off frame. Chain fix: render log tail only (310 MB log blocked the push).

## OWNER REVIEW Dec 5 08:07Z -> animatic v2 (rules 533-546)
Plan (23 scenes, END 1786 for a 4 s payoff): merge S04+S05 (harbour pan to customs; board mounted on harbour office wall), S12+S13 (family seated on sofa reading a multi-page book, circling titles), S17+S18 (fisherman + kids beside the podium, pan on 1120), S21+S22 (customs desk with PAPER form, props resting). Drop S05/S13/S18/S22 from _ST. Joins J15/J19 slabs -> object joins or hard cuts on the word. Fixes: sail clip S07, press platen vs books S09/S23 (books leave the press beside it), printer vs table S09, backwards walk S11, 2 mailboxes, wall textures N/A rooms, S26 lantern + more crowd + calmer flood, payoff 1666-1786 poster large.
Cast: cast.py egg heads (egg_pts, a372 b414 k0.11) + NBOW 70 / BEND 7 (loose hanging arms); backup src/cast_pre_egg.py; regenerating all kinds via /root/cc/castall3.sh. Preview sheet egg_heads_v1.png.
Audio: mix bed_under 13.5, foley replaces synth thumps.

## Checkpoint Dec 5 ~08:30Z: animatic v2 code (owner review 08:07Z, rules 533-546)
- 23 scenes, END 1786 (_ST in scene_rvk3.py, anim/assemble3.py). Merges: S05->S04 (harbour pan ship->customs hut, 1943 board MOUNTED on hut front, in frame 196-290), S13->S12 (living room: family SITS DOWN on the sofa 779-784, thick readbooks, dad circles titles in the flat Journal), S18->S17 (fisherman + kids beside the podium, camera slides on 1120), S22->S21 (PAPPIR reams on the customs desk stamped OK at 1426; rolls deleted).
- New engine pieces: cast.py props books/readbook/paperream + bodysit(); cast.json body variety (round: grandma organbuilder gent fishwife choirman; short: archivist postman singerM); scene seat() helper (body swap + root drop, no combos on seated chars); postcast3.py (bodysit + prop arms); wallpaper materials re-mapped to world Position (stretched stripes fix).
- Set fixes: office desk props to desk top 0.631 (were 0.76), framed chart instead of blue card, press bed holds one sheet (platen bottom 0.94 > Journal 0.915), G_table to GX+2.8, set D mailboxes removed (S11 makes exactly 2 along the postman's path), S11 camera follows the postman's root x (no backwards read), fisherman on the boat's aft deck (x 308.6, z 1.02, clear of sails x>=309.26), street_lamp_01 pole lamps, hall glass glow 0.35, N table props at 0.37 apart from the Journal.
- Joins: slab cards removed (J2 J14 J15 J17 J18 J19 J22 J23) -> hard cuts on words; kept dust, crane crate, Journal, mailbox slot, book (J26).
- Audio: music_patch3 v2 events (real Mixkit foley: 169+2003 press clunk, 2003 book drops, 3194 page turns, 2385/1108 wrap tears, 2683 switch clicks, 1107 reams); END_F 1786; mix END 1786/30. Next: bed_under ~13.5 (2-3 dB lower).
- Backups: *_v1.py / *_r0.py / cast_pre_v2.json next to each file.
