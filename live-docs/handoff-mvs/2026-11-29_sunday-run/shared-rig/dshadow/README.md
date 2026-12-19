# Rules 410 + 429 shared rig piece: directional silhouette shadows (Stockholm builder, 2026-11-29)

**Base:** bcn pipeline (mvp-media `claude/project-thread-icrzj6` b03bf93, /root/cc/src layout), tested on London's tall shaded rig (shared-rig/rig411_412). No changes to lib.py or cast.py are needed.

## What it does
One shadow per character, from a **shadow twin**: `attach()` builds a copy of the character's pivots and cards under a twin root that copies the real root's location and scale but turns to face the LIGHT (the real root faces the camera). Twin cards share the real cards' mesh data and action, so every arm swing, combo, walk card, face swap and hide_render key plays identically. Twins are visible to shadow rays only. Because the twin always faces the light, the shadow is the full drawn silhouette at the light's angle: it never thins to a sliver or flickers when the camera card turns edge-on (the 367c card-edge flicker). The real cards get `visible_shadow = False` and the ground blob is switched off for that character (one shadow system, 367c). Tall rig (412): the twin copies the 1250-row cards and the raised pivots automatically.

## Usage (after every char / combo / finish / ink call of the scene, before rigcheck and save)
```python
import dshadow as DS
T_SUN = DS.sun_target(sun_obj)      # outdoor: an empty far along the direction TO the sun
T_LAMP = DS.lamp_target(lamp_obj)   # indoor: window key, ceiling lamp or an empty at the window centre (follows it if animated)
DS.attach(ch, T_SUN)                # per character (DS.attach_all(chars, tgt) for a list)
DS.keep_blob(ch)                    # rule 429: soft-ambient interiors / night with no visible source keep the blob, no twin
DS.check_static()                   # prints DSHADOW_STATIC_FAULTS (cards that still cast, blob + twin on one character)
```
Twins live in `SHC_<shot>` collections, never `CHR_`, so rigcheck / shadow_only_pass / headover / ink leave them alone. Twin meshes carry `chr_shw = inst` and `noink = 1`.
**Stills / per-shot renders:** if your stills script excludes other shots' `CHR_` collections, exclude their `SHC_` collections too (see `stills_sth.py`). `twinvis.py` checks that no twin is render-visible outside its own shot (TWINVIS_LEAKS 0 on Stockholm).

## Gate (shtest.py: two characters, one walks behind the other, one waves and shrugs, wall + ground; `out` = sun, `in` = window key through blinds)
`dshadowcheck.py` renders shadows-only passes (B no twins, A all twins, C per character), then analyses: HOLE in the union of shadows (>1 % fails), OVERLAP darkness vs single shadow (>0.10 fails, rule 367), FLICKER on standing characters (a >10 % area spike that reverses next sample), JUMP on moving characters (a >35 % pop that reverses; steady trends and frame-edge entries are reported, not failed), tint median (rule 410 guidance 0.30-0.45).

| clip | holes | overlap diff (max) | flicker / pops | tint median | rig / static faults |
|---|---|---|---|---|---|
| outdoor, tall rig | 0 over 1 % | 0.024 | 0 | 0.411 | 0 / 0 |
| indoor blinds, tall rig | 0 over 1 % | under 0.10 | 0 | 0.352 | 0 / 0 |

A waving arm changes the shadow area once and holds (reported as GESTURE, not a fail). Picture: `gate/DSHADOW_GATE_beside_Rick.jpg` (ours outdoor + indoor beside Rick #01 f240, #23 f660, #25 f300).

## Lighting lessons from the Stockholm build (so the shadow actually shows)
- Closed-box interiors with the key outside the window and big no-shadow fills came out at 0.06-0.09 mean luma (Rick interiors 0.39-0.47), and when the fills were raised to fix it, the character shadows washed out. What worked: put the window key INSIDE the room just under the window top (spot, ~120 deg, aimed at the floor in front of the characters), keep no-shadow fills/bounce at about a third of the key's contribution.
- A very low sun (14 deg) throws the shadow straight away from the camera, so it hides behind the character. Keep the sun at 35-55 deg elevation and from the side, as in Rick #01.
