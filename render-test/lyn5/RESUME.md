# Lyon rebuild (lyn5): RESUME point (paused Dec 3 2026 22:05Z for the weekly usage limit; owner: Stockholm ships first)
Owner review Dec 3 21:53Z rejected the lyn3 cut: bowed legs, city scale, long/still scenes, same 3 people. Wants a drone-style camera flying from scene into scene (few cuts), 1.5-2.5 s beats, more people and props. Rules 472-477: research/rick-style-spec/new-analysis-11-lyon-owner-review/RULES_472-477_APPENDED.md (shared cast.py LEG_BOW 6; drone joins >= 75 %; still <= 1.0 s; >= 14 people / 24 extras / 40 props; human-scale city).
Done so far:
- cast.py here: Lyon copy with the outward leg bow removed (sx*220 -> sx*12, stride 30). Prefer the shared cast.py with LEG_BOW 6 when resuming.
- cast.json here: 13 new kinds (baker, fishw, gend, oldm, girl, boy, gran, lamp, band, flower, monk, worker, dandy) besides mc, arch, doubt, townW, townM, kid. Only baker generated (test, ~4 min/kind); run ONLY=<kind> python3 cast.py per kind, 4 in parallel.
- lyn4 PC chain cancelled; lyn3 cut stays the reference (cloud master /root/cc/final_lyn1/lyn3_2k.mp4, small preview sun-lyon/video_lyn3/).
Next:
1. Beat plan: VO phrase table (sun-lyon/audio/words_final.json) -> ~30 beats of 1.5-2.5 s; drone flights: hill->river->quay (0-252), window fly-in to study + calendar (252-334), out to market crowd + doubter (334-404), track MC through market to statue flares (404-552), hill rockets -> street band (552-623), storm over street + rain crowd + soaked rockets + trumpet gag (635-826), terrace cancel (837-948), sky clears + window candle (960-1117), window->street->hill pull-back then dive into singing crowd (1128-1340), empty street programme (1369-1423), years at the window (1433-1546), today festival flight through crowds to the poster (1557-1847).
2. Sets: narrower human-scale streets, props everywhere (rule 477 counts), crowds from the 19 kinds.
3. Limbs on ones (rule 470) + standing micro sway; no bow.
4. Style frames + camera-flight test to the owner (small previews < 10 MB), then PC render (earliest-posting video first), cloud post (post_lyn.py, assemble_lyn.py with -g 15), checks, Gate 2.
