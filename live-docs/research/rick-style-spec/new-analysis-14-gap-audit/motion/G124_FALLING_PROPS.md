# G124 Falling / dropped props (Dec 7 15:19Z)
Bursts /root/g61/v124: #14 33.95-34.6 ('a ball dropped.', bronze ball from a dragon mouth into a toad mouth), #07 40.6-42.2 (catalog said "phone slides off table, caught": it is a phone pulled UP onto the table, not a drop; catalog row wrong). Earlier: G82 hat hang (#07 fall), G84 knocked flying, G89 throw/mug toss.

#14 ball drop, on ones (y in crop px per frame from release): 0, +5, +7, +8, +15, +13, +19, +21, +20 -> ACCELERATING (gravity-like, ~0.35 H in 8 f, a touch slower than real g at that scale), no spin to speak of, no squash, no bounce: it lands IN the toad's mouth (caught) at +2..+3 f after 'dropped.' and is gone. Release starts +3 f after the noun 'ball'. Camera holds; the next ball/drop is cut to.
Cross-check with earlier findings:
- Heavy/plain props (balls, stones, tools) fall with gravity on ones, land on/just after the verb word (+0..+3 f), no bounce or one tiny settle, contact SFX 0..+2 f (G107).
- Comedy props (hat G82, mug G89) HANG 0.6-1 s+ with a slow spin (~10-17 deg/f) before falling, and land on a later stressed word (#07 hat ~19 f after the body impact; mug contents splash on the stressed word).
- People knocked flying (G84) tumble ~45 deg/f and leave frame in 4-6 f (no landing shown).
Ours: no drop/fall helper in lib or scene_rvk (rule 382 only requires a visible source and landing). Small gap: a prop_drop(obj,f_release,p0,p1,land_word_f) helper with gravity timing (y = 0.5 g t^2, solved so landing hits land_word_f..+3 f), optional comedy hang (0.6-1 s, spin 10-17 deg/f) before the fall, no bounce. Not built. n is small (1 plain drop + 3 related): INFERRED.

## G125 helper (Dec 7 15:23Z)
Kit gap-audit/kit/drop125/propdrop.py prop_drop(obj, f_release, p0, p1, f_land=None, hang=0, spin=0) + probe t125.py; clip A/characters/g125_prop_drop_v1_vs_rick.mp4 (ours left, Rick #14 crop right).
Lesson: Rick's drop is accelerating but NOT from rest: the first step is ~1/4 of the last (5 -> 20 px). A pure 0.5 g t^2 (first step 1/15 of the last) reads as a slow float-off, so the helper uses step weights V0 + (1-V0)(k-0.5)/n with V0 0.25, keyed on ones with CONSTANT interpolation. Landing frame returned for the contact SFX (+0..+2 f).
