# Rick's legs: openings, leg acting, and the tool (Dec 22 2026)
Asked for by the owner Dec 22 20:47Z. Source: the 7 full Rick videos in mvp-bridge reference/rick-new/full (#04 #10 #12 #22 #24 #34 #35).
Read by eye from close-up strips by ONE reader (most strips every frame or every 2nd, some every 3rd to 5th). Sizes are +-20 %, timings +-1 frame
(+-2 where noted). Not cross-checked by ChatGPT or Gemini. It adds to the older notes on arms, steps and mannerisms; those still hold.

## 1. Leg openings
| Situation | Rick | Seen in |
|---|---|---|
| Walking | tops behind the coat in 5 of 6 walks; over the hem in 1, on every frame of it | #12 f192-206 (two men), #35 f990-1034, #04 f184-198, #22 f100-144; over: #35 f552-600 |
| Standing | both ways | hidden #34 f300-374, #35 f838-868, #04 f688-782; over the coat with a round end #34 f0-38, #24 f873-935, #22 f1467-1511 |
| Turning | near leg over the coat while turned (#22 f1455-1468), both over once he faces us | |
| Leaning / bowing | behind the coat, the body tips over legs that stay (#12 f376-402) | |
| Seated, thighs raised | over the coat, round end, on every frame | #24 f585-620, #12 f318-402 |
Rick is NOT consistent himself: the openings switch inside a shot at #24 f571, f578/579 and f584/585, #24 between f1080 and f1105, #22 about f1283, #12 f1626/1627.
**Our rule (the owner's, stricter than Rick): one state per person per shot.** Walking, standing, turning, leaning = always behind the coat. Seated with raised
thighs = over the coat on every frame. Limits: 0 switches, 0 frames of stub. Hips 3.2-6.3 leg widths apart (front views, measured on #35 #34 #22 #04 #24).
What broke it in our film: (a) walking legs lay in the same depth as the flat coat (hipsocket.py repairs), (b) leftover stubs drawn on the coat's edge
(hem_clean.py repairs), (c) two different leg rigs for walking and standing (legact.py leaves only one for the standing part).

## 2. Leg acting: what was missing
Our standing legs were a flat picture that cannot bend. Rick's legs act rarely (moved in 5 of 63 gesture strips, rule 358) but on the big beats.
Drop and knee are shares of the leg length. in / hold / out in frames.
| Move | Rick | in/hold/out | Body drop | Use it when the line says |
|---|---|---|---|---|
| knee_pop | #35 f839-856 "Are you insane?" | 2/10/3 | 5 % | a hard word, disbelief, an argument |
| land | #24 f873-903 climbs out, "furious" | 3/21/3 | 12 % | arrives, plants himself, anger, showdown |
| duck | #34 f357-372 the shot | 6/10+/5 (out: INFERRED, he never comes back up in the shot) | 40 %, legs get short and stay straight | bang, something flies past, fright |
| bend | #24 f6-25 "plant" | 5/8/10 | 16 %, knees forward, coat tips forward too | puts down or picks up something low |
| shift | #04 f699-712 "couldn't be happier" | 5/14/5 (hold and out INFERRED, the camera leaves) | 0, one foot .22 out, body half of it | cheering, getting comfortable, taking room |
Also seen, no tool yet: bow with one leg folded (#12 f376-390: 5 in, 5 hold, 4 out, coat about 30 degrees), sitting down (#24 f584-598: about 12 f, hips first,
then the knees), throwing stance (#34 f0-36: wide, the knee on the side he leans to bends), sideways kick step (#12 f1714-1734).
Always: feet stay where they are (except shift), knees are ROUND arcs, never corners, and in bend they point where the toes point; the knee eases in and out (no straight-to-bent in one frame); the leg starts with the word or one frame before; the arm and face move with it.
At most one leg move per person per shot.

## 3. Tool: legact.py (tested on the owner's scene S12-S13)
Replaces the painted legs by one pair of tubes for every standing frame; hips belong to the body, feet stand where the painted feet stood, openings are behind the coat
by construction. Works with no move at all ("--chars A,B").
    python bpyrun.py -- X.blend hipsocket.py X1.blend              walking legs behind the coat
    python bpyrun.py -- X1.blend legact.py PLAN.json X2.blend --chars S12_monk,S13_shopman
    then gripfix (hands on a fixed prop: the body sinks), hem_clean, shadowfix with tube-leg shadows (shadowfix_j5.py), then the checks
    python bpyrun.py -- X2.blend hemorder.py OUT.json              own check: OVER, THIN, FLIP, ROOTJMP
Test: S12S13_v9 (the version the owner watched) fails hemorder on S13 f1010-1024; after hipsocket + legact: hipsocket OK, hipover OK (6 people, 321 person-frames),
hemorder has one note left, ROOTJMP .09 head widths at f1007 inside the walk (limit .08 is a guess, not from Rick).
Not done: "bend" does not tip the coat (key the lean in the acting); arms and held props are not re-aimed; shadows of the new legs not checked; tested on one blend only;
seated people are not handled. perf.py scenes already have bending legs and do not need legact.
Standard checks stay the street queue's hipsocket.py --check and Q's hem_clean.py --check. hemorder.py is only for testing here.
