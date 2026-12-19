# CAST GATE v1: Sun Nov 29, Strasbourg 1570 (rules 326a, 329, 330, 333b/c, 334, 335, 336/336a, 350, 375)
Date: 2026-11-24 ~05:50Z. Builder thread "Build Strasbourg Sunday video". Status: **submitted to the run lead. No scene build until it passes.**

## Files
- `REFERENCE_SHEETS/CAST_GATE_v1_sheet.jpg` (3000 x 3850). It has four parts:
  - Six Rick reference frames: 10#0409, 10#0587, 10#0757, 14#0219, 14#0695, 14#0857.
  - All 15 characters rendered in Blender from the real rig. `lib.char()` builds each one with its body card, both arm cards on their shoulder pivots and the face disc, using the same code the video uses.
  - An expression and turn grid for every character: neutral, angry, shock, grin, sad, smug, neutral@L2, neutral@R2 and back.
  - One prop hand for each prop.
- `CASTCHECK_gate1.txt`: probe output. **RESULT PASS, 15/15.**
- `REFERENCE_SHEETS/*_body.png` and `preacher_bodycore.png`: sample body cards. The bodycore card is the same rig drawn without the skirt, and it is used to measure legs under robes.

## Code base
- Motion comes from mvp-media d5lr4u 94946ea (det/). It includes every approved and measured combo and walks v3.
- The rule 336/350 rig fix was merged in by hand from D.C. z0l0eh 09eca41:
  - lib: BSY 1.045, ARM_Q 0.91, and GEO shoulder pivots 0.150/0.156/0.154 @ 0.868.
  - cast: WK 0.775/0.78/0.69, hem w0*0.90, mid bulge 46, legs LW 30 (fill LW-14), arms AW 50.
- The d5lr4u base did not carry that fix. The first castcheck read 0.88/1.12/3.00 H, which is short, so I fixed it before the gate.
- New in cast.py for this video:
  - Costume cues: gown, robe, tunic and kirtle.
  - Ankle-length skirts (`long`).
  - Props: book, scroll, doll, gingerbread, apple, rose, gift, mug, candle and smartphone. Det's `phone` is an old handset, so modern visitors get `smartphone`.

## Checks
| Check | Target | Measured | Result |
|---|---|---|---|
| Whole characters (329) | head, torso, 2 arms with mittens, 2 legs, feet, shoulder joins | 15/15 complete, and every shoulder pivot sits on the side outline | PASS |
| Body lengths, neutral sheet (336a) | torso 0.95-1.05, legs 1.20-1.30, total 3.2-3.35 H | torso 1.01-1.02, legs 1.30, total 3.31 H, all 15 | PASS |
| Robes and dresses (336a) | neck to hem 1.6-2.2 H | 2.03 H for all 7 long garments (preacher, 3 councillors, kidB, sellerB, mother); legs measured on the core rig | PASS |
| Hair and facial hair (326a/333b/333c) | approved list only; no sideburns, afro, big beard block or long-hair slab | see the line-up below | PASS |
| Hats at a 3/4 tilt (333) | angled like Rick's | preacher flatcap3d +8°, councilA flatcap3d -7°; the beanies sit straight | PASS (tilts are mild) |
| Expressions (332/334) | 14+ per video, 4+ per featured character | library "all", 51 faces x 7 turns + back for every character; talk mouths A-D for the 2 quoted speakers (kidA, councilA) | PASS |
| Skin (335) | near-white tint by scene light | rick_neutral for 1570 indoor and outdoor; rick_warm for the candlelit family and today's visitors | PASS |
| Props (375) | each prop nameable at a glance | 10 prop hands. The candle, rose and phone were redrawn at this gate because the mitten covered them; they now sit beside the mitten, clear of the arm | PASS |

## Cast line-up
- **preacher** (protagonist): black Schaube gown with white facings and a small pleated ruff, flatcap3d, goatee (333c, Rick #25), book.
- **kidA** (the doubter): red smock, bowl cut, doll or gift. Says the quoted line, so it has lip-sync mouths.
- **kidB**: kirtle with apron, M2 ponytail, gingerbread or gift.
- **kidC**: green smock, messy hair, apple.
- **Council**:
  - councilA: red fur-trimmed robe, chain, flatcap3d, walrus mustache, scroll. Says "fine, the saint is out", so it has lip-sync mouths.
  - councilB: green robe, white fur, whitebeard (333b).
  - councilC: brown robe, sidepart, pencil mustache.
- **Sellers**:
  - sellerA: apron, curly hair, chevron mustache, doll or gingerbread.
  - sellerB: kirtle, M3 top bun, candle.
- **1570/1605 family**:
  - mother: M1 bob, kirtle, rose, apple or gift.
  - father: vest, cowlick, curled mustache, carries the fir in S17.
- **Today**:
  - tourA: ponytail, beanie3d, mug and smartphone.
  - tourB: spiky hair, stubbledots, mug and smartphone.
  - kidM: bangs, gift.
  - chalet vendor: red beanie3d, toothbrush mustache, mug.

## New items for the living library (rule 334, labelled INFERRED until the owner sees them)
- Costumes: the 16th-c. preaching gown with ruff, the councillor's fur-trimmed robe with chain, the child's smock, and the kirtle with laced bodice and apron. They are drawn from Rick's long-garment frames (10#0587 dress, 10#0757 robe).
- Props: book, scroll with seal, doll, gingerbread heart, apple, paper rose, gift, mulled-wine mug, candle on a dish, and smartphone.

## Known differences from Rick (honest list)
- The goatee is long, as approved by the owner's benchmark ("bigger and hanging past the chin"). On the small sheet it reads as a brown stick.
- The ruff is small, so it stays inside the torso outline and the shoulder joins pass. A bigger, period-accurate ruff would cross the shoulder line.
- The ground shadow blob `tex/shadow.png` is repainted for this build: a soft plum ellipse, 47 % peak alpha [INFERRED]. The repo has no generator for it, and earlier blends had it packed.

## Next, after a pass
Scene build (`src/scene_sb.py`, 22 shots, 5 sets: 1570 square day and snow, nave, council chamber, family room, today's night market), then lib.rigcheck, then low-res cloud stills with set reference sheets beside Rick frames (10#0388 snowy night, 10#0406 candlelit room, 10#0757 lantern street). After that the PC render is queued behind D.C., Nuremberg and Barcelona.

---
## v1a (Nov 24 ~06:50Z): skin presets and on-screen face colour per scene (rule 335). This answers the run lead's ask after the v1 PASS.
**Change:** the nine 1570 characters (preacher, kidA/B/C, councilA/B/C, sellerA/B) moved from `rick_neutral` to `rick_warm`, and their heads were regenerated. Every character now uses `rick_warm`. The scene light sets the tint:

| Scenes | Light |
|---|---|
| S01-S04, S10-S12 | 1570 square, clear winter day (sun 5.0, sky 1.3) |
| S13, S16, S17 | overcast snow (sun 3.4) |
| S05-S07 nave, S08-S09 council, S14/S15/S18/S19 rooms | candle and hearth warm (fills changed from white or cool to warm at this step) |
| S20-S22 | today's market at night, warm bulbs |

Reference frames: Rick 10#0406 (candlelit room, warm peach faces), 10#0757 (night street, lantern-warm), 14#0857 (daylight, near-white).

**Why:** with neutral heads, the same faces read G/R 0.93-0.96 and B/R 0.89-0.91 in the warm rooms. That is much cooler than the warm-skinned mother next to them (0.92/0.83) and DC F11's 0.92/0.83.

**Measured** (`SKIN335_sb4.txt`, raw renders before any grade, cheek point, 5x5 median):

| Scene | G/R | B/R | n |
|---|---|---|---|
| Day square S01/S03 | 0.960-0.965 | 0.914-0.915 | 3 |
| Day square under a stall awning, S12 | 0.943 | 0.892 | 2 |
| Snow S13/S16 | 0.962-0.964 | 0.914-0.917 | 5 |
| Nave pulpit S07 | 0.918 | 0.846 | 1 |
| Council S08 | 0.942 | 0.865 | 2 |
| Christmas Eve room S14/S15 | 0.911-0.921 | 0.830-0.832 | 3 |
| 1605 room S18 | 0.884 | 0.823 | 3 |
| Chronicle S19 | 0.910 | 0.831 | 1 |
| Night market S21/S22 | 0.906-0.927 | 0.786-0.837 | 3 |

- The warm interiors are on DC F11's 0.92/0.83.
- The day and snow exteriors are near-white and slightly warm, which fits a low winter sun.
- **Open:**
  - S18 kidB reads 0.837/0.762. I suspect the probe point landed on her ponytail and will re-check on the 2K frames.
  - The night market's B/R of 0.786 is warm-orange from the bulbs. post_cc caps skin saturation gain at 1.0 (rules 355/369), and the graded frames get probed again at the verifier.
