# Heads & faces audit: ours (v7 pilot) vs Rick, 2026-12-14

Units: HW = head width (the skin area at its widest row). "Ours" = v7 render frames at t (s) of rvk7k_pilot_v7_sound_S04-S12_internal.mp4, and face2cards. Rick = video number_time in seconds.
I left out the issues that are already being fixed (double outline/seam, S12 moustache, kid scale, lamp clipping, dotted arms).
I sampled 10 Rick videos (01,06,08,10,14,21,23, plus the index tiles of 03/05/12/16/18) and made 11 measured Rick head crops and 11 of ours. Features I checked that already MATCH Rick: eye width (.19 vs .20 HW), eye spacing (.275-.287 vs .267-.286), eye-to-mouth drop (.19 vs .18-.22), mouth width, outline colour (ours 44,24,37 vs Rick ~41-65,24-26,27-35).

## Ranked gaps (biggest first)

1. **Skin renders as clipped pure white, with no form shading and no scene tint. Visibility: HIGH.**
   Rick (23_48, 23_4, 01_20, 21_36, 08_52): 0-4% of skin pixels are >=253. Skin median is cream, e.g. (253,235,212) in a warm mine and (250,244,234) at night. There is a side gradient: the thirds luma is 222/238/238 in 23_48 and 238/216/208 in 23_4. Skin takes the scene colour: R-B is +14 to +80 in warm scenes, and the skin goes blue or purple in 08_60 and 10_32.
   Ours: 34-81% of skin pixels are clipped (t=3.5 61%, t=10.5/11.5 81%, t=5.5 66%, t=8.5 43%). The thirds luma is 255/255/255 and R-B is 0. The card itself is fine: (251,244,241) with p5 luma 215. So the render's light or tonemapping is blowing it out.
   Fix: shade the head card with lighting and cap it at about 0.93 albedo. Multiply it by the key-light colour. Add a 10-15% darker shadow side away from the key light. Keep the card out of bloom and exposure.

2. **Head silhouette is a perfect circle, where Rick's is a full-jawed "bun". Visibility: MED-HIGH.**
   Width below the widest row, at 75% and 90% of the depth to the chin: Rick .69 / .49 (medians of 9 heads, range .61-.71 / .38-.51). Ours (cards) .63 / .40, and the render is .63-.65 / .40-.42. A true circle is .66 / .44, so ours is narrower than a circle at the chin, and Rick's chin is about 20% wider. Rick's heads are also slightly lumpy (14_4, 08_60).
   Fix: redraw the head mask with a superellipse lower half (n about 2.5) and nudge the widest row toward eye level.

3. **Hats are glossy 3D props, where Rick draws cel-shaded hats with thick outlines. Visibility: HIGH (S05/S06 bowler, S12 top hat).**
   Rick (23_36, 23_48, 06_0.5, 01_20): hats are flat colour with 1-2 tones and a clean outline as thick as the head outline. The top hat crown is about .78 HW wide and the brim about 1.24 HW.
   Ours: the bowler at t=7.5/8.5 has a specular hotspot and a fuzzy, jagged halo instead of an ink line. The S12 top hat crown is about .9 HW and the brim about 1.1 HW. The hat sizes are approximate, measured by eye from the crops (+/-.05). The specular and outline findings are INFERRED from looking at the crops.
   Fix: make hat materials toon-ramp and unlit-ish (no specular), use the same ink-line pass as the head, and set crown and brim widths to Rick's.

4. **At a 3/4 turn our features slide but nothing foreshortens. Visibility: MED.**
   Ours (cards L1/L2/L3): the eye-pair centre moves -.10/-.13/-.17 HW. Eye spacing stays at 93% of the front value (.268 vs .287), and the far eye only narrows to 90%. The head outline is identical at every angle (W stays 759 px), and there is no ear.
   Rick 14_4: the eye pair is shifted +.13 HW, spacing drops to .21 (about 75%), and the far eye is .172 vs .196. Rick 23_4: the features slide toward one side and an ear bump with inner lines shows at about .77-.83 HW on the back side (the position is measured; the "ear" reading is from looking).
   Fix: at L2/L3 and R2/R3, compress spacing to about 0.75-0.8, add an ear card on the trailing side, and bulge the leading cheek outline slightly.

5. **Outline weight is uniform, where Rick goes thin on the lit side and thick on the shadow side. Visibility: MED.**
   Ours: around the lower half the card outline is .032-.043 HW (p10-p90) and the render .041-.053. Rick: the lit side is .011-.032 and the shadow side or chin .056-.11 (consistent with the known .021/.058).
   Fix: drive the ink width from the light direction, .02 HW on the lit side and .06 on the shadow side.

6. **Hair is flat helmets or symmetric clown-like side tufts. Visibility: MED.**
   Rick (08_52, 10_32, 14_4, 21_36, 23_48): hair caps have an ink outline, 3-8 interior strand strokes and an irregular silhouette, and only small dark tufts show under hats. Ours: boyF/guestM have big symmetric brown ear-tufts (cards), the grandma hair is flat grey, and the gent card carries an odd brown bar on top. INFERRED (visual).
   Fix: build a hair library from Rick crops with outlined shapes and strand strokes.

7. **Brows are too thin and eyes too soft. Visibility: LOW-MED.**
   Brow thickness (area/width): Rick .028-.043, median .033. Ours in the render: .018-.026 in 4 of 5 frames, while the neutral card is .035. So the thin brows come from the expression cards that were used (the cause is INFERRED). Our eyes are flat plum with p10 luma 31-38, where Rick's have a black core with p10 luma 0-16. Rick's eyes also have about 15-20% more area (area/width .061-.075 vs .055-.058).
   Fix: set a minimum brow stroke of .03 HW on all expressions, give the eyes a #000-ish core, and make eye height about +15%.

## Contact sheets
- Rick heads: /mnt/project-files/handoff/2026-12-14_audit/faces_sheets/sheet_rick_heads.jpg (also /tmp/audit_faces/sheet_rick_heads.jpg)
- Our heads: .../faces_sheets/sheet_ours_heads.jpg
- Card turns L3..R3 (6 kinds): .../faces_sheets/cards_turns.jpg
- Segmentation check overlays: .../faces_sheets/ov_sheet.jpg
- v7 stills: .../faces_sheets/ours_stills_sheet.jpg
- Scripts and raw numbers: /tmp/audit_faces/ (meas.py, auto.py, prof.py, cards.py, *_meas.json)
