# Gap scoring method (thread "Find the biggest gaps to Rick's style", Dec 16)
Score the full Reykjavik video area by area vs Rick (newest tier 21-25 + #34/#35; gate on 24-video band).
1. Look/lighting/ink: rickcheck.py (gap-audit scripts) look rows; compare to newest-5 median.
2. Edit rhythm: joins/10 s + shot lengths vs BUILD_ORDER_v2 step 9 (2.0-3.6 joins/10 s, median shot 1.3-2.25 s). NOTE ffmpeg scene>0.30 undercounts Rick (camera-led transitions); use the shot plan for ours.
3. Camera: rickcheck cam_moving/cam_fast + 30 fps strips vs BUILD_ORDER step 8 budget.
4. Bodies/faces: head_w/head_centre rows + side-by-side sheets (kit.py grid / rickpool).
5. Motion: kit.py strip (30 fps, every 3 f) ours vs reference/rick-strips-dec15.
6. Sets: establishing frames vs Rick pool.
7. VO: vomeasure.py (narrator kit) vs rick_reference.
8. Music/SFX: kit/audscore.py on mix + bed + sfx stems vs rick_bands.json.
Blind closeness: kit.py blind -> pairs for Antigravity/Codex "which is Rick?" (key file kept out of the share dir). Fooled rate = overall closeness.
Each area gets 0-10 closeness with evidence; rank by (10 - score) x viewer weight.

## Pre-video baselines (Dec 16 ~09:00Z)
- Pilot v9 (S04-S12) rickcheck: 7 FAIL: luma .46 (Rick newest .53), sat .37, p2 .055 (crushed blacks; Rick .13), texture 7.2 (Rick 4.6 / newest 5.4), colourfulness 47 (newest 54), cam_moving .45 (>p90 .41), hard cuts 5.0/10 s. PASS: edges, cam_fast, captions, head size.
- Full mix v2c (audio final): vo-over-bed 17.6 dB PASS (low edge), bed range 5.5 dB FAIL (Rick 8-14.5: bed too flat), strong onsets 13.6/10 s FAIL (Rick 6.5-8: SFX too many/too sharp), low250 .48 / hi4k .035 / tempo 100 PASS.
- VO (narrator690 full): f0 192 Hz = Rick 194, no pauses = Rick, but brighter: centroid 2912 vs 1957 Hz, low tilt +3.8 vs +7.1 dB (Rick ref is mp3: guidance).

## Early shots (Dec 16 11:30Z: S04, S08, S12, S20a cloud 1080 renders, no captions, 6 chunks)
rickcheck: colourfulness 84.8 (newest-5 54! interiors oversaturated, red wallpaper), p2 .075 (blacks still crushed), texture 5.8, cam_moving .54 (> p90 .41), head_w p50 .29 / centre y .32 (Rick .22 / .44: heads too big + too high), dark frames .027. Edge, sat, cam_fast, shot colour steps PASS. S20a (night ext) reads as dusk/day in the grid: check on full.
