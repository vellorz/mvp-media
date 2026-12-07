# LIB 23+old: 15 Rick-front outfits (fork L3, Dec 7 2026)

## Files
- **Built by:** `build_lib_23_old.py` writes `lib_23_old.json`.
- **Sheet:** made by `sheet_lib_23_old.py` and saved as `audit/c16_lib_23_old.jpg` (v2). It shows each role as Rick's front crop next to our cast.body.
- **Entry format:** rick_outfits format: `src`, `base`, `details`, a G76 `finish`, and `c16` with sil, hat, hair, face and accessories.
- **Frames and crops:** frame extraction and crop boxes are in `/home/user/c16/l3/l3crops.py`. The torso box (u, v) is in 1080x1920 frame pixels.

## Rule 621 sources
Every entry was traced from a front frame (video and time):

| Video | Role | Frame |
|---|---|---|
| #23 | prospector23 | t0 |
| #23 | buddy23 | t5 (sitting) |
| #23 | bowlerexpert23 | t35 |
| #10 | wife10 | t56 |
| #10 | nightshirt10 | t15 |
| #10 | woman10 | t21 |
| #10 | redhenley10 | t21 (extra role: moustache man) |
| #11 | kyle11 | t4 |
| #08 | hawaiian08 | t20 |
| #08 | waiter08 | t18 |
| #13 | burglar13 | t51 |
| #13 | dad13 | t7 |
| #13 | mom13 | t24 |
| #14 | inventor14 | t4 |
| #14 | emperor14 | t22 |

The rich man was skipped (tophat), as were the G70 duplicates (priest #16, kings #17).

## Silhouettes
- **robe_floor:** inventor14, emperor14
- **dress_long:** wife10, woman10
- **tunic_flare:** bowlerexpert23, nightshirt10
- **capsule_r:** all the rest

## Hats
**Existing functions:**
- hats_brims.ranger (prospector)
- hats_soft.beanie, mustard (buddy)
- hats_brims.bowler (bowler expert)
- hats_soft.nightcap (nightshirt)
- hats_caps.guardcap (emperor)

**NEW, these need hat or hair work:**
- a lamp badge disc on the ranger hat
- red/white stripes on the nightcap, worn as a roll
- dive goggles pushed up (Hawaiian)
- a black ribbed balaclava with a bushy beard (burglar)
- a topknot with a gold hairpin and jade bead (inventor)
- a jewelled band with pendants on the guardcap (emperor)
- a braid crown (woman10)
- a curled quiff spike (Kyle)

## Finish
- There is no floral kind, so the Hawaiian print is drawn as detail dots: red flowers, green leaves and yellow centres.
- **Plaid:** two `check` patterns, laid under the suspenders.
- **Pinstripes and stripes:** `rib` (bowler, nightshirt, red henley, woman's blouse with over:0, burglar top).

## Known gaps (sheet v2)
- **wife10:** under dress_long, the bodice seam and button column still land lower than in Rick (about 35% vs 55% of the dress). v for dress_long seems to stretch over the full dress. Pull them up to about v 0.2 or remap.
- **kyle11:** the badges read small at sheet scale, so scale up again if it matters.
- **emperor14:** Rick's robe reads navy-plum under the throne light. Base (58,46,74) is a guess at the flat colour.
- **Colour bias:** colours were sampled from lit frames, so warm scenes (#23 mine, #08 beach) may run warm.
- **No 3/4 traces:** none of these roles had a clean 3/4 view in the sampled frames. All are front only.
