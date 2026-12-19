# Full v4 scorecard (final/reykjavik_full_v4_1080x1920.mp4), Dec 17 ~02:55Z
rickcheck: 5 FAIL (v3: 4).
- luma .459 FAIL (v3 .583 PASS)
- p2 .055 FAIL (v3 .082)
- tex 7.9 FAIL (metric unreliable, see texture_fail_v3.md)
- hard cuts 3.9/10 s FAIL (weak metric)
- dark frames 2.2 % FAIL (v3 4.5 %)
- Caption stroke 5.5 px, above Rick's 3.8-4.6 (v3 4.6): regression, check captions567 settings.
- PASS: heads, camera, saturation, colourfulness, edge.
- Joins: hard cuts everywhere; v3 dissolve ghosts gone. Exposure dips at 21.3 s (a real cut) and 34.5 s (camera move into the bookshelf; not a flicker). The v3 ~30 s dip is gone.
- LIGHT (per-3 s luma p50, v3 -> v4): interiors from 18 s on went 0.1-0.2 darker: 27 s .47->.31, 30 s .34->.23, 39 s .31->.22, 45 s .55->.38, 57 s .47->.25. Rick interior p50 is .38 (T197/T210), so several interiors are now BELOW Rick. Blown highlights are reduced (sofa and desk less hot), which is the intended fix.
- The darkening overshot: global luma and p2 both moved away from Rick. Keep the highlight cut, but restore mid-tones (e.g. +0.3-0.5 EV on interiors with the key highlights clamped), or lift fill rather than key. Night room (30 s) p50 .23 vs Rick night .18 is OK; the living room at 28 s and the poster room at 57 s are the ones too dark. Side by side: v3_vs_v4_light.jpg.
- ENDING (57-59.5 s): the poster sits in frame with the reader small at the right and off the poster's axis. Passes gate 9.
