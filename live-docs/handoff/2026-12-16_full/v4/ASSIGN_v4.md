# v4 render assignments (lead edits this file; workers read it)
STATUS: GO (22:10Z). v4 blends at 5kt6vs 2df32cc.

## Prep NOW (every worker)
1. Clone/pull vellorz/mvp-media branch claude/project-thread-5kt6vs; install Blender 4.2.23 linux at /tmp/bl (see render-test/rvk7/cloud_worker.sh header).
2. Smoke test: `bash render-test/rvk7/cloud_worker.sh rvk7r_day_v3 "S02:60-60" smoke_<you>` (then delete that smoke folder in render_v4/).
3. Wait for your row below. ONE Blender per container.

## Run (when your row appears)
`OUTROOT=/mnt/project-files/handoff/2026-12-16_full/render_v4 bash render-test/rvk7/cloud_worker.sh <BLEND> "<S##:a-b>" w_<you>_v4_<S##>`
(OUTROOT is supported from 5kt6vs 9e47ed3fd.)
Report done.txt to the lead thread. Hard cuts now: ranges have NO 6-frame handles.

| worker | blend | range | status |
|---|---|---|---|
| A | rvk7r_day_v4 | S07:360-450 | DONE 00:39Z (91 f) |
| B | rvk7r_day_v4 | S07:451-488,S08:489-533 | GO |
| C | rvk7r_day_v4 | S06:304-359,S11:690-725 | DONE 01:01Z (92 f) |
| D | rvk7r_interior_v4 | S03:122-176,S16:1009-1044 | GO |
| E | rvk7r_interior_v4 | S16:1045-1066,S19:1163-1230 | DONE 01:40Z (90 f) w_E_v4_S16 |
| F | rvk7r_interior_v4 | S19:1231-1260,S21:1340-1379 | DONE 01:22Z (70 f; 1380-1399 to D) |
| camera | rvk7r_interior_v4 | S21:1400-1447,S23:1448-1490 | GO |
| assets | rvk7r_interior_v4 | S23:1491-1506,S24:1507-1554 | GO |
| docs | rvk7n_nightx_v4 | S20:1261-1339 | GO |
| music | rvk7n_nightx_v4b | S27:1666-1730 | GO (v4 run stopped) |
| capture | rvk7n_nightx_v4b | S27:1731-1754 | GO (1755-1770 E, 1771-1786 assets) |
| PC | rvk7r_day_v4 | S02:0-121, S04:177-303, S11:726-770 | GO |
| PC (after S11) | v4c | nightx S12:771-892; interior S15:893-1008; nightx S20:1261-1339 (re-render, speckle fix) | queued |
| (PC S09 dropped; music has it) | | | |
| lead | rvk7n_nightx_v4b | S25:1555-1599 | running (lead container) |
| capture | rvk7n_nightx_v4b | S26 dropped (camera has 1600-1632, B 1633-1665) |

Blends: 5kt6vs 2df32cc pack_7r/*_v4.blend.part00-02 + .sha256 (git pull). Clear /tmp/w/frames_7r before a new blend.
OUTNAME = w_<you>_v4_<first shot>. OUTROOT=/mnt/project-files/handoff/2026-12-16_full/render_v4

v4b blends (22:35Z): 5kt6vs 00334e9 pack_7r/*_v4b.blend.part* (= v4 + motion reviewfix + S12 propdrop + sets v4c + leg ink). Shots already running on v4 stay on v4.

## Second wave (lead 23:35Z): PC tail is long, so the first free cloud workers take these (PC renders them too as backup; first finished wins)
| who | blend | range | status |
|---|---|---|---|
| B (after S08) | rvk7r_day_v4b | S17:1067-1114 | DONE 01:36Z w_B_v4_S17a |
| docs (second free) | rvk7r_day_v4b | S17:1115-1162 | CLAIMED docs 00:25Z |
| third free | rvk7r_interior_v4b | S10:582-635 | DONE 01:40Z w_assets_v4_S10 (v4b) |
| fourth free | rvk7r_interior_v4c | S10:636-689 | DONE A 02:34Z (54 f) |
| music (after S27a) | rvk7r_interior_v4b | S09:534-581 | claimed |
Claim a row by writing your name in it, then message the lead.

v4c blends (00:25Z): 5kt6vs d59ea4f pack_7r/*_v4c (= v4b + faces idclose: no ink speckles). New claims use v4c.
| C | rvk7n_nightx_v4c | S25:1572-1599 (w_C_v4_S25b) | DONE 02:07Z (28 f) |
| F | rvk7n_nightx_v4c | S20:1300-1339 (w_F_v4_S20b) | CANCELLED 02:41Z (PC full S20 used) |
| docs | rvk7n_nightx_v4c | S20:1261-1299 (w_docs_v4_S20a) | CLAIMED docs 01:32Z |
| B (lead 01:38Z) | rvk7n_nightx_v4c | S26:1633-1665 | DONE B 02:32Z w_B_v4_S26b |
| assets (lead 01:41Z) | rvk7n_nightx_v4b | S27:1771-1786 | DONE 02:13Z w_assets_v4_S27d |
| E (late) | rvk7n_nightx_v4b | S27:1755-1770 | DONE 02:22Z (16 f) w_E_v4_S27c |
| camera (lead 01:41Z) | rvk7n_nightx_v4c | S26:1600-1632 | CLAIMED camera 01:43Z w_camera_v4_S26a |
| C (backup B tail) | rvk7n_nightx_v4c | S26:1649-1665 (w_C_v4_S26z) | CANCELLED (B finished it) |
| assets backup (lead 02:14Z) | rvk7n_nightx_v4b | S27:1747-1754 | CANCELLED (capture finished it) |
| E (backup) | rvk7n_nightx_v4c | S26:1617-1632 | CANCELLED (camera finished it) |
| assets backup (lead 02:24Z) | rvk7r_interior_v4c | S10:672-689 | CANCELLED (A finished S10) |
| B (lead 02:32Z backup) | rvk7n_nightx_v4c | S26:1600-1616 | CANCELLED (camera did 1600-1632) |
