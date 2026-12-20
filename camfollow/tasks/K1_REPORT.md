| MEASURED Rick video | cloud travel / follow share | cloud crashes | NPZ crashes old -> new | crossing CUT old -> new |
|---|---:|---:|---:|---:|
|04_Mz72MuPgnGY.mp4|17 / .882|16|15 -> 16|1 -> 0|
|10_GM9UKnZ6JFw.mp4|21 / .714|16|16 -> 16|0 -> 0|
|12_0m6G8pDtzNs.mp4|23 / .913|24|25 -> 29|3 -> 0|
|22_i4hYq1oSXTg.mp4|20 / .750|27|24 -> 26|1 -> 0|
|24_aD73kaL_PtY.mp4|12 / .833|27|25 -> 25|0 -> 0|
|34_uvpU0esVoKc.mp4|24 / .667|38|36 -> 38|2 -> 0|
|35_fRiuArwaa5E.mp4|16 / .688|16|16 -> 20|2 -> 0|
|Total|133 events|164|157 -> 170|9 -> 0|

## Rick evidence
MEASURED camgate.py selftest against unchanged rickband.json (35 videos), hard pass 7/7 before and after, all metrics inside p10..p90 5/7 both on NPZ replay. Individual soft passes moving 6/7, motion 6/7, crashes 6/7 -> 5/7, follow 7/7. Original cloud JSON alone hard 7/7 and soft 4/7 with either gate.
MEASURED no cross-cut crash in 2/7 videos before and 7/7 after. rickfollow.py merged supra-threshold runs across edits within 6 frames. Block merging across CUT. The original cloud logs independently show 14 crashes spanning recorded shot ends. More events result from splitting merged runs.
MEASURED method in out/K1/tool.py runs the original and edited event blocks on identical Z/CUT, retains cloud travel, motion and moving metrics, updates crash counts and rates only. Inputs differ from cloud fits. This is a controlled replay, no fresh optical flow.
MEASURED cloud travel intervals overlap fixed CUT in 8 cases across 6/7 videos. CUT differs between sources. Scalar RES cannot reconstruct signed LK vectors. No travel change.
INFERRED dissolves and flashes can perturb affine fits, captions can dominate residual corners, and smoothing may leak across a cut. No verified labels for these causes, so no duration, mask or flash filter added. Splitting at cuts proves segmentation only.
MEASURED camgate.py consumed --band as input and always exited successfully after selftest. Edited version excludes option arguments and propagates failure. Exit codes with explicit band, missing follow data and empty list were 0, 1 and 2 respectively.

## Camera code and bench
MEASURED out/K1/dispatch.py ran original and revised apply_plan with Blender calls stubbed (dispatch.json). Original passed the second subject first through frame 145 despite shot end 120. Revised order was 20-75 then 80-120 with pre-roll bounded at 76. Whip received A, cut 121, B in both versions. Lens preservation flags matched keyed and unkeyed cameras.
INFERRED original replace-only key insertion risks missing new keys. camfollow.py now seeds curves through keyframe_insert, handles action slots and inserts linear samples. It snapshots lens ownership before shared-camera chains. camfollow_check.py clears animation on a private frozen lens copy and releases it after sampling.

MEASURED out/K1/bench.py logged 3.90, 5.07 and 4.59 GiB available via GlobalMemoryStatusEx in resources.jsonl. D free exceeded 270 GiB. All samples were below the required 6 GiB RAM. No Blender launch, render or GPU work. Both bench modes and all case runs blocked.
MEASURED historically by repository README.md only, not reproduced in this run. Before walk ratio .01 / inside .44, thrown .00 / .54, crash x1.0 FAIL. After walk .77 / 1.00 / zoom -8% / 0 pops, thrown .68 / 1.00 / +29%, crash x1.93 PASS. Current results unknown.
MEASURED syntax parsed for all changed Python files. No Rick blends available for per-window checks. Video gate counts above cannot establish Blender passes.

|test/test_cases.py case|INFERRED issue or coverage and deployed change|Before / after follow and pops|
|---|---|---|
|a parent|World offsets converted through parent basis|unrun / unrun|
|b QUATERNION|Write active delta quaternion for aim, chain and whip|unrun / unrun|
|b ZXY|Compose in camera axes and convert with Euler continuity|unrun / unrun|
|c dolly zoom|Skip chain lens writes on keyed lens, compare every frame|unrun / unrun|
|d overrun|Clip follow and checker to shot and bound lookahead|unrun / unrun|
|e two subjects|Sort windows and limit next pre-roll to avoid earlier action|unrun / unrun|
|f armature|Use evaluated child bounds, handle empty fallback in checker|unrun / unrun|
|g whip_in|Exercise distinct outgoing and incoming cameras, active rotation channels|unrun / unrun|
|h shifted lens|Use asymmetric frame centre and half extents|unrun / unrun|
|i 1440x2560|Exercise same portrait aspect at production resolution|unrun / unrun|

INFERRED further risks include overlapping actions, nonuniform rig scale, constrained cameras and layered actions. Checker isolates frozen camera data and rejects centres behind camera. No guarantee of smoothness until Blender runs.
Reproduce from D:/AI/mockrun-k/k1/camfollow using D:/AI/yt-research/venv/Scripts/python.exe -I -B with out/K1/tool.py, validate.py, dispatch.py and bench.py individually. The last script checks resources before each serial background launch of D:/AI/MVP-render/blender-4.2.23-windows-x64/blender.exe. It runs test/test_scene.py before and after, camfollow_check.py on both and test/test_cases.py against baseline and edited sources without rendering.
Repository inputs rick7/*.json, README.md, rickband.json. Metrics D:/AI/mockrun-q/mvp-bridge/research/mockrun-2026-12-19/out/metrics/*.npz.
Restored from D:/AI/mockrun-q/scratch/K1. Original sources in out/K1/baseline. Evidence out/K1/{rick.json,before.txt,cloud.txt,old.txt,new.txt,old/,new/,validation.json,PARTIAL.md}. Progress tasks/K1_PROGRESS.md. No git, commit or push per PC override.

## Cloud verification by track K (Dec 20, pip bpy 4.2, no render)
The PC run could not launch Blender (RAM below 6 GB), so track K ran the cases in the cloud.
| case | before K1 (d314c6f/714f704) | after K1 (ba88840 + merge) |
|---|---|---|
| parent | PASS | PASS |
| QUATERNION | FAIL (follow -0.09, in-frame 0.44) | PASS (0.75, 1.00) |
| ZXY | PASS | PASS |
| dolly zoom | FAIL | PASS |
| overrun | PASS | PASS |
| two subjects | PASS | PASS |
| armature | PASS | PASS |
| whip | PASS | PASS |
| shift | FAIL (in-frame 0.81) | PASS with shift_x 0.06 (0.13 put the walker outside the frame before any follow: test fixed) |
| portrait 1440x2560 | PASS | PASS |
Bench: before FAIL (as expected), after PASS (walk 0.75 / thrown 0.63 / crash x1.93), journey move-join PASS. Evidence out/K1/cloud_verify/.
