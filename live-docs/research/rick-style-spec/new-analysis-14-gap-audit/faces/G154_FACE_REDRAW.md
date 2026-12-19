# G154 Face redraw: our face cards moved closer to Rick's drawings (faces152 patch)

Stamp: 2026-12-07 19:43Z (`date -u`). Agent face-redraw. One measurer. Grade: GUIDANCE.
Sheet: `g154_faces_v1_vs_rick.jpg`. Each row shows a Rick crop, our old teacher `@F` card, and the new card. There are 18 rows.
Code: `/root/g154/faces152.py`, also copied to `kit/faces154/` (not committed). Cards: `/root/g154/tex/teacher_h_*@F.png` (80 cards).

## 1. Correction to G152: its vertical numbers were stretched
G152 resized each tight head box (w x h, median aspect **1.26**) to a 256 x 256 square. That stretched every vertical distance by about 1.26x.
- I re-grabbed all 405 labelled faces as **square** crops from the 1080x1920 frames (`grab.py`) and ran the same `parse.py` on them (`remeasure.py`).
- I kept the 285 clean parses. Excluded: chins that ran into white collars, and skin height over 1.02 W.

| item (fraction of head width W) | G152 (stretched) | **Rick, square crops** | ours old | ours new |
|---|---|---|---|---|
| eye line above chin | 0.579 | **0.479** [0.460-0.502] | 0.431 median, neutral 0.422 | neutral **0.469**; card median 0.492* |
| brow stroke | 0.049 | **0.042** [0.041-0.044] | 0.035 | **0.041** [0.041-0.043] |
| happy arc stroke | 0.037 | **0.033** | 0.022 (happy) | 0.037 (median of 4 arc cards) |
| closed eye | 0.18 x 0.06, st 0.038 | **0.183 x 0.051, st 0.034**, curved | flat dash 0.178 x 0.036, st 0.029 | **‿ 0.180 x 0.050, st 0.035** |
| mouth line stroke (tick/smile) | 0.048 | **0.041** | 0.033 | **0.041** |
| mouth centre below eye line | 0.222 | **0.188** | 0.190 | 0.190 (unchanged) |
| brow gap above eye | 0.193 | **0.171** | 0.158-0.166 | unchanged |
| ring eye | 0.242 x 0.287 (tall oval) | **0.245 x 0.245 (round)** | 0.22-0.24 round | unchanged |
| dot eye (grin) | 0.096 x 0.159 | **0.096 x 0.132** | 0.090 x 0.122 | unchanged |
| deadpan tick mouth | 0.110 x 0.054 | **0.106 x 0.044**, stroke 0.041 | none | deadpan_tick 0.106 x 0.048 |

\* The all-card median includes misparsed cards. Every card moves by the same 35 px (0.046 W).

What this changes in G152:
- The eye-line raise is real, but it is **0.046 W, not 0.12-0.15 W**.
- **Do not** lower mouths, raise brows, stretch rings to tall ovals, or make dot eyes taller. Those differences came from the stretch.

## 2. What the patch does
1. **Raise.** Every traced face (`rick_face_traces.json`) moves up 35 px = 0.046 W. Facial hair follows automatically, because `_fh_fit` reads the same traces.
2. **Thicken.** Thin ink polygons are dilated to Rick's strokes, by role relative to the eye line: brows 0.042 W, eye arcs 0.028 W as drawn (0.033 W by parse.py), mouth lines 0.041 W. Filled shapes are left alone (dots, lid eyes, lens mouths, rings).
3. **Closed eyes.** The flat dashes in content, sigh, closed_annoyed, asleep and smug_laugh become a down-sagging lid curve: 0.18 W box, sag 0.018 W, stroke 0.033 W.
   - **blink** is rebuilt from neutral: same brows and mouth, lids shut at neutral's eye line, so a blink no longer jumps the eyes down.
   - **blink_half** is new (G151 half-lid frame): neutral with the upper half of each eye covered and a lid stroke across the middle.
   - Rick #11@3.33-3.37 s shows that he also uses flat dashes on ring-eyed faces. The curve is the common case (14 faces in G152).
4. **Hair clearance.** `cast.head` is wrapped. If the raise pushes a brow under a character's own hair or hat, the brow moves back down, by at most the raise. The hairline comes from rendering each character once with no features, then caching it.

## 3. New cards
Each new card is added to the teacher at every angle (`''`, `@F`, `@L1-3`, `@R1-3`). Sizes are in W, corrected for the stretch.

| card | build |
|---|---|
| deadpan_tick | Neutral lid eyes and brows, plus a tick mouth 0.106 x 0.044 (stroke 0.041, slight downturn) at +0.179. This is Rick's most common face. |
| talk_lens | Neutral, plus Rick's own traced lens. The old `deadpan` trace was this talk mouth. Placed at +0.197. |
| talk_D | Flat top 0.26 wide, bottom 0.13 deep, ink outline 0.03, inside #3a1418, tongue #c8505a |
| talk_o | Filled ink ellipse 0.09 x 0.095 |
| talk_teeth | Ink lens 0.25 x 0.065 with a white tooth band along the top |
| talk_pursed | Small o 0.10 with a pink inside |
| hmm_curly | Skeptical trace (one brow raised), plus a curly ^ mouth 0.30 x 0.10, stroke 0.047 |
| grin_closed_teeth | Closed ‿ lids, plus a crescent grin 0.46 x 0.143 with 7 separate teeth (a row, not a grid) |
| laugh_squeeze | > < chevrons pointing in (0.15 x 0.11, stroke 0.038), Rick's laugh-trace open D and tongue at 1.2x, and a sweat drop |
| fired_up | V brows 0.23 wide (stroke 0.05, inner ends 0.04 lower), dot eyes 0.10 x 0.135, open D 0.30 x 0.15 with a tongue |
| dot_sweat | No brows, dot eyes 0.082 x 0.115 at ±0.125, small pink-red open mouth 0.115 x 0.057, sweat |
| blink_half | See section 2, item 3 |

## 4. How a builder applies it
```python
import sys; sys.path[:0] = ['/root/cc/src', '/root/mm/gap-audit/kit/faces154']
import cast, faces152
faces152.apply(cast)                # chars=('teacher',) gets the new face keys; dy=35 by default
img = cast.head('teacher', 'talk_D@L2')
```
- To regenerate all teacher `@F` cards into `/root/g154/tex/`, run `python3 faces152.py`. Use `FACES=a,b` to limit the set.
- `apply` patches `cast.TRACES` and `cast.C` in memory only. Run it once per process, before any `head()` call.
- Other characters automatically get the raise, thickening and closed-lid changes, because they use the same traces. They get the new cards only if listed in `chars=`.
- `raise_drawn=True` also lowers `cast.FEATDY` for characters drawn without traces. Untested.

## 5. Not matched or not done
- **smug.** Rick draws it frontal, with a centred one-sided smile. Ours still glances sideways (G152 item 13).
- **Ring pupils** are still off-centre on surprise. G152's ring-shape fix was an artefact of the stretch, so the rings themselves stay.
- Not built: glasses overlays, ring_zigzag, ring_blush_smile, crazy_wink, closed_O.
- The ink lines are dilated as polygons, so the stroke ends get a little rounder than Rick's tapered ends.

## Round 2 (G157)
Stamp: 2026-12-07 21:26Z (`date -u`). Agent faces-round2. One measurer. Grade: GUIDANCE.
Sheet: `g157_faces_v2_vs_rick.jpg` (Rick crop | round 1 card | round 2 card). It has 14 front rows and 6 side-look rows.
Code: `kit/faces154/faces152.py`, updated in place and not committed. New switches: `apply(cast, round2=True, looks=True)`, both on by default.
Cards: `/root/g157/tex/teacher_h_*.png` (84 faces x 8 angles = 672). Scratch: `/root/g157/` (rend.py, stats_sq.py, cmp10.py, sheet.py).
All sizes below come from the square-crop Rick parse (`/root/g154/scratch/rick_parse_sq.json`), in units of head width W.

### 1. Smug, now front-facing
- **Built from:** neutral lid eyes and brows, plus a one-sided smirk centred under the eyes.
- **Smirk:** 0.141 x 0.066 box, stroke 0.044, at +0.168. Rick: 0.141 x 0.068, stroke 0.041, at +0.187, n=42.
- **What it replaces:** the old trace, which glanced sideways and had its mouth 0.116 W off centre.

### 2. Ring pupils are centred
- **Pupils:** each pupil now sits at the centre of its white, in every trace (surprise, manic_grin, terrified, panic_rings).
- **Face position:** front traces whose eye midpoint sat 0.03-0.12 W off the head centre were moved back to centre. There were 14, including surprise (+0.048), oh (-0.087), ouch (+0.086) and snarl (-0.063). Larger offsets were treated as misparses and left alone.
- **Mouth:** sigh's mouth moved under its eyes (+0.086). The other faces G152 named were already handled: smug was redrawn, annoyed is a 3/4 trace, and side_eye draws its own look.

### 3. New cards (every angle)
| card | build | Rick ref |
|---|---|---|
| ring_zigzag | Rings 0.242 W, stroke 0.030, tiny centred pupils 0.041. No brows. Zigzag of 6 teeth, 0.35 x 0.08, stroke 0.045, at +0.228. Sweat drop. | 01@13.8 (0.349 x 0.088) |
| ring_blush_smile | Rings with 0.068 pupils, arched brows at -0.196, pink blush ovals 0.09 x 0.045 at x +-0.20, small open D 0.15 x 0.06 with tongue at +0.194 | 05@15.8 |
| crazy_wink | A > squint on the viewer's left, a 0.23 ring with a centred pupil on the right, and a tooth crescent 0.37 x 0.15 tilted 12 deg at -0.05 x. Rick's grin sits -0.16 x, but on a turned head; we use -0.05 so the grin stays on the head at @L2. The card skips the extra side slide. | 01@15.8, 56.8 |
| closed_O | Sagging closed lids, flat brows at -0.172, tall O 0.21 x 0.29 at +0.228 (maroon inside, tongue) | 22@35.8 (n=1, INFERRED) |

### 4. Side looks: our angle cards did not slide the group enough
- **Before:** cast's `tq` slide is 0.053 W at @L1/@R1, 0.107 W at level 2 and 0.169 W at level 3. Rick's range is 0.08-0.15 W, so level 1 was below it. The dot never moved inside the lid, and the eyes stayed the same width.
- **Patch:** the `head()` wrapper now runs `look()` on every @L1-3 and @R1-3 card:
  1. **Slide.** The whole eye, brow and mouth group slides to 0.09 W total at level 1 and 0.125 W at level 2. Level 3 stays at 0.169.
  2. **Dot.** Each lid-eye dot moves 0.13 of the lid width toward the look side and stays inside the lid ends. The lid keeps its full weight.
  3. **Eye width.** The eye on the look side is 10 % narrower.
  4. **Mouth.** The mouth is re-centred under the eye midpoint (tolerance 0.02 W).
- **Unchanged:**
  - Ring pupils stay centred, as Rick draws them.
  - Faces already drawn looking somewhere keep their pupils: side_eye, look_up, look_down, wink, wink_grin.
  - Level 2 and 3 cards that use Rick's own `_3q` trace are left as they are. Only `smile` has one.

### 5. Top 10 Rick faces against our cards (G152 counts; glasses excluded because they are a costume layer)
| Rick face (n) | card | result |
|---|---|---|
| deadpan lid + tick (88) | deadpan_tick | match: eyes 0.186 x 0.118 (Rick 0.196 x 0.120), mouth 0.106 x 0.048, stroke 0.041 (Rick 0.109 x 0.044 / 0.041) |
| smug (46) | smug | **fixed** (section 1) |
| lid talk (27) | talk_lens and the other talk cards | match on stroke and position (+0.185, Rick +0.198). The lens is wider (0.32 vs 0.24) because it is Rick's own trace. Left as is. |
| stern (27) | stern | **fixed.** The old trace had eyes 0.206 apart (Rick 0.265), eyes 0.056 W low, one brow raised (it read as skeptical) and a 0.27-wide mouth. Now: neutral lid eyes, both brows tilted toward the nose (0.183 W, stroke 0.042), and a flat mouth 0.151 W, stroke 0.046, at +0.181 (Rick 0.150 / 0.046 / +0.195). |
| happy arcs (18) | happy | match: arcs 0.174 x 0.069, stroke 0.029 drawn (Rick 0.182 x 0.068, 0.034). Rick's mouth height (0.123) includes moustaches in the crops, so it is not compared. |
| ring surprise (14) | surprise | **fixed** (pupils and centring). Rings 0.224-0.235, stroke 0.029, pupil 0.066 (Rick 0.242 / 0.030 / 0.072), measured on the trace. parse.py misreads this card. |
| skeptical (10) | skeptical | close: eye stroke 0.094 vs 0.065 and eye height 0.114 vs 0.101. Left alone; G152 rated it MATCH. |
| angry (10) | angry | Matches by eye on the sheet. parse.py misreads the card (it took the brows for eyes). |
| dot grin (10) | grin | match: dots 0.090 x 0.123 (Rick 0.097 x 0.133), mouth 0.456 x 0.141, stroke 0.052 (Rick 0.506 x 0.141 / 0.051) |
| closed lids (10) | blink | match: 0.180 x 0.053, stroke 0.035 (Rick 0.181 x 0.050 / 0.034) |

### 6. Still open
- **Brows sit low.** On the teacher, brows sit about 0.03 W closer to the eyes than Rick's: -0.144 vs -0.175 on deadpan. This comes from the hair-clearance step, which pushes raised brows back under his low hairline. It is character-specific and was not changed.
- **Profiles.** Level 3 profile cards still slide the front face. Rick draws one big dot eye at the edge instead. Not built.
- **Rare faces.** crazy_wink and closed_O rest on n=2 and n=1. Glasses overlays are still not built.
