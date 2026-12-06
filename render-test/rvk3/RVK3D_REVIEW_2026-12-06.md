# RVK3D_REVIEW_2026-12-06: owner rejection of the first Rick-cast animatic, causes and fixes
Reviewed: prev_d (c1bbf58), small cut rvk3d_small.mp4 (57.3 s). Owner (Dec 6 10:10Z): characters vanish when seen side-on; arms far too long (13 s mark, boat fisherman); arm start floats over the fisherman's head; arms reach the feet; scenes too quick; narration unrelated to what is on screen. Owner imposes NO average scene length and NO scene count: a scene must match what the narration says at that moment.

## What I saw in the frames (my own viewing of the small cut; t = seconds)
- 0.3-3.2 s: the opening 4.2 s sentence ("A Reykjavik bookseller wanted every kid ... on Christmas Eve") is split over two shots (S01 f0-64, S02 f58-132, ~2 s each) that show rooftops, a house facade and a door. The bookseller and the kids are a few pixels tall; at 2.2 s and 3.2 s the figures are thin vertical lines (flat cards seen edge-on).
- 4.5-6 s: shop interior; a shopkeeper is readable, then the next frame is a macro of a prop that fills the screen (not what the words name).
- 8-16 s: harbour; the boat figures are 10-15 % of frame height, a giant face sits in the foreground, and the arms read as long stick lines; no frame is dominated by the subject of the narration.
- The shot list (SHOTLIST_V3.md) says 16 shots and "scene lengths follow the words"; the rendered job has 23 shots (S01..S27 minus gaps) with 64-130 frame ranges, so the build split sentences into short shots instead of one shot per clause.

## Root causes (INFERRED from the build, not yet proven in code)
1. FLAT CARDS ARE NOT BILLBOARDED. Characters are 2D cards in a 3D set; when the camera orbits/dives they turn edge-on. Rick's frames never show a character as a line (to be counted by T011 Part B / T012).
2. NO MINIMUM SUBJECT SIZE. Wide drone and macro shots leave the narrated subject tiny.
3. ARM LENGTH NOT CLAMPED. Rule 504 / R-A9..R-A10 say arm <= 0.36 of body height, never stretched (measured 0.26-0.32, 0 stretch cases), but the ARM3_ARC rubber-hose arms reach the feet and the root floats over the head: root placement/length is not bound to the body.
4. GESTURES ARE CHOSEN BY RHYTHM, NOT MEANING. Hands go to thigh/foot while the character only talks.
5. SHOTS ARE CUT BY FRAME COUNT, NOT BY CLAUSE.

## Fix spec (hard checks, to run before any preview; coordinator/builder to implement)
F1 Billboard: every flat character card keeps |yaw to camera| <= 30 degrees (rotate the card toward the lens each frame, smoothed); the 3D camera may orbit, the cards do not. Gate: per-shot max card angle printed; > 35 = FAIL.
F2 Subject size: in any shot whose narration names a character/prop, that subject is >= 25 % of frame height for the whole time its words are spoken (>= 15 % only in an explicit wide establishing line). Replace with a medium/close camera or move the subject. Gate: measured from the render's character bounding boxes.
F3 Arms: arm length (root to hand centre) clamped to 0.26-0.32 x body height at every frame, root fixed on the torso (chest / neck base, T010), never above the neck base; no stretch to reach. If a prop is out of reach the character steps or leans. Gate: armcheck extended with length and root-height tests; 0 faults.
F4 Gesture zones: hands stay in head/face/chest/belly/hip/out-front/up zones during talk; thigh, knee or foot only for an on-screen action (pick up, tie, touch). Gate: zone histogram per character.
F5 Shot per clause: cut points sit on clause boundaries of the VO (word-aligned); one clause = one shot unless the clause is long (> 4 s), then one camera move inside the shot. No minimum or maximum shot count. Picture at every word must show the thing the words name (subject on screen, doing the verb); the shot list names the word that starts each action. Gate: a table word-range -> subject -> on-screen check, reviewed before rendering.
F6 Review loop: after each preview, extract one frame per second plus the first frame of every shot and look at them before reporting; do not report a preview as done without that look.

## Pending evidence
Antigravity tasks T011 (narration-picture match, camera vs flat characters, arm proportions on body) and T012 (subject size on screen, hand zones) are queued in mvp-bridge/inbox. Their numbers replace the INFERRED targets above (F2 25 %, F3 0.26-0.32 are from T005 and my reading).
