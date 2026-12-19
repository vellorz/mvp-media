# Extension Audit: Vocabulary & Taxonomy Coverage (`N = 33`)

**Purpose:** Audits coverage of all mandatory design-term vocabularies (`VOCABULARY.md`, `NEW_VOCABULARY.md`), the deep extension framework (`S–AL`), and all newly consolidated `ZZ` discoveries (`706` raw insights -> `66` canonical master entries) across all `33` Rick Shorts (`01–19`, `20`, `21–25`, `26–33`).

---

## 1. Baseline Vocabulary Coverage (`VOCABULARY.md`: `13` Sections + `NEW_VOCABULARY.md`: `25` Terms)

| Section / Standard | Source Scope Covered | Extension Sweep Refinement (`01–33`) | Status |
| :--- | :--- | :--- | :---: |
| **`T` (Typography) & `LM` (Lettering Motion)** | Captions (`#fff`, `4–6 px` `#000` stroke, `0f` swap) | Verified baseline lock (`71.67–73.49% H` across `33/33`), sharp **Miter** joins (`27`), `a/g` storey swaps (`20` vs `27/28/32`), lowercase `f0` hooks (`30`), and `WCAG 1080p vs 360px` real-frame collapse (`8/33 < 3.0`). | `100%` |
| **`C` (Colour) & `S` (Shape+Line)** | Palette strips, 3 ink tiers, silhouette reads | Extended to full `CIELAB/LCh`, `dE00` jump shocks (`max 62.18` `#08`), Notan value polarity, `B>250 / R>250` channel clipping, CVD shifts (`11.87%` Tritan), and `4`-tier set ink classification + `32` pale cutout light-wrap. | `100%` |
| **`CL` (Composition) & `DL` (Depth+Lighting)** | Rule of thirds, `vig`, dark acts (`m.4`) | Quantified `1-pt` spine symmetry (`0.74–0.99`), `f/1.4–2.0` macro shallow-DOF racks, slot/Venetian gobos, `vig 0.052–1.041` span, puddle/blade reflections, and character cast shadows (`22, 26, 29`). | `100%` |
| **`CM` (Camera) & `MD` (Motion Design)** | Whip/push cadence, transitions | Unified `4f` FFT motion calibration (`86.1%` moving med, `1.8% >=20 px/f`, `1.27 s` max hold) resolving `RULE 385` tool mismatch + documented `9` portal/occluder archetypes + Act 3 `1f` hard-cut bifurcation (`Nov 21, 23–25, 27`). | `100%` |
| **`CH` (Character) & `IA` (Imagery+Assets)** | Stick cast proportions (`3–4 H`), expressions, prop gags | Audited asymmetric `4–20 px` contour weighting, costume/soot multi-act progression (`22, 23, 26, 29`), sentient prop rigs (`15, 18`), `20 ft` space-breaking charts (`11`), and `120 px` thumbnail sharpness (`2.16x` boost). | `100%` |
| **`AV` (Audio–Visual Sync) & `EXTRA`** | `LUFS -14..-16`, duck swing, hook patterns | Fixed `ext_metrics.json` pause-detection undercount (`pause_count=1`) via direct `250–3500 Hz` probing across all `33/33` (`19` pauses med, `22.56 dB` swing, `83` SFX, `0.05–0.15 s` high-`z` hooks). | `100%` |
| **`NEW_VOCABULARY.md` (`25` First-Run Terms)** | `Asymmetric contour weighting` .. `World-door occlusion wipe` | Cross-checked zero overlap into `EXT_NEW_VOCABULARY.md`; all `25` concepts confirmed and deepened with Blender node graphs (`AL`) & cross-corpus metrics (`S–AK`). | `100%` |

---

## 2. Extension Taxonomy Coverage (`S–AL`) Across `33/33` Part B Files

Every file `partB\<id>_ext.md` (`01` through `33`, with `27` split across `27_NpRAk-5VKlo_ext.md` [`S–AA`] + `27_NpRAk-5VKlo_ext_part2.md` [`AB–AL, ZZ`]) delivers full coverage of all extension categories:

| Extension Axis | Required Scope | Videos Covered (`N=33`) | Final Output Location |
| :--- | :--- | :---: | :--- |
| **`S` (Colour Science & Perception)** | `LCh`, `c60/c80`, `dE00`, Notan bins, gamut clip, `bt709/tv`, warm/cool split, contrast/WCAG | `33/33` | [`EXT_REPORT.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/EXT_REPORT.md) §2–3 |
| **`T` (Shading, Materials & Light)** | PBR vs toon vs 2.5D, cast shadows, gobos, volumetrics, reflections, IOR, caustics, ink shaders | `33/33` | [`BLENDER_RECIPES.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/BLENDER_RECIPES.md) §1–3 |
| **`U` (Lens, Optics & Exposure)** | FOV, Dutch tilt, `f/1.4–2.0` DOF racks, vignette range (`0.052–1.041`), motion blur, safe zones | `33/33` | [`BLENDER_RECIPES.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/BLENDER_RECIPES.md) §4 |
| **`V` (Post & Codec Integrity)** | `AgX` highlight roll-off, localized Glare, zero grain/CA, `VP9 All-Intra` vs `H.264 4:2:0` red bleed | `33/33` | [`EXT_GAP_TABLE.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/EXT_GAP_TABLE.md) `EG-04, EG-11` |
| **`W–X` (Animation & Composition)** | `12` Disney principles overrides (`eg` stretch gags), holds vs motion, symmetry, tangents, `120/360 px` tests | `33/33` | [`EXT_GAP_TABLE.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/EXT_GAP_TABLE.md) `EG-18, EG-19, EG-23` |
| **`Y–AE` (Type, Characters, Sets, FX, UI, Transitions)** | Stroke/miter anatomy, soot/costume continuity, easter eggs, `9` portal/wipe classes, bookends | `33/33` | [`EXT_NEW_VOCABULARY.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/EXT_NEW_VOCABULARY.md) (`Y–AC`, `Z–AB`) |
| **`AF–AK` (Signal, Attention, Pipeline, Reuse, CVD, Story)** | FFT/Lap/Sobel/entropy, hook taxonomy, engine lineage, CVD (`Protan/Deutan/Tritan`), WAV pause/BPM sync | `33/33` | [`EXT_REPORT.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/EXT_REPORT.md) §2–4 |
| **`AL` (Blender Node Translation)** | `165` per-video recipes distilled into `25` canonical modular node/rig setups w/ Diff/Impact scores | `33/33` (`57` blocks) | [`BLENDER_RECIPES.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/BLENDER_RECIPES.md) |
| **`ZZ` (New Extension Terms)** | **`706` raw `[ZZ]` findings** across `33/33` videos (`20–24` per video) consolidated cleanly into **`66` non-redundant master entries** | `33/33` (`706` raw) | [`EXT_NEW_VOCABULARY.md`](file:///c:/Users/artem/OneDrive/Desktop/ModernVistaPrints-Claude-Handoff/rick-reference/_extension-output/partB/EXT_NEW_VOCABULARY.md) |
