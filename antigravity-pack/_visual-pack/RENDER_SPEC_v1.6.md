# RENDER_SPEC_v1.6 (adds to RENDER_SPEC_v1.5 in new-analysis-5; where they differ, v1.6 wins) 2026-11-26
Source: Gemini (Antigravity) analysis of Rick #01-#19 run by the owner, spot-checked by Claude (spotcheck/). Rulebook rules 384-396 (RULES_CONSOLIDATED.md). Status words as v1.5; all new numbers are GUIDANCE (one outside measurer + partial check). Speeds px/f at 1080 wide, 30 fps; x1.333 at the 1440 master.
## Core findings (carried in every doc)
1. SCENE TIME: 10 to 53 % of shots under 2 s, 20 to 47 % over 4 s, median 2.83 s; camera moving 80 to 98 % of frames (01-19 median 85 %); 12 to 25 % of frames are FAST moves >=20 px/f (median 17 %, p90 speed 28.5 px/f); a visual state change every 1.6 to 3.5 s; dissolves median 10 f (5 to 15). 2. MUSIC: bed 14.4 to 18.6 dB under VO, -14 to -15 LUFS, no ducking; bed louder into the payoff in 6 of 7 videos; owner's brief wins on genre and on a smooth bed. 3. SETS AND BODIES: torso 1.0 H, legs 1.1 to 1.3, total 2.9 to 3.35, noodle arms, mitten hands, no fingers.
## E. Camera (v1.6 additions; v1.5 durations and scale ratios stay)
- RETIRED: "no whip pans as a default"; rule 52's "p90 at most 3 px/f at 180 w, no lunges, big moves become soft dissolves"; "never still over 1 s".
- Kinetic budget (385): 12-25 % of frames >=20 px/f, p90 >=25 px/f; handoff floor 8 % and 18 px/f. One whip, crane dive or object-follow of 40-140 px/f at least every 15 s.
- Moving share (384): >=80 %, target 85-95 %. Longest still (386) <2 s, up to 6 s only on a readable card, chart or deadpan gag.
- Hook (388): 0-1.5 s tight on the absurd prop on VO word 1, then a >=40 px/f crane-out or whip by 2.5 s, done before 3.0 s.
- Uncut bridges (389): 40-55 % of beat changes are camera moves across one 3D stage, not joins.
- Whip class (390): 10-25 f, 40-140 px/f peak, ease-in-out bell speed, ease-out zero-jerk settle on the noun; push-ins and pull-outs also settle ease-out; Cycles motion blur on whips allowed [INFERRED]. Never through geometry (372), never double push across a join (306), boats keep 377.
- Blender recipe [INFERRED]: whip = camera Z-rotation (pan) or X (tilt) of 25-70 deg over 10-25 f with Bezier handles auto-clamped (ease-in-out), pivot near the camera so the far set sweeps 40-140 px/f; crane-out = camera up 2-4 m and back 3-6 m over 20-40 f, ease-in then ease-out; object-follow = camera parented to an empty that tracks the thrown object's path with a 2-4 f lag.
## E2. Joins (v1.6)
- Dissolves (391): 5-15 f, median 10 f, smoothstep, camera moving >=2 px/f on both sides; about 79 % of scene joins.
- Portals and prop wipes (392): 10-18 % of joins, at least 2 per 60 s: accelerating 20-37 f push into a mirror/window/eye/screen/photo, swap inside 3-17 f to a wide exit that holds or pulls; or a foreground wipe (smoke, tree, paper, passing body) of 4-18 f. One whiteout bloom dissolve per video allowed.
- Hard cuts (393): free, no cap (Rick #21-25 use 7-11). A frame jump that is not a planned cut is a pop: fix it.
- Cadence (387): state change (join, fast burst, scale flip, portal, prop pop, relight) every 1.6-3.5 s, no gap over 4 s. Write the cadence column into the shot list.
## F. Music and SFX (v1.6)
- SFX timing (394): peaks -130 to +150 ms around the event; whooshes LEAD the peak camera speed by 20-180 ms; dissolve arrival pops +15 to +200 ms; impacts 0-2 f after contact. Replaces "never before the picture".
- Whoosh count (395): a whoosh on every whip >35 px/f, dive and portal; 6-14+ per video. Rules 192 and 342 still apply.
- Loudness (396): -14.0 to -15.1 LUFS, LRA 1.7-2.3 LU, VO about -15.3 dBFS and near-continuous.
- NOT adopted pending owner: bed swing of about 7.6 dB across pauses and 4-15 dB pre-twist dips; setting-matched instruments (ragtime, Western guitar, pirate, lute). Owner brief stands (melodic house / UK garage, punchy bass, smooth constant bed, no pumping). v1.5's "80-100 BPM, minor, D minor most often" stays [INFERRED]; Gemini could not measure BPM or key under continuous VO [UNCERTAIN].
## G. Scorecard additions (v1.6)
render/kineticcheck.py on the small preview, line printed in the Gate 2 handoff: move >=80 %, burst >=8 % (target 12-25), p90 >=18 (target >=25), longest still <=6 s (typical <2), hook >=40 px/f in f15-90, isolated jumps all planned. Shot-list checks: cadence <=3.5 s median and no gap over 4 s; portals/wipes >=2 per 60 s; uncut bridges 40-55 % of beats; a whoosh on every fast move. Rick reference values for the same measurer: spotcheck/results.jsonl.
## F2. Owner decisions 2026-11-26 2:15 AM CT (win over section F's "NOT adopted" line)
Both approved: rule 396a (story bed swing 6-15 dB across pauses, 4-15 dB dip right before a twist, swell into the finale; no pumping, no SFX dips) and rule 396b (instruments match the story's era and place; house/UK garage stays the default for modern stories; punchy bass, clean VO, -14 to -15 LUFS kept).
