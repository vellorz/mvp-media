# Owner's-eye pass (rule 378) on dc16l_2k.mp4: the 4 replaced shots and 8 seams
Verifier: a separate agent that did not build the video. Video: `/root/dc/out/dc16l/dc16l_2k.mp4` (1440x2560, 30 fps, 2087 frames). I extracted all 2087 frames at full size and checked frame numbering against `select=eq(n\,F)` (f100 matches exactly). I looked at every frame of S02 (f60-168), S04 (f290-416), S11 (f966-1246) and S18 (f1632-1738), and zoomed in on full-size crops at each event. All crops are in `crops/`.

Scope: S02 f64-162, S04 f296-410, S11 f972-1240, S18 f1638-1732, and the seams 63/64, 162/163, 295/296, 410/411, 971/972, 1240/1241, 1637/1638 and 1732/1733.

Q1 nothing passes through anything · Q2 feet planted · Q3 travel takes steps · Q4 held objects can be named at a glance · Q5 tools used the way they work · Q6 structures planted and square · Q7 camera smooth · Q8 one steady shadow

## Targeted checks

### A1. S02 and S11 tosses: NOT FIXED (new failure mode)
**S02 basket: FIXED.** The wastebasket is now open. Its inside back wall shows, and the brown floor sits below the rim. Every ball drops in over the rim and rests inside: ball 1 at f110→f111, ball 2 at f129→f130, ball 3 at f143→f144. There is no lid, and no flat letter lands (`s02_basket_full.jpg`, `s02_land1.jpg`, `s02_land23.jpg`).

**S02 throw: NOT FIXED.** Each ball is a crumpled ball for its whole flight, but it is never in the hand.
- The throwing hand holds a flat sealed envelope with a red seal. It never lets go: it holds it through the wind-up, the throw and the follow-through, every time (f98-f156) (`s02_hand.jpg`, `s02_chest.jpg`).
- Each crumpled ball pops into being in one frame at his chest, over the red vest, where no hand is: f100→f101, f109→f110 and f133→f134 (`s02_spawn.jpg`, `s02_pop.jpg`, `s02_spawn23.jpg`).
- Each ball then flies its own arc down past the desk, apart from the arm. The owner sees a man waving a letter while paper balls shoot out of his chest.

**S02 Q1 (minor, new):** ball 3 lands inside ball 2. From f144 to the end of the shot (about f156), the right-hand ball reads as one ball sunk into another, an open cup with a ball inside it (`s02_merge.jpg`).

**S11 tosses: NOT FIXED.** S11 has four tosses, and none comes from the hand.
- Toss 1: the hand holds the flat envelope f1038-f1041. The ball pops into the air above the paper stack at f1039→f1040, and the envelope vanishes from the hand at f1041→f1042 (`s11_t1z.jpg`).
- Toss 2: the ball pops in mid-air to the right of the hand at f1067→f1068 while the hand still holds the envelope. The envelope vanishes at f1069→f1070 (`s11_t2z.jpg`).
- Toss 3: the ball pops in under the hand at f1103→f1104. The envelope vanishes at f1105→f1106 (`s11_t3z.jpg`).
- Toss 4: the president raises his other, empty hand on the left. The ball pops in at the far right over the stack at f1139→f1140, with no hand near it (`s11_t4z.jpg`, `s11_t3.jpg`).

**S11 basket:** S11 shows no wastebasket. Every ball bounces off the desk's right edge and leaves the frame (f1047, f1074, f1111, f1150). A landing "inside an open wastebasket" cannot be confirmed for S11.

### A2. S18 stamp: FIXED
- From the first frame of the new shot, through the dissolve (f1643), Lincoln holds the wooden rubber stamp, red face down, a little above the PROCLAMATION sheet. No envelope turns into a stamp (`s18_a.jpg`, `s18_zoom.jpg`).
- He holds it there f1643-f1669, raises it f1670-f1676 and brings it down f1677-f1679.
- At f1680 it lands face down on the page. A burst follows at contact, f1681-f1691.
- From f1692 the red YES imprint shows on the page through to the dissolve (f1692, f1700 and f1720 in `s18_zoom.jpg`; also `s18_b.jpg`).
- The stamp never leaves the hand.

### V1. S04 mailman's bag: FIXED, with a minor Q4 note
- In the old build a small case was in his hand, and a large beige sack also appeared at f325 (`old_s04.jpg`). In dc16l he carries one small brown leather mail case, with a letter peeking out, in his left hand.
- It is present in every frame from his entrance (f303) until he leaves at the left edge (about f385): checked on every odd frame and every even frame from f300 to f384 (`s04_bag_a.jpg`, `s04_bag_b.jpg`, `s04_bag_odd.jpg`).
- It never vanishes and never doubles. No second sack appears.
- The heap is envelopes with red wax seals (`s04_heap.jpg`).
- Minor Q4: the case is small, about 60 px wide at full size, so on a phone it reads as a little brown box or purse. A heap of 30-plus envelopes coming out of it is a stretch (`s04_case.jpg`). The large U.S. MAIL sack that the eye16j pass accepted is gone.

### A3 (carried from eye16j, S11 map tear): NOT FIXED
The map tear looks the same as in dc16j (`oldnew_s11.jpg`).
- A white bubble cluster sits on the tear, f1194-f1210.
- The torn halves slide out past the picture-frame moulding onto the wall. The moulding crosses over the paper at f1204-f1222 (`s11_map.jpg`, `s11_map_zoom.jpg`).

## Per-shot grid (dc16l, replaced shots only)
| Shot | Frames | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
|---|---|---|---|---|---|---|---|---|---|
| S02 | 64-162 | **NO** minor (ball 3 sinks into ball 2, f144-f156; a ball spawns overlapping the vest at f101, f110, f134) | n/a | n/a | **NO** (the hand holds a flat envelope that is never thrown; crumpled balls pop in at the chest, f100→f101, f109→f110, f133→f134) | **NO** (the throw doesn't release what the hand holds; the balls fly apart from the arm) | yes (the basket is open, and the desk is square) | yes (slow push) | yes |
| S04 | 296-410 | yes (the envelopes scatter around his feet, not through his legs) | yes (soft contact shade, f308-f315) | yes (strides f303-f312) | yes, minor (a small brown mail case; tiny at phone size, and it pours out a big heap) | yes (raises the case and envelopes tumble out, f322-f340) | yes | yes (truck right) | yes |
| S11 | 972-1240 | **NO** minor (map halves slide past the frame moulding, f1204-f1222; carried A3) | n/a | yes (presidents swap behind the desk) | **NO** (balls pop into existence in mid-air: f1040, f1068, f1104, f1140; the envelope vanishes from the hand: f1041→f1042, f1069→f1070, f1105→f1106; bubble cluster at the tear, f1194-f1210) | **NO** (toss 4: the ball appears on the opposite side from the raised empty hand, f1140) | yes | yes | yes |
| S18 | 1638-1732 | yes | n/a | n/a | yes (rubber stamp from the first frame) | yes (face-down strike at f1680, burst at contact, YES imprint from f1692) | yes | yes | yes |

## Seams
Grade check: I compared mean RGB with dc16j at every seam frame and at untouched frames (f40, f200, f500, f1800). The offset between builds is the same everywhere: about +0.4 R and +0.5 B, a JPEG/encode constant. No grade jump at any seam.

| Seam | Type | Grade | Captions | Motion | Verdict |
|---|---|---|---|---|---|
| 63/64 | dissolve starts f64 (S01→S02) | matches | "about" carries across | smooth | OK (`seam64.jpg`) |
| 162/163 | dissolve ends f162 | matches | "You see," carries across | smooth | OK (`seam162.jpg`) |
| 295/296 | dissolve starts f296 (S03→S04) | matches | "none." carries across | smooth | OK (`seams_rest.jpg`) |
| 410/411 | hard cut (S04→S05) | matches | "groan." carries across | the clerk goes from arms up to arms down at the cut. The same cut and pose change are in dc16j (`old410.jpg`), so this is not new | OK (not a regression) |
| 971/972 | dissolve starts f972 (S10→S11) | matches | "it again." carries across | smooth | OK |
| 1240/1241 | mid-dissolve S11→S12; the luminance ramp is continuous (89→85→84) | matches | "war," carries across | smooth | OK |
| 1637/1638 | dissolve starts f1638 (S17→S18) | matches | "president." then "And" | smooth | OK |
| 1732/1733 | dissolve ends f1732 | matches | "You see," carries across | smooth | OK |

## Every NEW or remaining NO in the replaced shots
| # | Frames | Shot | Q | What is wrong | Fix |
|---|---|---|---|---|---|
| B1 | f98-f156 (spawns f100→f101, f109→f110, f133→f134) | S02 | Q4, Q5, Q1 minor | The throwing hand keeps a flat sealed envelope the whole time. Crumpled balls pop into being at his chest over the vest and fly off on their own (`s02_spawn.jpg`, `s02_pop.jpg`, `s02_spawn23.jpg`, `s02_hand.jpg`) | re-render: put the crumpled ball in the hand from the wind-up (or crumple the envelope in the hand on screen), and release it from the hand at the top of the swing |
| B2 | f144-f156 | S02 | Q1 minor | Ball 3 lands inside ball 2 and they merge (`s02_merge.jpg`) | re-render: offset the landing spot or add collision |
| B3 | f1039-f1150 (pops f1040, f1068, f1104, f1140; envelope vanishes f1042, f1070, f1106) | S11 | Q4, Q5 | Same problem as B1, plus the envelope disappears from the hand. In toss 4 the ball appears on the far side from his raised empty hand (`s11_t1z.jpg`, `s11_t2z.jpg`, `s11_t3z.jpg`, `s11_t4z.jpg`) | re-render as in B1 |
| B4 | f1047, f1074, f1111, f1150 | S11 | (brief) | No wastebasket is in frame; the balls bounce off the desk edge and leave the frame | optional: show the basket, or accept off-screen |
| A3 | f1194-f1222 | S11 | Q1 minor, Q4 minor | Bubble cluster at the tear; the halves slide past the frame moulding. Unchanged from dc16j | optional (as before) |
| V1n | f303-f385 | S04 | Q4 minor | The mail case is tiny at phone size and spills a huge heap | optional: enlarge the case or bring back a sack |
