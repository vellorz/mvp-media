# DETAIL16 (Dec 7 2026, costume thread): torso details for plain roles, plus tie and bowtie kinds
Source: audit/C16_GAP_RANK.md, items 3 and 5. Switch: DETAIL16=1 -> outfits/details16.apply(expressions). It merges outfits/details_c16.json into RICKOF at the data level, so cast.body, shade16, fabric16 and the view16 3/4 remap all see plain poly/line/dot details.
Sheet: new-analysis-16-costumes/audit/c16_details_v1.jpg. Scripts: audit/details16/run_d16.py and sheet_d16.py.

## Finding: "every Rick torso has 2-4 details" does not hold
Rick's own frames show plain casual tops, so these stay PLAIN:
- bunmum: #13 52.8, plain pink dress
- brownbob: #18 2.1, plain purple
- blackglasses: #12 47.8, plain purple

Details come in with cardigans, suits and uniforms, not with plain tees and tops.
The gap rank's "neck-scarf bow" (#12 14) is a gift-box ribbon, not a garment, so no scarf kind was added.

## Changes
| id (role) | conf | change |
|---|---|---|
| greyglasses (grandma) | INFERRED | Replaces the placket and 2 dots with a light cardigan V and 4 cream buttons with dark centres. Grammar from Rick's #06 t63 cateye cardigan; the role's own frame is defocused. |
| blondbun (guestW) | INFERRED | V + 3 buttons. No Rick front view of this role; closest same-type figures are the #06 teal cardigans. |
| lavkid (girlF), pigtails (girl) | INFERRED | Neckline curve + hem line (kids' tee grammar). |
| capboy (boyF) | INFERRED | Neckline curve added; red tag kept (traced from #24). |
| suitguy (singerM) | TRACED #19 23.8 | Bowtie = two rounded lobes + darker knot (template "bow"), ~0.40 W, replacing the two triangles + dot. |
| insurer21 | TRACED #21 t34 | Gold slanted lines replaced by dense light "/" stripes clipped to the tie blade (template "stripes", spacing .045 v, slope -0.45) + a gold tie-clip bar at v .19. |
| redtie12 (NEW) | TRACED #12 t54 | Navy suit (base INFERRED from a shadowed frame, measured 14,24,63), lapel lines, white collar points, red tie (template "tie": knot .088 W, blade .07 -> .13 W, tip v .65) with 5 light stripes sloping down to the right every .094 v. |

## Templates (details16.py)
- **stripes:** lines clipped to a convex poly (Cyrus-Beck).
- **bow:** two 7-point lobes + knot.
- **tie:** knot trapezoid + 5-point blade, with optional stripes.

## Open
- The kid neckline curve reads faint. Rick's kid frames in this sample are small, so its weight is inferred.
- On the 3/4 bowtie the far lobe squashes, as the remap expects. No Rick 3/4 bowtie frame has been checked.
- The insurer's stripes in Rick slightly overrun the blade, like stickers. Ours are clipped.

## v2 (Dec 7 ~22:00Z): audit/C16_GAP_RANK.md rows 4, 6, 7, 12, 13. Sheet audit/c16_details_v2.jpg
- Row 4, legs: cast.py fills every leg tube with dk(c['legs'], 0.8), its "trouser colour" (r6det), so teacher (97,85,100), choirman, emperor (red) and others got coloured legs. Rick's legs are always ink. New kit limbs/legink16.py (LEGINK16=1) sets c['legs'] = (48,28,38) for every character, so dk() gives Rick ink (38,22,30); far legs stay 0.7 darker. This is card drawing only: no Blender rig code reads c['legs'], so the Reykjavik thread only needs LEGINK16=1 at card regen.
- Row 7, police belt (#13 t17.8 + #02 t32): the near-black navy band (20,22,40) now spans the full torso at v .78-.89 (was .73-.85). The buckle is square: u .39-.60, v .775-.895, ink 3. It was a tall narrow strip, because u spans the narrower torso-box side. The rvk6v "navy narrow" look is mostly the Blender light on the band.
- Row 6, collars: no change. Every casual Rick role already carries what its own frame shows (glassesguy collar button, office, railman, headband, bandana stripes). The kids' necklines and cardigans are in v1.
- Row 12, boyF red tag: Rick capboy #24 t1.0 DOES show a small red tag low on the left-centre of the teal top. Kept and shrunk to 0.09 u x 0.11 v (was 0.15 x 0.15).
- Row 13, straps: new template {"strap": {"pts", "w", "col"}}, a plain dark line over the garment in u,v, so view16 remaps it on 3/4. New TRACED role camera19 (Rick #19 t22): orange top, V neck strap, dark camera with grey lens and red dot. #14 t22 is NOT a sash: it is crossed red-gold collar bands on a robe, so no sash was added. ranger21's "radio strap" is already in lib_21_24.

## v5 kids necklines (2026-12-07)
- Checked against Rick #06 t22 and #21 t8: Rick's kids show no neckline or hem stroke because the head covers the collar. The "faint neckline" was an inferred detail, so it was removed instead of thickened.
- lavkid: plain tee (add=[]). capboy: neckline removed, red tag kept.
- pigtails (Rick's #21 t8 yellow kid): henley placket line (w 0.02, dark) plus one pale button at v 0.105, replacing the v1 neckline and hem.
- Sheet: new-analysis-16-costumes/glasses/c16_glasses_v5_kids.jpg
