# C16 hats, group H3 (soft + period), Dec 7 2026, costume thread fork H3

Module `costumes16/hats/hats_soft.py`. Each hat is `fn(name, D)` and returns the main object. The origin is the band bottom centre, +Z is up and the front faces -Y. Extra parts are parented to the main object.
- Ink: no inverted hull. Ink comes from Freestyle on the HATS collection (`hatrig.py`). Builders must ink these hats the same way.
- Colours: sampled from the Rick crops (sRGB to linear).
- Stripes, ribs, dots and tweed: procedural on object coordinates, so they stay fixed on the hat when it tumbles.
- Seat: per-hat `SEAT` dict, in D below the head top.
- Sheet: `new-analysis-16-costumes/hats/c16_hats_soft_vs_rick.jpg` (Rick crop | old 2D card | 3D front | 3D q, v3).
- All shapes were judged by eye against one Rick crop each (n=1 per hat), so they are INFERRED.

| hat | Rick ref | shape (D = head width) | seat | status v3 |
|---|---|---|---|---|
| beanie | #23 4.8 s | dome 1.10 D, 0.28 D above the head top, 34 rib stripes; folded ribbed cuff 0.17 D | 0.32 | close |
| toque | #04 48.3 s | pleated band 0.82 D, puff 1.07 D with 6 lobes, top 0.92 D above the band | 0.30 | close; puff a bit squarer than Rick's |
| nightcap | #10 13.8 s | grey cuff with red lines; striped cone flops to viewer-right; red faceted pompom at eye height | 0.32 | close |
| crown | #17 1.3 s | open gold band 0.95 D x 0.20 D; 5 front spikes 0.38 D with pearls; ruby/sapphire jewels | 0.22 | close |
| kettle | #22 9.8 s | steel dome with 8 seams, gold rivet band, narrow brim 1.15 D; red fan crest on a gold knob | 0.30 | close; Rick's crest is fuller, with arc lines |
| bicorne | #04 8.3 s | navy crescent 1.48 D x 0.62 D curved round the head; gold piping on both edges; red-white cockade | 0.34 | close in front; the q view shows the thin side edge |
| tricorn | #15 13.3 s | lathe crown + brim cocked on 3 corners; gold edge; white skull badge | 0.22 | weakest: reads chunkier and more angular than Rick's smooth up-swept brim. Next: rebuild as a curve-based shell like the bicorne |
| newsboy | #03 0.3 s | puffy crown 1.25 D overhanging the front, 20 blue/white radial panels, button, short peak | 0.28 | close; Rick wears it tilted (use hat_tilt) |
| flatcap | #05 5.8 s | wedge crown 1.16 D, front lower and pulled forward, brown tweed speckle, short peak | 0.28 | OK; the speckle is finer than Rick's |
| bandana | #15 9.3 s | tight dotted dome 1.07 D, knot + 2 flat tails at viewer-right | 0.30 | OK; the dot grid is 3D, so dots near the rim look smaller |

Render command: `blender -b --python hatrig.py -- hats_soft <fn> out.png front|q <seat>` (cwd costumes16/hats). `run_soft.sh <ver> [hats]` renders both views of a set; `sheet_soft.py` builds the sheet.
Lesson: an open-band crown must not have spikes all the way round. The back spikes show above the head disc, and Rick only draws front spikes.
