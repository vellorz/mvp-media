# FABRIC16: G76 fabric finish integrated in cast (Dec 7 2026)

## Switch and order
Turn it on with `FABRIC16=1`, then call `fabric16.apply(cast)` after `shade16.apply` (apply does that itself when SHADE16=1) and after `sil16.apply` / `view16.apply`.

It wraps `cast._shade411`, so the finish is painted onto the composited garment just before shading. This covers `body`, `split_body`, `turn_top` and view16 `q_top`, because they all go through `body`.

## Painting rules (same as prev76)
- Patterns:
  - `region:'base'` patterns go under all details.
  - `over:i` patterns go after detail i, and the details after i are redrawn on top.
  - Other patterns go over the details.
  - Every pattern is clipped to its region and to the garment mask, in colour `shade(on or coat, -9)`.
- Folds: colour `col` or `shade(coat, -14)`, width `max(2, w*Wt)`, blurred 1.2 px at prev76 scale (1.2*Wt/380 at SS=2).
- vgrad: `1 - vgrad/60 * v^1.5` over the torso box, applied inside the garment only.
- Then shade16 (L only) and the sil16 outline run as before.

## Where a finish comes from
The first match wins:
1. The entry's `_fin16` (view-remapped).
2. The entry's `finish`.
3. Inline `vgrad` and `pattern`/`fold` details in the entry.
4. outfits_c16.json `finish`.
5. finish76.json[rick id].
6. The finish76 id named in `src` ("G70 <id> ...").

For view16, `remap_outfit` is patched so that fold and region u values go through `_umap` and `over` indices follow the dropped details.

## Checks
- The 21 cast characters without a finish are pixel-identical (max diff 0) in `body` and `split_body`, and also in `turn_top` for teacher.
- gent changes (folds and vgrad 10).
- The sheet is audit/c16_fabric_v1.jpg, made with sheet_fabric16.py. It has 13 G70 outfits, each shown three ways: the G76 reference, ours without the finish, and ours with FABRIC16.

## Our 22 cast characters
- **Get a finish:** gent (customs70, which is captain_navy in G70) gets two side folds and vgrad 10.
- **No finish, no Rick outfit:** priest, emperor, tsar.
- **Plain, still need a finish read:** these 19 Rick ids have no finish data, so under the "older outfits are plain" rule they stay plain and nothing is invented:
  - office (teacher)
  - oldrail (choirman)
  - railman (organbuilder)
  - bunmum (singerW)
  - suitguy (singerM)
  - blackglasses (archivist)
  - headband (kidS)
  - brownbob (womanS)
  - tophat (guestM)
  - blondbun (guestW)
  - cateye (fishwife)
  - police (postman)
  - greyglasses (grandma)
  - bandana (sailor)
  - pigtails (girl)
  - glassesguy (teen)
  - capboy (boyF)
  - lavkid (girlF)
  - boater (face/top only)
- **Read first:** the Rick ids taken from the newest five videos (#21-#25). Only two of ours are from there:
  - tophat: #23 t48.8, used by guestM
  - capboy: #24 t1.0, used by boyF

  Read their source frames (23_146.png and 24_3.png) for prints and folds. The G76 prints to look for:
  - #21 52 s: red dot grid
  - #25 16 s: purple flower/dot grid
  - #25 8-14 s: teal ribs
  - #22 26 s: lacing
  - #22 42 s: cream-shirt folds
  - #23 60 s: a seam

  The other 17 ids come from #03-#19 (the older style), so they stay plain unless their crop shows a print. bandana's polka dots are already traced as details. To add a finish, put a `finish` key in the rick_outfits entry; no code change is needed.
