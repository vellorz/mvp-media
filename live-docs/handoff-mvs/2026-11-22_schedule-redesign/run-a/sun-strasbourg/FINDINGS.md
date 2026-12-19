# Strasbourg (Sun Nov 29): findings for the doc loop

Builder thread "Build Strasbourg Sunday video". Per the brief, the builder does not edit the guide, gap report, rulebook, RESUME or lessons log. These findings are for the coordinator thread (sole writer of the loop docs) to fold in.

## Round 1 (render sb1, PC, Nov 24)

- Render: package sb1 = mvp-media `claude/project-thread-f4gp4a` 1221ca8, `render-test/sb1` (sha dde3c76e…, 100.6 MB after slim). 22 shots, 2,041 f. Post and mix in the cloud: `sb_r1_2k.mp4`, 68.03 s.
- Verifiers: 5 independent slices (visual, shots/continuity, text, audio, payoff/facts) plus a non-builder owner's-eye pass (rule 378). Reports are in the cloud work dir `/root/sb/verify/r1/` (summarised below).

### Criticals found in r1, with cause and r2 fix

| # | Shot / frames | Finding | Cause | r2 fix |
|---|---|---|---|---|
| 1 | S21 1818-1860 | kidM had no face (headless kid) | no face keys on that character (faces()/drift_faces() never called) | drift_faces added; **faceprobe_sb.py** (every visible root shows exactly one `_d_` face disc, every 3rd frame) now runs before packing. r2: 0 faults |
| 2 | S21 | frontal row of three at eye level, head spread 1.12x (rule 345 wants >= 1.5x) | three characters on one depth line | three depths (kid 6.2, tourB 7.5, tourA 8.8) |
| 3 | S21 1881-1895 | "450" / "years" caption over the kid's eyes | kid's face at about 67 % frame height, caption baseline at 71.7 % | camera dropped to kid-head height (z 1.05), kid moved right of the caption column |
| 4 | S21 | graded faces grey (B/R 0.905-0.939) | night set, cool bulbs; the cloud probe passed but the 2K graded video did not | warm point fill keyed on S21 only (energy 70, use_shadow off); probe again on the 2K graded r2 |
| 5 | S07 564-702 | preacher's torso came up through the pulpit top | the parapet was a closed cylinder; its lid read as solid (rule 372) | lid and base faces deleted: open parapet |
| 6 | S06 522-558 | congregant standing inside a pew | rows placed on a 0.9 m step, pews on 1.5 m | congregants stand in the gaps between pews |
| 7 | S15 1314-1360 | bench plank cut through a figure | figures inside the bench footprint | kids moved in front of the bench |
| 8 | S01, S02, S11 (+S18) | props popped (book, gingerbread, doll) | `lib.combo` swapped a prop arm card for an empty pose card | `lib.combo(keep=…)`: an arm that holds a prop card keeps it through the move; one-arm moves on the prop side flip to the free arm (scene pass prints PROPFLIP/PROPKEEP) |
| 9 | S09 | no decree; lips shut on "the saint is out" | the scroll arm was swapped out; lipsync window ended at 27.4 s, words at 27.58-28.32 s | scroll hand raised (arm keys 806/814); lipsync 25.0-28.4 s |
| 10 | S14 | nobody sets a gift down; candle sunk in a gift | static boxes; candle placed at a gift's xy | the blue gift rides the mother's reaching mitten and settles on the table; table 0.16 m lower so the reach clears it; candle moved |
| 11 | S18 | rose/apple/sugar appear with no hand, apple never seen, kidC cut and hidden | ornaments keyed visible on the word, behind the boughs; three-person row too wide for lens 32 | each ornament rides the reaching mitten from the word (tip from the reach drawing's alpha extreme, u 0.961, v 0.57) and settles onto the nearest bough; props 4 %+ of frame height; lens 26, no dolly; tree lowered 0.15 m so kid hands reach the boughs |
| 12 | S17 1462-1484 | near lantern pole wiped over the father's face at the TURN | lantern post between camera and actor | that post hidden for S17 only; father's arms held on the fir through the walk (`keep={-1,1}`) |
| 13 | S22 1944-2040 | vendor read as a head with no body, then a face crescent at the right edge through the payoff hold; visitor's arm entered from off-frame | vendor behind the counter next to the poster; visitor at the edge | vendor removed; visitor fully in frame; snow kept off the lens and off the poster quad |
| 14 | S08 | 1 of 3 councillors in frame | dolly 0.75 on a 3 m row | row at +-1.05 m, lens 26, no dolly |
| 15 | joins | 17/21 joins pushed in on both sides (rule 306) | every path was a dolly-in | S02, S03, S06, S08, S10, S12, S14, S16, S18, S20 pull out instead |
| 16 | S02 f162/222 | leg-shaped cast shadows beside the blob (rule 367c) | character cards cast sun shadows | character cards cast no shadows; the ground blob is the one shadow system |
| 17 | dissolves | all 18 were 8 f | fixed overlap | post blends 5-8 f inside each 8 f overlap (payoff 8 f) |
| 18 | audio | payoff ding under the bed; VO clicks at 20.73/55.64 s; stop-time line inert | music MAP too loud at the end; a comment swallowed the `gl=` line | MAP lowered, declick, stop-time fixed, SFX on the new landing frames (1610/1632/1650), ding on "Nicholas" (f2002) |

### Minor items: fixed or accepted

- Captions: "Gifts", "450" and the last "Nicholas" were re-timed from audio onsets (the ASR gave zero-length or late starts).
- End trimmed to f2036 (tail 1.2 s after "Nicholas", payoff E3).
- Poster true-colour paste now starts at f1954.
- Snow discs at the lens in S13/S16/S21/S22: flakes inside about 1.2-2 m of the camera removed.
- S01 rage "gloom" reads magenta. Accepted: the eye pass passed it and the visual verifier called it minor. Changing it means regenerating face art.
- Heads small (R07 / C3): a note only; newest-Rick MS median is 21 %.
- Facts: F3b "just before Christmas" is uncertain, because fr.wikipedia says "trois jours avant cette date". F7 sources were mis-cited; the fact table needs honest sources. "then" compresses 1570 to 1605 in the VO. The coordinator should know these before Gate 2.

## Lessons for the loop docs (proposed; the coordinator decides)

1. **Face presence probe before packing.** A character with no face keys renders with no face. Rigcheck does not catch this. `faceprobe_sb.py` (one visible face disc per visible root, every 3rd frame) should run with rigcheck on every build.
2. **Prop cards and combos.** `lib.combo` replaced any arm it used with an empty pose card, and a returning arm became the plain `arm` card, so props vanished for good. Fix in lib: keep prop arms by default (`keep=None` gives auto). This affects every video using combos with props.
3. **Story beats with "placing" need a hand.** An object keyed visible on the word reads as a pop. The working method is to ride the reaching mitten (the reach drawing's tip), then settle onto the surface.
4. **Probe skin on the 2K graded video, not only on cloud raw stills.** S21 passed the cloud probe and failed on the graded 2K.
5. **Mid-line comments.** Inserting `# comment` into a line before code on the same line silently disabled code three times in this build (scene S19 path, music stop-time, S15 loop colon). Append comments only at the true end of a line, then parse-check (`python3 -c "import ast; ast.parse(...)"`).
6. **Captions vs faces.** Captions sit at 71.7 % frame height. Any featured face projected between about 62 % and 74 % height in a captioned frame is a T7 risk; keep kids' eye-lines off that band (camera at head height).

## Round 2 (render sb2, PC, Nov 24; post Nov 25)

Verifiers: visual, shots, text, audio, payoff (5) plus a fresh non-builder eye pass. Reports: cloud `/root/sb/verify/r2/`.

**Fixed from r1 (confirmed by the verifiers):** S21 headless kid, S21 depth staging (head spread 1.87x), prop pops, S06 pews, S15 bench, S09 decree, S17 pole, S08 three councillors, S18 placing beats and edge cuts, S22 vendor, rule 306 (0/21 joins push in on both sides), one shadow system, dissolves 5-8 f, captions re-timed, tail 1.18 s, F7 sources.

**Still open after r2, and the r2b fix (patch render of 14 shots, sb2b = f4gp4a 5e20931, plus post/audio):**

| Finding (slice) | Cause | r2b fix |
|---|---|---|
| S07 pulpit still reads as a lid (shots, eye pass) | the gold RAIL was also a closed cylinder; deleting only the parapet's caps left the rail disc on top | rail caps deleted too; open band |
| S02 f221-247 giant head bottom right (all three) | S02 now pulls out, ending at the old start position, right beside kidB's walk | kidB strolls the other way |
| Captions over faces S15 f1342-1376, S21 f1896-1916 (text, eye pass) | kids' faces fall in the 62-74 % band as the camera pans | those cards ride at 52 % / 50 % H (post) |
| Payoff ding -1.7 dB vs bed; 5 SFX under 8 dB (audio) | rule 192 cap (SFX >= 8 LU under VO) beats A6 where the bed is close under the VO | short stop-time hits: the bed steps 3-8 dB down under those SFX only (not under the VO); payoff stop-time moved to the ding (66.69-67.10 s); sugar ding on the word (f1644) |
| VO tick 20.73 s still audible (audio) | 6 ms crossfade too short | 24 ms 1 ms-average smoothing |
| Dress tear at the lean seam, S18 (shots) | 18 deg lean on split torso/legs cards with a skirt | skirted characters (S14 mother, S18 mother and girl) lean 0.35x |
| Frontal rows S08, S18 (visual) | camera square to a row | 3/4 views down the row |
| Main characters cut: S03, S10, S11, S12, S15 (shots) | dolly too tight / one off-axis | less dolly, S11/S12 wider lens, positions nudged; S12 kidB moved clear of kidA's head |
| S21 faces grey at 2K, B/R 0.929 (visual) | graded B too high for the night set | S21 tint B 1.099 -> 1.02, graded test frame B/R 0.854, G/R 0.930 |
| S05 p98 0.776 (visual R19) | daylight exterior highlights dull | S05 added to the post highlight floor |
| S16 sunglasses read wrong for 1570 (eye pass) | cool_shades face | 'smug' face |
| S22 mug over the poster's bottom border f1924-1989 (payoff) | centre counter mug in the poster's x-band | centre mug removed |
| S15 "starlit window" read as a shutter (shots) | window glass plane sat inside its frame box | glass in front of the frame |
| S09 lips on narration "They said," (shots) | lipsync window started 25.0 s | starts on "Fine," (26.95 s) |

**Accepted / not fixed (noted for Gate 2):** heads small in medium shots (C3/R07, guide m.4 softens), no depth of field (pipeline-wide), outline thick/thin ratio disputed (1.34x vs 2.1x by two tools), sets read as clean CG with blob snow (pipeline-wide), bridges 2/18 (R13), rule 354 variety (three lean_reach in S18), props 2-2.5 % H, S17 no visible grip on the fir, S19 head leaves the top during the chronicle push, F3b "just before Christmas" only partly sourced, 1570-1605 compression in the VO, S01 rage magenta.

## Lessons from round 2 (proposed)

7. **Reversing a camera path moves its end to where the start was.** Check the end frame of every reversed path for characters standing near the old start (S02 head).
8. **Every closed cylinder seen from above is a lid.** When a figure stands inside a ring-shaped set piece, delete the cap faces of every ring part (rail, parapet), not just one.
9. **Captions vs a moving camera:** check face height through the whole shot, not one frame (S15 pan sank a face into the band).
10. **Rule 192 vs A6 clash:** when the bed sits only 15 dB under the VO, SFX capped at 8 LU under the VO can't reach 8 dB over the bed; short bed stop-time hits on the SFX (not the VO) satisfy both.
11. **Split-card lean tears skirts.** Skirted/apron characters need a smaller lean (about 6 deg) on combos.
12. **Cloud skin probe on raw stills is not enough:** always re-probe on the graded 2K video (S21 twice).

## Round 3/4 (post only, Nov 25-26)

- r3 = sb2 + sb2b clips (clips3), posted in quarters. Payoff verifier: 1 CRITICAL. The r2b S21 caption raise window (1888-1928) ran into the S21->S22 dissolve, so "on." / "All because" sat on the poster f1920-1928 and jumped height at f1929.
- r4 fix (post only): a card's height is set by its START frame and a raised card is cut at its window's end (CAPUP S15 1335-1397, S21 1875-1919). Checked by frame: no caption on the poster 1920-2036, no caption over the S16 preacher in the 1398-1405 dissolve, no mid-card jumps. Final: round4/sb_r4_2k.mp4 (2037 f, 67.9 s) + sb_r4_small.mp4.
- NOT re-run: the visual, shots, text and audio verifiers and the eye pass on r3/r4. They were cut off by the weekly usage limit. Only the payoff slice finished (round4/payoff_report_r3.md). The audio is unchanged from the r2b mix. Payoff minors: visitor face cut at the left edge f1966-1980, F3b partly sourced, 1570-1605 compression, bed std 2.06 dB.
- Lesson 13: a caption-height override window must end before the next shot's dissolve, and it must apply per card, not per frame.
