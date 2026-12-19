# G126 Two-character contact (Dec 7 15:27Z)
Catalog: very rare (~6 rows of 759): #02 22.0 escort+shove, #02 32.0 arm-wrestle, #10 22.0 drag by the foot, #10 44.0 shovel pressed on a buried head, #22 25.7 slap, #07 21 carry a man piggyback. Bursts /root/g61/v126 (#02 22.2, #02 32.3, #10 21.9).

| case | grammar |
|---|---|
| escort + shove (#02 22.2-23.2) | the group (2 guards + inmate) moves as ONE rigid unit, guards' hands fixed on his arms (no grip adjust), inmate turns to back view on 'guy'; the shove lands on 'throw' with the guards leaning ~15 deg toward the door |
| arm-wrestle (#02 32.3-33.3) | the active one leans in and reaches on 'to', hands MEET on the noun 'arm' (0 f), on 'wrestle' he leans further with a gritted face swap; the other stays relaxed and smiling (comic contrast, NO reaction), locked hands held to the end of the phrase; the reacher's arm is drawn in front |
| drag by the foot (#10 21.9-22.9) | dissolve onto the pose already held (dragger leaning back, arm out to the foot, victim lying), fully in +4 f after 'drags'; the drag = the victim slides slowly, the dragger stays planted (G85: effort never cycles) |
| shovel on head (#10 44.0), carry (#07 21) | held poses; contact via a prop or a rigid piggyback while walking (G86 carry: rigid, stop on the destination word) |

Rules (INFERRED, n=4 traced + 2 catalog): contact pairs are PRE-POSED at the cut or meet ON the noun of the contact (0 f); after contact the pair is RIGID (no grip fiddling), the active one adds a lean/strain face on the verb, the passive one keeps its own mood (often a contrasting calm face) unless hit; travel with contact = the group slides/walks as one unit; violent contact (slap, shove) lands on the verb with lean 15 deg and no follow-through cycling.
Ours: no two-character contact helper in lib (only per-character combos); rvk6 plan has no contact pairs. Small gap: a pair helper that parents the passive card to the active hand (rigid), keys the meet on the noun and the lean/face on the verb. Not built (rare in Rick: ~1 per 4 videos).

## G140 kit (Dec 7 16:48Z): pair140/pair.py (tkrtgf 4dd76b1)
- `pair(a, b, f0, f1, travel=(dx,dy))` parents both roots under one empty at their midpoint (world pose kept) and slides the unit on ones with constant keys. The yaw billboards keep working.
- `strain(ch, f, lean_deg, face, hold_to)` puts one in-between at half the lean on f-1 and the full lean plus strain face on the verb frame f. Call it BEFORE L.finish(); otherwise the split rig leaves the legs off and a ghost body.
- A negative lean leans toward +x.
Test: escort travels 0.6 m in 12 f, guard leans 20 deg with angry_teeth, inmate stays calm (characters/g140_pair_escort_v1.jpg).
Grip: `L.gesture(active, side_toward_partner, f, 'reach')` on the verb frame lands the mitten on the partner's shoulder at a 0.4 m spacing (characters/g140_pair_grip_v1.jpg). Rare in Rick (~1 per 4 videos).
