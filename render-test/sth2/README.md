# sth2: Stockholm Nobel video (Fri Dec 4) - PC GPU render package, all 17 shots (round 29b scene)

Work in D:\AI\MVP-render\sth2 with absolute D: paths only. One GPU job at a time (start only when no blender.exe is running); never stop another program; delete nothing outside our own 0-byte placeholders. Run Blender with --threads 8. Check nvidia-smi power.limit is ~170 W first.

1. Join: `copy /b sth2.blend.part0+sth2.blend.part1+sth2.blend.part2 sth2.blend`; SHA256 must equal `87f88ffc16481b648290ee16c76bcfd66dfb94a47970216ce1b14f76504c9015` (213999318 bytes). Textures are packed.
2. Test (report seconds per frame): `blender.exe -b sth2.blend --threads 8 --python pctest.py -- D:\AI\MVP-render\sth2\test S02:160 S08:880 S09:930 S17:1941`
2b. sth2b scripts (Dec 2): per-shot light-link collections + SHC_ exclusion; S02 test 3.9 GB, S14 3.4 GB scene memory (was 9.3 GB = all 2274 textures every shot).
3. Render all shots (resume-safe): `blender.exe -b sth2.blend --threads 8 --python pcrender.py -- D:\AI\MVP-render\sth2\frames` (17 shots incl. dissolve overlaps; 16 spp, S08 32 spp, OptiX denoise)
4. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\sth2\frames D:\AI\MVP-render\sth2\clips`
5. Push `clips/*.mp4`, `test/*.png` and the S08 occluder mattes `fgmask/fg_0770.png ... fg_0904.png` (written next to the blend by the compositor) to `render-test/sth2/out/` on claude/project-thread-uuvbfc. Use `git config gc.auto 0` on the clone.

Cloud gates before packing: clipcheck 0 pairs (1798 tests), TEXTFRAME 0 cuts, TEXTMARGIN PASS, lookcheck 15 of 28 (owner chose to render at this level, Dec 2 01:25Z), fresh verifier ver.json in REFERENCE_SHEETS/style_frames_r29/.

sth2c (Dec 2): speed settings from London (PC_SPEED_SETTINGS.md): OIDN denoise on the GPU (the blend's own OIDN/ACCURATE, no OptiX denoiser swap), compositor on the GPU at FULL precision, persistent data (reset per shot), OPTIX devices only. pctest.py renders every test frame twice (base = old CPU path, fast) and prints `AB shot frame base_s fast_s mean_diff_255 max_diff_255 PASS|FAIL` (PASS = mean diff <= 0.5/255). Run pcrender.py with FAST=1 (default) only if all 4 AB lines PASS; otherwise `set FAST=0` before pcrender.py.
