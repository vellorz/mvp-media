# C16 VIEWS: Rick's 3/4 torso cards replace the cylinder warp (rule 605) (costume thread, fork V1, Dec 7 2026)

Kit: mvp-media claude/project-thread-3xxwx9 `costumes16/views/view16.py` (+ `sheet_views.py`).
Sheet: `c16_views_v1_vs_rick.jpg`. Columns: Rick 3/4 crop | ours `turn_top` now (cylinder warp) | ours view16 | view16 + capsule_r + shade16.

## Use
```
import cast, view16; view16.apply(cast)   # needs env VIEW16=1 (or force=True)
```
- `turn_top(name, theta)` routes 30-70 deg to the 3/4 cards (qL/qR) and 20-30 deg to slight (sL/sR). Under 20 deg and the 150+ deg back views keep the old path.
- `view16.q_top(cast, name, 'qL'|'qR'|'sL'|'sR')` returns the torso card at the same size and registration as `turn_top` (800x1050, same rows; about 1.04x wider).

## Grammar (numbers from T022 / G53, MEASURED; the implementation choices are INFERRED)
| item | Rick (T022) | view16 |
|---|---|---|
| centre line u | 3/4 0.28 / 0.72 (0.10-0.34 / 0.63-0.84); slight 0.33-0.44 / 0.55-0.63 | 0.28 / 0.72; slight 0.40 / 0.60, piecewise-linear map of u |
| warp | none: stripes, belts and studs stay flat | small elements are translated whole (no squash); elements wider than 0.35 (belts, hems, yokes, suspender pairs) get their points remapped, so belts stay straight |
| far details | far pockets vanish; far suspenders compress to a rim | far closed shapes past \|u-0.5\| > 0.12 and narrower than 0.30 are dropped; far dots and lines are kept but compressed in position |
| lapels | both visible to ~60 deg; far ~0.6x | far lapel-type polys shrink to 0.6x about their own centre |
| buckle | tracks the placket | translates with the centre line |
| width | 3/4 = 0.97-1.26x front (median 1.05) | x1.04 |
| silhouette | convex belly on the facing side, flatter back | +5 % facing side / -3 % back at mid rows |
| shading | dark band 20-35 % of the width on the BACK side | 27 % band at x0.80 L with a soft edge, inside the ink ring |

## Other choices
- **Per-view traces win.** A `rick_outfits['<rick>@qL'/'@qR']` hand trace is used as it is, mirrored for the other side. choirman uses `oldrail@qL`.
- **'cue' characters** (procedural, no Rick trace): the detail layer is the full card minus a `cue=None` card; `tex` fields stay as flat patterns.
  - Thin one-colour rows across the full width (belt, breeches band) stay put.
  - Small parts are translated, or dropped on the far side.
  - Wide centre pieces (V-neck, chain of office, collar) follow the column remap, so the chain medallion gets a mild per-half stretch.
  - Checked on emperor, tsar and priest.
- **shade16 conflict:** shade16 lights from screen-left. On a qR card the back band is viewer-left, which would fight that key light. view16 sets `shade16_side='R'` for qR/sR so the back band and the core shadow agree, following Rick's rule that the back band wins on 3/4. On qL the two already agree (both viewer-right).

## Result (by eye on the sheet, 6 rows)
- **Postman (police #02 0.5 3/4-L):** the placket is at about 0.28. The far pocket is gone and the near pocket and star stay full size. The belt is straight with the buckle beside the placket.
- **organbuilder (railman #03 20.0 3/4-R):** 18 of 22 elements kept. The far pocket is gone, the suspenders are straight and the near button column is full size.
- **choirman (oldrail #03 20.0 3/4-L):** the hand trace is used.
- **teacher (office 3/4-R):** the tie, lanyard and badge move to about 0.66 with no squash.
- **guestM (tophat #23 36.0 3/4-L):** the two button columns are compressed in position, not in shape.
- **The old turn_top** smears and streaks at the edges, bends belts and squashes patterns. view16 has none of these artefacts.

## Still differs / open
- **kidS:** the row's Rick crop (#22 12.0 red cross-hatch headband kid) and our kidS outfit (teal) do not match. That is an outfit-trace mismatch, outside the view question.
- **Police star:** in T022 #02 0.5 Rick's star sits on the FAR chest (u 0.09-0.23), but our front trace (#13) has it near. Rick is inconsistent between videos, so it is left as traced.
- **Arms:** on 3/4 the near arm root moves onto the torso (u 0.55-0.85). That lives in the arm rig and is not done here.
- **Feet:** both feet point the facing way on 3/4. That belongs to `turned_legs` and is not changed here.
- **Turn timing:** a 1-2 f hard swap or 3-4 f stepped turn belongs to the builders.
- **Mild stretch on cue pieces:** wide centre pieces on cue characters get a small stretch (0.56x / 1.44x per half). Traced outfits have none.

## Arm roots on 3/4 cards (C16 fork, Dec 7 ~21:45Z) — kit costumes16/arms/arm16.py (ARM16=1), sheet views/c16_arm_root_v1.jpg
MEASURED by eye on 10 Rick 3/4 frames (#02 0.5, #03 20.0, #05 24.5, #21 40, #22 12, #23 42, #25 14/16/40; crops /home/user/c16/arm/c_*.png). u = from the FACING edge of the torso, v = below the visible torso top (head's lower edge), HW = head width.
| frame | pose | active root u / v | other arm |
|---|---|---|---|
| #02 0.5 police 3/4-L | raise | .02 / .03 (facing outline top) | hidden |
| #03 20.0 railman 3/4-R | handshake | .19 / .20 (placket under the bandana) | hidden |
| #23 42.0 miner 3/4-L | hand to belly | .13 / .17 (facing outline) | straight hang line inside the back edge |
| #25 14.0 kid 3/4-R | carry low | .56 / .04 (neck base) | hidden |
| #25 16.0, #25 40.0, #05 24.5 | idle | both arms hidden | — |
Rick: ONE active arm rooted on the FACING side (median u .13, placket .28) at v ~.17, drawn over the torso toward the facing direction; the other arm hidden 6/9 here (T010: 7/12). T010 keeps 3/4 idle arms at both shoulder edges (5/5, #07); these crops show 3/3 idle with both hidden: idle is left unchanged (open).
OURS before (lib T010 port, rig u .08 + ROOT_CHEST): active root at the card centre (u .46-.54 from the facing edge) and 0.05 m under the pivot (v .28 HW): ~0.35 torso widths (~0.20 HW) toward the back and ~0.11 HW low; the far arm always hangs visible off the far shoulder.
arm16 (lib monkeypatch, NOT an edit of tegld4 lib.py): active near root x = facing x 0.64 shx (u .18), dz 0 (v .16); hz > .15 raise: x = facing x 0.90 shx (u .05), dz +0.05 (v .04); walks keep T010; far arm hidden (hide_render keys on its noodle, hand and cards) while the near arm is active and the far hand is not raised. Needs ch['facing'] (-1 qL, +1 qR; default -near). Logic tested in Blender 4.2 with stub materials (pivot keys x -0.080 / -0.1125, far arm hidden 0-40); not yet rendered in a real shot.
Side note: 'round' bodies (GEO x .179) put the shoulder pivot ~20 px (0.05 HW) outside the torso outline at the pivot row on front AND 3/4 cards (organbuilder outline 241..558 at row 192 vs pivots 221/579); 'tall'/'short'/'kid' sit within 8 px. Not changed here.
Teal lightness: HUE16 coat_c16_hue.json now sets organbuilder (railman) (76,193,185), kidS (headband) (62,185,171), boyF (capboy) (40,162,154) = each role's Rick lit-middle patch (+5.7..+7.7 L, hue/C kept).

## Idle 3/4 arms + round pivots (C16 fork, Dec 7 ~22:00Z) — arm16.py idle mode (ARM16=1), sheet views/c16_idle_arms_v1.jpg
MEASURED by eye (one reader), 15 idle or talking 3/4 figures with no gesture, from 9 videos: #04 7.5 (cook, captain), #05 24.5, #06 9 / 30 (two) / 31.5 (two), #08 10, #13 25.5, #21 39 / 42, #25 16 / 40, #01 21. Crops /home/user/c16/idle/hr.
| class | n | what Rick draws |
|---|---|---|
| none visible | 6 | blank torso (police #06 9, captain #04 7.5, kid #13 25.5, #25 16, #25 40, #05 24.5) |
| near (facing-side) arm only | 3 | hangs inside the facing edge, hand at the hip/hem or bent to the front (#21 39, #08 10, #21 42) |
| both visible | 5 | thin lines ON the torso outline, rooted ~.10-.20 HW under the chin, hanging straight (0-5 deg), hands at the hem (#06 30 x2, #06 31.5 x2, #04 7.5 cook) |
| back arm akimbo | 1 | #01 21 |
=> FAR arm hidden in 9/15 (60 %, wide CI on n=15). When arms are visible they hug the outline; nothing hangs outside the shoulder.
Holding 3/4 (excluded): near arm holds, far hidden 3/3 (#07 33 cowboy, #06 9 police mug, #13 10.5 kid mug).
OURS (lib T010): idle 3/4 = both roots at the shoulder edge (u 1), both arms visible.
arm16 idle mode: on view '3q' with ch['idle'] the far arm is hidden for the whole range except frames where its hand is raised (hz > .15); the near arm stays at the edge (lib u 1, hanging), which matches the visible cases. IDLE_HIDE_FAR = False switches it off. Logic test costumes16/arms/test_arm16_idle.py (far hidden 0-19, shown from the raise at 20).
Round bodies: lib GEO['round'] shoulder x .179 -> .158 (ROUND_SHX), so the arm stroke centre sits on the torso outline (organbuilder outline 241..558 at row 192; the old pivots 221/579 were ~0.05 HW outside). The kit applies it in arm16.apply() before characters are built.
Open: n=15 by one reader; T010 (5/5 idle both visible, #07) disagrees, so a 2nd reader should recount if the owner flags idle arms; the near-only 'bent to the front' variant (#08 10) is not modelled.

## Dec 7 ~22:00Z details34: card add-ons follow the view
- q_top sets `c['_view16'] = view` while it builds the card, and pops it in `finally`. sil16 dress_long uses it: no bodice arc on 3/4, remapped on slight.
- fabric16: every G76 pattern now follows the 3/4 u-map (plaid/check, rib, dots...). stitch16 dashed stitching is expanded after the remap, so far lapels keep their stitch.
- Sheet audit/c16_details_34_v1.jpg.
