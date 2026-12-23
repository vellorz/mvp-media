# Rule 724 (proposed by track K, Dec 19 2026; lead merges it into the rules addendum in the doc loop)
724. [C] CAMERA FOLLOWS THE ACTION, GATED ON RICK'S RANGE (fix 7; amends the mock-run prompt's "inside Rick's p10-p90 band").
Owner, Dec 19 22:47Z: "I don't really care if it clashes with one of my rules. If it needs to be amended or edited, to make it correct, then so be it. Whatever makes us have the style that he does."
Cause: a p10..p90 band misses 20 % of Rick's own videos per number by construction; on 7 Rick videos only 3/7 pass all four numbers at once, so a p10..p90 FAIL would fail Rick himself (rule 698).
Rule:
- Every narration line with a travel verb gets a camera follow in the shot that shows the movement (camplan_check.py), keyed by camfollow.apply_plan (pans/tilts with lead room, never trucks through deep sets), checked per frame in Blender (camfollow_check.py) before render.
- Shots are PLANNED to land near Rick's MEDIAN on all four numbers: camera moving % of frames, per-shot camera motion, crash-zoom events per minute, follow share of travel events (camera_plan.json + chain calibration).
- camgate.py on the final: FAIL outside Rick's min..max (10 % margin); WARN outside p10..p90, looked at by eye. Rick self-test: gate 7/7 (7 cloud videos; rebuilt from the 35-video run when it lands).
Code: vellorz/mvp-media claude/project-thread-nomqq7 camfollow/.
