# RICK_EXPRESSION_ADDITIONS_2 (2026-12-05) - pass over the other 27 videos

Method: for each of the 27 Rick reference videos not covered in `RICK_EXPRESSION_ADDITIONS.md` (01-07, 09, 10, 12, 14, 16, 18, 19, 20, 22-33; video 08, 11, 13, 15, 17, 21 were done in part 1), I viewed 12 evenly spaced frames at a time offset from the earlier catalogue pass (`t = (k + 0.12) * duration / 12`, 1080x1920 originals, contact sheets 4x3) by eye myself (NOT Antigravity), listed every face that is big enough to read and not already in T009 or part 1, and cut one ~160 px square crop of the face for each into `rick_faces_new/` (file name = `v<video>_k<cell>_<slug>.jpg`). Labels are my reading of the drawing, not measurements. Any frame can be re-extracted with `ffmpeg -ss <t> -i <video> -frames:v 1`. Time is the frame time in seconds.

What is new compared with T009 + part 1 (summary): beyond plain dot/ring eyes there are (1) **X/chevron squeezed eyes with open laugh or teeth** (01 @ 0.5 style, 18 headache), (2) **closed arc eyes + blush dots** (cheeks), (3) **one-eye wink** (03, 16, 30), (4) **solid black dot eyes with a huge crescent grin** (01), (5) **spiral/swirl eyes with tongue out** (07), (6) **glowing red eyes with anger lines / cracks** (02, 24), (7) **face with no features at all** (02 drained prisoners), (8) **tear streams + steam puffs / flushed red skin** (31 poison), (9) **single magnifier lens as an eye** (05), (10) **extreme close-up of one giant ring eye + teeth corner** (28), (11) **motion/ripple lines and pain ticks around the head** (04, 18, 30), (12) **hooded/visored faces** (22, 24), (13) **pen / stick / toothpick / straw in mouth** (01, 05, 07, 27), (14) **cap-brim and visor variants that hide the eyes** (24), plus many more half-lid / brow / smirk combinations that repeat the T009 taxonomy but on different heads (flagged as "family" in the feeling column where they only repeat).

| video @ s | what is drawn (eyes / brows / mouth / extras) | feeling | crop (`rick_faces_new/`) |
|---|---|---|---|
| 01 @ 0.6 | both eyes as X/chevron ticks (squeezed shut), mouth wide open with top teeth, cap kid | howling laugh | `v01_k00_xlaugh.jpg` |
| 01 @ 5.9 | two big solid dot eyes, huge crescent grin with upper teeth row, no brows | manic proud grin | `v01_k01_dotgrin.jpg` |
| 01 @ 21.7 | closed arc eyes, one brow slanted down, open laughing mouth with teeth, hair quiff | villain laugh | `v01_k04_villain-laugh.jpg` |
| 01 @ 27.0 | dot eyes, flat mouth with a thin stick/cigarette held in it | cool / bored | `v01_k05_stick-mouth.jpg` |
| 01 @ 32.2 | half-lid flat eyes, one brow slanted hard, small frown | hostile glare | `v01_k06_glare.jpg` |
| 02 @ 0.7 | ring eyes, mouth as gritted teeth grid, guard cap | alarmed / bracing | `v02_k00_grit-ring.jpg` |
| 02 @ 17.0 | curly ginger prisoner: ring eyes, gritted teeth grid | nervous grimace | `v02_k03_ginger-grit.jpg` |
| 02 @ 27.9 | glaring red filled eyes, sneer, red crack/vein lines radiating on the wall behind | rage / red-out | `v02_k05_red-eyes.jpg` |
| 02 @ 33.3 | guard: half-lid eyes, V brows, gritted teeth grid | aggressive | `v02_k06_grit-brow.jpg` |
| 02 @ 60.5 | closed arc eyes, small smile, pink blush dots on cheeks, knitting | content / cosy | `v02_k11_blush-smile.jpg` |
| 03 @ 11.5 | one eye dot, other eye a closed arc (wink), half smile, top hat | sly wink | `v03_k02_wink.jpg` |
| 03 @ 17.0 | ring eyes squeezed by thick slanted brows, teeth grid, bowler hat | snarling | `v03_k03_snarl.jpg` |
| 03 @ 55.0 | big ring eyes with dot pupils, wide grin with teeth | gleeful | `v03_k10_ring-grin.jpg` |
| 04 @ 22.2 | captain: ring eyes, mustache, teeth grid under it, angry brows | furious | `v04_k04_grit-ring2.jpg` |
| 04 @ 38.3 | bandana sailor: ring eyes, teeth grid, brows pinched | terrified | `v04_k07_sailor-grit.jpg` |
| 04 @ 49.1 | chef: heavy lowered brows, flat mouth, round pink cheek blush, ripple lines around head | sulking / embarrassed | `v04_k09_blush-scowl.jpg` |
| 05 @ 6.0 | half-lid eyes, one brow low, side-curl smile, red polka bow tie | smug | `v05_k01_smirk-lid.jpg` |
| 05 @ 11.3 | half-lid eyes, flat mouth with toothpick, bowler | laid-back menace | `v05_k02_toothpick.jpg` |
| 05 @ 27.4 | round glasses with huge dot pupils, mouth as bared teeth grid with gap | manic / nervous grin | `v05_k05_bug-grin.jpg` |
| 05 @ 38.1 | ring eyes with large pupils, big open O mouth, visor cap | gasp | `v05_k07_O-shock.jpg` |
| 05 @ 54.1 | one eye replaced by a big magnifier lens (spyglass), brow raised | peering / spying | `v05_k10_magnifier-eye.jpg` |
| 05 @ 59.4 | eyes squeezed as diagonal ticks, mouth a zipper-line of teeth | straining / hush | `v05_k11_zip-teeth.jpg` |
| 05 @ 59.4 | closed arc eyes, wide open mouth, blush | belly laugh | `v05_k11_belly-laugh.jpg` |
| 06 @ 0.7 | white ring eyes with tiny pupils, huge grin with teeth, red-shirt kid | manic glee | `v06_k00_wide-manic.jpg` |
| 06 @ 0.7 | cop: concentric ring eyes, small flat mouth, cap | blank stare | `v06_k00_cop-ring.jpg` |
| 06 @ 22.5 | half-lid eyes, brows flat, frown, V-sign hand | sullen | `v06_k04_peace-frown.jpg` |
| 06 @ 38.9 | round wire glasses, sweat drop, small O mouth | worried | `v06_k07_sweat-O.jpg` |
| 07 @ 0.6 | half-lid slanted eyes, teeth grid, hat brim shadow | sneer / draw | `v07_k00_sneer-grit.jpg` |
| 07 @ 9.9 | flat dash eyes, big mustache, straw in mouth, wide-brim hat | stoic | `v07_k02_mustache-stick.jpg` |
| 07 @ 23.9 | dot eyes, down-turned mouth, mustache | grumpy | `v07_k05_grump.jpg` |
| 07 @ 33.3 | spiral eyes (swirl), tongue out, hand waving | goofy / dizzy | `v07_k07_tongue-spiral.jpg` |
| 07 @ 42.7 | ring eyes, mouth small curl, sweat drop, black hat | nervous | `v07_k09_sweat-bug.jpg` |
| 07 @ 47.3 | green visor, half-lid eyes, wavy smirk | sly | `v07_k10_visor-smirk.jpg` |
| 09 @ 0.6 | narrowed eyes, brows slanted, flat mouth, hands on hips | annoyed | `v09_k00_furrow.jpg` |
| 09 @ 16.5 | narrow dash eyes, brows lowered, mouth flat | suspicious | `v09_k03_slit-eyes.jpg` |
| 09 @ 42.8 | round glasses over ring eyes, flat mouth | startled | `v09_k08_ring-glasses.jpg` |
| 10 @ 20.4 | dot eyes, mustache, sweat drop at temple | anxious | `v10_k04_mustache-sweat.jpg` |
| 10 @ 20.4 | closed-bar eyes slanted, wide open shouting mouth | shouting | `v10_k04_shout.jpg` |
| 10 @ 25.4 | glasses, eyes shut flat, flat mouth, hands crossed on chest | feigned dead | `v10_k05_dead-pose.jpg` |
| 10 @ 45.3 | ring spiral eyes, orange mustache, tongue peeking | gleeful trick | `v10_k09_ring-mustache.jpg` |
| 10 @ 50.2 | half-lid eyes looking sideways, one brow raised, flat mouth | wary / sceptical | `v10_k10_side-eye.jpg` |
| 12 @ 5.7 | teeth grid smile with closed arc eyes | forced polite | `v12_k01_teeth-smile.jpg` |
| 12 @ 10.7 | half-lid eyes, brow raised, small smile | cool / amused | `v12_k02_cool-lid.jpg` |
| 12 @ 15.7 | closed arc eyes, huge open mouth with teeth and tongue | booming laugh | `v12_k03_big-laugh.jpg` |
| 12 @ 30.9 | closed arc eyes, wide grid-teeth smile, cheek lines | beaming | `v12_k06_grid-beam.jpg` |
| 14 @ 0.6 | ring eyes with dot pupils, small O mouth, hairpin | wonder | `v14_k00_ring-wonder.jpg` |
| 14 @ 6.1 | half-lid eyes, tiny fangs and wide down-turned mouth, hat | smug drowsy | `v14_k01_fang-drowsy.jpg` |
| 14 @ 22.3 | half-lid eyes, brows angled down, deep frown, hat | stern | `v14_k04_stern-frown.jpg` |
| 14 @ 38.5 | ring eyes, wide toothy grin behind bars | crazy grin | `v14_k07_cage-grin.jpg` |
| 14 @ 43.9 | X-closed eyes, down mouth, weak | defeated | `v14_k08_x-weep.jpg` |
| 16 @ 0.4 | half-lid eyes, smirk, visor open | knowing | `v16_k00_knight-smirk.jpg` |
| 16 @ 17.4 | half-lid eyes, one brow raised, grin | scheming | `v16_k05_priest-smirk.jpg` |
| 16 @ 24.1 | half-lid eyes, grit smile | smug | `v16_k07_visor-grit.jpg` |
| 16 @ 30.9 | one eye winked to a slash, huge toothy grin | cheeky wink | `v16_k09_knight-wink.jpg` |
| 16 @ 34.3 | red devil: ring eyes, teeth grid, angry brows, sweat | raging | `v16_k10_devil-grit.jpg` |
| 18 @ 0.3 | half-lid eyes, one brow down, sweat, small red pain ticks | pained | `v18_k00_pain-lid.jpg` |
| 18 @ 3.2 | eyes as > < chevrons, teeth grid wide open, red pain lines, sweat | splitting headache | `v18_k01_x-teeth.jpg` |
| 19 @ 0.5 | dot eyes, frown, red tie, under lamp | glum | `v19_k00_sad-lit.jpg` |
| 19 @ 15.5 | closed arc eyes, mouth as teeth grid, cheeks | delighted clench | `v19_k04_clench.jpg` |
| 19 @ 19.2 | half-lid eyes, brow tilt, flat mouth | cool | `v19_k05_cool-lid2.jpg` |
| 19 @ 23.0 | closed arc eyes, small bright smile | shy happy | `v19_k06_shy-smile.jpg` |
| 19 @ 30.5 | half-lid eyes, brow lowered, frown | stern | `v19_k08_stern-lid.jpg` |
| 19 @ 41.8 | black round sunglasses, curved smile | cool smile | `v19_k11_shade-smile.jpg` |
| 20 @ 2.9 | half-lid eyes, brow down, small O mouth | what? | `v20_k01_o-brow.jpg` |
| 20 @ 5.5 | half-lid eyes, flat mouth | bored | `v20_k02_lidded.jpg` |
| 20 @ 8.1 | dash eyes (nearly closed), flat mouth | zoned out | `v20_k03_dash-eyes.jpg` |
| 20 @ 10.6 | cap boy: dot eyes, teeth grid grin | hyped | `v20_k04_gold-grin.jpg` |
| 20 @ 15.8 | one brow raised, half-lid eyes, small frown | doubtful | `v20_k06_doubt-brow.jpg` |
| 22 @ 0.7 | half-lid eyes, one brow raised, O mouth | casual / whistling | `v22_k00_whistle.jpg` |
| 22 @ 6.2 | hooded chain-mail faces: dot eyes, sneer line | jeer | `v22_k01_hood-sneer.jpg` |
| 22 @ 6.2 | beard + wide open grin with teeth, dot eyes | jolly | `v22_k01_ginger-beam.jpg` |
| 22 @ 11.8 | slanted brows, teeth grid, squiggle at the side of the head | snarl | `v22_k02_captain-grit.jpg` |
| 22 @ 23.0 | eyes shut as > < ticks, small open mouth | straining | `v22_k04_strain.jpg` |
| 22 @ 34.1 | dash eyes, small O mouth | deadpan | `v22_k06_flat-O.jpg` |
| 22 @ 39.7 | dot eyes, big open O shout | bellow | `v22_k07_shout-small.jpg` |
| 23 @ 0.6 | half-lid eyes, one brow raised, small O | unimpressed | `v23_k00_lid-O.jpg` |
| 23 @ 15.9 | ring eyes, huge toothy grin, hat | manic | `v23_k03_wide-ring-grin.jpg` |
| 23 @ 15.9 | dot eyes, wide toothy grin | excited | `v23_k03_teal-grin.jpg` |
| 23 @ 21.0 | closed arc eyes, mustache, smile, arms up | cheerful scam | `v23_k04_cheer-mustache.jpg` |
| 23 @ 31.2 | round glasses, dot eyes, small O | puzzled | `v23_k06_glasses-O.jpg` |
| 23 @ 36.3 | closed arc eyes, mustache, two big front teeth | smug scam | `v23_k07_buck-grin.jpg` |
| 23 @ 41.4 | dot eyes, teeth grid | nervous nod | `v23_k08_teeth-nod.jpg` |
| 23 @ 46.4 | closed eyes, wavy mustache, smile | pleased | `v23_k09_mustache-eyes-closed.jpg` |
| 24 @ 0.6 | closed dash eyes, tiny mouth | relaxed / deadpan | `v24_k00_relax.jpg` |
| 24 @ 20.4 | round glasses, wide ring eyes, small mouth | anxious | `v24_k04_ring-glasses2.jpg` |
| 24 @ 25.4 | white visor hides eyes, tiny mouth | blank | `v24_k05_visor-blank.jpg` |
| 24 @ 30.3 | glowing red eyes, V brows, bared teeth, red anger spikes | furious | `v24_k06_red-glow.jpg` |
| 24 @ 35.3 | half-lid eyes, small dot mouth, hat bill | bored | `v24_k07_half-lid-dot.jpg` |
| 25 @ 0.6 | half-lid eyes, one brow raised, small pout, topknot | smug | `v25_k00_side-smug.jpg` |
| 25 @ 10.4 | closed ticks eyes, goatee, grimace | wince | `v25_k02_goatee-wince.jpg` |
| 25 @ 15.4 | V brows, wide open shouting mouth with teeth, goatee, red cheek flower | commanding rage | `v25_k03_commander-shout.jpg` |
| 25 @ 20.3 | closed arcs, open laughing mouth | laughing | `v25_k04_laugh-open.jpg` |
| 25 @ 25.2 | ring eyes, sweat drop, tiny mouth | uneasy | `v25_k05_sweat-ring.jpg` |
| 25 @ 30.2 | half-lid eyes, flat mouth, topknot | bored | `v25_k06_flat-lid.jpg` |
| 25 @ 35.1 | ring eyes, brows raised, small O | worried | `v25_k07_worry-O.jpg` |
| 25 @ 40.0 | half-lid eyes, small smirk, white cone hat | smug | `v25_k08_cone-smirk.jpg` |
| 26 @ 0.6 | headlamp, half-lid eyes, teeth grid, V brows | determined | `v26_k00_miner-grit.jpg` |
| 26 @ 5.2 | dot eyes, big open smile, headlamp | gleeful | `v26_k01_gleeful-O.jpg` |
| 26 @ 14.4 | sunglasses, sweat drop, tiny mouth | nervous | `v26_k03_shade-sweat.jpg` |
| 26 @ 14.4 | dot eyes, mustache, frown | grim | `v26_k03_beanie-mustache.jpg` |
| 26 @ 19.0 | goggles up on hair, mask band, dot eyes | sneaky | `v26_k04_mask-goggles.jpg` |
| 26 @ 23.6 | half-lid eyes, fangs-like smirk, holds mug | smug sip | `v26_k05_mug-smirk.jpg` |
| 26 @ 28.2 | closed arc eyes, goggles on head, wide smile | happy | `v26_k06_goggle-smile.jpg` |
| 26 @ 46.7 | half-lid eyes, brow, flat mouth, cap | bored | `v26_k10_cap-lid.jpg` |
| 27 @ 0.6 | closed arc eyes, open mouth (ah), hands on hips | relieved sigh | `v27_k00_ahh.jpg` |
| 27 @ 10.8 | half-lid eyes, brow, flat mouth | deadpan | `v27_k02_cap-flat.jpg` |
| 27 @ 10.8 | dot eyes looking up-left, tiny mouth | thinking | `v27_k02_eyes-up.jpg` |
| 27 @ 10.8 | half-lid eyes, pen in mouth, smirk | scheming | `v27_k02_pen-mouth.jpg` |
| 27 @ 15.9 | one brow up, half-lid, sweat drop | doubtful | `v27_k03_doubt-sweat.jpg` |
| 27 @ 21.0 | ring eyes, O mouth, floating | startled | `v27_k04_ring-O.jpg` |
| 27 @ 36.3 | half-lid eyes, smirk | sly | `v27_k07_sly.jpg` |
| 28 @ 0.4 | ring eyes with pinprick pupils, mouth as big teeth grid, dark hair | terror | `v28_k00_terror-grid.jpg` |
| 28 @ 3.7 | same terror face rotated, motion | falling scream | `v28_k01_flip-scream.jpg` |
| 28 @ 7.1 | extreme close-up: one giant ring eye with dot pupil, teeth grid corner | extreme panic | `v28_k02_mega-ring.jpg` |
| 28 @ 17.1 | round glasses, ring eyes, flat mouth | blank stare | `v28_k05_glasses-stare.jpg` |
| 28 @ 17.1 | red cap, round glasses, small O | worried | `v28_k05_cap-worry.jpg` |
| 28 @ 27.1 | closed arc eyes, wide open grin | laughing | `v28_k08_duo-laugh.jpg` |
| 28 @ 37.1 | red cap, half-lid eyes, smirk | smug | `v28_k11_cap-smug.jpg` |
| 29 @ 8.3 | half-lid eyes, one-side smirk | smirk | `v29_k02_smirk-teller.jpg` |
| 29 @ 16.2 | dot eyes, wide teeth grin | pleased | `v29_k04_teeth-grin.jpg` |
| 29 @ 20.1 | dot eyes, one brow raised, wide teeth grin | cocky | `v29_k05_brow-grin.jpg` |
| 29 @ 24.1 | wire glasses, ring eyes, tiny frown | worried | `v29_k06_worry-glasses.jpg` |
| 29 @ 35.8 | wire glasses, half-lid, small smile | amused | `v29_k09_glasses-lid.jpg` |
| 29 @ 39.8 | ring-ish eyes, wavy mouth under nose | uneasy | `v29_k10_squiggle-mouth.jpg` |
| 30 @ 0.4 | half-lid eyes, mouth flat | sleepy | `v30_k00_droop.jpg` |
| 30 @ 3.7 | one brow high, half-lid, smirk | knowing | `v30_k01_brow-smirk.jpg` |
| 30 @ 6.9 | closed arc eyes, small smile | serene | `v30_k02_serene-arc.jpg` |
| 30 @ 10.2 | half-lid eyes, brow low, half smirk | smug | `v30_k03_lid-smirk.jpg` |
| 30 @ 20.0 | brows in V, eyes slits, frown, motion lines | angry | `v30_k06_v-angry.jpg` |
| 30 @ 23.2 | one eye a slash wink, side smile | wink | `v30_k07_edison-wink.jpg` |
| 30 @ 26.5 | closed eyes, flat mouth, water ripple | dreaming | `v30_k08_underwater.jpg` |
| 30 @ 33.0 | eyes closed, tiny mouth, blue tint | dreaming asleep | `v30_k10_blue-calm.jpg` |
| 30 @ 36.3 | half-lid eyes, one brow low, smirk | smug | `v30_k11_smug-lid.jpg` |
| 31 @ 0.7 | closed dash eyes, tiny mouth | drowsy | `v31_k00_sleepy-lid.jpg` |
| 31 @ 12.0 | ring eyes with dot pupils, frown, sweat | worried | `v31_k02_worry-ring.jpg` |
| 31 @ 34.8 | closed arc eyes, small smile | content | `v31_k06_content-arc.jpg` |
| 31 @ 40.4 | face flushed red, ring eyes, tears streaming, wobbly frown, sweat, steam puffs on head | poison burn | `v31_k07_crying-red.jpg` |
| 31 @ 46.1 | closed dash eyes, tiny line mouth | sleepy bliss | `v31_k08_soft-closed.jpg` |
| 31 @ 57.5 | closed eyes, flat mouth, firelight | calm | `v31_k10_calm-fire.jpg` |
| 31 @ 63.2 | ring eyes with red veins, tears, wobbly frown, sweat, blush | agony | `v31_k11_thermal-cry.jpg` |
| 32 @ 0.6 | half-lid, smirk, top of skull lifted off | smug | `v32_k00_skull-smirk.jpg` |
| 32 @ 5.3 | ring eyes, mustache, sweat drop, bald head | worried | `v32_k01_ring-mustache2.jpg` |
| 32 @ 10.1 | V brows, teeth grimace, sweat | strained | `v32_k02_grimace-teeth.jpg` |
| 32 @ 19.6 | ring eyes with pupils, teeth grid, sweat | panic | `v32_k04_ring-sweat-grit.jpg` |
| 32 @ 24.3 | eyes squeezed ticks, teeth grid | strain | `v32_k05_squeeze-grit.jpg` |
| 32 @ 29.1 | wire glasses, half-lid, small smirk | deadpan | `v32_k06_scientist-lid.jpg` |
| 32 @ 38.6 | V brows, teeth grid, sweat | furious | `v32_k08_grit-lady.jpg` |
| 32 @ 48.1 | half-lid eyes, flat mouth, cap | stoic | `v32_k10_cap-lid2.jpg` |
| 32 @ 52.8 | dot eyes, tiny smile, lavender glow | blank happy | `v32_k11_beret-dot.jpg` |
| 33 @ 23.1 | ring eyes with glitch lines, squiggle mouth | glitching | `v33_k05_glitch.jpg` |
| 33 @ 32.1 | half-lid, flat mouth | tired | `v33_k07_bench-lid.jpg` |
| 33 @ 50.2 | dot eyes, wide teeth grin, phone at ear | cheery | `v33_k11_toothy-phone.jpg` |

Coverage and limits: 27 videos x 12 offset frames = 324 frames viewed; 152 face crops kept (about 11 candidates were cut but dropped because the crop missed the face or a caption covered it). A face on screen for less than about one frame interval (~3-5 s) can still be missed. Many half-lid / smirk / grid-teeth rows repeat T009 shapes on a different character; they are kept so each design has a reference crop for its own head shape. Antigravity was not used (weekly budget kept in reserve); a verification task can be written if wanted.
