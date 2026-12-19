# Sets kit: hand-off for video builds (sets thread, Dec 8 2026)

The kit builds semi-real sets at the level of Rick's newest videos (#21-#27). Every preset below has been measured against Rick frames and passes its band: brightness (luma), saturation, colourfulness, and fine texture.

## Use

```
python3 scenekit.py list                      # presets + Rick targets
python3 scenekit.py build PRESET out.png [W H SPP] [K=V ...]
python3 scenekit.py check PRESET still.png    # PASS/FAIL vs Rick
blender -b -P test_X.py -P blockprobe.py -- out.png 64 112 1   # list plain blocks by frame share
./stations_bs.sh / ./stations_hb.sh           # five-station check (hero, reverse, high, low, insert)
```

Cloud runs use Blender 4.2.3 Cycles. Poly Haven and ambientCG files are fetched by `phfetch.py` and `acgfetch.py` into `cache/`. Warm the cache with one run before you start parallel runs, because parallel downloads race.

## Presets that are our own Reykjavik scenes

- **`night_street`**: built by `test_rvkstreet.py`. The PC version, `mvp-bridge ue5-sets/fab_rvk_street` (v5), adds the Fab Standard cars, a block-free house detail pass and a planter with a fir. Its texture score is 7.35 against Rick's 6.7.
- **`bookshop`**: built by `test_bookshop.py` with KIT2, DETAIL, ROOM360 and FX. It is a 360 room with a shop window, an entrance, a back door and a right-wall shelf run. It uses scanned floor, wall and ceiling, plus Poly Haven props and real pendant lamps. Books have bound spines. Snow falls past the windows.
- **`harbour`**: built by `test_harbour.py` with KIT2, SHED2, DETAIL, BOAT2, FARSHORE, MOREBOATS and FX. It has detailed tin sheds, street_lamp_01 lamps, an own-built fishing boat plus 3 more boats, rope coils and nets. A far-shore town with lit windows sits across the bay. Snow, boat exhaust, crawling water and lamp flicker are included.

## Presets that copy Rick scenes

These are references for new settings: `interior_counter` (#23 assay office), `garage` (#24), `day_road` (#21), `storm_road` (#24, PC/UE5), `town_street` (#24).

## Rules the kit enforces (all measured on Rick)

1. **No plain blocks.** 98 % of Rick's set area is either scanned surface with modelled parts, or textured simple shapes (T029). Run `blockprobe.py`: any untextured mesh over ~1 % of the frame is a fault. `detailpass.run()` fixes most of them.
2. **Keep surfaces clean.** Rick's house walls, doors and cars show no wear (22/27, 6/8, 8/10). Grime belongs only on ground, rock and masonry.
3. **`colour_pbr(tex, rgb)` takes LINEAR albedo.** Dark wood is about (.09,.035,.012). Numbers that look like sRGB come out pale.
4. **Night framing.** Sky takes 10-25 % of the frame. The character fills 35-50 % of frame height at 2-4 m. Near props sit as a corner sliver; a near prop filling a quarter of the frame reads as the subject.
5. **360 hubs (rule 657).** Every hub must hold up from at least five stations. Close seams with an outer shell. Put far-shore towns on the shore strip in front of their hill.
6. **Moving FX on about 45 % of shots.** `fx.py` provides snowfall, chimney_smoke (ONE metaball chain), lamp_flicker and water_ripples. They are keyed 1-250 at 30 fps, so video frames get motion for free.
7. **Lamps.** On lamp models, put the light just under the shade or head, otherwise the housing blocks it.
8. **Night grade.** Desaturate only sky and snow, never globally.

## For a video build

1. Import the preset's set once per hub and keep it for every shot there. Rick shoots a hub from 6-7 stations.
2. Choose cameras from the five stations, then add story-specific ones.
3. Leave FX on, and render with motion blur on.
4. Check one still per station with `scenekit.py check` before the full render.
5. Characters, faces, motion and costumes come from the other kits (gap thread and costume thread). This kit only covers the set.

## Video render settings for sets (S99, 2026-12-08, measured on stills)
- Keep Cycles `use_animated_seed` OFF (Blender default). Same frame rendered with a new seed differs by 1.5 grey levels mean, 3.4 % of pixels by >6 levels, almost all in the Christmas tree, plants, rug pattern and edges: with the seed animated that boils from frame to frame. With a fixed seed the frame-to-frame change is 0.17 (only the real FX: snow, lamp flicker).
- Denoiser OpenImageDenoise (4.2 default). 96 spp only cuts seed noise from 1.38 to 1.07, so samples are not the fix; a fixed seed is.
- After the first PC test shot, compare two neighbouring frames in a static stretch (mean abs diff should stay < 0.5 outside the FX).
