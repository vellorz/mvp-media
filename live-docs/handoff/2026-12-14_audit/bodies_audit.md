# Bodies and costumes audit: Rick vs v7 (2026-12-14)

**Scope:** torsos, costumes, legs and silhouettes. Nothing was changed.

**Rick sample:** 26 standing torsos measured from 17 videos (01-25). About 10 more were checked by eye (women, robes and 3/4 views).

**Our sample:** 11 torsos from rvk7k v7. Frames come from the mp4 (1440 px) and from the v7 stills, which were upscaled 2x.

**How the numbers were taken:**
- Landmarks were read by hand on ruled crops, at about ±3-5 % per reading.
- HW = head width, measured outer ink to outer ink.
- Colour, shading and texture were measured with numpy/OpenCV.
- Values are given as median [IQR].
- Data are in `bodies_sheets/stats.json` and `landmarks.py`.

Known issues were ignored: double outline, kid scale, lamp clipping, dotted arms and seated suspenders.

## Ranked gaps

1. **Our torso is too squat and too even in width (visibility: high).**
   - Height/width: Rick **1.43** [1.22-1.60] (n=26); ours **1.21** [1.16-1.27] (n=9).
   - Width/HW: Rick .73 [.66-.86]; ours .80 [.73-.90]. Height/HW matches (.98 against .96).
   - Taper, measured as width at 20 % of torso height divided by width at 80 %:
     - Rick .86 (redshirt07 .86, purplekid06 .86, yellowtee21 .93, whitesuit23 .84). Shoulders are narrower and the body is fuller lower down, like a pear-shaped bean.
     - Ours 1.00 (customs .98, postman 1.05, teacher 1.02, choir 1.00). Sides are straight and the shoulders are square.
   - Rick refs: #02 16 s, #07 34 s, #06 34 s, #21 28 s, #23 40 s. Our regular/round kinds render at .90-.96 HW. Rick's "regular" men are .52-.72.
   - This contradicts the Dec 7 C16 finding that widths match. That sample was 8 figures from rvk6.
   - **Fix:** make the bean card narrower at the top (top width about .86 × the 80 % width). Lower the widest row to about 65-75 % of torso height. Cut the regular width to about .68 HW and the round width to about .85 HW.

2. **Shading is weaker than Rick's and sometimes comes from the wrong side (visibility: high/med).**
   - Left-minus-right lightness (L) across the torso: Rick **+14.7** (n=21), lit from screen-left in 81 % of cases. Ours **about +6** (n=7), and 2 of the 7 are reversed: teacher m11 −14, teacher f340 −17, so the scene light is winning.
   - Left-edge gloss over the body colour: Rick +5.5 L; ours −0.6 L.
   - Fall-off to the right side: Rick −10 L; ours about −2 L.
   - Refs: #04 10 s (captain), #25 16 s, #21 28 s, #12 28 s.
   - **Fix:** bake left-key shading into the card: about −12 L on the right third, plus a gloss strip about +15 L. Make costume materials ignore scene light direction (emission/unlit with the baked ramp).

3. **Mid-tone costume colours come out darker and duller (visibility: med-high).**
   - Matched pairs, centre L:

     | Costume | Rick | Ours |
     |---|---|---|
     | Ochre waistcoat | 69 (#03 16 s) | 54 (choir m09); hue 40° against ours 33°, browner |
     | Light-blue shirt | 80 (#12 28 s) | 57-65 (teacher) |
     | Royal navy | 33 (#04 10 s) | 19 (customs) |
     | White suit | 95 (#23 40 s) | 99 (OK) |
     | Police navy | 19 (#02 52 s) | 25 (OK) |

   - Rick keeps costumes bright even at night (#01 22 s coat, L 90).
   - **Fix:** add a per-kind albedo lift (+12-15 L on mid-tones). Clamp the render so the costume median L is within ±5 of the card value.

4. **Interior detail is too fine (visibility: med).**
   - Button diameter: Rick .04-.066 HW (#03 16 s, #23 40 s, #04 10 s); ours .025-.035 HW.
   - Inner ink lines (welts, pockets, lapels): bold in Rick; hairline and low-contrast in ours. Postman pockets and grandma pockets nearly vanish.
   - Line width was not pixel-measured. **INFERRED** from `pairs_rick_vs_ours.jpg`.
   - Detail count is fine: about 5 per adult torso for both.
   - **Fix:** scale buttons to about 1.6×. Draw inner details at about .02 HW in plum ink, with an ink ring on every button.

5. **Too few fabric patterns and no stitching (visibility: med).**
   - Rick: about 13 of 32 bodies carry an all-over pattern:
     - plaid (#05 4 s, #23 46 s)
     - quilting (#22 22 s, #22 10 s)
     - polka dots (#25 16 s)
     - denim (#05 16 s)
     - rivets and woven bands (#22 10 s, #25 28/40 s)
     - fleck (#03 16 s)
     - stripes (#15 4 s)
   - Rick: about 6 of 30 show dashed stitch lines.
   - Ours: 1 of 14 kinds is patterned (sailor), plus faint ribbing. Zero stitching.
   - **Fix:** build a pattern-overlay library (plaid, quilt, dots, denim, fleck, ribs) and a dashed-seam stroke. Assign one per kind in the blueprint.

6. **Women and period garments are all short capsules (visibility: med for period stories).**
   - Rick: ankle dresses with torso about **2.3 HW** (#10 40 s). Robes run 1.7-2.5 HW (#16 16 s, #16 34 s, #10 40 s nightgown).
   - Ours: fishwife, grandma and guestW torsos are .93-1.0 HW, so women read as men with different hair.
   - **Fix:** add dress and robe silhouette classes (torso 1.8-2.4 HW, slight flare, legs .3-.5 HW visible).

7. **Bodies do not narrow in 3/4 view (visibility: low-med; n is small).**
   - Rick 3/4 is about .65 × the front width (#16 34 s against #16 16 s; #12 28 s at .62 HW).
   - Ours: sailor m13 3/4 is .76 HW, against a front card of about .70; choir m07 is about 1.0.
   - **Fix:** apply x-scale .65-.70 to 3/4 torso cards.

8. **Legs (visibility: low).**
   - Length: Rick 1.21 [1.16-1.35] HW (n=21); ours 1.15 (n=6). Within noise.
   - Thickness: Rick .053 HW (n=20). Ours could not be measured cleanly because of the double-outline issue.
   - Kids: Rick kid torsos are plain, with 0-1 details (#06 34 s); our boyF card has about 6. **INFERRED**, low priority.

## Sheets

Main sheets, in `/mnt/project-files/handoff/2026-12-14_audit/bodies_sheets/`:
- `pairs_rick_vs_ours.jpg`: role-matched pairs, normalised to head width.
- `taper.jpg`: torso widths at 20/50/80 % height.
- `ours_cards.jpg`, `ours_cards_zoom.jpg`
- `women_kids.jpg`
- `rick_c00-c12.jpg`, `ours_c00-c04.jpg`: ruled crops the readings were taken from.

Also in that folder: `stats.json`, `landmarks.py` and the scripts.

Working copies: `/tmp/audit_bodies/`.
