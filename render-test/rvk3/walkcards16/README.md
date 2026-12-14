# walkcards16 (faces/costumes thread, Dec 11 2026): Rick side-walk legs (costumes16/walk/walk16.py, WALK16=1 in bodycards16.py)
Same file names as bodycards16b blegswk* (120 cards: R/L/F x st/nm/br drawings). F (toward camera) unchanged.
Measured full-res Rick #24 f733-757 + #03 f1022-1039 (n = 2, guidance):
- foot span at the extreme 1.2-1.4 HW (normal) / 1.5-1.7 HW (fast) vs ours 0.33-0.43 HW -> stride st 1.0 / nm 1.3 / br 1.6 HW (430/560/690 px)
- legs straight + ~9 % stretch at the extreme; swing knee bends forward
- FAR leg = leg ink at ~40 % opacity, no outline (floor colour shows through: #24 grey on road, #03 beige on boards); ours was opaque + darker
- feet: flat ovals 0.22 HW long pointing the walk way
- torso width does NOT change with turn (#24 .52 front/.58 side, #03 .73/.76): cylinder turn_top already right, no profile card.
FOOT PLANT: the stance foot slides back `stride` px over half a cycle (st 10 f, nm 8 f, br 6 f), so planted feet need root speed
  Dec 14 UPDATE (Codex T092, 9 Rick walkers: step 8 f #03 C8, 9-10 #12, 11-12 #24, 14-16 #22): half cycles now st 12 f, nm 10 f, br 8 f (was 10/8/6, brisk faster than any Rick walker); set in motion's walkcad WALKSPEED.
st 1.29 / nm 2.10 / br 3.45 m/s (was .29/.53/.93). Slower walkers must advance the drawings slower (drawing step = root speed / that
speed), never keep the old cadence (feet would slide backwards = moonwalk). OPT-IN until the motion thread syncs walk cadence.
- Dec 11 01:45Z v2: legs drawn as ONE polygon per leg (walk16._thick); PIL line joints left pale seam ticks across diagonal legs (also in the old v2 cards). NOTE bodycards16.py SKIPS existing files: delete before regenerating.
