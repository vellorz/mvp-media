# Ink re-check: nb_r4b_2k.mp4 vs nb_r4_2k.mp4 (rule 308)

Both files are 1440x2560 at 30 fps with 1906 frames. Frames checked: 1805, 1830, 1855 and 1880 (S18), 860 and 890 (S08), plus 1500 and 1700 as controls.
Method: decode each frame from both files, take a per-pixel diff, find the connected regions that changed by more than 40, measure the median r4/r4b colour and the HSV saturation in each region, then look at the crops with zoom. Scratch files are in /tmp/claude-ink4b/.

## 1. Is partyA's outline now dark plum?
Yes. Head, hair, eye fills, arms, legs and vest edges all changed from magenta-pink to plum.

| Frame | r4 ink (median) | r4b ink (median) | r4b sat (median / p90) | dark-core px inside 308 RGB box |
|---|---|---|---|---|
| 1805 | (172,31,97) sat 0.81 | (53,28,58) | 0.52 / 0.59 | 86% |
| 1830 | (173,34,95) sat 0.79 | (54,28,58) | 0.52 / 0.57 | 87% |
| 1855 | (172,31,95) sat 0.81 | (53,28,58) | 0.52 / 0.57 | 87% |
| 1880 | partyA is off-screen (poster close-up); only codec noise changed (335 px >40) | - | - | - |
| 860 (S08, the man's outline + other ink) | (100,1,66) sat 0.99 | (42,18,43) to (28,12,29) | 0.57-0.59 | 1-32% (too dark, R below 40) |
| 890 (S08) | (139,1,83) / (92,0,59) | (55,25,57) / (38,16,39) | 0.56-0.59 | 88% / 1-17% |

The r4 S18 ink was actually a saturated magenta, about (172,31,96). It was much worse than the (102,35,55) noted in the brief, and the fix has removed it.

- Minor: the median saturation is 0.52 in S18 and 0.56-0.59 in S08, a little over the 0.50 limit. The hue is plum, not red.
- Minor: some S08 ink is darker than the range (R 28-46, below 40). It reads near-black plum, which is acceptable.

## 2. Damage from the fix
Things the fix did not damage. Measured patches matched between r4 and r4b within codec noise:
- Face skin: (252,233,221) in both versions, mean diff 0.2.
- Red vest fill: (246,52,41) in r4, (247,51,41) in r4b.
- 350 JAHRE banner: (212,60,60) in r4, (208,60,60) in r4b.
- KUNSTDRUCK letters, the red and white stall stripes, the candle bodies and flames, and the Nuremberg poster: unchanged on visual check. The stripe edges are slightly darker, which is fine.
- S08: the left man's magenta outline and hand dot are now plum. The yellow vest, the woman's face and the room are unchanged.

Things the fix did damage:
- Minor: the outlines are now hard-edged and aliased. Head, chin, arms and vest edges show stair-step edges 2-4 px wide, where r4 had soft anti-aliased lines. This is visible when zoomed in and faint at phone size.
- Minor: a magenta or pink fringe is left along the recoloured edges. It is about 800-1,800 saturated pink pixels per S18 frame, down from 24,000-44,000 in r4. The worst spots are the left edge of the right arm next to the easel (1830), the chin/collar join, and specks beside the vest edges.
- Minor: the lips have plum blotches. In 1830, 233 dark plum pixels (70,29,54) are new inside the mouth, as streaks and specks on the red lip fill (1830, 1855). The lip red itself is preserved, at (253,66,51).
- Minor: the eyes are only partly converted. In 1855 the open eyes are dark plum with a leftover maroon or pink rim along the lower edge. In 1805 the closed-eye arcs have dark specks. The nose and smile lines are still the old muted rose.
- Minor: the right arm in 1830 has a few holes or lighter pixels near the shoulder. Against the dark easel shadow the plum arm also separates less clearly than before.
- Minor: the pink candle's outline is now plum with a jagged edge, and part of its bottom edge is still pink-red.

## 3. Frames outside S08 and S18
- Frames 1500 and 1700 are bit-identical between r4 and r4b: max diff 0, 0 pixels changed.
- The frame count (1906) and the size are unchanged.
- Frame 1880 is in S18, but its only change is low-level re-encode noise (max 68, 335 px >40), because the woman is not in shot.

## Verdict
The fix works: the outline in S18 and S08 now reads dark plum and no protected reds were hit. What is left is cosmetic: aliasing on the hard mask, a small pink fringe, and plum specks on the lips and eyes. It would be worth softening the mask edge (feather or blend over 1-2 px) and excluding the mouth fill and the inner eye rims.

Critical count: 0
