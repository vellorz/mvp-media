# G143 JOIN ANCHOR, OUT-OF-SAMPLE (Dec 7 17:06Z)
Test: does G141/G142's "join lands on the first content word after So/Then/But" hold on fresh cases?
Method: 16 random turn-word joins from G136 res.json, excluding the G135/G141 rows (seed 143), script /root/g136/oos.py. The join frame is the first frame of a hard cut, or the end of the main change run for a dissolve (auto, noisy). Content nouns were picked by hand.

| anchor | hits within +-3 f (of 16) |
|---|---|
| (a) turn word +3 f | 1 |
| (b) first content word (join_after_turn) | 1-2 |
| (c) first content noun | 2 |

**None of the anchors works.** The G141 lesson did not generalise: its 2/3 in-sample hits were luck.

What the joins actually do:
- HARD CUTS (5): 4 of them land 3-6 f BEFORE the turn word (#07 44.4, #04 36.5, 21.0, 18.4), i.e. just ahead of 'But'/'So'/'Then'. This matches rule 630's cut range (-3..+4) at its early end.
- DISSOLVES (7 clean): fully in at a median +13 f after the turn word (IQR +10..+14), ending inside the first clause rather than on any particular word. 3 more dissolves came out 1.8-2.2 s later and are probably a later join; they are excluded.

## Changes
- verbplan.join_after_turn() is marked NOT VALIDATED (it was 1/16 out-of-sample).
- New planner default for turn-word joins:
  - hard cut 0..-3 f before the turn word;
  - dissolve starting ~+3 f after the turn word (G136) and fully in at ~+13 f.
- Rule 630's "fully in on the first content noun" stays as card wording, but the noun anchor is weak (2/16). The absolute +13 f number is the safer one to build with. Flagged in PROPOSED_RULES under 630 for the owner's decision; the card itself is unchanged.
