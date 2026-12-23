# Rick set look: detail, texture, colour, outlines and props (spec v1, 2026-12-20)

Thread "Match set detail and props to Rick". Source: Rick's newest tier #22 #24 #34 #35 (126 frames, 1 per 2 s, measured on set pixels only, characters and captions masked). Older tier #04 #10 #12 measured for contrast only. Owner rule (Dec 19): aim at Rick's median, gate on Rick's band, warn outside p25-p75; too little and too much both fail.

## 1. Which Rick
Rick has two set styles. Older videos (#04, #10, #12) use flat toon sets with black ink outlines on props and walls. His newest videos (#21-#25, #34, #35) use stylised semi-real game-asset sets with NO ink outlines. We follow the newest tier (rule 650). Outline answer for the owner: sets and props get no black outline; only characters are inked. What Rick's sets do have is dark contact crevices (brick joints, plank gaps, where objects meet the ground) at 0.4-1.1 % of set pixels.

## 2. Set look numbers (newest tier, per still group)
Tool: `setmatch.py setcheck band_new.json <3+ stills of one set>`. Group median is gated on Rick's frame p10-p90 and should sit in p25-p75. Leave-one-video-out on Rick passes 79 of 80 checks (rule 698).

| metric | Rick aim | ok (p25-p75) | gate (p10-p90) | older tier median | meaning |
|---|---|---|---|---|---|
| fine | 1.877 | 0.757-2.706 | 0.262-3.880 | 0.502 | fine-band energy (1-2 px grain), median tile std of L - G1 |
| mid | 1.875 | 1.002-3.010 | 0.560-3.717 | 1.043 | mid-band energy (2-6 px: seams, bricks, planks), median tile std |
| coarse | 2.316 | 1.510-3.340 | 0.983-4.054 | 1.412 | coarse-band energy (6-18 px: shapes, panels) |
| grain | 0.892 | 0.729-1.049 | 0.494-1.204 | 0.591 | fine / mid ratio: >Rick = gritty photo-scan grain, <Rick = plastic |
| weak_edge | 0.179 | 0.146-0.238 | 0.120-0.291 | 0.113 | share of set px with weak gradient (soft detail) |
| strong_edge | 0.049 | 0.036-0.073 | 0.023-0.098 | 0.032 | share of set px with strong gradient (hard edges) |
| calm | 0.250 | 0.160-0.355 | 0.080-0.452 | 0.387 | share of set tiles that are almost flat |
| rich | 0.362 | 0.258-0.509 | 0.194-0.624 | 0.239 | share of set tiles that are busy |
| tile_col_std | 8.225 | 5.253-11.425 | 3.088-14.857 | 4.355 | median local colour std per 32 px tile (Lab) |
| chroma_p50 | 16.127 | 10.655-20.601 | 8.594-26.455 | 33.025 | median chroma C* of set px |
| chroma_p90 | 37.118 | 27.631-49.226 | 20.864-61.944 | 65.227 | 90th pct chroma C* |
| colourful | 50.707 | 38.104-67.475 | 29.799-84.269 | 76.485 | Hasler-Suesstrunk colourfulness |
| sat_share | 0.078 | 0.024-0.186 | 0.007-0.349 | 0.372 | share of set px with C* > 40 (strong colour) |
| hue_spread | 4.000 | 3.000-5.000 | 2.000-6.000 | 3.000 | number of 30-deg hue bins holding >= 5 % of chroma |
| warm_share | 0.349 | 0.195-0.646 | 0.090-0.839 | 0.246 | share of chroma that is warm (red-orange-yellow) |
| L10 | 0.175 | 0.116-0.292 | 0.075-0.366 | 0.177 | luma p10 (0-1) |
| L50 | 0.508 | 0.343-0.609 | 0.240-0.668 | 0.429 | luma p50 |
| L90 | 0.830 | 0.708-0.889 | 0.534-0.965 | 0.760 | luma p90 |
| set_ink | 0.008 | 0.004-0.011 | 0.003-0.022 | 0.004 | thin near-black line px share outside characters (set outlines) |
| wc_split | 8.847 | 0.740-16.867 | -7.307-28.074 | 22.117 | warm/cool split: b* of highlights (L>75) minus b* of shadows (L 8-35) |
Plain-language version:
- **Detail level.** Rick's detail is mostly MID scale (bricks, planks, seams, panel lines) with modest fine grain (grain ratio 0.73-1.05). Photo-scan grain everywhere is "too much"; flat untextured primitives are "too little". About 25 % of a set is calm (sky, smooth wall, road), about 36 % is busy.
- **Textures.** Clean painted surfaces with soft gradients and low-contrast grain. 79 % of Rick's props show no wear at all; heavy wear (rust drips, cobwebs, scuffs) is saved for one hero prop per video.
- **Colour.** Clearly saturated but not neon: set chroma median 16 (ok 11-21), with 2-8 % strong-colour patches (taxi yellow, teal facade, red brick, green grass). 3-5 hue families per frame. Warm and cool both present: warm share 0.20-0.65, never an all-orange frame.
- **Warm/cool split.** Highlights warmer than shadows by about 9 b* units (ok 1-17). Shadows lean cool lavender/blue (palette swatches #342c3e, #4a4350, #2f2c3e), highlights cream (#f6efe0, #eae5da).
- **Tone.** Shadows open but present: luma p10 0.12-0.29, median 0.34-0.61, highlights 0.71-0.89.
- **Palette swatches per video:** `palette_sets_22_24_34_35.png` / `palette_sets.json`.

## 3. Props (catalogue: rick-props/, 1,008 props)
| category | n | median parts | bevel tight/soft/none % | no wear % | no outline % | high detail % | chroma | most common |
|---|---|---|---|---|---|---|---|---|
| architecture | 200 | 6 | 44/31/24 | 80 | 78 | 26 | 14 | stone arch gateway, stone castle wall, dark stone castle wall, stone paving, teal traffic dept building, stone parapet wall |
| nature | 153 | 4 | 0/50/50 | 72 | 88 | 35 | 18 | long grass, oak tree trunk, street trees, green hills, gravel shoulder, tree canopy |
| vehicle | 109 | 6 | 36/60/5 | 68 | 90 | 25 | 13 | cart wheel, hand cart with rocket rack, sheriff suv, wiper cowl, red sports car, wooden hand cart |
| street_furniture | 105 | 3 | 20/9/71 | 88 | 100 | 0 | 11 | hooked wall post, barbed wire fence, telegraph poles with wire, wooden railing, wooden ladder, orange traffic cones |
| other | 66 | 3 | 38/42/20 | 80 | 100 | 12 | 14 | coiled rope, barrage balloon, fuse rope, round stone ball, rope coil, rope with knot |
| military | 59 | 6 | 25/34/41 | 81 | 92 | 29 | 20 | hedgehog barricades, white paper rocket, bamboo rocket bundle, bamboo rocket with wrapped head, field gun with wheel, bamboo-shaft rockets |
| device | 55 | 5 | 55/42/4 | 80 | 95 | 35 | 8 | steering wheel, instrument cluster gauges, rear-view mirror, instrument cluster, binoculars on mount, flip counter box with digit 0 |
| light | 47 | 3 | 30/40/30 | 94 | 100 | 9 | 18 | wall lantern, police light bar, lit torch, hanging lantern, marquee bulbs, taxi 2217 roof sign |
| furniture | 45 | 5 | 64/36/0 | 76 | 89 | 13 | 19 | perforated rocket-rack board, front seat, rack board, driver seat, pegboard panel, palanquin litter |
| sign_text | 41 | 5 | 63/27/10 | 76 | 83 | 46 | 20 | days since last crash sign, marquee arrow sign, don't hit this tree sign board, marquee arrow with sign board, seat belt checkpoint sign, days since last crash marquee sign |
| decor | 37 | 3 | 14/14/73 | 92 | 100 | 5 | 25 | blue tiger banner, blue heraldic banner, blue banner, blue pennant, brass plaque, flagpole with flag |
| container | 31 | 4 | 77/23/0 | 74 | 97 | 3 | 18 | wooden barrel, wooden crate, ink bottle, wooden crate with dark panel, lumber stack, barrels stack |
| textile | 26 | 9 | 0/96/4 | 85 | 100 | 4 | 16 | sandbag parapet, sandbag wall horizon, foreground sandbags, sandbag wall, flying quilted tarp, sandbags |
| tool_handheld | 24 | 3 | 75/17/8 | 79 | 83 | 0 | 16 | mallet, brass ruler, frame saw, hand-crank drill rig on wooden stand, samurai sword, metal ladder |
| paper_document | 7 | 2 | 29/0/71 | 71 | 100 | 29 | 7 | pinned paper notices, map on table with figurines, pinned text sheet, pinned map sheet left, battle map, pinned typed sheet |
| food_kitchen | 3 | 2 | 0/100/0 | 100 | 100 | 0 | 11 | coffee cup, tin mug, white coffee mug |
Prop rules from the census (replace the eye-judged T218 numbers where they differ):
1. **No outline** on props (90 % none, 9 % dark seams only, 1 % black ink and those are small hand props).
2. **Bevel by material:** wood, metal, devices, signs, containers tight (small crisp chamfer); fabric, sandbags, trees, cars, cushions soft; wire, poles, flat roads none. No razor-edge boxes, no pillowy crates.
3. **Parts:** hero and medium props 5-9 visible sub-parts (crates with planks and cleats, carts with wheels and rails); poles, cones, lamps 3. Single-primitive props are a tell.
4. **Wear is rare:** 2-3 wear cues only on the hero prop; everything else clean (T218's "2-3 wear cues on every prop" is too much).
5. **Text on 13 % of props:** signs, labels, stencils (STEEL SPIKES QTY 5,000, KRELLMAR boxes); lit marquee signs as hero props.
6. **Density:** median 8 nameable props per frame (p10-p90 6-10), near 2 / mid 3 / far 2, bare area 25 % (14-40 %).
7. **Colour:** props are a little more saturated than the set (chroma 18-25 for decor, signs, furniture, lights; 8-14 for vehicles bodies' shadows, devices, poles).

## 4. Our sets against Rick (setcheck, YouTube-like VP9 encode applied first)
| set | FAIL | main gaps |
|---|---|---|
| Lisbon bakery interiors (PC stills SHOP/PAY/VAULT) | 7 | far too dark (L10 0.01, L50 0.24) and one-hue orange (warm share 0.98, 2 hue families); too little mid/coarse detail and too few strong edges (few props, DOF blur); no dark crevices |
| Lisbon river street (cloud render, before) | 5 | grey (chroma p90 18 vs 28-49, colourfulness 26 vs 38-67); cobble grain everywhere (weak edges 0.29, too much); shadows washed out (L10 0.40 vs 0.12-0.29); no contact crevices; too few props (rich 0.25) |
| Reykjavik v4 (small stills) | 2 | all-warm (0.88), shadows crushed (L10 0.085), no crevices |

## 5. Fix shipped: rickify.py (materials pass)
Blender pass for any set or library prop: keeps 70 % of texture contrast (flattened right after the image node), saturates chromatic materials x1.35 and neutralises near-grey scans (roads/stone never turn olive), bump/normal x0.4, wear/grime mixes x0.35, AO crevice multiply 0.3, removes ink shells on set objects. Characters, cards, hats and the poster are skipped.
Test on Lisbon street_RIVER (two cameras, plus a world/sun tweak to stop the grey desaturated sky): setcheck 5 FAIL -> 2 FAIL; chroma, colourfulness and grain move into Rick's band. Still failing: L10 (shadows too light: the sun sits behind the camera, so walls are flat-lit) and set_ink (no dark contact lines). Those are light and dressing jobs for the sets thread: side or 3/4-back sun (Rick side key ~60 %), denser props (8 per frame), AO-dark contacts.
Before/after sheet: `demo_river_before_after.jpg` (before, after, before, after, Rick #35).

## 6. How builders use this
1. Build the set, run `rickify.py` (blender -b X.blend -P rickify.py -- OUT.blend), keep hero props listed in RK_HERO untouched.
2. Render 3+ stills per set, pass them through `ytsim.sh` (VP9 5 Mbit/s like Rick's YouTube files), run `setmatch.py setcheck band_new.json stills*.jpg`. 0 FAIL to pass; fix WARNs that are cheap.
3. Dress with the catalogue: open `rick-props/sheets/<category>_N.jpg`, pick the Rick prop type, look up our nearest library asset (section 7), apply the prop rules in section 3.

## 7. Our library vs the catalogue
asset-lib (vellorz/mvp-media claude/project-thread-ajqd7l, 179 blueprints) is mostly Poly Haven photo assets: right shapes, wrong surface (photo grain, heavy wear, muted colour). Run rickify on them. Good coverage: barrels, crates, chairs, tables, shelves, lanterns, street lamps, hydrant, signpost, cars (fab_taxi, fab_police...), trees, ladders, tents, fences, benches. Missing compared with Rick's top types: sandbags/sandbag walls, traffic cones and barriers, lit marquee/bulb signs, cardboard boxes with stencil text (cardboard_box_01 is plain), car interiors (seats, dash, steering wheel), awnings, telegraph poles with wire, hedgehog barricades, pegboards, hanging banners with emblems (banner_hanging exists), rope coils, flip-counter signs.

---
## v1.1 addendum (2026-12-21): Rick's "pop" methods and vibrant characters
Owner, Dec 21 03:22Z: the gate looks much better. Keep learning the methods Rick uses to make scenes pop, such as emblems on banners and the low-res mountains seen through the arch in #22. Rick's characters look more vibrant than ours.

### 8. Set "pop" methods (reusable, from the 126-frame census + catalogue)
1. **Nothing plain at eye level.** Every flat cloth or board carries a design: heraldic animal + chevron on banners (#22 tiger banner, 22 frames), logos on vans/mics (#35 CH 6), stencils on boxes (STEEL SPIKES QTY 5,000), crests on plaques. Designs are flat 2-3 colour graphics (bold shape, thin trim border), lit by the scene. Blank banners and blank boards are a tell.
2. **A far vista in every exterior.** Low-detail painted backdrops through any opening or above walls: green mountains and farm patchwork (#22, #24), city skyline and towers (#35), smoke columns and stakes on a horizon (#34). They are soft, slightly hazy and lighter/bluer than the mid layer, but they have real shapes and colour (seen in 35 of 126 frames as named props, plus most exterior far layers). Never grey blocks or a white void behind an arch, window or wall top.
3. **Saturated hero colour against a neutral set.** Each frame has 1-3 strong-colour objects (sat_share 2-19 %): yellow taxi, teal facade, red car, blue banners, lime grass. The set around them stays mid-grey or brown so they read.
4. **Lit practicals and signs** (39 of 126 frames): marquee bulbs, lanterns, caged bulbs, light bars, neon. They glow (small bloom) even in daylight.
5. **Lime-bright grass and foliage** with light tips and dark roots, in verges, yards and at tree bases. Green covers 15-40 % of most exterior frames.
6. **Wet and reflective accents**: puddles reflecting the sky (#34 mud), rain-wet roads at night (#24). These are cheap, high contrast and they move.
7. **Dark contacts everywhere** (set_ink 0.4-1.1 %): joints, gaps and object-to-ground lines go near-black. This is what makes surfaces read "drawn" without ink outlines.
8. **Raking side light** with long cast shadows (strong_edge 0.036-0.073). Front light flattens any set (the gate went 5 to 1 FAIL mostly from items 2, 3, 5, 7, 8).
9. **Depth through openings**: arches, doors and windows show something lit behind them (a vista, a lit room). A dark or empty opening reads as a hole.

### 9. Why Rick's characters pop (Rick 87 frames vs our Lisbon v3 stills, charpop.py)
| measure | Rick median (p10-p90) | ours | verdict |
|---|---|---|---|
| face white (L p97 inside character) | 93.7 (76.5-99.0) | 68-75 | ours grey: below Rick's p10 |
| costume colour (chroma p75 of fills) | 24.9 (14.2-39.5) | 16-21 | ours muted |
| ink darkness (L) | 10 | 6-7 | same (ours a touch blacker) |
| ink width at 540 px | 5.7 (3.8-6.6) | 5.7-6.6 | same |
Eye-judged from the crop sheet (char_vs_rick.jpg). The Rick soldiers and guards show:
- **Faces stay near-white** in daylight. Our rule-723 shading and the light make the monk's face grey-blue. Rick shades faces only a little.
- **Patterned costumes**: chainmail scale pattern, studded quilted armour (gold dots on navy), plaid/tweed weave, pocket flaps, buttons, belts with buckles, pouches. Each costume carries a repeating small pattern in a darker or brighter tone of its base colour. Ours are plain brown gradients with one belt line.
- **Inner ink lines on costume details**: belts, pocket flaps, helmet rims and collars all get the same black ink as the outline. Ours have the outline only.
- **Strong accent colours** on each character: red plume, ginger beard, gold studs, red sash, hi-vis yellow. The monk is brown on a beige wall, which is the lowest-contrast pairing possible.
- Characters are bigger in frame (POP report: 0.38 of frame height vs ours 0.14-0.19).
Fixes for the character kit: face shade cap (faces L >= 85 in day shots), one pattern texture per costume (scale, dots, weave, quilting) plus inked details (belt, pockets, collar, buttons), and one saturated accent per character. Pick costume colours that contrast with the set behind (hue and value).
