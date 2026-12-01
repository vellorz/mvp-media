# Row 16: edge-based occluder blur (Lyon, Dec 1 2026, for Amsterdam S06)

The Laplacian-variance match compared the occluder box with a blurred in-focus box, so the reading depended on CONTENT: a flat
occluder (Amsterdam's red/yellow book cover) never loses less variance than an ink-lined head and read 30 px at f/2.8, f/3.5 and f/6.
Now `blur_sigma` measures the occluder's OWN edges by the re-blur gradient ratio (Zhuo & Sim 2011): a step blurred by s and re-blurred
by r keeps |grad| ratio R = sqrt(s^2 + r^2) / s at the edge, so s = r / sqrt(R^2 - 1). Strongest edge maxima (top 3 %), median, a
2.5 px pre-filter against grain (subtracted), second pass with r near the measured width. No in-focus reference needed. The old
Laplacian match stays only as a fallback when the box has no edges. Pass band unchanged (6-14 px @1080). Both lookcheck/ and
lookcheck_mask/. lookcheck_mask also takes an optional scene `fg_mask_id` (occluder ID mask, closed, minus a 15 px zone round other
characters) to restrict the edges.

Test: Lyon S06 still, a region pasted back blurred at a known sigma, gaussian grain added; focus box = an ink-lined head.
| occluder | true sigma | grain | old | new |
|---|---|---|---|---|
| flat book cover | 2 | 0.0 % | 30.0 | 2.0 |
| flat book cover | 2 | 0.9 % | 30.0 | 2.0 |
| flat book cover | 4 | 0.0 % | 30.0 | 4.0 |
| flat book cover | 4 | 0.9 % | 30.0 | 4.0 |
| flat book cover | 6 | 0.0 % | 30.0 | 6.0 |
| flat book cover | 6 | 0.9 % | 30.0 | 5.5 |
| flat book cover | 8 | 0.0 % | 30.0 | 8.0 |
| flat book cover | 8 | 0.9 % | 30.0 | 8.0 |
| flat book cover | 10 | 0.0 % | 30.0 | 10.0 |
| flat book cover | 10 | 0.9 % | 30.0 | 10.0 |
| flat book cover | 12 | 0.0 % | 30.0 | 12.5 |
| flat book cover | 12 | 0.9 % | 30.0 | 12.0 |
| flat book cover | 14 | 0.0 % | 30.0 | 14.5 |
| flat book cover | 14 | 0.9 % | 30.0 | 14.0 |
| textured set patch | 2 | 0.0 % | 3.5 | 0.0 |
| textured set patch | 2 | 0.9 % | 3.5 | 0.0 |
| textured set patch | 4 | 0.0 % | 6.0 | 3.0 |
| textured set patch | 4 | 0.9 % | 5.5 | 3.0 |
| textured set patch | 6 | 0.0 % | 11.0 | 5.5 |
| textured set patch | 6 | 0.9 % | 11.0 | 5.5 |
| textured set patch | 8 | 0.0 % | 17.0 | 7.0 |
| textured set patch | 8 | 0.9 % | 17.5 | 7.0 |
| textured set patch | 10 | 0.0 % | 21.0 | 8.0 |
| textured set patch | 10 | 0.9 % | 20.0 | 8.0 |
| textured set patch | 12 | 0.0 % | 26.0 | 9.0 |
| textured set patch | 12 | 0.9 % | 25.5 | 9.0 |
| textured set patch | 14 | 0.0 % | 27.0 | 10.0 |
| textured set patch | 14 | 0.9 % | 26.5 | 10.0 |

USE: the fg_box must hold the occluder's own edges and NOT in-focus content seen beside or behind it: the sharpest edges in the box
win the median (Lyon's old strip beside the doubter read 0 px because his ink and the bricks were in it). On a textured occluder the
reading runs low above ~10 px (true 14 -> 10). Lyon's DOF-dithered ID mask covered the whole OTS card, so the mask option did not help
there; Lyon uses a box inside the OOF head (hat / face / band lines): f/2.8 reads 4-5.5 px there.

## Update (Dec 1, later): profile-width method replaces the re-blur ratio

Amsterdam's real graded DOF frames read 1.5-2 px with f312797 at f/2.8 and f/6 alike (the eye sees ~10-15 px soft edges at f/2.8).
Cause: Cycles' disc bokeh plus the grade's 0.8 px unsharp steepen the gradient peak, which is all the ratio method sees.
New edge_sigma: at the top 3 % gradient maxima, sample the luma (pre-smoothed 1.5 px) along the gradient, walk the monotone
ramp (tolerance = 2x measured noise, so grain can't stop it), cut it where the slope falls under 5 % of the edge's peak (so a
second edge nearby can't lengthen it), take the 10-90 % rise; sigma = sqrt((width/2.563)^2 - 1.5^2). Band unchanged (6-14).

Real frames (books mask, dilate 9 as in blur_sigma):

| frame | f312797 | new |
|---|---|---|
| Amsterdam S06 f/2.8 | 1.5 | 5.0 (book interior only: 7.5) |
| Amsterdam S06 f/6 | 2.0 | 3.0 (interior 3.4) |
| Lyon r14 S06b f/2.8, OOF head box | 5.5 | 4.0 |

Amsterdam f/2.8: the book silhouette reads sharper than the cover's own print (5.0 with the outline vs 7.5 inside); an ink line
drawn on the out-of-focus occluder after DOF would do that. f/6 correctly stays under the band.

Synthetic (1080 wide), gaussian and disc blur, 0 / 0.9 / 2 % grain, raw / after a 0.8 px unsharp:

| blur | true | reads (all six cases) |
|---|---|---|
| gaussian | 2 / 6 / 10 / 14 | 1.7-2.0 / 5.8 / 9.6 / 13.1-13.5 |
| disc (equiv. sigma) | 2.3 / 6.2 / 10.9 / 14.8 | 2.0 / 6.2 / 10.6-10.8 / 14.7-15.1 |

Limit: structures closer than ~3 sigma merge into one ramp (the synthetic cover with a line 30 px inside its edge reads 12.5
at a true 10); real occluders with dense print can read high by that much.

Full old/new synthetic table (flat cover and textured patch): see below.

| occluder | true sigma | grain | old | new |
|---|---|---|---|---|
| flat book cover | 2 | 0.0 % | 2.0 | 2.0 |
| flat book cover | 2 | 0.9 % | 2.0 | 2.0 |
| flat book cover | 4 | 0.0 % | 4.0 | 4.0 |
| flat book cover | 4 | 0.9 % | 4.0 | 4.0 |
| flat book cover | 6 | 0.0 % | 6.0 | 6.0 |
| flat book cover | 6 | 0.9 % | 5.5 | 6.0 |
| flat book cover | 8 | 0.0 % | 8.0 | 8.0 |
| flat book cover | 8 | 0.9 % | 8.0 | 8.0 |
| flat book cover | 10 | 0.0 % | 10.0 | 12.5 |
| flat book cover | 10 | 0.9 % | 10.0 | 12.5 |
| flat book cover | 12 | 0.0 % | 12.5 | 13.0 |
| flat book cover | 12 | 0.9 % | 12.0 | 14.0 |
| flat book cover | 14 | 0.0 % | 14.5 | 16.0 |
| flat book cover | 14 | 0.9 % | 14.0 | 15.0 |
| textured set patch | 2 | 0.0 % | 0.0 | 1.5 |
| textured set patch | 2 | 0.9 % | 0.0 | 1.5 |
| textured set patch | 4 | 0.0 % | 3.0 | 3.5 |
| textured set patch | 4 | 0.9 % | 3.0 | 3.5 |
| textured set patch | 6 | 0.0 % | 5.5 | 5.5 |
| textured set patch | 6 | 0.9 % | 5.5 | 5.5 |
| textured set patch | 8 | 0.0 % | 7.0 | 7.5 |
| textured set patch | 8 | 0.9 % | 7.0 | 7.5 |
| textured set patch | 10 | 0.0 % | 8.0 | 8.5 |
| textured set patch | 10 | 0.9 % | 8.0 | 9.0 |
| textured set patch | 12 | 0.0 % | 9.0 | 9.5 |
| textured set patch | 12 | 0.9 % | 9.0 | 10.0 |
| textured set patch | 14 | 0.0 % | 10.0 | 11.0 |
| textured set patch | 14 | 0.9 % | 10.0 | 11.0 |
Lyon r14 S06b (f/2.8): old 0.0 new 0.5

## Update 2 (Dec 1, evening): mask path fits the occluder's own border (Stockholm S08 coat stand)

With fg_mask_id, the ID mask is the occluder's SHARP footprint. Inside it there is only soft texture (S08 fell back to 30 px).
The suggested 25-30 px dilation was tried first: it pulls in the in-focus set behind, whose sharp edges win the strongest-gradient
pick (synthetic coat stand true 4/8/12 read 0.0/0.0/0.0; Amsterdam books f/2.8 2.0, f/6 1.0), so it was not kept.
New occluder_edge_sigma: the defocused silhouette is centred on the footprint border (alpha 0.5 there). From each border point,
walk INWARD along the normal and fit P + A*erfc(t/(sigma*sqrt2))/2 over 0..max(8, 3.5 sigma) px; the set behind weighs < 50 %
on that side and falls off fast, so sharp texture behind can't steepen it. The 15 px close and the 31 px cut round other
characters stay (others are kept out of the border points). Band unchanged (6-14). Without a mask, edge_sigma is unchanged.

| case | 5bd0bd6 (mask footprint) | new (border fit) |
|---|---|---|
| synthetic coat stand (dark) over the textured S06 set, true 3 | 2.5 | 3.0 |
| synthetic coat stand (light) over the textured S06 set, true 3 | 2.5 | 3.0 |
| synthetic coat stand (dark) over the textured S06 set, true 6 | 3.5 | 6.0 |
| synthetic coat stand (light) over the textured S06 set, true 6 | 3.5 | 5.5 |
| synthetic coat stand (dark) over the textured S06 set, true 10 | 1.0 | 9.5 |
| synthetic coat stand (light) over the textured S06 set, true 10 | 3.5 | 9.0 |
| synthetic coat stand (dark) over the textured S06 set, true 14 | 1.0 | 13.0 |
| synthetic coat stand (light) over the textured S06 set, true 14 | 2.0 | 12.0 |
| Amsterdam S06_f2.8 books (mask 229/230) | 5.0 | 6.0 |
| Amsterdam S06_f6 books (mask 229/230) | 3.0 | 4.0 |

Limit: the occluder must be >= 6 px deep along the normal; a very defocused thin part (half-width < 2 sigma) reads low.
