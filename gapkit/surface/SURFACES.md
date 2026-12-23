# Walls, floors, coins, clothes: grain and structure (Dec 23)
Owner, Dec 23 21:05Z: "walls still look bleak", walls, coins, clothes and props need visible grain. Rick's numbers: ChatGPT study N1 of all 35 videos (mvp-bridge, branch claude/project-thread-c24n6t, research/mockrun-2026-12-19/out/N1).

## What Rick does with a wall
- About 68 % of a wall stays free. Filling it with things is not the fix; the free part has **structure**: courses 8 % of the picture high with joints under 1 %, a bright lip at the joint, split stones, clouds 4 to 12 % of the wall wide, hairlines a quarter of the wall high.
- One **light or shadow shape** lies across it (sun wedge 35 % of the wall, slats, tree, lamp pool).
- A **foot**: plinth, skirting or rail (2 to 5 % high). Then one small group of hung things and wear near them.
- His plainest plaster is as smooth as ours. The owner wants more than that, so `wallpaint` goes above Rick's plain walls on purpose (INFERRED).

## Build step (every wall and floor, before props)
1. `wallpaint.wall(kind, w, h, base=, seed=, foot=, holes=)` for a new wall, or `wallpaint.dress(object, kind, base=, seed=)` on a wall, floor, box or pillar that exists. Other kind, colour and seed for each house; no house of one plain colour.
2. One shadow or light shape: `wallpaint.shade(...)` or `sets/rickland.shadow`.
3. One group of hung things (sign, lamp, notice), not spread evenly.
Kinds: stone, block, brick, plank, plank_v, plaster, tile. Looked at on the Lisbon street (S17 f1240) beside the old wall.

## Coins, coin.py (owner on Lisbon: "coins without texture")
Rick: outline, a second ring at 80 %, a symbol of 42 % of the coin, three golds (#E69715, #FFC23E, #FFF793), a hard highlight. `coin.coin(r, 'crown')` one, `coin.swap(obj)` puts them in place of flat discs, `coin.pile(n, r)` a heap in which every coin rests on something. Symbol from the story (8 symbols, or 1-3 letters), scratches included.

## Everything stands, stand.py (owner on the Beethoven film: floating trees "must never happen again")
Rick, 60 feet: a dark strip at the foot, a base, grass or a cast shadow; roots and soil under trees, a shoe under poles.
1. Build the ground first, with all its hills. 2. Put things roughly in place. 3. **Last building step of every scene:** `stand.settle_all({'ft': 'tree', 'column': 'pillar', 'crate': 'box'})` with the beginnings of your names. It lets each thing down until it rests and gives it its foot (tree: roots, soil, grass; pillar: two slabs, rubble; post: collar of stones; all: pebbles, tufts; `tufts=0` indoors and on paving). No ground under it: it stops with an error.
4. Moved something afterwards? Settle it again. Then `groundcheck.py`.
Tried on Beethoven p04b: 5 trees were 1.0 to 1.2 m up; after one call groundcheck went from FAIL 2 to OK.

## Words, letter.py (owner: "2E class" too small, box text across seams)
`letter.sign(text, w, h, loc, rot, style)` a whole sign (enamel, wood, stone, brass, paper, chalk); `letter.fit(text, thing)` on a door, crate, book, cart. It picks the split into lines with the biggest letters, stays inside the frame, keeps off every gap (planks get a nailed plate) and refuses letters with less than 25 steps of lightness from the board. Never set the size of letters by hand. Give the board the shape of the words: one long word wants a long board. Then `signcheck.py`.

## Can the grain be seen? graincheck.py
`python3.11 -I graincheck.py SCENE.blend OUT.json` (or through bpyrun.py), about 20 seconds a picture, no people, no blur. BARE: a wall, floor or other big thing where more than 60 % has no visible grain (Rick's plainest measured wall 52 %, middle one 12 %). COIN: a coin's face with less than 16 steps of lightness. CLOTH: more than 60 % of a garment is one even colour (INFERRED, the owner's wish). viewcheck PLAIN only asks whether a pattern exists.
It fails the Lisbon kitchen wall (80 % bare), house front (85 %) and three plain coats in the queue; the parts on this page pass. Not proved on Lisbon's own coins: in that scene file they lie hidden.
Smooth on purpose: scene property grain_ok with a reason.

## With the realistic settings look (owner's yes, Dec 23 22:35Z; segment-zero-look/LOOK.md)
These parts stay the way a set is built; `szlook.py` runs after them, last. Tried on a scene with a house front, sign, crate, coins, trees and grass from here: all kept their shape, words readable. Its material words are in our names (stone, claytile, plank, shut, copper). Soft backgrounds and wear on things of the SET are right with that look; people and their clothes stay as Rick draws them. Run graincheck.py before the look.
Keep the wp_ at the beginning of material names: the look then adds only a third of its wear.
Order: build, stand.settle_all, letter.fit, checks, look.
