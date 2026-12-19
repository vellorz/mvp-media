# T001 - How Rick mixes 2D and 3D (Antigravity, Dec 3 2026) - READ FIRST
Source: T001_RESULT_antigravity_verbatim.md (16 videos #10,#14,#20-#33; contact sheets + full-res frames). Labels as Antigravity gave them: MEASURED / INFERRED / UNKNOWN. NOT yet independently re-checked by Claude; treat as guidance-grade (single analyst), spot-check frames listed in section C before making any of it a blocking rule.

## Verdict per layer
- Set / terrain / buildings: 3D (98 %). Camera: 3D (99 %).
- Characters: 2D cut-out cards living INSIDE the 3D scene (billboard to camera up to ~60 deg orbit; dissolve to a separate top-down sprite instead of >70-90 deg overhead; occluded by 3D, reflected in glass, hit by real 3D gobo light). 96 %.
- Backdrop: HYBRID. 2D painted plate in storybook/coastal/older videos (#10,#14,#31); real 3D distant skyscrapers/terrain/star dome in newer PBR videos (#21,#22,#27,#28).
- Props: HYBRID, ~75-80 % 3D meshes, ~20-25 % 2D inked cards.
- Shadows: HYBRID. Soft oval blob under feet (#10,#25,#31,#33) OR projected silhouette shadows (#23,#24,#26). Outlines per-layer, scale with camera distance (not a global toon pass).
- Rick-style hypothesis H0 held for set, characters; partly for backdrop and props.

## 3D PROPS - concrete options for the owner (his stated interest)
Which props are real 3D in Rick's newest videos: cars/SUV/tow truck, chairs/stools, steel/chrome balls, drills, cannonball, booths, stopwatch (CHRONO-2 with bevels/screws/LEDs), pickaxe in a wall (0 px ink, casts shadow), glass elevator walls, palanquin/parasol, slot machines, vault doors.
Which stay 2D cards: playing cards, paper bills, leaves/foliage, floating pouch/charm, pigeon, sweat/tears/blasts/smoke/speed lines.
Options (INFERRED where noted):
1. PROP SPLIT RULE: rigid / reflective / hero / thing-a-character-holds-or-sits-in = real 3D mesh; thin flat or VFX = inked card. Easy to apply per video.
2. HERO-PROP MACRO SHOT: 50-85 mm, f/1.4-2, focus ~0.35-0.6 m, mesh with bevel, screws, emissive detail, character hand card behind it; background blurs by true distance (#28 t=19 s).
3. PROP-IN-FRONT OCCLUSION: a 3D prop passes in front of or behind a character card using the Z-buffer (#25 t=27 s spear, #22 palanquin pole) - gives the depth Rick has.
4. REFLECTIVE PROPS: chrome balls, glass, polished floors reflect the character card (#30, #29 t=18 s) - needs glossy shader + the card visible to reflection rays.
5. OUTLINE TIER: PBR props 0 px ink, or 2-4 px Freestyle/Line Art on hero props; characters keep their own baked ink (keep character ink distance-scaled).
6. Seated/in-vehicle characters: place the card physically inside the 3D seat behind windshield/pillar; foreground arm planes in front of steering wheel (#24 t=26.5 s).
Caveat: owner design rules still win (taste overrides Rick, Dec 3 entry AG).

## Not determined (UNKNOWN)
Billboard axis mode on steep crane; shadow proxy vs light-facing card; whether torso gradient is shader or painted; when Rick picks 2D plate vs 3D distance; render engine/focal numbers.

## Proposed additions (to be numbered by the doc-loop writer at fold time; provisional ids T001-1..8)
T001-1 characters are cards placed in the 3D Z-buffer, never a 2D overlay. T001-2 billboard cap ~60 deg yaw, pitch <=35 deg; beyond that dissolve (6-10 f) to a dedicated overhead sprite. T001-3 prop split rule (option 1). T001-4 backdrop: choose 2D plate (far Z 150-400 m, matte-lit, DOF-blurred) for storybook/coastal/ocean settings, 3D distant geometry + fog + dome for urban/valley. T001-5 shadow tier per scene: blob disk (shadow ray OFF on card) for soft/ambient scenes; invisible 3D shadow proxy (camera OFF, shadow ON) for strong key-light scenes. T001-6 optical DOF from a physical camera, never a uniform 2D blur. T001-7 optional pale sticker rim 3-4 px around character mask for caption scenes (#32). T001-8 prop outline tier (option 5).
Status: INFERRED recipes (rig numbers 75-90 %). No render has used them yet.
