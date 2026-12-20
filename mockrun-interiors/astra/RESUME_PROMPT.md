RESUME (2026-12-20). You were stopped yesterday because the PC ran low on RAM. Continue the same goal, with these changes:

MEMORY LIMITS (strict): run ONE python process at a time, never two in parallel. Work one video at a time and release each capture before opening the next. Sampled frames at most 480 px wide (change the 540x960 resize in measure_interiors.py to 480x854). Before each video, check free RAM with `(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory`. If it is under 3 GB, wait 60 s and check again. CPU only, no GPU.

SMALLER SCOPE (allowed): classify interior shots in at least 12 of the 35 videos. Shots are already detected and sampled for 01-04 (work/NNshots.json, work/frames). Choose 8+ more videos that most likely have shops, kitchens and rooms; a quick look at a 6-frame contact sheet per video can tell you. Then measure per interior shot: practical light count by type, key side, face shading yes/no, warm/cool hue and b* for lit vs shadow, luma p10/p50/p90, saturation, plain-wall %, whether the ceiling is visible and its %, env FX present (motes, steam, smoke, fire flicker, beams), framing class, subtype. Prop/object count is optional.

CHECKPOINTS: after each finished sub-step (detection done, classification done, metrics done, aggregates done), rewrite PARTIAL.md (done / left / numbers so far) and write the current rick_interiors.json. I will push these.

FINISH: RICK_INTERIORS.md (headline p10/median/p90 table first), rick_interiors.json, METHOD.md, measure_interiors.py. Add 5 best example frames (video + time) for: shop counter, oven close-up, dim one-lantern room. Contact sheets: at most 6 frames each, under 300 KB, in sheets/. Mark the goal complete only when these exist. Final message: the headline table.
