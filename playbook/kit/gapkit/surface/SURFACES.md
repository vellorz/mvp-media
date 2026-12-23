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
