# G148 Rick camera easing (Dec 7 ~18:05Z; owner 17:46Z asked for "camera motion easing if he does")
Method: 40 random catalog rows with a camera move (push-in, pull-back, crane, pan, track); per-frame similarity transform between consecutive frames (ORB features + RANSAC, 270x480, caption band masked), speed = |zoom| (px at the frame edge) + pan px per frame, 3-frame smoothing; a move = frames above 15 % of its peak inside one shot. Scripts /root/g148/camprof.py + ana.py (kit copy gap-audit/kit/cam148). Same probe on our rvk4c animatic. Character motion can leak into the estimate (RANSAC keeps the background mostly), so these numbers are INFERRED.

| | Rick (45 moves, 23 videos) | ours rvk4c (17 moves) |
|---|---|---|
| move length | median 70 f (moves fully inside one shot: 36 f) | 56 f |
| constant-speed stretch (>= 80 % of peak) | median 12 % of the move; only 5/45 over 40 % | 21 % |
| symmetric ease-in-out (peak in the middle 30-70 %) | 18/45 (40 %) | 10/17 (59 %) |
| SNAP START, long ease-out (peak in the first 30 %) | 14/45 (31 %): ease-in ~1-2 f, ease-out ~36 f | 5/17 |
| SLOW START, quick stop (peak in the last 30 %) | 13/45 (29 %): ease-in ~54 f, ease-out ~6 f | 2/17 |

Findings:
1. Rick DOES ease every camera move; there are almost no linear (constant-speed) moves. Most of a move is acceleration or deceleration.
2. He uses three easing shapes about equally: ease-in-out (drifts, pans, tracks), snap-in then a long glide out (crash pushes on a punch word, whip arrivals; = rules 384-396), and a long slow build that stops hard (reveal pushes that land on a noun; guide row 8 "eased moves arrive on the spoken noun").
3. Ours leans on the symmetric Bezier default (L.kloc auto-clamped keys). Small gap: pick the shape per move: snap-start for punch words, slow-build + hard stop for a move that lands on a noun, ease-in-out for drifts. No rule card yet (n small, inferred).
