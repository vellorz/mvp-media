# Cape Cod Pilgrims: findings for the coordinator (draft, round 4 rendering)

The coordinator is the only writer of the rulebook, gap report, guide and change reports. Each finding below gives the cause, a proposed rule, a probe and the render adjustment.

- Verifier reports: `verify/round1/` (audio, text, visual, shots, payoff). The ledger runs on round 2.
- Sources: mvp-media branch `claude/project-thread-p4mk68`.
  - Round 1 package: commit e1fe1a2; clips at c1c0e1d.
  - Round 2 package: commit 9dae92c.

## Round 1 results (2K master `/root/cc/out/cc_r1_2k.mp4`, 60.57 s)

| Slice | Pass / rows | Critical fails |
|---|---|---|
| Audio | 19 / 22 | Bed std 2.24 dB, \|r\| VO vs bed 0.163 (both borderline) |
| Text | 18 / 24 | Rule 288: S01 f108 tourist face at the caption box |
| Visual | 17 / 29 | Edge density 22.9 %, frontal row in S13, MS heads 25 %, legs, saturated ink, dark blocks |
| Shots | 16 / 28 | S10 whip, occlusion S10 1107, rule 306 double pushes, few bridges, shots over 4 s at 15.8 % |
| Payoff + script | 30 / 36 | None. Poster E1-E5 pass; facts web-checked. Doubter late and group protagonist are owner-accepted. |

Visual closeness was estimated at about 55 %; BF round 9 was about 72 %. Most of the gap traced to the engine bugs F1-F3 below, not to style.

## Findings (cause → proposed rule → probe → render adjustment)

### F1. Shared shot dressing vanished after the first shot [C]

**Cause.** pcrender, pctest and cloudrender exclude every other shot's `CHR_` layer collection. When a parent layer collection is excluded, Blender also flags its child layer collections as excluded, and re-including the parent does not clear them. A shared collection linked under several shots (`R_1741` under S16+S17, `R_today` under S01+S14+S18) therefore rendered only in the first shot that used it.

**What it caused in round 1:**
- The 1741 wharf never appeared in S16 or S17.
- The rope posts and the 1620 plate were missing in S14 and S18.
- Only the ink hulls rendered, because they sat in the global hull collection. They showed as dark "fences" and blocks in S01, S14 and S16.

**Proposed rule.** After setting per-shot exclusions, re-enable every child of the active shot's `CHR_` collection. Ink hulls of shared dressing live in the same collection as their source.

**Probe.** For each shot, check that every object in a child of `CHR_<shot>` is in the depsgraph at the shot's first frame. Render one test frame per shot that uses shared dressing.

**Adjustment.** Patched pcrender.py, pctest.py and cloudrender_cc.py, plus lib.py `ink()` hull placement.

### F2. An inline comment swallowed the sun setup [C]

**Cause.** In `world_and_sun()`, a `# preview r1 ...` comment was placed before `; sun=...; sun.data.energy=4.6 ...` on the same line. The sun rendered at Blender's default strength 1 instead of 4.6, so the hull, piles and 3D props read near-black. The verifier counted these as "black boxes".

**Proposed rule.** Comments never go mid-line before more statements. The probe asserts the sun's energy after the build.

**Probe.** A post-build assertion: the light named `sun` exists and its energy equals the spec value.

**Adjustment.** Fixed; the props are lit again.

### F3. Signs tipped flat [C]

**Cause.** The route sign (S01) and the CORN HILL sign (S09) were given `rotation_euler x=90°` on a `plane()` card that is already upright. They lay flat and were never readable, which broke the hook beat and the Corn Hill beat. This is the same bug as the round-1 shallop sail.

**Proposed rule.** An upright `plane()` card takes yaw only. Every sign is yawed to face the camera at the frame where its beat lands.

**Probe.** Compute the angle between the sign normal and the camera ray at the beat frame; it must be ≤ 35°.

**Adjustment.** Yaw -30° / -29°. Each sign now sits 0.16 m in front of its post, so the post no longer cuts the lettering.

### F4. A date shown in the wrong era

**Cause.** The rock's "1620" plate was in the base set, so it showed in the 1741 shots. The carving dates from 1880.

**Proposed rule.** Era-specific props (dates, signs, modern dressing) live only in that era's shared collection.

**Probe.** A per-shot era table checked against the object list.

**Adjustment.** The plate moved to `R_today`. The rope posts at 260° and 280° were removed because they cut the carving.

### F5. Fast camera moves inside a shot (K9)

**Cause.**
- S10 rotated 62° in 10 f (1100→1110) to reach a profile framing.
- S05 jumped from the splash to the deck in 14 f.
- S01 and S04 swings ran at 12-18 % W per frame.

**Proposed rule.** Within a shot, the camera yaw rate stays ≤ 3°/f. A second framing needs a cut or at least 24 f.

**Probe.** camcheck_cc yaw rate per frame.

**Adjustment.**
- S10: one continuous push, with the profile framing dropped.
- S05: 26 f transition.
- S01: swing over 30 f.
- S04: an extra key.

### F6. Shots over 4 s at 15.8 % (must-have 1)

**Cause.** S01 measured exactly 3.98 s between join midpoints.

**Adjustment.** S01 now runs 0-127 and the S02 dissolve is 120-127. The midpoint lands on "You see" (123.6), so S01 is 4.12 s. This gives 4 of 19 shots over 4 s (21 %).

### F7. Rule 306 double pushes

**Cause.** S14→S15, S16→S17 and S07→S08 pushed in on both sides of the join.

**Adjustment.** S08, S15 and S16 are now lateral trucks.

### F8. Frontal row (P3) in S13

**Cause.** Three crew stood in a line, side-on to the camera.

**Adjustment.** The crew are staggered across the boat and in height, and the camera is three-quarter from the bow, so they stack in depth.

### F9. Faces too large or cut (C4)

**Cause.** In S03 the head was 37 % W and in S15 it was 53 % W.

**Adjustment.** Both shots are wider.

### F10. Sky dome open top

**Cause.** The world colour showed as a grey band at the top of low-angle shots (S01, S02, S04).

**Adjustment.** A camera-only cap was added. The cap must not block light rays: a cap visible to all rays darkened every exterior, which was caught in preview.

### F11. Audio

**Bed.**
- Std was 2.24 dB and \|r\| was 0.163.
- The level map was re-timed and searched so \|r\| ≤ 0.15 at 0.2-0.5 s windows: now 0.089 / 0.094.
- Std is now 2.56 dB (2.81 non-overlapping).
- The open lift is +4.4 dB; it was +0.1, against bedcheck's +2..+6.

**SFX.**
- Measured +4.0 median over the bed (A6: 8-12; rule 319: ≥ +4, payoff ≥ +6). The payoff ding sat 2.1 dB under the bed.
- Each event is now levelled on its own to +9 dB (payoff +10), capped at 8.3 LU under the VO (rule 192 wins).
- The payoff gets a 0.36 s stop-time: the bed drops 12 dB under the ding, then returns at full payoff level.
- Result: min +5.0, median +9.0, payoff +8.1; 15 of 19 events in 8-12; worst SFX 8.3 LU under the VO.

**Probe bug.** sfxcheck/bedcheck carried BF paths and a 58.4 s window. Cape Cod copies exist, and `audiometrics_cc.py` reproduces the verifier's numbers.

**Header fix.** music_cc.py's stale "D minor 96 BPM" header is corrected to E minor 92.

### F12. Ink saturation and edge density (post)

**Cause.**
- Ink saturation: the grade solver pushes saturation to about 0.52 mean (sat up to 2.4), which turns plum ink into saturated crimson and magenta.
- Edge density: Cape Cod sets are big open beaches, sea and sky.

**Adjustment (post_cc.py `finish()`).**
- Darks below luma 0.30 keep 40 % of their chroma.
- Painted-surface local contrast: amount 0.45, sigma 24 px at 2K. On round-1 frames this moves edge density from 22.5 % to about 29 %.
- This is a grade choice, labelled as such. It is not new set dressing.

### Still open (not fixed in round 2, reported honestly)

- Medium-shot heads have a median of about 25 % W against 28-36 % (C3/R07). BF round 9 had the same gap.
- On-screen legs are 1.33-1.57 H, against Rick's 1.1-1.3, on low cameras. This is the engine's card build, same as BF.
- Work not touching its material: the S06 quill, S09 shovel and S16 hammer.
- Bridged dissolves are about 36 % (R13).
- Caption dwell: mean 0.374 s and P90 0.663 s, against 0.32-0.35 and 0.53-0.57.
- Third escalation has no time marker. This is script only; the owner accepted the script.
- Rules 323-325 are not yet in RULES_CONSOLIDATED.md on this branch. Verifiers scored them from the prompt text.

## New assets

- Sets: R (Plymouth shore, today and 1741), S (sea), I (below deck), D (dunes and Corn Hill), E (dawn beach), G (print shop).
- Painted cards: sign_route, sign_cornhill, chart, compact0-2, journal, rock1620, treeline, sky_cape, shore_far.
- Cast: pilgrimA-D, master, sailorA/B, tourA/B, townA/B, elder, nausetA-C (cast.json).

## Reuse decisions

- Pipeline: BF lib.py, post.py, mix.py, music.py, probes, copied and adapted as *_cc.
- No Rick media is in the repo.

## Time and tokens (approximate)

| Step | Time |
|---|---|
| PC GPU round 1 | 70 min, 2.35 s/f, 1,936 frames |
| Post assembly | about 45 min on the cloud CPU |
| Verifiers (5) | 9-27 min each |

The audio verifier used the most tokens (about 150k); the shots verifier used about 320k.

## Round 2 results (`/root/cc/out/cc_r2_2k.mp4`, reports in `verify/round2/`)

| Slice | Pass / rows | Critical fails left |
|---|---|---|
| Audio | 22 / 23 | none (A6 15/19 in 8-12 dB, capped by rule 192) |
| Text | 17 / 23 | T7 + rule 288: S01 tourist face under "second stop." f97-104 |
| Visual | 19 / 29 | ink crushed to black by my new post contrast (R19, 308), MS heads (R07), black stripe at the waterline, dark hull, stick arms |
| Shots | 22 / 28 | C4 (S13 heads covering heads, S09 lens sweep), rule 306 (S14->S15, S07->S08 still edge toward camera) |

Fixed in round 2 as verified: signs readable, chart upright, 1741 anachronism gone, S10 whip gone, wharf renders, scene time (shots over 4 s 21 %), edge density 32 %, bed std/|r|, body proportions on screen (legs 1.08-1.35 H).

### F13. Local contrast crushed darks to RGB 0 (my round-2 regression)
Cause: CLAR 0.45 unsharp on full range plus a chroma cut pushed ink/coats to 0 (p2 0.038; 1354 frames under 0.05).
Proposed rule: grade contrast passes are midtone-weighted (4y(1-y)); darks below luma 0.22 blend 75 % toward Rick's dull plum (46,28,54); p2 >= 0.05 is checked on the finished frames before any verifier runs.
Probe: p2 and ink-ring RGB per shot on the post output (L3, 308).
Adjustment (r3): finish() rewritten; tested on round-1 frames: edge 31.6 %, p2 0.119, 0 frames under 0.05 at CLAR 0.8.

### F14. Waterline black stripe (S01, S18)
Cause: the shore sea plane's near edge (with wave displacement) showed as a flat dark band in front of the beach. Not ink: removing ink did nothing; hiding the sea removed it.
Proposed rule: open-water planes extend under the sand and sit below the beach line so their edge is never visible.
Adjustment: R_sea centre y 50, depth 110, z -0.3; no ink on shore terrain and open water.

### F15. Inline comment swallowed statements again
Cause: appending "# r3 ..." to `HULL=surf(...)` commented out `; DECK=...; SAIL=...` (build failed with NameError). Same class as F2.
Proposed rule: never append a comment to a line that holds more than one statement; the build script greps for `#.*;\s*\w+=` before running.

### Round 3 changes (package commit 0469d75, cc.blend sha256 178332ce...)
- S01 tourist B moved back to (2.8, 5.0) so the face stays above the caption band.
- Hull material emission 0.35 (S02/S04/S05/S08/S13 hulls read as wood).
- S13 crew spread across the boat, camera wider; S09 watcher moved off the camera path; S17 1640 framing keeps the elder in frame; S03 wider.
- S15 and S08 end further from their subjects (rule 306 after S14 and S07 pushes); S18 end keeps the 1620 carving in frame.
- Signs touch their posts (check_scene float).
- Post: caption cards leave after at most 17 f (dwell mean 0.34 s, P90 0.55 s, on screen about 91 %).

## Round 3 results (`cc_r3_2k.mp4`, `round3/`; reports in `verify/round3/`)

| Slice | Pass / rows | Critical fails |
|---|---|---|
| Audio | 22 / 23 | None. A6 SFX 15/19 in 8-12 dB, held by the rule-192 cap. |
| Payoff + script | 32 / 38 | None. The doubter-late and group-protagonist rows are owner-accepted. |
| Text | 19 / 24 | T7 and rule 288: S09_look face under the caption f928-935; S01 tourist chin touches the box f98-100. |
| Visual | 19 / 29 | Six (about 63 % close to Rick): R07 medium-shot heads (median 25.1 %), must-have 3 stick arms, crimson interior ink (rule 308), S10 frontal Nauset row (P3/R21), S19 band 3.0-3.4 % under luma 0.07 (rule 317). |
| Shots | 22 / 29 | C4 face covers (S13 crew, S05 pilB, S01 tourist behind the sign, S09_look), rule 306 (S14→S15 and S07→S08 forward rate on both sides), rule 317 (S19 band and the S11 smoke notch). |
| Ledger | 29 in / 7 out / 5 not scored | Scorecard 15 PASS, 1 FAIL ("Nauset" caption +4.2 f). Found the S17 elder sinking to the torso at f1604-1606. |

- Fixed from round 2: crushed blacks (p2 median 0.106), the waterline stripe, the dark hull, black ink in day shots, S11 paint and caption dwell.
- Scene time, music bed, body proportions and edge density (33 %) are all in range.

### F16. The post contrast pass made halos and pushed edge density over the band
- **Cause:** the round-3 `finish()` used CLAR 0.8 at a 24 px sigma. It made 10-20 px glow bands around dark figures, and metrics.py edge density reached 0.361 (band 0.20-0.35).
- **Proposed rule:** local contrast at most 0.55 with sigma 14 px at 2K. Check halos on a dark-figure-against-sky frame before the full post.
- **Probe:** a post TESTF mode renders only the listed frames.

### F17. Crimson ink in interiors (rule 308)
- **Cause:** the interior grades (high saturation, warm tint) turn plum ink into crimson, about (100,24,44).
- **Fix:** post `floor_()` pulls dark, saturated, red-dominant thin lines (darker than their 5 px surroundings) to plum. Smooth wood shadow is left alone. A first version without the line mask turned the S06 vignette corners muddy purple.

### F18. The vignette brought back sub-0.07 darks in S19 (rule 317)
- **Cause:** the plum floor ran before the vignette.
- **Fix:** S19 gets the floor again after the vignette. Other shots keep the floor before the vignette, because running it after turned vignette corners purple.

### F19. Arms read as straight sticks (must-have 3)
- **Cause:** `noodle()` put its control point straight below the shoulder. That gave a curve too shallow to read at 38 px on a 670 px arm.
- **Fix:** the control point now bows sideways by 110 px (sagitta about 55 px, total turn about 35-40°). The elbow side is outward.
- **Proposed rule:** an arm card's curve sagitta is at least 7 % of the arm length.
- **Caveat:** raised prop arms can now curl over their own face. The S01 phone arm hit armprobe and was lowered.

### F20. Ground snap could land on water under the sand
- **Cause:** the round-3 shore sea was enlarged and sits under the beach. `_ground()` could hit it, which sank the S17 elder to the torso for 3 frames.
- **Fix:** the ground ray skips `*_sea` and `*_bay`.
- **Probe:** check_scene WALK_CLIP is now 0. Treat any walk-clip against water as critical, not cosmetic.

### F21. Second dolly calls override the first
- **Cause:** `dolly()` scales from the original keys.
- **Fix:** a second dolly pass must multiply the factors (S09/S11 use 0.675 = 0.75 x 0.9). This is easy to get wrong.

### Round 4 changes (package commit f8ad3c3, cc.blend sha256 f3a12545...)
- **Arms:** curved noodle arms.
- **Ink:** head ink 27→23 px and body ink 20→17 px (C2 was 15-30 % too heavy).
- **Medium-shot dolly:** S03 0.82, S09 862-1012 0.675, S10 1080-1140 0.72, S11 0.675, S17 1640-1712 0.85. S08 lens 34→36.
- **Faces uncovered:**
  - S01 tourist moved to (-2.6, 6.4) with the phone arm lowered.
  - S05 pilB moved left, and pil's lean toward the lens shortened.
  - S09_look moved behind the dig.
  - S13 down to two rowers, far apart.
- **S10:** Nauset men staggered in depth (y -16.6 / -19.5 / -21.4).
- **Rule 306:** pull-outs in S08 and S15.
- **S11:** smoke puffs offset in depth (the notch was a puff intersection).
- **S17:** elder ground fix.
- **Post:** halos and edge density, crimson ink, S19 band, and number captions may dwell 30 f.
- **Cloud probes:** armprobe 0, capprobe 0 (boxes rebuilt from the round-4 caption list; the old capboxes.json was stale), occprobe 0, camcheck no double push, moving 98.4 %, walk-clip 0, float 4 (sign anchors off their posts, not visible; unchanged).
- **Headprobe medians:** S08 34 %, S09 32 %, S11 35 %, S15 36 %, S17 28 %. S10 13 % and S13 11 % are wide shots.

### Still open after round 4 (engine level, not attempted)
- No foreground layer in S02/S04/S13.
- Work props don't touch their material (quill, shovel, hammers).
- S05 glide.
- K8 stops on nouns.
- Set surface detail at 27.7 against 75-142.
- No long one-take (8.1 s).
- Percussive-to-harmonic 0.35.
- Hairless circle heads.
- Rule 326 big mustaches (info only; existing cast, not reopened).

## Round 4f cast gate and Rick gaps for the next round (Nov 23 2026, 00:15Z)
- Package 67cbf4a (cc.blend 102,768,949 B, sha256 b05d5176). Rig: expression library v7vnb2 cd3a329 (rig round 3, owner-approved 5:52 PM CT) hand-merged; PIL import made optional for Blender.
- Gate: limbcheck 55/55, castcheck 15/15 (shoulder joins), arm/cap probes 0, walkclip 0, float 4 (known sign anchors). 25 distinct faces in the video; per featured character 5+ (Nauset 5/5/9). Turn 0.35-0.45 matched to mouth_side; hat tilt 5-9 deg.
- Looks: trucker (tourB), goatee (pilgrimA), fullbeard (sailorA), walrus (master), chevron (pilgrimB), curled (sailorB), pencil (townA), whitebeard (pilgrimD), sidepart (pilgrimC), curly (townB). Nauset: no facial hair or hair changes (respect rule).
- Coordinator check r4f PASS for render. Remaining Rick gaps, NOT blocking Tuesday (for the change report and gap report):
  F22 Rick's heads read warm peach/pink; ours read white-grey (skin tone and sheet/scene light).
  F23 Rick's eyes, brows and mustaches are larger and bolder relative to the head.
  F24 Rick's legs are still thicker than ours.
- castcheck needed a fallback for casts with no own faces (library only): f0=(list(faces) or ['neutral'])[0]. Detroit's copy has the same assumption.
- GitHub cap: cc.blend is 102.8 MB, 2 MB under 100 MiB. Further texture growth needs a split package or lower texture size.
- Render: cc4 queued on Detroit's PC session after det9; clips land on claude/project-thread-v5jm25 render-test/cc4/.

## Round 4g (rule 335) and cc4 package (Nov 23 2026, ~00:55Z)
- Library v7vnb2 be340ee merged (skin presets, feat_scale rick); Detroit d5dea37 neck-skin fix copied into lib.py. Package mvp-media claude/project-thread-p4mk68 40edf91, render-test/cc4 (2 parts, 119,435,400 B, sha256 a170cf80). Single-file cc.blend is now over GitHub's 100 MiB cap, hence the split.
- F25 (all videos, for the library and doc-loop threads): with the scene's AgX "Punchy" view transform, the raw rick_warm preset (250,231,208) renders grey: sheet heads measured ~226,222,217 (R-B 9; Rick ~42). Face emission 0.25 -> 0.7 moved it only +7. Cape Cod uses a pre-compensated texture skin 255,214,178: sheet ~228,217,208; S16 overcast scene face 207,189,173 = G/R 0.91, B/R 0.84 vs Rick 0.92/0.83 (hue matched, darker under the grey sky). Suggest a library preset "rick_warm_agx" or a per-scene check of on-screen skin. Evidence: cast/skin_check_r4g_S16.png.
- Gate r4g: limbcheck 55/55, castcheck 15/15, arm/cap 0, walkclip 0, 25 distinct faces. Sheets cast/cast_sheet_r4g_scene.jpg, _stand.jpg.

## Rule 336 check on cc4 (Nov 23 2026, 03:45Z) - coordinator decision (a): keep cc4, log gaps
- Sheet lengths (unit = head width): torso 0.97-0.98, legs 1.23, total 3.21 for all 15: PASS 336(a).
- F26 castcheck bug (shared): padded face cards (beards, tall hats, rig round 3 pads) move the card centre, so torso read 0.88-0.89 for pilgrimA/sailorA. Fixed in the cc copy (head centre corrected by 0.75*HS*(pt-pb)/2048). Detroit's castcheck has the same bug.
- F27 widths: chest 0.75-0.83 H PASS; pear hem 0.95 H on round bodies (over 0.85 if read as max width); leg tube 7.9 % H incl. ink (336(a) 5.5-6.5 %; Detroit measured Rick 6-7.5 %). Shared rig LW 34. Logged as gaps; not changed for Tuesday.
- F28 S16 framing (caught on cc4 test frame): diggers were half out left / off right / behind camera. Fixed, S16-only re-render package cc4b (b4a89a4).
- COMMON_r4.md = COMMON_r3 + VERIFIER_ADDENDUM_2026-11-22 (rule 336 bands, 335a skin ratios, 332 faces, 329 parts).

## Round 4 verifier results (cc_r4_2k.mp4, 60.567 s, Nov 23 2026 ~07:00Z) - reports in verify/round4/
| Slice | Pass/rows | Critical |
|---|---|---|
| Audio | 22/23 | 0 (A6 SFX over bed, unchanged since r2) |
| Text | 20/24 | 0 (both r3 criticals fixed) |
| Payoff | 31/38 | 1: Nauset orange skin + grass "crest" (S10) |
| Shots | 24/33 | 4: C4 S16 w2 face behind w0 + heads cut at edges; 306 double push S07>S08, S14>S15 (unchanged); 268 S16 f1559; 276 occprobe S16 |
| Visual | 25/37 | 8: Nauset orange + grass; 308 crimson interiors; R07 small heads (median 25.2 % W); legs 1.35-1.50 H on low cameras (medians pass); flat 2D hats (capotain/fedora/tricorn/sunhat not library items); skin 335a too orange (G/R 0.86, B/R 0.65); L5 borderline 26.8 % |
| Ledger | 27 in / 9 out / 5 n/s | scorecard 15/1 FAIL (Nauset caption +3 f); critical = Nauset orange |
Closeness to Rick ~66 % (r3 63 %).
- F29 ROOT CAUSE (all videos): post grade solver drives saturation gain to 2.4 on pale shots (S10, S01) to reach mean sat 0.52; skin and tan cloth go orange. Raw S10 clip is calm brown. Fix r5: skin-hued pixels capped at SKMAX 1.0 sat gain in apply(). Test: Nauset face 169,99,71 (was 232,84,14); Pilgrim f60 G/R 0.88, B/R 0.77 (Rick 0.92/0.83). Detroit/DC use the same solver: check them.
- F30: rule 308 crimson pull extended to luma < 0.40 (was 0.32).
- F31: S10 grass tufts removed from the centre band behind the Nauset (|x-EX|<6.5, y<-12).
- F32: headedge_cc.py / headnudge_cc.py: new C4 probes (head disc cut while body on screen) and automatic sideways nudges per character (NUDGE in scene_cc.py, keyframes shifted too). r4: 145 cut frames.
- Not fixed for Tuesday (engine-level): R07 head size (lens), flat 2D period hats (capotain/tricorn/sunhat need library 3D versions via CONTRIBUTING), 306 double push, sets surface detail, one-take, perc:harm.

## Round 5 verifier results (cc_r5_2k.mp4 from cc5, 60.567 s, Nov 23 2026 ~19:30Z) - reports in /root/cc/verify/round5/ (copies in verify/round5/)
| Slice | Pass/rows | Critical |
|---|---|---|
| Payoff | 35/41 | 0 (Nauset respect critical from r4 FIXED: brown skin 166,100,74, no tufts) |
| Audio | 22/23 | 0 (A6 SFX over bed, unchanged; mix identical to r4) |
| Text | 20/24 | 0 (dwell 0.350, cards/s 2.67, on-screen 93.7 %, safe-area key subject) |
| Ledger | 26 in / 10 out / 5 n/s | scorecard 15/1 (Nauset caption +4 f); row 41 legs 1.08 H OUT (one measurer, +-0.08) |
| Shots | 26/35 | 2: faces hidden behind a nearer head S05 462-510 and S08 654-711 (occprobe missed both); C4 edge cuts incl. S09 Wampanoag man off frame 936-1012 |
| Visual | 25/37 | 6: R07 head size, must-have 3, 336 legs on low rock camera, 308 crimson S03/S11, hats not library, skin 335a (G/R 0.89, B/R 0.745); NEW L2 saturation 0.334 (grey day shots) |
Closeness to Rick ~68 % (r4 66 %).
- F33 ROOT CAUSE L2 regression (all videos using a skin cap): the r5 skin mask (hue 0.15-0.95, sat 0.06-0.62) caught sand, dunes and wood, so day shots stayed grey even at sat gain 2.4. r6 mask: hue (G-B)/(R-B) 0.22-0.58, sat 0.14-0.55; test grade sat S09 0.245->0.341, S17 0.259->0.331, S01 0.209->0.259 (= r4 levels); Nauset face unchanged (164,101,76).
- F34 occprobe blind spot: it missed whole-head covers (S05/S08/S17). New headover_cc.py projects every visible head disc and flags a farther face covered >= 15 % by a nearer head: cc6 build 69 frames -> 0 after fixes. Suggest it joins the shared probe set.
- F35 rule 308: crimson pull now also takes deep crimson fills (sat > 0.6, luma < 0.22) that are not thin lines (S03 95,26,41; S11 67,22,31).
- F36 S09 hand-back: the second dolly pass (0.675) put the camera 2 m from the pair so both the carrier and the Wampanoag man left the frame. Dolly passes now stop at 930; framing 0.3 m left; both heads at x 0.17-0.81.
- F37 S10 Nauset close-up face 'determined' read sly/menacing (visual r5): now 'skeptical' (wary).
- F38 motion library (rules 356-364) merged from d5lr4u 8f6a0c4 + ec45d35 JSON: 19 combo uses of 14 kinds (owner-approved only), rule 330 sheet round6/combo_*.jpg. Shared-code notes: (a) lib.bob's x-pitch pushed face cards into the arm/pose planes (rigcheck COPLANAR 0.2-0.8 mm): bob is now a 2.9 cm head dip; (b) _lean_rig reparents hp but did not shift existing hp location keys: fixed; (c) rigcheck _root walked up to the ship for onship characters (FOOT +2-4 m false faults): stops at the billboard root and measures in the deck frame; (d) AIR frames are lost in a standalone rigcheck: scene stores sc['air']; (e) limbcheck must accept pivots under root>whole>lean, btop+blegs bodies and pose cards without mittens.
- F39 package size: turns/poses 'all' made ~416 face cards per character, packed blend 619 MB. prune_cc.py removes never-visible cards before packing: 65 MB, visible-card sets identical on every 3rd frame.
- F40 post: one 1817-frame pass ran past the 2 h task limit under CPU load; post_cc.py RANGE=a,b writes segments (concat + audio after). Three parallel segments OOM-killed with Blender running: run at most two at once.
- Re-render (rule 365e): cc6 (full film) dropped; cc6b re-renders only S05, S08, S09, S10, S17 (767 frames); the other 14 shots stay from cc5. Grade fixes are post-only.
- F41 rule 367 check (before + after render): rig shadow_pairs finds close pairs (< 1 head width) only in S03 (master + Pilgrim, f207-278, 72 frames). shadowcheck on the r6 frames flags 68/72, but every sample point (y 1845-1915 at 2K) lands on the chart table top: both characters stand behind the table and their feet and ground shadows are hidden (frame 240). Ray casts from cam_S03 (cc5.blend, every 6th frame) hit I_ctable_ink before both blob centres and the midpoint on all 12 sampled frames, so nothing of either shadow is on screen: no visible 367 defect. Rig side (367a): the two blobs (1.0 x 0.45 m, centres 0.80 m apart) are coplanar (dz 0.0 mm) and would be a SHADOW_OVERLAP fault; my rig predates d5lr4u 5b08bf3. Hidden here, so no re-render (rule 365); the next build must take the 1.3 mm blob height stack before render. Probe note: shadowcheck should skip pairs whose sample points are covered by nearer geometry (needs a depth or shadows-only pass, as m11test.py does).
- Round 6 = cc_r6_2k.mp4 (1817 f): S05, S08, S09, S10, S17 from cc6b (combos + fixes), other 14 shots from cc5; post with r6 skin mask + crimson fill pull. Gates on cc6b shots: arm 0, cap 0, occ {}, headover 0, rigcheck 0, limbcheck 54/54, camera moving 98.5 %.

## Round 6 verifier results (cc_r6_2k.mp4, Nov 24 2026 ~00:00Z) - reports in verify/round6/
| Slice | Pass/rows | Critical |
|---|---|---|
| Payoff | 34/40 | 0 |
| Audio | 23/24 | 0 (A6 SFX over bed, unchanged) |
| Text | 20/24 | 0 |
| Ledger | 25 in / 11 out / 5 n/s; scorecard 14/2 | row 16 camera events moved OUT (88.2/min); torso 0.88 one measurer +-0.08 |
| Shots | 29/41 | 2: C4 S10 near Nauset man's head cut 1053-1061 as the push passed him (+ S05 pilB exit 454-465); rule 306 S12->S13 both pull out (borderline, unchanged cc5 clips, camcheck clean) |
| Visual | 32/44 | 7: NEW S10 grade regression (Nauset mantles traffic-cone orange 222,88,0, face-rim speckle); known engine gaps R07, must-have 3, 336, 308 S06, skin 355, hats |
Closeness ~67 %. Fixed by r6: faces behind heads (headover 0), S09 hand-back framing, S10 close-up face reads wary.
- F42 rule 355 trap: narrowing the skin mask (F33) left already-saturated warm pixels (deerskin 163,103,62, sat 0.62; darker skin rims) outside it, so sat gain 2.4 pushed them to pure orange. Post fix: on protected shots a warm pixel's gain falls to 1.0 as its own saturation rises 0.30 -> 0.62 (sand at 0.1-0.25 keeps full gain). Test f1130: mantle (222,89,4) -> (192,117,67), orange px 112k -> 4.8k. Applied to S10 only (SATPROT) to avoid regrading approved shots; suggest it becomes the default for every video's post.
- F43 S08 C6 regression was mine: an inline comment added in r6 swallowed the lipsync call on the same line (second time this lesson: never write code after a '#' on an edited line). Restored in cc6c.
- F44 S10 near Nauset man: a numpy projection grid (cam_S10, every 2nd frame) found no spot that keeps his head in frame for the whole push without hiding him behind the close-up man or stacking him under the far man (test renders 1090/1125). cc6c drops him: two staggered Nauset men remain. Lesson: when the camera pushes past a foreground figure, plan the figure out of the push path at layout time.
- F45 S05 pilB exit 454-465 (camera swing carries him out of the right edge; no in-frame spot clear of the other Pilgrim's head) is a camera-motion exit, left as is and explained (rule 344 "explained").
- F46 round 6b = r6 + S10 grade fix (post only). cc6c (S08 + S10, 248 frames, mvp-media p4mk68 1bc9384) on the PC now; round 6c = r6b with those two shots replaced.
- F47 round 6c assembled 02:15Z Nov 24: cc_r6c_2k.mp4 (1817 f, sha256 8f706b1d...) = r6 + S10 grade protect + cc6c S08/S10 clips (v5jm25 7f2bd82; PC 10.2 min). Frame check: S08 sailor mouth shapes change 704-746; S10 two Nauset men in frame, deerskin mantles (orange px at f1130: 112k in r6 -> 4.2k). Targeted verifier on S08/S10 running (verify/round6c/).
- F48 timing lesson (rule 368): cc6c was announced to the PC thread at 23:13Z but pushed at 01:15Z; my S10 re-placement failed two gate rounds and a container restart cost a rebuild. I also relayed "PC offline" without a server offline mark. Announce a package only once it is pushed.
- F49 targeted r6c verifier (verify/round6c/targeted_report.md): 7 PASS, 1 FAIL [C]: S08_pil head clipped ~6 % by the left edge 758-765 (present since r4; r5/r6 shot verifiers missed it although headedge_cc printed it every round). Lesson: every HEADEDGE line must be fixed or explained before packing, not only those a verifier names. Fix cc6d: S08_pil 0.12 m toward centre, S08 only (112 f, PC 5.2 min, v5jm25 0538055).
- F50 FINAL round 6d: cc_r6d_2k.mp4 (1817 f, 60.567 s) = r6c with the cc6d S08 clip. Frames 758-765 checked at 2K: head and hat 50-65 px inside the left edge. Gates on the changed shots: headedge 0, headover 0, occ 0, arm 0, cap 0, rigcheck 0. Open, not critical: known engine gaps R07 head size, hats outside the library, rule 336 legs on the low rock camera, rule 308 crimson in S06, skin 355 on Pilgrims, rule 306 S12->S13 borderline, A6 SFX level.

## Owner review of r6d (Nov 23 2026, 10:11 PM CT) - APPROVED and scheduled; no re-render. Notes the verifiers MISSED (timestamps = video seconds; shot/frames mapped by the builder)
| # | Time | Shot / frames | Owner note | Likely cause (builder, [INFERRED] until probed) |
|---|---|---|---|---|
| O1 | 7 s | S03 207-278 | a pole-like object goes through the chart table; the man on the left clips through the table | rigging/mast or pointer card intersecting the table mesh; character card behind the table edge with no depth test of body vs set |
| O2 | 15 s | S05 ~450 | a man crosses the deck by sliding, not stepping | S05 pilB / pf moved by location keys without a walk cycle (shots r6 C8 glide 0.32 m, 0.25 m was logged but not critical) |
| O3 | 18 s | S06 ~540 | quill not writing: held, does not touch or move on the page, and does not read as a pen | quill card 0.31-0.37 m off the page (shots r6 'work touches material' FAIL); prop drawn as a stick |
| O4 | 35 s | S10 ~1050 (Nauset men with bows) | bow and arrow look awkward; should be held with both hands | arm_bow is a one-arm card; no two-hand hold pose in the library |
| O5 | 43 s | S12 1244-1330 | FIRST ENCOUNTER BEACH sign: posts cut into the banner; right post not planted in the ground | post boxes overlap the board; post base above the dune surface |
| O6 | 44 s | S13 1322-1412 | camera following the shallop on the waves is glitchy; nearest rower's foot hovers over the water and he clips into the planks; both hold unidentifiable objects (oars?) | camera parented to the boat bob; rowers sunk 0.10/0.25 m (shots r6 feet FAIL); oar cards unreadable |
| O7 | 49 s | S15 1436-1516 | writer again holds the utensil without writing; utensil badly made | same as O3 (journal shot) |
| O8 | 51 s | S16 1509-1574 | mallet swings incoherent, not a hammering motion; shadows glitchy | sine arm keys with no strike/contact; left digger 0.46-0.88 m off the wharf (shots r6 FAIL); rule 367 check covered only close pairs |
| O9 | 55 s | S17 1567-1712 | shadows glitchy; man holds a strange extension in his right hand | pose/prop card (pointing stick or pipe?) unreadable; rule 367 blobs coplanar in this rig (pre-5b08bf3) |
| P1 | whole | S04/S13 sea | PRAISE: water animation superbly done; keep this kind of creative environmental detail and improve on it | positive benchmark |
- F51 lesson: several of these were in the round-6 shots report as non-critical FAILs (C8 glide, feet sunk, work not touching material); the owner treats them as visible defects. Held props must be identifiable, touch their material and move with the action; two-handed objects need two-hand poses; sign posts never cut into boards and stand in the ground; a wave-follow camera must be smoothed. The Redesign thread is writing these as rules (coordinator note Nov 24 04:11Z).
