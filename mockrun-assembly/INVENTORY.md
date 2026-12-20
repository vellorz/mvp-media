# Track B PC inventory (DESKTOP-J4S6HTO, 2026-12-19 ~23:00Z, Claude)
D: free 287.7 GB at start. RAM 16 GB total, ~1.8 GB free while other tracks run (tight: one CPU Blender build at a time).
Git: mvp-media clones on this PC have user.name "Bob Harrington" in the old D:\AI\MVP-render\repo config; my new clone
D:\AI\MVP-render\mockrun\repo (blobless, sparse: mockrun-assembly/) commits as ArtemiyZakorchemnyy on claude/project-thread-9j1jvm.

## (a) Scene-builder library (Reykjavik rvk3 -> rvk6 -> rvk7)
| what | PC path | tracked? |
|---|---|---|
| lib.py (char(), walk, turn, gesture, combo, lipsync, shadow_pairs, rigcheck; TX='/root/cc/tex/' hardcoded, CASTJSON env default /root/cc/src/cast.json) | D:\AI\MVP-render\rvk3\wt\render-test\rvk3\rvk6\src\lib.py (newest), also src\, src_v3\, src_v4\ | git worktree of mvp-media, branch rvk3-push @9a0ac44 (render-test/rvk3/...) |
| shots3.py | ...\rvk3\rvk6\src\shots3.py ; rbr version ...\rvk3\src\rbr\shots3.py | same |
| sets3.py | ...\rvk3\wt\render-test\rvk3\src\rbr\sets3.py | same |
| motion.py, expressions.py | ...\rvk3\wt\render-test\rvk3\src\motion.py, src\expressions.py | same |
| dshadow.py | D:\AI\MVP-render\repo\render-test\style1\lib\dshadow.py (older style1 lib) | mvp-media clone (repo) |
| cast.json | rvk6: ...\rvk3\rvk6\src\cast.json ; rvk7: D:\AI\MVP-render\rvk7\wt\render-test\rvk7\cast.json (22 kinds: priest teacher choirman organbuilder singerW singerM emperor tsar gent archivist kidS womanS guestM guestW fishwife postman grandma sailor girl teen boyF girlF; no monk/shopman) | tracked |
| texture dir (= /root/cc/tex equivalent) | NOT one flat dir on the PC. Pieces: D:\AI\MVP-render\rvk7\c16n\render-test\rvk3\{face2cards (8681 png), bodycards16b, look16} ; costumes16 at D:\AI\MVP-render\rvk7\c16n\costumes16 (also c16, c16f/h/k/m/v variants) | PC-only copies of ygfz4h/c16 pulls (c16n is not a git checkout) |
| rickpack / gap-audit kit (face2.py, facemotion.py, headbob.py, headpass.py, clip.py ...) | D:\AI\MVP-render\rvk7\c16n\gap-audit\kit\face2\ (rickpack itself not found as a folder on D:; gap-audit/kit pulled per job into D:\AI\MVP-render\gapkit\wt*) | PC-only copy / per-job worktrees |
| plan92 camplan/verbplan | not found on D: under those names; closest: rvk6 shotplan.py + rvk6_shotplan.json + verbs609.py (...\rvk3\rvk6\) and camrick*.py / camkick.py (rvk7) | tracked |
| built packed blends (rigs with textures packed, usable as cast source) | D:\AI\MVP-render\rvk7\rvk7n_day.blend / _interior / _night (~272 MB each); split packs in rvk7\wt\render-test\rvk7\pack_7r\*.part0N | blends PC-only; parts tracked |

Practical note: a fresh lib.py build on Windows needs lib.TX re-pointed and a merged tex dir (lib loads TX+name+'.png' with
names like '<kind>_h_<expr>'); the cloud rebuild was never reproducible from git (DEFAULT_BUILD.md "known gaps").

## (b) Props
| what | path | tracked? |
|---|---|---|
| prop-lab (stopwatch, chrome ball, vault door, stool, slot, pickaxe, glass wall, lantern, bar chair, cars) | D:\AI\prop-lab\out_set1\*.blend, builder make_props.py, INVENTORY.md, CREDITS.md | PC-only |
| key / lock / gate / spoon / paper / tray / oven / tins / bowl / eggs / door | NONE as asset blends on the PC. Gate + lock + KEY_big come with track S gate_GATE.blend; shop door leaves with street_RIVER.blend; paper/spoon etc. = builder procedural props (regen_prop.py, heldprop.py, storyprop.py) | - |
| asset-lib | D:\AI\asset-lib (pipelines + repo; no matching prop blends) ; polyhaven trees only | PC-only |

## (c) rvk7 pass scripts
D:\AI\MVP-render\rvk7\wt\render-test\rvk7 (git worktree, branch claude/project-thread-5kt6vs @d59ea4f): walkrig, walkarms, walkbob,
walkcad, heldprop, propsnap, turnpass, headpass, faceclear, feetlock, gesthold, gestsnap, camkick, camrick*, nofs, csoff, clipgate,
DEFAULT_BUILD.md, pcrender_pc.py, chain_rvk7*.bat.

## (d) Blender
D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe (PC-only, portable).

## (e) Codex
D:\AI\codex\codex.cmd, codex-cli 0.177.4, CODEX_HOME=D:\AI\codex\home (logged in). Model list has gpt-6.3-astra.
Features: goals = stable/true, defer_goal_tools = true (goals mode is on by default; exec runs to completion; resume via
`codex exec resume <id>`). Other tracks' codex processes are running on this PC right now.

## Inputs pulled for track B (copies in D:\AI\MVP-render\mockrun\assembly\inputs\)
plan/ (rnzi6r: shotplan.json, camera_plan.json, SHOTPLAN.md, build_plan.py), camfollow/ (nomqq7), sets/ (occupu mockrun-sets code).
take1_final.words.json: not on rnzi6r yet (only take1_final.mp3).
