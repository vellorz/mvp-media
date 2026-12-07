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
