# G117 Head colour FX (Dec 7 14:43Z)
Probe: /root/g61/v117/tint.py <vid> t0 dur x0 y0 x1 y1 = median Lab of head pixels (L>60) per 30 fps frame.
Search: catalog + frame logs list only TWO kinds of Rick head colour change; no sick-green, cold-blue or pale heads found in 23 videos (n=0, do not invent them).

1. RAGE FLUSH (#16 33.27-34.3, 'screamed' onset 33.52; n=1, INFERRED)
   - White head L 97 a 0 b 5 -> L 72 a 37 b 29 (salmon red-orange, NOT pink, NOT pure red).
   - Starts 1 f BEFORE the word (33.47), ramps over 6 f (ease-out, half way at f3), then HOLDS to the shot end (no fade back inside the shot). Face swaps to teeth-rage 2 f before the word; steam puffs at both head sides from +1 f; sweat drop (pale blue) kept on.
   - Ours: teacher_h_rage_red is a static texture, median L 81 a 10 b 7 (pale pink, ~1/4 of the hue strength), no ramp. GAP: hue/strength and the 6 f ramp.
2. BLUSH (#14 f179/f186/f679 emperor + guards + courtier, #10 f1213 smug; n=4)
   - Two pink cheek ovals under the eyes (~#F2A0A8), head stays white; POPS in 1 f (no ramp), 3-5 f before the laugh/stress word (#14 5.95 vs 'burst' 6.12), held through the following faces of the laugh.
   - Ours: rage has ~4 % pink texels, other faces 0; no blush variant to overlay. GAP (small): a blush overlay card that can sit on any face.
Fix sketch (not built, needs owner OK): head tint = card material mix toward (L72,a37,b29) keyed 0->1 over 6 f from word-1 f; blush = overlay card on the face disc, on/off in 1 f.
