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
