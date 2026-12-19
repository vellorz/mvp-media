# Video motion checks (London owner review, Dec 2 2026)
The owner found 7 faults in the London v22 video that no still-frame check could see. All 7 came from motion, not from the look.
Run both checks on EVERY video before Gate 2. They need no owner and no verifier.

## The faults and their causes
| Owner note | Cause | Proposed rule |
|---|---|---|
| Year numerals 'glitch and spaz' (S09) | A style-round helper picked the nearest numeral and turned, scaled, moved or hid it from the CURRENT camera on every frame. Numerals 8 m wide stood 5 m from the camera path. | V1 |
| '21 m' too quick to read (S16) | Numerals were re-placed in screen space each frame and left the frame as the crane rose during '21 metres tall'. | V1, V2 |
| Spy novel levitating (S05) | It was placed at a fixed screen point each frame, so it rode with the camera. | V1, V3 |
| Ending swung off the poster (S18) | The framing helper (dolly + re-aim) re-solved every frame and fought the shot's push-in. | V1 |
| Gold flash 53-54 s (S16) | An 8-frame sunburst 'flood' behind a gag. | V4 |
| Sawing wrong (S10) | The saw sat still and both sawyers' arms hung down. | V5 |
| Tree on the ship not attached, 'weird beam' (S12) | The cones sat half through the deck and the mast ran through the tree. | V3, V6 |

## Proposed rules (for the rulebook owner to number)
- **V1:** No helper may place an object or camera from the CURRENT camera on every frame of a video. Style helpers built on stills are solved ONCE per shot (at the style-still frame) and then stay put in the world. The camera moves only by its own keys. Check: propcheck MOVER / CAMJUMP = 0.
- **V2:** Any on-screen text (numerals, years, signs, tags) stays readable (fully in frame, >= 3 % of frame height) for at least 30 frames in a row, and covers the whole spoken line it illustrates. Check: propcheck DWELL = 0. Exception: a timeline or counter of 5 or more items shown in sequence (London S09: 12 years on a fly-past) may give each item 8 or more steady frames, because the sequence is the message. propcheck still lists those items, so name the exception in FINDINGS.
- **V3:** Every prop either rests on a surface (lowest point within 3 cm of the surface below, never through it) or is held (hand on it every frame). Check: propcheck FLOAT = 0 (objects hung on purpose, such as gift tags, are listed in env HUNG), and the eye pass names the support of every prop.
- **V4:** No flash. No run of 2-14 frames may jump in colour away from both neighbours. Background floods and pops last at least 20 frames, ease in, or are cut. Check: flashcheck PASS (dissolves can flag at their end, so look at those).
- **V5:** Tool use moves the way the tool works, every frame. A saw strokes along its blade, a hand sits on each grip (0 px on screen), and the body rocks with the pull. A still frame of the pose is not enough: look at 3 frames across one stroke.
- **V6:** Cargo is attached. It rests on cradles or a deck, is lashed (ropes or straps visible), and nothing else (mast, rail, pole) passes through it.

## How to run
    # in Blender, with the same env as the video render (e.g. NXVIDEO=1 ...)
    SHOTS=S05,S09 blender -b X.blend --python propcheck.py -- OUT.txt 3
    python3 flashcheck.py FINISHED.mp4
propcheck execs the style layer from NXST/style_v1.py (London layout). For another build, change the exec line to your scene setup and per-shot setup call.
