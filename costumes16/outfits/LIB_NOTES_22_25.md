# C16 outfit library, #22 (fort) + #25 (samurai camp), fork L2, Dec 7 2026

- Files: `build_22_25.py` -> `lib_22_25.json` (15 entries); sheet `sheet_22_25.py` -> audit/c16_lib_22_25.jpg (v2).
- Rule 621: every entry is traced by eye from a Rick FRONT 1080 frame (gridded crops in /home/user/c16/l2/crops, frames at 1 fps contact sheets).
- Render: cast.body under SHADE16 + SIL16CAP + FABRIC16 with a temp cast.C entry (`_l2`, copy of gent, coat = base) and the lib injected into expressions.RICKOF.

## Roles (src frame, sil, confidence)
| id | Rick frame | sil | conf |
|---|---|---|---|
| commander22 (+@qL) | #22 t10.3 F, t49.3 3/4 | skirt_flare | traced |
| inventor22 (+@qL) | #22 t30.3 near-F 3/4-L | tunic_flare | traced |
| soldier22_green | #22 t7.3 F (t34.3 darker variant) | tunic_flare | traced |
| soldier22_blue | #22 t7.3 F | tunic_flare | traced |
| gambeson22 | #22 t49.3 F | capsule_r | traced |
| enemy22_yellow | #22 t40.3 close + t45.3 crowd | tunic_flare | traced |
| warlord22 | #22 t40.3 small | capsule_r | INFERRED |
| captain25 | #25 t16.3 F | capsule_r | traced |
| samurai25_lamellar | #25 t30.3 F (t48.3 close) | capsule_r | traced |
| whitehat25 | #25 t42.3 F | capsule_r | traced |
| general25_antler | #25 t57.3 F | capsule_r | traced |
| bombmaker25 | #25 t7.3 F | capsule_r | traced (no obi visible there, so not drawn) |
| headband25 | #25 t36.3 crowd | capsule_r | INFERRED |

Not made: a separate spear guard for #25. It was not found as a distinct costume in the sampled frames; the spearmen wear the samurai25/headband25 lamellar.

## Hats (c16.hat)
- Existing: `hats_soft.kettle` = commander22 exactly. soldier22_green needs the kettle with no crest, the brim widened to about 1.5 D and a steel rivet band. That is a parameter variant, not a new hat.
- NEW:
  1. Steel conical helmet with a short spike, gold rivet band and neck/ear flaps (enemy22_yellow).
  2. Black kabuto with gold kuwagata horns and a gold mon (warlord22).
  3. Black kabuto with tall gold antlers (2 x 4 tines, about 1.4 D), a gold brim edge and a hex crest (general25_antler).
  4. Tall white cone, eboshi-like (about 2.2 D), on a small white brim with a dark band (whitehat25).
  5. Red domed official hat with a black flat brim and a teal feather plume on a gold knob (captain25).
  6. White cloth coif / skullcap (soldier22_blue).
  7. Hachimaki: a white band with a red front and a side knot (headband25). This can be a 2D band.
- 2D headbands, not hats: the white cloth band on inventor22 and gambeson22.
- Faces / hair, to note for cast: commander22 full brown beard over the collar; captain25 goatee + thin moustache; general25 black moustache + chin beard; samurai25 / bombmaker25 chonmage topknot.

## Known issues
- In the sheet, view16 q_top with sil16 keeps the symmetric skirt_flare outline. The commander22@qL details are used (the buckle moves to the centre), but the card does not narrow or get the back band. This is a sil16 x view16 interaction, not a library issue, and is left for the sil/view owners.
- Lamellar rows, quilting and stripes are drawn as detail lines, with a low-contrast `rib` finish under the samurai rows. Rick's stud/dot rows are drawn as gold/white dot details.
