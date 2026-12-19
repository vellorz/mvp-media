# Spot check: nb_r4c_2k.mp4 vs nb_r4b_2k.mp4 (rule 308 mask softening)

Both files are h264 yuv420p at 1440x2560, 30 fps, with 1906 frames and identical keyframe positions.
Method: decode with ffmpeg (framemd5 of every frame, plus PNG frames 0, 500, 814, 860-890, 1000, 1500, 1759, 1760, 1780, 1799, 1805, 1830 and 1855), take per-pixel diffs, measure the ink inside character ROIs, and view crops at 0.5x-3x.
In the tables, "ink" means the large dark plum strokes (max channel below 95, R>G+8, B>G+5, components of at least 3,000 px). "Pink fringe" means pixels within 4 px of the ink with hue 280-336 deg, S>=0.35 and V>=90. This hue range leaves out red-into-plum blends. "Strong magenta" means hue 280-336 deg, S>=0.6 and V>=120.
Scratch files are in /tmp/claude-spot4c/.

## 1. Ink, edges, fringe, specks and damage

| Frame | Ink median RGB r4b -> r4c | Sat med/p90 (r4c) | Px in 308 box | Edge step p50/p90 r4b -> r4c | Pink fringe r4b -> r4c | Strong magenta (ROI) r4b -> r4c |
|---|---|---|---|---|---|---|
| 1805 | (54,31,57) -> (55,31,58) | 0.44 / 0.53 | 68% | 25/72 -> 21/62 | 984 -> 1,323 | 555 -> 444 |
| 1830 | (54,30,57) -> (54,31,58) | 0.45 / 0.53 | 69% | 26/74 -> 21/66 | 1,828 -> 1,944 | 1,388 -> 994 |
| 1855 | (53,29,57) -> (53,29,57) | 0.48 / 0.54 | 77% | 31/80 -> 26/69 | 2,254 -> 2,284 | 1,799 -> 830 |
| 860 | (44,24,46) -> (44,24,46) | 0.53 / 0.62 | 58% | 31/71 -> 30/69 | 96 -> 76 | 7 -> 4 |
| 875 | (43,23,46) -> (43,23,46) | 0.53 / 0.64 | 56% | 31/77 -> 30/74 | 258 -> 210 | 50 -> 25 |
| 890 | (43,23,46) -> (43,23,46) | 0.53 / 0.63 | 55% | 30/72 -> 29/70 | 111 -> 99 | 22 -> 10 |

Full-frame strong magenta in S18 fell from 397 to 290 (f1805), from 1,073 to 672 (f1830) and from 1,360 to 680 (f1855).

- **Ink colour.** It is still dark plum and unchanged: about (53,30,57) in S18 and (43,23,46) in S08. It is never red or pink.
  - Minor: the median saturation is within 0.5 in S18 (0.44-0.48), but S08 is 0.53, with a p90 of up to 0.64. This was already the case in r4b.
  - Minor: S08 ink stays slightly dark, with R around 43-44, the bottom of the 40-75 range. It reads as near-black plum.
- **Edges.** They are softer in S18. The horizontal luminance step across the outline fell by about 15% at p50 and 12-14% at p90.
  - On the crops, the head outline is visibly smoother at f1830 and f1805.
  - Minor: some stair-stepping remains on the eye fills (right eye at f1855), the eyebrows and the vest edges.
  - Minor: S08 is practically untouched. Its max diff is 53-56, only 21-32 px differ by more than 40, and the edge metric is unchanged. Its hard edges are therefore unchanged too.
- **Pink fringe.** The bright magenta specks are gone, but the fringe is not smaller by count.
  - Strong magenta fell by 20-54% in S18 and about 50% in S08.
  - At the f1830 shoulder and arm by the easel, pink pixels fell from 1,058 to 821, and the median dimmed from (196,26,92) with sat 0.86 to (126,28,76) with sat 0.78.
  - The S18 pink-fringe count is flat or slightly up, at 1,323 / 1,944 / 2,284 px. That is still in the 800-1,800+ range of the r4b note. The fringe is now a dimmer mauve-rose band. It sits mainly along the vest outline, where the count rose from 758 to 930 px at f1830, because the soft blend creates pink transition pixels.
  - Minor: two soft mauve blobs and a streak are left inside the upper right arm at f1830. They replace the r4b magenta specks and are visible only when zoomed.
- **Lip specks.** They are reduced and lighter, but not gone.
  - f1830: plum px in the mouth went from 216 to 197, median (69,29,54) -> (86,41,66).
  - f1855: from 190 to 141, median (74,32,52) -> (91,42,63).
  - Minor: specks are still visible along the upper part of the mouth at f1855 when zoomed. The lip red is preserved at (253,66,50), but the lip-red area shrank about 5-8% (866 -> 793 px at f1830, 1,202 -> 1,140 px at f1855) because the soft edge bleeds onto it.
- **Eyes.** Minor: the maroon or brick rim along the lower edge of the open eyes (f1855, f1830) is unchanged. The closed-eye arcs at f1805 have fewer dark specks, but some remain.
- **Arm holes (f1830).** The light and magenta "holes" along the arm are gone, and the arm interior is smoother. Minor: a grey-blue patch between the arm and the vest by the shoulder is still there, the same as in r4b. It looks like background showing through.
- **Damage check.** No new magenta and no blotches outside what is noted above.
  - The red vest fill is identical: patch median (248,108,95) in both.
  - Skin is unchanged.
  - The KUNSTDRUCK letters, the 350 JAHRE banner, the candles and stall, and the Nuremberg poster look identical. Their diffs are only re-encode noise: mean 1-7, no structured change on the crops.
  - In S08, the photographer's face, vest, camera and the woman are visually identical.

## 2. Frames outside S08 and S18

The framemd5 check over all 1,906 frames found that the frames that differ are **815-934 and 1760-1905**.

| Frame | Result |
|---|---|
| 0, 500, 814, 1000, 1500 | Bit-identical (max diff 0) |
| 1759 | Bit-identical |
| 1799 | **Not identical** |

- Minor (process): frames 1760-1799 lie before S18 (which starts at 1800) but differ from r4b. The change is unstructured re-encode noise with no recolouring and no new magenta:
  - f1760: mean diff 0.9, p99 8, max 49.
  - f1780: max 43.
  - f1799: mean 2.8, p99 12, max 41, 1,174 px >20.
  - It is invisible, but it breaks the "only S08 and S18 change" contract. The re-encoded range seems to start at 1760 rather than 1800.

## 3. S08 hand on the tripod camera

Yes. At f860, 865, 870, 875 and 879, the photographer's hand dot rests on the top-left of the tripod camera body during the flash bursts. This is the same as r4b.

## Verdict

The softening is a modest improvement in S18. The edges are smoother, the vivid magenta specks are roughly halved, the arm specks are gone, and the lip specks are fewer and lighter. Everything protected is intact.
- The pink fringe is not reduced by pixel count. It is only dimmer.
- The lip specks, the eye rims and the grey patch at the shoulder remain.
- S08 is essentially unchanged.
- Frames 1760-1799 are not bit-identical, but the difference is invisible codec noise.

Critical count: 0
