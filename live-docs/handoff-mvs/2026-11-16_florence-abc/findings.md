# Florence A/B/C: findings notes (for the page)

Refs: #10 = "bell" (GM9UKnZ6JFw), #14 = "dragon" (VS1Z_Q-Klt8). Frames at 1080x1920.
Pairs = same shot at t and t+0.7 s (/root/rea/pairs.jpg).

## Backdrop construction
- VERIFIED #14 15.6 s (castle gate): arch, banners and wall edges change perspective between t and t+0.7 s during the push-in. These are 3D box sets with painted textures.
- VERIFIED #14 4.2 s (crowd and avenue): the rows converge differently as the camera descends (3D layout). The mountains and far city do not shift (painted card).
- VERIFIED #10 32.4 s (coffin cross-section): zero perspective change between t and t+0.7 s; only the face in the window swaps. This is a flat 2D diorama layer.
- VERIFIED #14 27.0 s and #10 19.5 s: backgrounds are depth-of-field blurred (bokeh on lamps). The sets are 3D, but the lens softens them so the 2D characters read first.
- INFERRED: roughly half 3D painted sets, a third flat 2D layers or cards, the rest cross-sections.

## Character build
- VERIFIED #14 21.5 s (emperor close-up): the head is a flat white disc, 560 px wide, with a 13 px outline (2.3% of the head width).
- VERIFIED #10 5.0 s: the head goes from profile to front by a drawing swap, not a 3D rotation.
- VERIFIED #14 21.5 s: the body is a flat card with a painted soft gradient. Luminance falls from 67 to 49 left to right at y=1500 (about 27% darker), with fine drawn fabric stripes.
- VERIFIED #14 27.0 s: props (dragon urn, frog statue, gold cup) are full 3D glossy or metal models. 3D props, 2D people.
- Ours (A): head outline 26 px on an 800 px disc = 3.25%, about 1.4x thicker. Our body shading is a hard one-tone block versus Rick's smooth gradient plus fabric lines.

## Shading
- Sets: lit 3D, warm practical lights, additive glows (the light beam across grandma at #10 19.5 s).
- Characters: no terminator. Painted gradient plus scene tint.

## Outline style
- Characters: thick, slightly wobbly brown-black, 2-3% of the head width.
- Sets: thin, 2-4 px at 1080, on silhouettes only. Many edges are painted dark rather than lined.

## Texture
- Sets: hand-painted pattern detail (quilted throne, damask wall, porch wood grain). This is where the detail lives.

## Camera depth
- VERIFIED: true 3D dolly and crane moves on the 3D sets (#14 15.6 s, #14 4.2 s).
- VERIFIED: cross-sections get a 2D push only (#10 32.4 s).
- INFERRED: moves are slow; the energy comes from cuts and face swaps.

## Next steps for the picked variation
- Add depth-of-field on character shots.
- Thin the outline to about 2.3% of the head width.
- Give body cards a gradient plus fabric lines.
- Make held props full 3D models.
- Keep cross-sections as flat 2D layers.
