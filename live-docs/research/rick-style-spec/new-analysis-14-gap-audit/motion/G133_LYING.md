# G133 LYING / RECLINING (Dec 7 16:11Z)
Not covered before: G78/G82 cover the fall INTO lying and G114 covers sleep FX, but nothing covered the held lying pose. 6 catalog rows were judged on 5 fps strips (/root/g133/sheet0-1.jpg). n=6, INFERRED.

| row | how it is drawn | camera | motion |
|---|---|---|---|
| 06 49.5 Gary wakes in the grass | normal FRONT card laid FLAT on the ground, arms splayed (one above the head), legs apart | TOP-DOWN, slow rotate/pull; then a cut to a low close angle beside the head | body still; eyes open (face swap) on 'wakes' |
| 07 19.5 shot gunslinger, prone | card turned ~70-90 deg ON ITS SIDE, cheek on the dirt, big head in the foreground | LOW ground-level camera, then a crane up to the head imprint | body still; wince/one eye swaps |
| 08 13.2 kid off his bike | tiny lying body in a wide, bike on its side | wide, cranes up to the wall | still; the fall itself is in-shot just before (tip ~60 deg, G82) |
| 08 17.5 rich man on a lounger | SPECIAL recline pose card (back ~45 deg, legs out, hands in lap), 3/4 | static/slow push | still; face warms to a smile on 'summers.' |
| 08 66.4 brother in bed | propped against the headboard, blanket covers the lower body | static medium | sits up on 'sits up' (66.80): upright by 67.0 (+6 f), arms out to the sides +12 f, grin on 'cured' |
| 10 1.2 man in a coffin | normal FRONT card laid FLAT, arms at the sides | TOP-DOWN, pushes down into the grave | still; grinning face held |

## Findings
1. A lying body is ALWAYS still: no breathing, no idle. Only face swaps and the camera move (top-down rotate/push, crane up, ground-level push).
2. Three ways to draw it:
   (a) Lying on the back: the FRONT card laid flat, shot from a top-down camera, so it reads as a normal front view (#06, #10).
   (b) Face-down or on the side: the card turned on its side, with a ground-level camera close on the head (#07).
   (c) Reclining in a chair or lounger: a dedicated recline pose card, 3/4 view.
3. Beds: the blanket hides the legs, so sitting up is only the upper body. It takes ~6 f from the verb, then an arm and face accent +12 f.
4. Getting into the pose: either pre-posed at the cut (4/6), or the fall happens in-shot just before (G82 fall grammar) and the next shot holds the lying pose.

## Our lib
- `L.char` puts a LOCKED_TRACK billboard on the root (yaw only, lock Z), so a character cannot lie flat or on its side as built. A top-down camera would also break the yaw tracking.
- Gap (small): we need a helper `lie(ch, mode)` that mutes the root billboard and then:
  - mode 'back': rotate X +90 deg so the face points up, placed on the ground plane, for a top-down camera;
  - mode 'side': rotate Y 70-90 deg, for a ground camera.
- There is also no recline pose card for loungers; add one with the hands in the lap and the legs out.
- Use only for still holds. Face swaps keep working, because face cards are children of the head.

## Kit lie133 (tkrtgf a453fd7, gap-audit/kit/lie133)
`lie(ch, mode='back'|'side', at, side_deg=80)`:
- parents the root to a pivot and mutes the root billboard;
- removes the ground blob, because finish() keys its visibility and it would stand on end;
- turns off shadows on every card, so they don't print box shadows when lying just above the ground.
Test sheet: characters/g133_lie_back_side_v1.jpg.
- 'back' with a top-down camera reads like Rick #10/#06.
- 'side' works, but floats ~0.05 m above the ground (lower its lift), and the head needs a ground camera framed on it as in #07.
Use it for still holds only.
