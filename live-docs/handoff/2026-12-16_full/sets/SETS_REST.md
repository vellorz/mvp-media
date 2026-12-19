# Sets: rest shots of the full Reykjavik video (sets thread, Dec 16 ~03:00Z)
Mapping from the build's own tables (tegld4 scene_rvk4.py ROOM8 / OUT8) + camera probe, confirmed on stills:
| shot | set | blend / finish |
|---|---|---|
| S02 | L street (sunlit, dusk window) | rvk7n_day, MODE=day |
| S17 | L street | rvk7n_day, MODE=day |
| S03 | Y shop | rvk7n_interior |
| S15 | N living room (same room as S12) | rvk7n_interior (or rvk7n_night: same MODE=interior) |
| S16, S19 | A bookshop | rvk7n_interior |
| S21 | O customs office (ROOM, not night exterior) | rvk7n_interior |
| S23 | G print shop | rvk7n_interior |
| S24 | H hall with door (ROOM, not night exterior) | rvk7n_interior |
| S20 | WN harbour at night | rvk7n_nightx (NEW) |
| S25, S27 | MN street / shop window at night | rvk7n_nightx (NEW) |
| S26 | PN glass hall square at night | rvk7n_nightx (NEW) |

4th blend recipe (yzrarr sets-kit >= S252b, after the v10 stack):
  blender -b rvk7n_night.blend -P sets-kit/rickfinish_post.py -- MODE=night GLOWMIX=-0.35 SAVE=rvk7n_nightx.blend
  blender -b rvk7n_nightx.blend -P sets-kit/nightext.py -- SAVE=rvk7n_nightx.blend
Render S20 S25 S26 S27 from rvk7n_nightx; S12 stays on rvk7n_night.
Stills: day/ interior/ (cloud rvk7f copies + finish), night_v0_strongbloom/ (MODE=night default bloom), nightx/ (recipe above).
Notes: S16 f1040 and S17 f1120 are mid camera-whip (blur) in the stills; the sets themselves are fine. S02 ground is hex too (optional: run nightext on the day blend with NXSHOTS=S02,S17 NXMATTE=0 NXQC1=.46,.43,.39 NXQC2=.36,.34,.31 NXFLOOROBJ=).
