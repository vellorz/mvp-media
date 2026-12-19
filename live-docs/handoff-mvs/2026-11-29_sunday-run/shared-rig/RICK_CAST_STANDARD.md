# RICK CAST STANDARD (builder doc, Dec 5 2026; rules 547-558)
Owner order (Dec 5 23:29Z): Rick's characters, copied as exactly as humanly possible, are the style for EVERY future video. Our own character designs and the old look menus (326/326a/333b/333c/335) are retired.

## Where the cast lives
- Code + data: mvp-media branch claude/project-thread-tegld4 (commit c30dff52 or later), render-test/rvk3/src/: cast.py, lib.py, cast.json, rick_outfits.json (19 Rick ids), rick_char_traces.json, rick_face_traces.json (60 faces).
- Tracing tools: render-test/rvk3/rick_chars/ (hand.json + handtrace.py = grid hand-trace; roitrace.py only for clean outlines). Brow fixer/auditor: render-test/rvk3/tools_round7/ (fix.py, audit.py, fuzz.py).
- Catalogue: render-test/rvk3/CHARACTERS.md (119 Rick designs, 33 videos, hex colours, crops). Face tables: RICK_EXPRESSION_ADDITIONS.md + _2.md.
- Method + numbers: render-test/rvk3/RICK_HEAD_BODY_MEASURE.md s1-16 (copy in handoff/2026-11-29_sunday-run/wed-reykjavik/, sheets REFERENCE_SHEETS/). Style package page: https://claude.ai/artifact/KfviUMcYjHrKLKANrVbEzs (v7, owner-approved).

## Build steps (every video)
1. Copy the rvk3 src cast/lib files into the build (do not fork the rig; pull fixes from tegld4).
2. Cast each role in cast.json with "rick": "<id>" and "rick_src": "#NN". Reuse the 19 ids first: boater, office, oldrail, railman, police, glassesguy, tophat, bandana, suitguy, bunmum, brownbob, blondbun, cateye, greyglasses, blackglasses, pigtails, lavkid, capboy, headband. No two characters in one scene share an id.
3. Missing role: pick the closest CHARACTERS.md design, hand-trace it (hand.json -> handtrace.py), sample colours, log video+second, add to rick_outfits.json + rick_char_traces.json in the same run (library only grows). No invented hair, hats, outfits or facial hair.
4. Faces from rick_face_traces.json only; both brows always; run tools_round7/audit.py: 0 MISSING. Pick smile vs smile_3q to match the head angle. 14+ faces per video, 4+ per featured character.
5. Rig: L.ARM3=True, L.ARM3_ARC=True (ARM2 retired), ROOT_AUTO on, set ch['view'] / ['near'] / ['idle'] / ['walk3q'] on turned or walking characters. Working elbows bow outward; no inward elbow; no bowed-out REST pose (544).
6. lib.alive(ch, ...) on every character in every shot, seeded per character; beats on narration words on top.
7. L.armcheck(chars, out) over every frame of every shot: 0 faults before style frames, animatic, 2K or PC pack. Lib arm code changed -> tools_round7/fuzz.py 0 faults on 5 seeds.
8. Cast gate sheet (rule 554): each role whole-body beside its Rick source frame, PASS/FAIL rows hair/hat, facial hair, glasses, outfit colour +-10 %, details, build/legs, both brows, limbs, armcheck.
9. Never use a blend built before the new cast (e.g. rvk3b.blend, Dec 4) for anything showing the style (rule 557).
10. Gate 2 prints: "RICK CAST: N roles, all rick ids logged; AUDIT brows 0 MISSING; ARMCHECK 0 faults over N shots; ALIVE on N/N characters".

Still ours: story, script, shot list, names. Unchanged: S8 (no logos/real people/endorsement), S10 (never publish Rick frames/videos/transcripts). Owner-taste rules (472+) still win where they speak.
