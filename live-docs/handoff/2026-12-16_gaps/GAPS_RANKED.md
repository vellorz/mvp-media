# Reykjavik full video vs Rick: ranked gaps (FINAL on full v1 60 s, Dec 16 ~16:45Z; first pass 13:40Z on 32 s)
Closeness score 0-10 per area (10 = indistinguishable). Evidence = rickcheck (gap-audit bands, newest-5 median), blockprobe on the real pack_7r day blend, side-by-side sheets vs Rick #22 #34 #35, blind pairs.

| rank | area | score | evidence | fix for Thursday |
|---|---|---|---|---|
| 1 | SETS: surfaces + density | 3 | blockprobe: every day shot is built from untextured primitives (S02 toyshop/road/sky, S04 hut/quay/water/sky, S06-S08 quay/edge/awning; untextured share far over the 1 % rule). Edge density .043 vs Rick newest .090. Rick: textured paving/wood/stone, props at every depth, foreground occluders. | Sets step must use the semi-real kit (scenekit preset + detailpass + alib). TEST: detailpass on S04 raised edge .045 -> .086 (Rick .09) in one pass (S04_detailpass_A_vs_B.jpg). Make blockprobe BLOCKING at step 5. |
| 2 | LIGHT + ATMOSPHERE + SKY | 4 | flat plain gradient skies, no clouds, no haze/glow; p2 .09 (Rick .13-.16: crushed blacks), dark frames 8 % (Rick ~0). Rick: dramatic painted cumulus, sun glare, haze, warm key/cool fill, bloom glints. | rickset.sky_grad + cloud_cards/stylised_cloud on every exterior; haze; lift blacks (p2 >= .12). |
| 3 | STAGING + FRAMING | 4 | characters stand centred, full body, facing camera in lineups; heads too high (centre y .36 vs .44). Rick: characters DO a verb with a prop (drill, crawl, peek, steer), close/low/over-shoulder angles, foreground objects, comic cues. | Antigravity T195 census; one verb+prop per beat, close framing share, foreground occluders. |
| 4 | RENDER NOISE (REJECTED: flat-region noise = Rick; see research/set_surfaces.md) | - | texture 7.8 (Rick 4.6, newest 5.4) with flat sets = grain, visible blotches on walls (crops.png). Blend carries 4 spp, cloud driver 16 spp + PCT 75. | raise spp / OIDN prefilter accurate; check before render (still noise probe). |
| 5 | SOUND: bed + SFX | 6 | bed level range 5.5 dB (Rick 8-14.5: ours too flat), strong onsets 13.6/10 s (Rick 6.5-8: too many sharp hits). VO/bed 17.6 dB, tempo, spectrum PASS. | rickmix2: let the bed swing (cue-level automation +-4 dB), thin/soften SFX ~45 %. |
| 6 | FACES | 6 | card style right; expressions mild vs Rick's sweat/gritted/wide-eye beats. Render bug: S02 kid torso shows through the lower face (S02_kid_torso_over_face.png, sent to lead thread). | add a torso-over-face check to clipgate; expression intensity per beat. |
| 7 | BODIES/OUTFITS | 6 | bean right; outfit detail lower than Rick (pockets/belts/pouches). | costume detail pass (faces thread). |
| 8 | CAPTIONS | 8 | full v1: stroke 4.6, centre .702, in band (pilot was 7.5). | done. |
| 9 | CAMERA | 7 | cam_moving .35, fast .044: in band. | keep. |
| 10 | EDIT RHYTHM | 7 | inside BUILD_ORDER joins band (2.0-3.6/10 s); rickcheck hard-cut band disagrees (needs reconciling). | keep. |
| 11 | VO | 8 | pitch 192 vs 194 Hz, no pauses, pace 3.5 w/s OK; brighter (centroid 2912 vs 1957 Hz, low tilt +3.8 vs +7.1 dB). | rickvo: +2-3 dB low shelf <250 Hz, -2 dB 2-5 kHz (test). |
Top research targets (my pick): 1 sets surfaces/density, 2 light/sky/atmosphere, 3 staging. Bridge: T193 AG blind pairs, T194 Codex set-surface measure + material recipe, T195 AG staging census.

## Full v1 additions
- Blind judge (captions both sides): tells SETS 5, STAGING 4, LIGHT 1, RENDER 1, CAMERA 1; faces/bodies never a tell.
- Fault sweep (research/full_v1_fault_sweep.md): props over faces 10/22/26-28/38 s, night beat into sunlit room 30-33 s, edge-cropped heads 44-48 s, snow spheres read as artefacts.
- Method: BUILD_ORDER_v3 section H + H7.
