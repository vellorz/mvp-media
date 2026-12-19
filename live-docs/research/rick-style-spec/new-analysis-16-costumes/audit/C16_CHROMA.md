# C16 garment chroma, second measurer (costume thread, Dec 7 2026 ~21:45Z)

Question: F1 (C16_SHADE.md) measured Rick garment chroma at 41 against ours at 28-33, which contradicts G47 ("ours 1.3-1.6x more saturated": Rick 24.6/19.3 vs ours 31.4). Which one is right?
Sheet: c16_chroma_v1.jpg. Code: mvp-media claude/project-thread-3xxwx9, costumes16/audit/chroma16.py (measure), chroma16_summ.py (summary + sheet), chroma16_data.json.

## Method (independent of F1's cluster probe)
- Rick: 32 garments in 31 torso crops from 13 videos (#02 #03 #04 #05 #07 #09 #12 #13 #15 #17 #21 #22 #23 #24 #25), using the C16 shade crops. Each garment has a hand rectangle on the LIT PLATEAU only: left or middle, never the right shadow third, and clear of buttons, belts, pockets and lapels (checked by eye on overlays; 4 rects re-placed). Two patterned torsos are skipped (#22 41 s dots, #25 40 s studs). Inside each rect, ink (L<8) is dropped and only pixels within 18 ab of the rect median are kept. Family is by hue, with 12 set by eye.
- Ours RAW: the current stack on the 22 cast.json cards (SHADE16 + SIL16CAP + FABRIC16 + coat_c16.json coats). Mask = garment base cluster, per row u .20-.55, rows v .25-.70 (the same plateau). Left out, like F1: priest, tsar, emperor, singerM, sailor (patterned or near-black). n=17.
- Ours RENDERED: hand rects on the Reykjavik thread's rvk6v stills (tegld4 render-test/rvk3/rvk6/st6v/sheet.jpg, after Blender light + grade). n=5.
- Lab = CIE L*a*b* D65 from sRGB floats. The statistic is the median per patch, then the median per family.

## Results (median L / C*)
| family | Rick n | Rick L / C | ours raw n | ours L / C | C ours/Rick |
|---|---|---|---|---|---|
| navy | 5 | 32 / 58 | 2 | 32 / 61 | 1.04 |
| blue | 2 | 59 / 32 | 2 | 74 / 29 | 0.92 |
| red | 3 | 44 / 57 | 1 (pink) | 76 / 37 | n/a, ours is pink |
| green/teal | 8 | 58 / 35 | 6 | 59 / 33 | 0.95 |
| brown | 4 | 64 / 34 | 0 | - | - |
| yellow/orange | 4 | 74 / 82 | 2 | 75 / 72 | 0.87 |
| purple | 2 | 49 / 48 | 3 | 61 / 72 | 1.50 (Rick n=2) |
| grey/white | 4 | 96 / 3 | 1 | 92 / 14 | ours tinted |
| ALL coloured | 28 | 53 / **43.3** (IQR 31-65) | 16 | 63 / **36.2** (IQR 31-64) | 0.84 |

Render chain, raw card to rvk6v still:
- gent/customs: 63 to 53 (x0.84)
- postman: 58 to 55 (x0.95)
- grandma: 26 to 23 (x0.90)

The median is x0.90, and L drops 3-14. So ours on screen is about **32.5** coloured, against Rick 43.3.

## Verdict
- Rick: F1 41 and this study 43.3 AGREE (~95 %). G47's 24.6/19.3 is a method artefact: an auto patch below the head mixes in ink, shadow third, details and background.
- Ours: F1 28-33 (raw cards, older stack) and this study 36 raw / ~32.5 rendered AGREE that ours is LESS saturated than Rick, not more. G47's "ours 1.3-1.6x more saturated" is withdrawn for garments.
- Where the gap sits:
  - Matched families (navy, green/teal) are equal on the raw card, so their on-screen gap is the render/grade loss (about -10 %).
  - Yellow/orange is short on the card (0.87).
  - Our cast has no Rick-style reds or browns, and our blues are pale (L74 vs 59, n=2). This cast-mix effect pulls our median down too.
- Agreement between measurers is at least 75 % on direction and size, so the fix below is proposed (guidance; families with n<3 are excluded).

## Proposed fix (not applied; for the next costume round / rule note under 670)
1. Card-level garment chroma gain x1.10 (Lab a,b) on coloured garments (card C >= 14), capped at C 90, to cancel the measured render loss. Put it in shade16/fabric16, applied after the shade. Expected on screen: navy ~58, green/teal ~35 = Rick.
2. Yellow/orange: x1.15 in total instead of x1.10 (card 72 to ~82 = Rick 82).
3. White/cream garments: C <= 6. guestM coat (249,228,206) to **(238,230,222)** (C 13.8 to 5.0), in coat_c16.json.
4. No change, because n is too small or the families aren't comparable: purple (Rick n=2), blue lightness (Rick n=2: teacher would go (140,202,255) to (105,178,235) at L70 C36 if a third Rick blue confirms), red/pink.
5. Cast mix: when casting, prefer Rick's saturated reds/oranges and mid-brown coats (lib_21_24 / 22_25 / 23_old) over pastel coats.

## Caveats
Rick n per family is 2-8, and rendered ours is n=5 from one build. The render loss depends on the scene light (dusk/interior lose more). The patch tiles on the sheet are display crops: the numbers come from the masks.

## Fix applied (Dec 7 ~20:50Z): CHROMA16=1, costumes16/fabric/garmchroma16.py
- After shade16 + fabric16, on the garment mask only: Lab a,b x1.10 (yellow/orange pixels x1.15), capped at C 90. Ink (L<20) and white/grey garments (median C<14) are untouched. guestM coat set to (238,230,222) in coat_c16.json.
- Card medians, Rick | before | after (estimated on screen = after x0.90):
  - navy: 58 | 61 | 67 (~60)
  - green/teal: 35 | 31.5 | 34.6 (~31)
  - yellow/orange: 82 | 71.5 | 78 (~70)
  - blue: 32 | 29 | 31 (~28)
  - purple: 48 | 72 | 77.5
  - white: 3 | 5 | 5
  - ALL coloured: 43.3 | 35.4 | 38.6 (~35)
- The 47-48 card target is NOT reached. A gain can't lift pastel and light coats: pixels clip at high L, and the cast mix still has no reds or browns. On screen, navy now matches; green and yellow stay ~10 % short; purple (n=2 Rick) overshoots further, so consider excluding purple.
- By eye: a subtle but correct shift on navy, teal and yellow. Hue choice matters more than gain: Rick's orange is red-orange C 92, ours is yellow; Rick's green is grass green C 64, ours is teal. The sheet's 'brown' row (pink singerW) is a family misfile.
- Sheet: audit/c16_chroma_fix_v1.jpg. Data: costumes16/audit/chroma16_data_after.json.

## HUE16 per-role check (Dec 7 2026 ~21:40Z)
Method: costumes16/hue/hue16_measure.py. For each role, sample the lit middle of its OWN Rick source frame (the rick id's src time in rick_outfits_c16.json): hand rects at 540 px wide, ink L<20 dropped, pixels within 18 ab of the median kept. Compare against our coat (coat_c16.json). 12 roles were measurable. Skipped: blondbun, greyglasses, lavkid and pigtails (Rick source inferred or defocused), and tophat, bandana and suitguy (white, striped or black).
- Result: 0 of 12 roles are off by more than 12 deg in hue or more than 8 in C*. Median |dh| is 0.4 deg (max 9.7, boyF/capboy). Median C* is Rick 38.2 vs ours 37.9.
- So our role colours already match their Rick sources. The "red-orange vs yellow, grass vs teal" difference in the CHROMA16 section came from comparing DIFFERENT characters across the population. The population C* gap (Rick 43 vs ours ~36) is a CASTING-MIX gap: our cast leans on teal (C ~35) and has no Rick reds or browns. It is not a per-role colour error. The lever is to cast more of Rick's saturated outfits (reds, browns, red-orange, grass green) from the libraries (lib_21_24, lib_22_25, lib_23_old).
- Side finding: Rick's teals are lighter than ours by 5-8 L* at the same hue and C* (railman 71.6 vs 63.9, headband 68.4 vs 60.7, capboy 60.4 vs 54.7). This was not changed (outside the hue/C thresholds) and is left OPEN.
- outfits/coat_c16_hue.json is empty, and HUE16=1 (hue/hue16.py) is a no-op until a new role or re-trace exceeds the thresholds.
- Sheet: audit/c16_hue_fix_v1.jpg (Rick source patch | Rick median | ours before | ours after).
