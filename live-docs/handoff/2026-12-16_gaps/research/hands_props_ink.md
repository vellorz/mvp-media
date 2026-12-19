# Hands on props + outline (ink) thickness: Rick vs ours (2026-12-16)

Frames: /tmp/hp (full-res 1080x1920 PNG grabs). Sheet: hands_ink_sheet.jpg (rows 1-3 Rick props, row 4 ours, row 5 ink crops at the same scale, bottom: face blobs used for the measurements).
Rick sources: R = mvp-bridge/reference/rick-new/full/<nn>, S = rick-style-spec/videos/<nn>. Ours = /home/user/gap/full.mp4.
Labels: [M] = measured by script, [E] = judged by eye.

## B) Ink thickness (numbers first) [M]
Method: the bright face card is flood-filled from a seed. On rows within ±15% of the face's center height, the dark run just outside the card's left and right edge is measured at half-max (between the darkest outline pixel and the brighter of the face or the background). Median of all rows. headW = outer-edge to outer-edge.
Rejected samples: hats, hair or a prop on the sides, and failed blobs (R a01 sheriff, chef a11, k4b, k7 top-hat, k8 worker, k5 soldier, a13 woman with hair on the sides, O o26 man).

| who | src | headW px | ink px | ink/headW |
|---|---|---|---|---|
| R boss | R12 14.5s | 461 | 12 | 2.6% |
| R chef | R04 47s | 413 | 12 | 2.9% |
| R top-hat man | S23 47.5s | 409 | 9 | 2.2% |
| R reporter man | R35 29s | 320 | 12 | 3.8% |
| R pool man | S21 37.5s | 319 | 6 | 1.9% |
| R policeman | R35 8.5s | 285 | 11 | 3.9% |
| R captain | R04 8s | 214 | 10.5 | 4.9% |
| R kid (background) | R10 19.5s | 174 | 9 | 5.2% |
| R kid (background) | R10 20.5s | 172 | 10 | 5.8% |
| R far adult, red | R10 40s | 150 | 8 | 5.3% |
| R far adult | R24 13.5s | 125 | 5 | 4.0% |
| R small soldier | R22 22.5s | 81 | 4 | 4.9% |
| O bowler adult | 38s | 223 | 15.5 | 7.0% |
| O bowler adult | 37.5s | 189 | 15 | 7.9% |
| O kid L | 54.5s | 151 | 19 | 12.6% |
| O kid R | 54.5s | 169 | 17.5 | 10.4% |
| O kid | 53.5s | 140 | 20 | 14.3% |
| O kid | 53.5s | 154 | 20 | 13.0% |
| O kid R | 37.5s | 127 | 18 | 14.2% |
| O woman | 26s | 317 | 22 | 6.9% |
| O baker | 22s | 432 | 21 | 4.9% |
| O fisherman close-up | 12s | 808 | 32 | 4.0% |

Torso [M, 2 samples]: R reporter torso 10 px (head 12), R policeman torso 11 px (head 11), so Rick uses the same ink on the torso as on the head. Our torsos could not be measured cleanly because the arm slots sit right next to the outline. [E] Our kids' torso ink looks the same as their head ink: a thick dark "sticker halo" around the whole cut-out, hat included.

Findings:
- Rick's ink is neither a constant pixel width nor proportional to size. Best fit [M]: **ink_px ≈ 0.59 · headW_px^0.49 ≈ 0.6·√headW** (at 1080 wide). That gives about 3% of head width for adult heads of 300-460 px and about 5% for small or far heads of 80-175 px. Range seen: 4-12 px. No Rick head card measured over 12 px of ink.
- Ours is 1.8-3.0x thicker than that curve at every size. Adults are 1.8-2.0x. Kids are the worst at 2.4-3.0x: 17.5-20 px on 127-169 px heads, where Rick would use about 6.5-7.5 px. Our kids also carry thicker ink in absolute pixels than our adults (18-20 vs 15). That is backwards: Rick's ink gets thinner as the character gets smaller.

**Target rule:** `ink_px = clamp(0.6 * sqrt(headW_px), 4, 13)` at 1080x1920, the same value for head, torso and hat outlines of one character. Check: kids at 140-170 px should get 7-8 px; adults at 200-450 px should get 8.5-12.5 px. If the stroke is in world or texture units, compute it per shot from the head's projected width, or in practice scale our current stroke by about 0.45 for adults and 0.37 for kids. QA gate: measured ink/headW ≤ 6% for heads under 200 px and ≤ 4% for heads over 300 px.

## A) Hands on props: Rick (12 moments) [E]
| # | src, t | prop | hands | height vs face | overlaps face card? | layering |
|---|---|---|---|---|---|---|
|1|S23 14.5s|newspaper (wider than the head)|both at the outer side edges; a hand dot shows at the top-left corner|chin to belly; top edge just under the eyes|YES, mouth and chin hidden, eyes and brows fully clear (a "reading" beat)|paper in front, arms hidden behind|
|2|R12 14.5s|gift box|both; arms go behind the box, round hand dots sit on the side edges|chest; lid at the chin (bow touches the chin)|no|box in front of the arm lines|
|3|R22 13s|perforated board|hand dot on the left edge|chest to belly; top at the chin|no|board in front|
|4|R04 47s|oil can|one palm over the cap (arm arcs over the top), the other at the bottom-right corner|chest, below the chin|no|can in front of the torso, hand on top|
|5|R12 41.5s|cups|hand behind the cup; cup drawn over the fingers|chest to mouth (straw)|no|cup in front|
|6|R10 56s|IOU papers|one hand at the hip, gripping a corner|hip|no|papers in front of the hand|
|7|S21 11.5s|briefcase|one hand on the handle, arm hanging|hip, at the side|no|case below the hand|
|8|S23 48.2s|dynamite stick + coat|stick gripped at the bottom end and raised beside the head; the other hand holds the coat edge|beside the head|no (the stick sits next to the face card)|hand over the end of the stick|
|9|R35 29s|microphone|grips the bottom of the handle|chin height, beside the other character's face|no|mic in front|
|10|R10 40s|paper card (far)|one hand at the right edge|chest|no|card in front|
|11|R22 9s|board at the side|one hand on the edge|hip, at the side|no|board in front|
|12|R22 0.5s|crank box|hand on the crank|waist, at the side|no|-|

Ours [E]:
- 22s baker, 26s and 27s top-hat man: the paper is raised over the mouth and chin with the eyes clear, like Rick #1. But the paper is **narrower than the head**, so the face card shows on both sides and the paper reads as stuck onto the face. Rick's paper is wider than the head (about 1.4x).
- 38s and 54.5s kids: open books at the chest with the top edge at the chin (fine), but the **hands are dark blobs in the middle of each page**, so the palms read as pushed through the book. Rick never puts a hand inside the face of a prop.
- 27s: same as 26s (narrow paper over the lower face). 28s: paper at the chest, Rick-like.

## Rules (never again)
1. **Hands go on the edges.** A grip is a hand dot on the prop's outer side edge (or on top or under it), overlapping the prop silhouette by no more than half the dot. Never place a hand dot inside the prop face. For open books, put hands on the outer cover edges at mid-height or under the bottom edge, never on the pages.
2. **Layer order: body < arm line < prop < hand dot.** The arm line stops where it meets the prop edge. No arm line or hand crosses the face of a prop, and the prop never cuts through an arm except where the arm goes behind it.
3. **Default height:** the prop's top edge is at or below the chin (bottom of the face card), centered on the chest or belly. Boxes may touch the chin.
4. **Face overlap only for a deliberate reading or hiding beat:** the prop must be at least 1.2x the head width (no face card visible on both sides), the top edge stays below the eye line (eyes and brows fully visible), and the hold is short. In every other case the prop never overlaps the face card.
5. **One-hand carries** (bags, papers, tools) hang at the hip, at the side of the body, clear of the torso center. Long props are raised beside the head, never across it.
6. **Kids follow the same rules.** The book is at most 1.3x the torso width and sits at the chest with hands on the cover edges, and the prop stays inside the character's silhouette width + 30%.
7. **Ink:** `ink_px = clamp(0.6*sqrt(headW_px), 4, 13)`, the same on head, torso and hat. Never give small or kid characters thicker absolute ink than the adults in the same shot.
