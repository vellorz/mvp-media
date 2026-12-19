# New Visual & AV Terms (`NEW_VOCABULARY.md`)

*Scope:* Visual, lighting, shader, camera, and audio-visual craft terms documented across `01–25` that are absent from `_visual-pack\VOCABULARY.md` (lines `1–14`). Every definition gives plain production meaning plus a corpus example.

- **Asymmetric contour weighting (`GUIDANCE`)** — Drawing character outlines `1.5–2.8x` thicker (`#1c0803`–`#3b2e41`) on the shadow-facing side than the lit rim (`01 f180`, `10 f0`, `14 f0`, `22 f0`).
- **Backlit paper-lantern glow (`GUIDANCE`)** — Warm interior light illuminating an entire semi-translucent external hull or canvas structure from inside (`15 f1080` burning galleon sails).
- **Chromatic black floor (`RULE`)** — Darkest night/tunnel values tinted deep indigo, plum, or umber (`#0d1437`, `#180e19`, `#2d170c`) rather than neutral dead grey `#000000` (`08, 10, 17, 19, 23, 25`).
- **Cutaway strata (`GUIDANCE`)** — Camera slicing underground/interior geometry vertically to reveal layered subterranean cross-sections cleanly mid-shot (`10 f180` grave shafts, `14 f1890` seismic fault + fossil).
- **Diegetic ink hierarchy (`GUIDANCE`)** — Rendering distant terrain/walls at `0 px` ink while giving foreground interactive hero props (`gauges, blueprints, mirrors, crates`) `2–4 px` dark comic borders (`02, 17, 19`).
- **Double-rim bounce tint (`GUIDANCE`)** — Adding a crisp `1–3 px` colored edge highlight (`#f8c70f` amber, `#bec9e2` moon blue, `#f6dae1` pink) on the lit silhouette edge of `2D` character cards inside `3D` sets (`13 f1500`, `23 f240`, `25 f1710`).
- **Exploded-view mechanical split (`GUIDANCE`)** — Pulling an opaque `3D` prop's outer shells apart mid-air along vertical/axial offsets to inspect animated gears or fuses inside (`25 f1307–1350`).
- **Flashlight / aperture vignette (`RULE`)** — Crushing corner-to-center brightness down to `vig_ratio = 0.14–0.38` via a tight motivated beam cone (`08 f840`, `17 f840`, `19 f1260`, `21 f1230`, `24 f1620`).
- **Foley-locked visual tremor (`GUIDANCE`)** — A `1–6 f` high-frequency alternating horizontal/vertical camera shake synced `0–2 f` onto an impact shockwave (`22 f776–781`, `22 f1138`).
- **Four-point sparkle burst (`GUIDANCE`)** — Crisp `2D` additive white/gold star sprites layered over shiny treasures, clean porcelain, or glowing veins (`09`, `23 f240`, `23 f1710`).
- **Hard directional cast shadow (`GUIDANCE`)** — Sharp key-lit silhouette shadows projected by `2D` cutout characters directly onto `3D` walls, cliffs, or streets (`01 f240`, `02 f1530`, `07 f480`, `23 f660/1290`, `25 f30`) — distinct from floor contact ovals.
- **Inverted-hull comic shell (`INFERRED`)** — Extruded darkened backface geometry around `3D` props/arches producing view-consistent `2–10 px` toon borders (`04, 09, 10, 14`).
- **Keyed skin luminance (`RULE`)** — Keeping hero faces `p98 >= 0.85` (`>= #dcdcdc`) via local bounce lights even when scene ambient luma drops below `0.25` (`19, 21, 23, 24`).
- **Light-as-a-beat relight (`GUIDANCE`)** — Keyframing sky/ambient brightness (`-40..60%` or dusk->dawn LUT) continuously over `16–33 f` without cutting away (`10 f1554–1587`, `24 f445–465`, `24 f915–938`).
- **Material-tiered `2D` costume (`GUIDANCE`)** — Embedding woven plaid, quilted diamond stitching, corduroy dots, or brass lamellar rivets directly inside `2D` cutout torso sprites (`07, 15, 22, 23, 25`).
- **Multi-exposure ghost smear (`GUIDANCE`)** — Stacking translucent lagged frame silhouettes on moving limbs/characters inside one take to signify hypnotic time-lapse or speed (`01 f15` hammer echo, `10 f1470` rocking wife).
- **Object-POV projectile dive (`GUIDANCE`)** — Attaching the virtual `3D` camera tightly behind/beside a fired or rolling projectile down its flight path into impact (`03 f51`, `04 f13`, `07 f20`, `15 f43`, `23 f49–90`, `25 f24–95`).
- **PBR/cel comic bridge (`GUIDANCE`)** — Combining `0 px` physically based lit environments (`puddles, brick bump, wet gloss`) with outlined `2D` characters and flat-shaded `2D` comic particles (`19, 21, 24`).
- **Physical gag chart (`GUIDANCE`)** — Visualizing quantitative exposition as towering, stacking, or mechanical `3D` props inside the world instead of overlay graphics (`08` needle dial, `11` Polaroid stack, `16` `"Price of Sins"` tower, `17` CAD blueprint).
- **Pre-twist pause-and-dip (`GUIDANCE`)** — Dropping voice briefly (`200–370 ms`) while pulling music bed `-4` to `-15 dB` immediately before a deadpan or twist reveal (`06 59.9s`, `12 13.3s`, `25 25.58s`).
- **Pupil marquee / aperture portal (`GUIDANCE`)** — Animating diegetic symbols (`neon arrows, reflections`) inside widened character pupils or lenses, or dollying directly through them into the next scene (`07 f1311`, `13 f660`, `24 f1590`).
- **Rage vein / shock-tick decal (`GUIDANCE`)** — Sparing `2D` cartoon overlays (`3–6 px` black-rimmed red pulsing veins, `4` short black radiating forehead ticks, stepped cyan sweat beads) popped for `1–23 f` on comedy spikes (`07, 14, 18, 22, 24, 25`).
- **Selective ink fade (`GUIDANCE`)** — Dropping architectural edge ink down to `0 px` past foreground/midground planes so distant horizon mountains/castles read hazily (`10, 14, 17`).
- **Wet glare reflection map (`GUIDANCE`)** — High-specular low-roughness street/asphalt planes reflecting overhead neon signage or headlights cleanly across rain scenes (`19 f90`, `21 f1740`).
- **World-door occlusion wipe (`GUIDANCE`)** — Physically sweeping a foreground `3D` prop (`oak barrel planks, torn blueprint sheet, passing wiper blade, falling card`) across `100%` of the frame (`4–18 f`) to hide a hard cut/scene swap (`15, 16 f150, 17 f1140, 21 f1710, 24 f1742`).
