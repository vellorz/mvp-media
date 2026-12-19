# Rules 411 + 412 shared rig piece (London builder, 2026-11-29)

**Base:** Barcelona pipeline, mvp-media `claude/project-thread-icrzj6` b03bf93. It uses the /root/cc/src layout. The full diff against the base is in `rig411_412_vs_b03bf93.patch`.

## How to adopt it
Copy `cast.py`, `lib.py` and `expressions.py` over your bcn copies, or apply the patch. Then:
- Add to every kind in your cast.json: `"body":"tall"`, plus `"tex"` and `"rim"` (keys below).
- Regenerate the cast with `python3 cast.py`. Use `ONLY=a,b` to split the work across 4 processes. Each kind with `library:'all'` takes about 7-10 min on one core.
- Run `castcheck_ldn.py` (bands 0.8-1.3 / 1.3-2.1 / 3.2-4.0), then `cast_sheet_ldn.py SRC OUT TITLE`. The sheet puts the cast beside Rick #21-#25. The Rick frames are in /root/ldn/rick on the London box, or extract them from the Rick videos.

## Rule 412: tall build
- `cast.py` constants: `LEGX=150`, `H1=1250`. Body and leg cards are 800 x H1. Legs stretch in leg space below row 425; torso rows and feet stay the same size.
- `lib.py` constants: `LEGX`/`H1`/`HR`/`LEG_DZ`. Every upper pivot (head, shoulders, torso split, lean rig) rises by LEG_DZ, and the body, top and legs planes grow by HR.
- Result on 12 kinds: torso 1.00 H, legs 1.65 H, total 3.65 H.
- Walks: multiply your stride travel by `L.HR` (London `walk_move` does `d=SPEED[st]*(b-a)*L.HR`), or the feet skate (rule 360).

## Rule 411: shaded cards
- `_shade411` applies a 12 % cylinder falloff on garment pixels. It also draws an environment rim band on the lit side (3 px at supersample, about 1.5 px final, alpha 0.85).
  - `"rim"` values: `amber` #f8c70f, `moon` #bec9e2, `pink` #f6dae1.
- `_tex411` draws one costume texture tier, clipped to the garment.
  - `"tex"` values: `knit` (Nordic yoke with stars), `tweed`, `cord`, `quilt`, `plaid` (`plaid2` = line colour).
- Heads stay flat; ink is unchanged.
- Dark garments: navy below about (50,65,120) reads as a plum ink blob once shaded. Keep coats lighter than that (London round 1 fail).

## Fixes and additions inside these files
- `hairstyle:"bob"` (approved M1) was never drawn by the bcn cast.py, so a bob rendered bald (the Barcelona tourW had this bug). It is now drawn: back hair to the jaw, a crown cap with a side part.
- New cues `chain` (civic chain), `sweater` (roll-neck) and `duffel`. New 3D hat `navycap3d` in expressions.py.
- New prop arms `tag`, `songbook` and `mug`. `proparms_ldn.py` writes only the prop arms from cast.json `props`, with no face regeneration.

## Gate results (London)
CASTCHECK PASS for all 12 kinds, and the shaded tall sheet passes beside Rick #21-#25. The sheet is `thu-london/gate/cast_sheet.jpg`; the check is `thu-london/gate/CAST_CHECK.md`.
