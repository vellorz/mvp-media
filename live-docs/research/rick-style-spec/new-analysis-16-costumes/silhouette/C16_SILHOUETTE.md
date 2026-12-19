# C16 garment silhouettes (costume thread, Dec 7 2026 ~20:00Z, fork F2)

Gap: cast._sil gives every character the same capsule torso. Rick changes the garment OUTLINE for long and flared clothes.
Kit: mvp-media costumes16/sil/sil16.py (cast.json "sil" per character; sil16.apply(cast) monkeypatch; characters without "sil" render
pixel-identical: capsule diff 0 on postman body and teacher split_body). Sheet: c16_sil_v3_vs_rick.jpg (v1, v2 kept): Rick | ours capsule | ours sil16.
Tools: sheet16.py (sheet), gridcrop.py (1080 crops with a 50 px grid for hand measuring).

## Method
1 fps contact sheets of #04 #10 #14 #15 #16 #17 #22 #25 read by eye; one 1080 frame per class measured by hand on a 50 px grid
(MEASURED-by-eye, about +-0.1 HW; n = 1-3 per class, so GUIDANCE grade, not a 99 % rule). HW = head width, HH = head height.

## Classes (Rick evidence, numbers)
| class | Rick examples (video t s) | shoulder / mid / hem (HW) | length collar->hem | hem shape | legs below hem |
|---|---|---|---|---|---|
| capsule (default) | most named characters; #25 t26 samurai armour (0.63/0.63, 0.76 HW long), #25 t10 captain robe-over (0.88, 0.96 HW) | 0.6-0.9 | 0.95-1.3 HW | round | full legs |
| tunic_flare | #22 t7 blue + green tunics, #22 t41 white artisan, #22 enemy yellow tunics | 0.79-0.94 / = / 0.97-1.09 (hem x1.16-1.23 of the body) | 1.25-1.31 HW | flat, small round corners; flare from the belt (~45 %) | ~0.8-1.1 HW |
| skirt_flare | #22 t10 commander (brigandine + red skirt), #14 t42 guards (scale armour + red skirt), #22 t7 chainmail guard | 0.93 / 0.99 / 1.34 (x1.44); guard x1.29 | 1.39-1.74 HW | flat, sharp corners, kink at the belt (~60 %) | 0.5-1.2 HW |
| robe_ankle | #16 t14.5 priest, #10 t24-26 nightshirt | 0.74 / 0.80 / 0.87 (x1.18) | 1.82 HW | flat with a hem band, round corners | ~0.5 HW |
| robe_floor | #14 t44.5 inventor, #14 t21-26 emperor, #14 courtiers | 0.83 / 0.91 / ~1.05 (x1.27) | 2.1 HW | flat, slight flare | feet only |
| dress_long (women) | #10 t56 wife (maroon), #10 t19-21 orange woman, #10 t25 yellow woman | 0.76 / waist 0.80 / 1.06 (x1.39); bodice straight to the waist (~40 %) then A-line | 2.4 HW | flat, on the floor | none (feet hidden) |
| cape | #17 t0-6 red king, teal king | robe as robe_ankle + cape from the shoulders to ~ankle, hem ~1.3-1.5 HW | to ankle | wavy (scalloped) | feet |

Frequency (named characters, the 8 scanned videos, by eye): capsule ~85-90 % (matches T019 ~90 % bean); tunic/skirt flares ~6-8 %
(mostly #22, #14 guards); long robes/dresses ~5 % (#10, #14, #16, #17); capes 2 characters (#17). Long and flared garments are
SETTING-BOUND: medieval, ancient Asian, 1800s women. Modern stories stay capsule. NOT seen: coat tails on a front card (#15 captain
and #03 conductor are capsules; tails only in side views, unmeasured), aprons change no outline (#04 chef, #17 smith are capsules with an apron panel).

## Kit numbers (cast card space; floor = _my(1056) ~ 1006)
Widths are ratios to our capsule shoulder half-width w0; the capsule's own mid bulge is 1.26 w0, so Rick's hem/mid ratios are applied on 1.26 w0.
Shoulder cap = exactly the capsule's (arm pivots, collar, head seat unchanged); only the outline below the chest changes.
- tunic_flare hem row 660 (legs ~0.8 HH), hem 1.52 w0; skirt_flare 700, kink at 0.595, hem 1.86 w0; robe_ankle 820, hem 1.48 w0;
  robe_floor 975 (feet show), hem 1.62 w0; dress_long 1012 (feet hidden), bodice to 0.40 then hem 1.76 w0; cape robe 900 + cape 960,
  cape hem 2.3 w0, wave 14 rows, cape colour cast.json "cape" (default coat x0.72), cape drawn behind the robe with inner shadow + 2 folds a side.
- Overrides: "sil_hem" / "cape_hem" (rows).
- Verified: split_body puts the whole garment in the torso card (robe_floor rows 92-989; cape 92-980; tunic 92-678); turn_top and walk2_legs run.

## Caveats for builders
1. Long classes (robe_ankle, robe_floor, dress_long, cape) pivot leans at HIP_ROW 520, so a lean swings the whole robe like a board.
   Keep leans <= 15 deg for them, or (better, TODO) split the robe at the waist. Leg-card poses (crouch, lunge, kneel, sit) are hidden
   under floor-length robes: Rick never shows those for robed characters in the sample (they stand, walk, and gesture). Walk: feet shuffle under the hem (Rick #10 wife walks this way).
2. rick_outfits u,v traces map over the whole garment box. That is right for outfits traced on Rick's robed characters (whole robe),
   but wrong for a capsule-traced outfit put on a long class (buttons stretch): trace robe outfits from robe frames (rule 621).
3. Outside this kit: our torso is narrower than Rick's overall (our capsule 0.51-0.64 HW wide vs Rick 0.63-0.94, T019 median 0.69-0.71 HW); see WK in cast.py. Flagged, not changed.

## Which of our roles use which class (INFERRED from the setting rule)
- Medieval / ancient / Asian court stories: soldiers and workers tunic_flare; armoured guards and commanders skirt_flare;
  priests, monks, scholars robe_ankle; emperors, officials, inventors in robes robe_floor; kings and queens cape.
- 1800s-1900s women in long dresses (Reykjavik grandma/fishwife only if their era is pre-1920): dress_long. Modern women: capsule.
- Nightshirts and nightgowns: robe_ankle.
- Everything modern (police, office, rail, sailors, kids): capsule (no change).

## dress_long bodice v-map (Dec 7 2026, C16 pattern pass)
Rick #10 t56 wife: the waist band is a straight full-width band ~0.03 W thick at 0.31 of neck->hem, under a capsule bodice that ends round at ~0.41, over a near-straight skirt. Ours drew the traced v 0.32 band at 0.335 (cast maps v to .07+.93v of the card). Fixes:
- sil16 class `vmap` [(0,0),(0.32,0.30),(1,1)] for dress_long, applied to the current character's Rick outfit (details + finish) through a wrapped `expressions.rick_outfit`. The band now draws at ~0.31.
- The wife10 seam was changed from a V to a straight band (patch_patterns16.py).
The older LIB note of "55 %" did not reproduce: before the fix the band was measured at 0.335.
Open: Rick's bodice is a separate capsule overlapping a straight column skirt. Ours is one A-line outline, and the hem flare (x1.76) is wider than this Rick frame shows.

## dress_long v3 (Dec 7 ~21:10Z, C16 dress fork)
MEASURED by hand on Rick #10 t56, t58 (wife, front), t43 (wife 3/4) and t25 (yellow woman). Rick's long dress is a capsule bodice over a near-straight skirt:
- the bodice is 0.79-0.86 HW wide;
- the band sits at 0.31-0.33 of neck-to-hem;
- the bodice bottom is rounded and inked across the skirt at ~0.40;
- the skirt starts about 0.96 of the bodice width;
- the hem is x1.03-1.14 of the bodice (0.85-0.95 HW);
- neck-to-hem is 2.2 HW, with a flat hem on the floor.
Ours v1/v2 was one A-line flaring to x1.47 of the bodice.
v3 changes:
- `bodice=dict(t=0.27, hw=1.15, r=0.70, skirt0=1.00, hem=1.22)` (w0 units).
- `_bodice_geom` builds the corner-arc notch into the profile, sampled at n=160 for this class only.
- `_dress_body` inks the rounded bodice bottom.
- Measured on our card: bodice 0.60, notch 0.53, hem 0.64 of the test head width, so hem/bodice x1.07, and the bodice bottom lands at ~0.41 of neck-to-hem.
The waist-band vmap is unchanged (band at ~0.33). It works on front cards and on view16 3/4.
Sheet: c16_dress_long_v2.jpg.
OPEN:
- On 3/4 the inked arc stays centred, but Rick's 3/4 wife shows almost none of it.
- woman10 (a pinafore in Rick) also gets the bodice arc; it may want a plain skirt variant.
- Our bodice is narrower than Rick's relative to the head. This is the known torso-width question.

## dress_long on 3/4 and slight views (Dec 7 ~22:00Z, details34 fork)
- Rick #10 t43 (3/4): the rounded bodice-bottom arc is NOT drawn. Only the straight waist band (a remapped outfit detail) and the skirt seam show. On qL/qR, sil16._dress_body now skips the arc. view16.q_top sets `c['_view16']` for the duration of the card.
- Slight views sL/sR (INFERRED; no Rick slight-view dress frame): the arc follows view16's centre-line map, the far corner is dropped (the flat bottom is kept), and the line is clipped to the view-patched outline.
- Sheet audit/c16_details_34_v1.jpg row 1.
