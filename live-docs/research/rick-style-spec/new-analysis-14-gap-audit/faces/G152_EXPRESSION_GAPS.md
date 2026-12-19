# G152 Rick face drawings vs our face cards: gaps, differences and cards to draw

Stamp: 2026-12-07 19:27Z (`date -u`). Measurer: Claude (agent expression-gaps), one measurer. Grade: GUIDANCE until a second measurer checks the labels.
Sheet: `g152_rick_vs_ours.jpg`. Each pair shows a Rick crop (left) and our nearest teacher `@F` card (right). Red = missing, green = differs.
Scratch and scripts: `/root/g152/` (sample.py, labels.py, parse.py, stats.py, lidpupil.py, rick_parse.json, stats.txt).

## 1. Method
- **Sampling.** One frame every 0.5 s from 24 Rick videos (01-25; there is no 20). The heads detector (`/root/gap/scripts/heads.py`) kept heads at least 60 px wide at 540x960. Repeated crops of the same head were dropped (mean grey difference under 6).
  - Result: 473 crops. 405 are readable faces from 22 videos. 62 are not faces and 6 are extreme eye close-ups.
  - Timestamps are good to about ±0.25 s. One was checked with burst.py (25@13.6-14.0 s).
- **Labels.** Every crop was labelled by hand at 150 px, and unclear ones again at 256 px from the 1080x1920 source. Labels record eye type, brows, mouth and extras.
- **Geometry.** `parse.py` measured the features automatically: 333 of 405 Rick faces and 61 of 68 of our cards parsed. Every number is a fraction of the head width W.
  - Origin: the midpoint between the two eye centres (x to the right, y downward).
  - "Eye above chin" is measured from the lowest point of the head outline.
  - Stroke = the thickest point of a line.
  - Some of our cards misparse, for example `deadpan` (its brows were read as eyes). Those cards were checked by eye.
- **Caveat.** "Not seen" in this sample means fewer than about 1 in 400. The 868-label library (`expression-library/README.md`) is larger evidence for the rare faces, so its counts are quoted in section 5.

## 2. Biggest style differences (measured, Rick median [IQR] vs ours)
| item | Rick (n) | ours (n=61 cards) | fix |
|---|---|---|---|
| eye line height above chin | **0.579 W** [0.545-0.617] (333) | **0.432 W** [0.403-0.503] | Raise the whole feature group by about 0.12-0.15 W. Rick heads are taller ovals and partly hidden by hats, so the exact amount is INFERRED; the direction is not. |
| brow stroke | **0.049 W** [0.046-0.052] | **0.035 W** [0.030-0.041] | Make brows about 40 % thicker. |
| brow gap above eye centre | 0.193 W [0.176-0.208] | 0.166 W [0.137-0.193] | Raise brows by 0.03 W. |
| mouth centre below eye line | 0.222 W [0.203-0.247] | 0.191 W [0.172-0.224] | Lower mouths by 0.03 W. |
| eye spacing (centre to centre) | 0.268 W | 0.267 W | Same. Keep it. |
| dot eye (grin/oh/dot types) | 0.096 x **0.159** (aspect 1.65) (15) | grin/smile 0.090 x 0.123 (1.37) | Make dot eyes about 30 % taller. |
| ring eye | 0.242 x **0.287** (aspect 1.19, tall oval), stroke 0.032 (19) | surprise 0.23 x 0.23, manic 0.245 x 0.22, terrified 0.247 x 0.245 (round or wide) | Stretch rings to tall ovals. |
| ring pupil | 0.067 W solid dot, **centred**: offset at most 6 % of ring width in 26 of 30 eyes. Small-pupil panic variant: 0.040 W (#01@13.8, #07@54.2) | surprise pupils offset −11 % (looking aside); stunned pins 0.021 W | Centre the pupils. Tiny pupils = 0.04 W. |
| happy arcs ∩ | 0.183 x 0.090, stroke **0.037** (28) | happy 0.166 x 0.061, stroke 0.022 | Make the stroke 70 % thicker and the arc taller. |
| closed eyes | **downward curve ‿**, 0.18 x 0.06, stroke 0.038 (14) | blink/content: flat dashes, stroke 0.023-0.028 | Draw a curved lid line with a thicker stroke. |
| deadpan mouth | **tiny tick** 0.110 x 0.054, stroke 0.048 (84) | deadpan: filled dark lens 0.32 x 0.09 | Our deadpan mouth is a Rick *talk* mouth (sheet row 1). |
| lid eye height (dot hangs below lid line) | 0.196 x 0.140 (84) | neutral 0.19 x 0.12, skeptical 0.20 x 0.115 | Let the dot hang about 0.02 W lower. |
| smug | Eyes level and front-facing. A small one-sided smile curve 0.14 W wide, centred under the eyes (mouth offset ~0). | Eyes glance sideways, brows slant, mouth shifted +0.116 W | Redraw frontal. |
| mouth vs eyes | Mouth stays under the eye midpoint (median offset 0.000; IQR within ±0.02) | side_eye −0.127, smug +0.116, annoyed +0.107, sigh +0.137 | Rick does not slide the mouth sideways on its own. |

## 3. How Rick draws a sideways look, and talking mouths
**Looking sideways** (dot and lid eyes; 90 of 386 measured eyes):
- The whole group (brows, eyes, mouth) slides 0.08-0.15 W toward the side the face looks. 22 % of lid-eye faces show a shift over 0.08 W. Examples: 10@43.2-57.2 s (−0.10), 21@50.2-53.2 s (+0.09), 04@6.2 s, 25@19.2 s (+0.17).
- The dot also moves inside the lid, the same way, by 0.10-0.17 of the lid width.
- The eye on the side of the shift is drawn about 10 % narrower (0.17-0.18 vs 0.20).
- The mouth stays centred under the eye pair (|dx| ≤ 0.02 in 36 of 63 shifted faces, ≤ 0.05 in 45 of 63). The exceptions are talking three-quarter faces: 22@0.2-0.8 s and 25@58.2 s, mouth −0.18 W.
- **Ring eyes almost never look sideways:** pupils stay centred. One exception: 22@36.2 s, pupils down-left by 0.11 of the ring width and 0.10 of its height.
- There is no eye white with a moving pupil, except inside rings.
- For full profiles (09@55.8, 10@9.2, 13@16.8, 21@7.2 s), Rick draws one large dot eye at the head edge plus a short mouth line or open D. That is our `@L3/@R3`.

**Talking:** 27 lid-eye talk faces in 7 videos, plus 3 with glasses. That is 7 % of all faces, the third-largest group. Median open mouth: 0.278 x 0.154 W, centred, 0.228 W below the eye line, eyes and brows unchanged. There are 5 shapes:
1. **Lens.** A filled dark lens, 0.28 x 0.10, flat-ish top. Examples: 03@45.8, 46.2 s; 13@20.8 s.
2. **Open D.** A straight top edge 0.26 wide and a semicircle bottom 0.15-0.18 deep. Inside is dark maroon (about #3a1418), with a red-pink tongue blob in the lower 40 %. Examples: 04@10.2, 13.2, 17.8, 18.2 s; 23@35.2 s.
3. **Small o.** A filled dark ellipse, 0.08-0.10 x 0.10-0.12. Examples: 03@46.8, 47.2 s; 13@18.2, 20.2 s; 22@32.8, 33.2 s.
4. **Teeth slot.** A narrow lens 0.25 x 0.06 with a white tooth row. Examples: 01@20.8 s; 22@34.2 s.
5. **Pursed pink o.** A small o with a pink inside, used on three-quarter faces. Examples: 22@0.2, 0.8 s; 25@58.2 s; 21@37.8 s.

The teacher has **no talk cards** (only choirman has talkA-D). Choirman's talkC is a boxy rectangle with top teeth, which Rick never draws. Choirman's talkA "smile-D" is close to shape 2, but it has no tongue and its interior is too red.

## 4. Rick drawings vs our nearest card (405 faces, 22 videos)
Status: MATCH = drawn the same by eye; DIFF = same idea, visibly different (see section 2); MISSING = no card.
| Rick drawing | n | videos | timestamps (first ones) | our nearest | status |
|---|---|---|---|---|---|
| deadpan lid eyes + tick mouth | 88 | 11 | 02@4.2, 04@6.8-11.8, 10@43.2-58.8, 22@38.2-60.2, 21@50.2 | deadpan / neutral | DIFF (mouth, see section 2) |
| smug (lid + one-sided smile) | 46 | 12 | 01@31.8, 02@15.2-19.2, 05@5.8-11.8 (13 in a row), 09@57.8 | smug | DIFF (ours glances sideways, mouth offset) |
| glasses (clear round / cat-eye) over lid eyes | 51 | 4 | 06@55.8-65.2, 13@6.2-47.8, 23@25.8-38.8 | none (only cool_shades) | MISSING costume layer |
| lid talk (5 shapes, section 3) | 27 | 7 | 03@45.8-47.2, 04@10.2-18.8, 13@18.2-21.2 | none for teacher | MISSING |
| stern (angled brows + lid + tick) | 27 | 11 | 03@13.8, 04@10.2, 07@21.2-23.8, 13@16.2-17.8, 25@8.2 | stern | DIFF (brow stroke) |
| happy arcs + small smile | 18 | 7 | 01@35.8, 12@41.8, 23@37.8-48.2 | happy / content | DIFF (arc stroke) |
| ring eyes + o (surprise) | 14 | 6 | 04@9.8, 22@21.8-42.8, 25@33.8, 34.2 | surprise | DIFF (round rings, offset pupils) |
| skeptical (one brow up, lid) | 10 | 7 | 05@0.8, 11@33.8, 15@12.8-13.2 | skeptical | MATCH |
| angry (V brows + lid) | 10 | 6 | 03@14.8-16.8, 22@23.8-25.2, 25@40.2 | angry | MATCH (brow stroke) |
| dot eyes + toothy grin | 10 | 5 | 01@4.2-5.8, 03@45.2, 09@14.2 | grin | DIFF (dot height) |
| closed ‿ lids, calm | 10 | 5 | 01@20.2, 04@14.8-17.2, 10@42.8 | blink / content | DIFF (flat vs curved) |
| closed ∩ arcs + teeth grid | 9 | 5 | 04@5.2, 12@3.8-4.2, 12@30.2, 25@9.2 | cheesy_grin | MATCH |
| lid + toothy smirk | 8 | 5 | 01@6.2, 21@0.2-14.2, 22@48.2 | smug_grin | MATCH |
| ring eyes + toothy grin | 6 | 5 | 01@30.2, 03@12.2-13.2, 09@14.8, 22@36.2, 23@45.8 | manic_grin | DIFF (ring shape) |
| ring eyes + one raised brow + small mouth (doubt) | 6 | 4 | 03@14.2, 08@0.2-5.2, 23@55.2 | worried | DIFF (Rick: no wavy mouth, one brow) |
| ring + teeth grid + sweat | 4 | 2 | 07@54.2-54.8, 15@25.2-25.8 | terrified / panic_rings | MATCH (ring shape) |
| closed ‿ + wide toothy grin | 4 | 4 | 03@35.2, 09@44.2, 15@20.2, 16@32.2 | cheesy_grin | **MISSING** (Rick uses the tooth-row crescent, not the grid) |
| arcs + open D laugh | 4 | 2 | 13@21.8, 25@21.2, 37.2, 38.2 | laugh | MATCH |
| "hmm" curly ^ mouth (lid/closed/lens eyes, ±sweat) | 8 | 6 | 03@37.2-37.8, 07@37.8, 14@16.2, 23@22.8, 09@8.2, 01@32.2, 07@55.8 | skeptical / dazed | **MISSING mouth** |
| profile, one big eye | 4 | 4 | 09@55.8, 10@9.2, 13@16.8, 21@7.2 | @L3/@R3 | not checked |
| side glance (group slide) | 3 | 3 | 15@22.2, 21@15.8, 25@19.2 | side_eye | DIFF (section 3) |
| dot eyes + sweat, no brows | 3 | 1 | 25@13.8-15.8 | nervous | **MISSING** |
| ring + zigzag mouth + sweat | 2 | 1 | 01@13.8-14.2 | panic_rings | **MISSING mouth** |
| ring + blush + small smile | 2 | 1 | 05@15.8-16.2 | surprise | **MISSING** |
| V brows + dot + open D (fired up) | 2 | 1 | 25@36.2, 37.8 | eager | **MISSING** |
| lid + toothy smirk + sweat | 2 | 1 | 21@7.2, 9.8 | smug_grin | MISSING extra (sweat as overlay) |
| chevron eye + ring eye + crooked grin | 2 | 1 | 01@15.8, 56.8 | wink_grin | **MISSING** |
| >< chevrons + open D + tongue + sweat | 1 | 1 | 21@8.8 (12@... in library as wince) | wince / wince_o | **MISSING** (ours has grit or o) |
| >< chevrons + crooked toothy grin | 1 | 1 | 01@0.8 | wince | **MISSING** |
| closed ‿ + tall O (yawn/shout) | 1 | 1 | 22@35.8 | shout | **MISSING** INFERRED (n=1) |
| closed / ∩ + small o | 2 | 2 | 25@17.2, 21@36.8 | whistle | DIFF (ours: lid eyes) |
| one ∩ arc + one dot eye + teeth grid | 1 | 1 | 11@42.2 | squeeze | MISSING INFERRED (n=1) |
| closed ‿ + sweat | 1 | 1 | 25@14.2 | none | MISSING INFERRED (n=1) |
| tired lid + grey under-eye bags | 1 | 1 | 25@16.2 | sleepy | MISSING INFERRED (n=1) |
| gold glinting eyes + grin | 2 | 1 | 25@31.8-32.2 | starstruck | DIFF (gold diamond pupils, not stars) |
| lid + freckle blush | 2 | 1 | 05@20.8-21.2 | proud | DIFF INFERRED |
| others matched: beam_open (22@6.8, 7.8), cool_shades (21@10.8, 13.2), shout (22@47.2), angry_teeth (03@20.8), oh (25@11.8, 41.2), smile+brows (11@56.8, 25@37.2), stunned (14@3.8), squeeze (16@28.2) | 12 | | | | MATCH |
| extreme eye close-up (ring fills frame) | 6 | 2 | 07@43.2-43.8, 09@31.8 | none | MISSING shot card (one giant ring eye, pupil 0.35 of ring) |

Shares: lid-eye faces (deadpan, smug, stern, skeptical, angry, talk, smug_grin) make up 216 of 405 (53 %). Ring eyes: 35 (9 %). Arcs or closed eyes: 47 (12 %). Dot eyes: 19 (5 %). Glasses: 51 (13 %).

## 5. Our cards Rick never uses in this sample (0 of 405)
- angry_squint, asleep, cry_laugh, dazed (as drawn), determined, frown, hypnotized, hypnotized_lids, look_down, look_up, open_smile, panic, rage, rage_red, sad, sad_tears, sad_tilt, shock, sigh, smug_laugh, squint, startle, tongue, wink.
  - The 868-label library does have evidence for these: squint 15, frown 9, asleep 9, sad 8, look_down 6, rage 6, angry_squint 7, cry_laugh 6. So they are rare, not wrong. Keep them.
- Our cards with **no Rick evidence in either set** (later additions): eager, innocent, ouch, queasy, snarl, shout_teeth, sad_tilt, wince_o. They are low priority. Re-check against Rick before using them on featured close-ups. INFERRED.

## 6. Priority list of new cards
Coordinates use the origin and units of section 1, with an x mirror for the left eye. For every card, apply the section 2 globals: eye line 0.58 W above the chin, brows 0.049 W thick at y −0.193, mouth stroke 0.05 W. Line colour = the outline ink.

| # | card | why | spec |
|---|---|---|---|
| 1 | **talk_lens, talk_D, talk_o, talk_teeth** (teacher, and every lid-eye face) | 7 % of faces; the teacher has none | Eyes and brows = the deadpan card, unchanged. Mouth centred at y +0.228. **lens**: filled ink lens 0.28 x 0.10, upper edge flatter than lower. **D**: flat top 0.26 wide, semicircle bottom 0.16 deep, ink outline 0.03, inside #3a1418, tongue a pink-red (#c8505a) half-ellipse 0.12 x 0.05 sitting on the bottom edge. **o**: filled ink ellipse 0.09 x 0.11. **teeth**: lens 0.25 x 0.06, ink, with a white band 0.03 tall along the top inside. Cycle per FACES_DYNAMICS PF3. |
| 2 | **deadpan (redraw)** | 88 faces, the most common drawing | Lid eyes at x ±0.134: horizontal lid stroke 0.19 wide, 0.045 thick, with a solid ink dot 0.10 wide x 0.10 tall hanging from its centre (total eye height 0.14). Brows 0.18 wide, slight arch, at y −0.20. Mouth = **tick** 0.11 x 0.05, stroke 0.048, at y +0.216, x 0 to +0.02, a very slight downturn. Move today's lens mouth to talk_lens. |
| 3 | **hmm_mouth** (as a mouth part, used with lid, closed and lens eyes) | 8 faces in 6 videos | Curly inverted V: centre peak at y +0.23, both arms fall to y +0.29 at x ±0.13, and the tips hook up 0.02. Total 0.30 x 0.13, stroke 0.054, round caps. Variants: lid eyes + one brow raised 0.04 (skeptical_hmm); closed ‿ eyes (closed_hmm); + sweat (awkward). |
| 4 | **chevron_laugh** (><, open D, tongue) | Rick's laugh-cringe (21@8.8; library 'wince' refs) | Each eye a chevron pointing in toward the nose (> on the left, < on the right): 0.17 wide, 0.14 tall, stroke 0.045, centres at x ±0.14, y 0. No brows, or short brows lifted to y −0.22. Mouth = open D 0.35 x 0.21 at y +0.20 with a tongue (spec 1). Sweat drop at the upper outer side (x +0.33, y −0.20, 0.06 x 0.09, light blue with an ink outline). Variant: crooked tooth-row grin (01@0.8). |
| 5 | **closed_grin** | 4 faces in 4 videos | Closed ‿ lids, 0.18 wide, sag 0.04, stroke 0.038, at x ±0.14. Brows optional at y −0.19. Mouth = crescent grin 0.46 x 0.17 at y +0.257: top edge nearly straight, bottom curved; a white tooth band with 6-8 separate vertical ink tooth lines (not a box grid); ink outline 0.035. |
| 6 | **fired_up** (V brows + dots + open D) | 25@36.2, 37.8 | Brows 0.23 wide, stroke 0.063, inner ends 0.05 lower than outer (~25° slope), at y −0.18. Dot eyes 0.10 x 0.15 at x ±0.15 (eye shape INFERRED: brows and eyes merged in the parse). Open D 0.37 x 0.22 at y +0.30, inside #3a1418 with a red tongue. |
| 7 | **dot_sweat** (blank worry) | 25@13.8-15.8 | No brows. Dot eyes 0.08 x 0.14, spacing 0.19-0.27 (narrow spacing measured on three-quarter faces; front value INFERRED 0.25). Small open mouth, filled pink-red 0.12 x 0.07 with an ink rim, at y +0.255. Sweat drop at x +0.30, y −0.15. Variant: closed ‿ + sweat (25@14.2). |
| 8 | **ring_zigzag** | 01@13.8-14.2 | Ring eyes 0.24 x 0.28, stroke 0.032, tiny centred pupils 0.045. Mouth a zigzag of 5 sharp teeth (4 valleys) 0.35 wide x 0.11 tall, stroke 0.05, at y +0.27. Sweat drop. Fixes the panic_rings mouth. |
| 9 | **ring_blush_smile** (delighted awe) | 05@15.8-16.2 | Ring eyes 0.24 x 0.25, pupils 0.068 centred. Short arched brows at y −0.205. Pink blush ovals 0.08 x 0.04 at x ±0.24, y +0.13 (no hatching). Small open smile D 0.17 x 0.075 at y +0.20. |
| 10 | **crazy_wink** (> + ring + crooked grin) | 01@15.8, 56.8 | Left eye chevron > 0.15 x 0.12. Right eye ring 0.22 x 0.26 with a centred pupil 0.06. Mouth = tooth-row grin 0.40 x 0.18, tilted ~12° and shifted −0.09 x toward the chevron side, at y +0.30. |
| 11 | **closed_O** (yawn / sung note) | 22@35.8 (n=1, INFERRED) | Closed ‿ lids as in card 5, brows flat at y −0.18. Mouth a tall O 0.21 x 0.34 at y +0.27, inside #3a1418, a tongue in the lower quarter. |
| 12 | **glasses overlays** (costume layer, not a face) | 51 faces, 13 % | Round: two circles 0.25 W across, stroke 0.022, bridge 0.05, lenses lightly grey-tinted. Cat-eye: tilted trapezoids 0.26 x 0.17, dark red-brown frame stroke 0.04. Eyes inside are lid eyes at 0.8 x scale. INFERRED sizes (n of 3 characters). |
| 13 | small fixes | | Rings → tall ovals (aspect 1.2) in surprise, manic_grin, terrified, panic_rings; centre all ring pupils. Dot eyes → 0.10 x 0.16. Happy arcs stroke → 0.037. Closed eyes → ‿ curve (blink, content, closed_annoyed). Smug → frontal, mouth centred. Whistle → closed ∩ eyes + small o 0.12 x 0.14 (as the library spec says; the teacher card has lid eyes). Starstruck → gold diamond pupils with a white glint (25@31.8). |

## 7. Limits
- One measurer, sampled at 2 fps. Rare drawings (n ≤ 2) are marked INFERRED where the spec goes beyond what was seen.
- Video 04 (chef) and video 05 (smug) together supply 72 faces, so their faces carry heavy weight in the deadpan and smug medians.
- The eye height above the chin depends on head shape: Rick's heads are taller ovals, often under hats. Treat the size of the shift as INFERRED, but its direction is consistent: 326 of 333 parsed Rick faces sit above 0.41 W (5th percentile 0.48) vs our median 0.43.
- Our cards were measured on the teacher `@F` view only. Angle variants @L1-R3 were not checked.
