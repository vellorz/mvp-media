# Owner Nov 30 22:32Z / 22:34Z checks (Amsterdam build)

1. **clipcheck_ams.py**: interpenetration probe (nothing passes through tables, benches, cabins, roofs). Blocking before render.
   - `python3 alphagrid.py` first: coarse 32x32 alpha grid of every card texture in /root/cc/tex -> alphagrid.json (~2 min, 4 cores). Edit paths for your build.
   - `blender -b X.blend --python clipcheck_ams.py -- OUT.txt STEP` (env SHOTS=S08,S10 to limit). Expects scene['shots'], CHR_<shot>/SHC_<shot> collections, cam_<shot>.
   - Each visible character/prop card is rebuilt from its opaque cells in world space and BVH-overlapped with every visible set mesh. Feet (bottom 8 % of the drawing) touching floors/decks/ridges/saddles are allowed.
   - Amsterdam r10 found 17 clips the eye pass missed: pupils standing through school benches (S07, S13), the saint inside the steamer cabin (S08), the flying horse's hind hooves inside a higher roof ridge (S10). CLIP_r10.txt.
2. **textmargin_ams.py**: text inside a border (calendar, signs, boards) must be centred on its INK box with balanced margins (|top-bottom| and |left-right| <= 8 % of the panel, every margin >= 8 %). Panel list is per build. Fix pattern: paint_ams.py text_box() centres the ink bbox, not the font em box (PIL anchor 'mm' leaves digits/caps high).
3. Held props (owner: tools held the way they work): a stick/quill drawn from the mitten back up the forearm reads as passing through the arm; draw it leaving the fist at an angle, away from the forearm.
