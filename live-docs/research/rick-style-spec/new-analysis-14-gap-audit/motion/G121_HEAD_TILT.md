# G121 Head tilt (roll) while acting (Dec 7 15:05Z)
Grid with 20 px reference lines: A/motion/g121_head_tilt_grid.jpg (8 held faces, 7 videos). Eye-line probe /root/g61/v121/roll.py works only on plain two-dot eyes (#02: +0.2..+0.8 deg over 33 f); by eye for the rest.

| sample | state | roll (by eye) | hat |
|---|---|---|---|
| #02 54.2 | smug, hand at temple | 0 (probe 0.5 deg) | - |
| #05 40.3 | crying, bill on the eye | ~12 deg toward the hand | visor rolls with the head |
| #05 40.8 | smug, bill at the forehead | ~8 deg | rolls with it |
| #14 33.7 | asleep | ~10 deg down to one side | hat + pin roll with it |
| #16 33.62 | rage scream | 0 | - |
| #25 23.2 | 3 startled guards | 0 / ~5 / ~8 deg (group variety) | rolls with it |
| #11 8.0 | talking, shouting | 0 | 0 |
| #13 12.4 | phone at the ear | ~10 deg toward the phone | - |

Findings (n=8, INFERRED grade):
- Talking, shouting, shock and rage heads stay LEVEL (0 deg). Rick does not add idle head roll.
- A tilt of 8-15 deg goes with: sleep/sinking moods (cry, sleep), a prop or hand pressed against the head/ear/eye (tilt INTO it), and group variety (one of three heads tilted ~5-8 deg so a row is not identical).
- The tilt arrives with the face swap / pose landing (on the swap frame or the in-between), is held flat for the whole hold, and the hat or visor rolls rigidly with the head (no lag when static).
- Correction to G119: the #02 temple touch has NO head tilt; tilt into the hand applies when the hand/prop presses the face (eye wipe, phone), not for a light temple touch.
Ours: rvk builds after rule 608 hold the head level (lib.alive drift off), which matches the level cases. GAP (small): no tilt key for cry/sleep/phone poses and no group variety tilt. Fix sketch: head piv roll 8-12 deg keyed on the pose-landing frame for those classes, hat card parented rigidly.

## G139 kit (Dec 7 16:44Z): roll139/roll.py (tkrtgf 968c6cb)
`roll(ch, f, deg, hold_to)` keys ch['hp'] about Y. It holds level at f-1, rolls on f (put the face swap on the same frame), holds flat with constant keys, and returns at hold_to (the next swap). Painted hats roll rigidly with the head. Test sheet characters/g139_head_roll_v1.jpg (teacher sad_tears 0/12 deg, asleep 12 deg) reads like Rick #05 40.3 (crying) and #14 33.7 (asleep). Use it only for the G121 classes.
