# Black Friday: scene-by-scene retime and redesign table (from the Rick newest-videos analysis)

> **THE THREE CORE FINDINGS (owner: must be stated in every document; re-confirmed against the source tables on 2026-11-19).** BF = our Black Friday test video, round 3. Rick = his 5 newest videos, #21 to #25.
> 1. **SCENE TIME.** Our average shot length is fine (3.65 s; Rick 2.65 to 4.54 s). The shape is wrong: 6 % of our shots are under 2 s (Rick 20 to 53 %) and 50 % are over 4 s (Rick 20 to 26 %). Our ending is slow on both measures: a shot is visible for 3.00 s on average during the last sentence (Rick 0.93 to 2.98 s), and shots that start in the payoff average 6.37 s (Rick 1.57 to 5.37 s; 4 of 5 videos at 1.6 to 2.4 s). [Corrected 2026-11-19: an earlier summary line paired our 6.4 s with Rick's 0.9 to 3.0 s, which are two different measures.]
> 2. **MUSIC.** Rick's bed sits 14 to 18 dB under the voice (mean gap 14.4 to 18.5 dB) and swings 8 to 15 dB with the story (level range 7.8 to 15.0 dB). Ours is 19.1 dB under and flat (5.65 dB). The old rule "constant, about 20 dB under" was our measuring error and is superseded. Key: two independent tools that pass known-answer tests confirm a minor key for 4 of 7 Rick videos (#21 E minor, #22 D minor, #23 D minor, #10 D minor); the other 3 are not confirmed either way and none is confirmed major; ours is F major. [Corrected 2026-11-19: "minor key" was first stated for all of them from one tool.]
> 3. **SETS AND BODIES.** Rick's newest sets carry little edge ink (thin lines, median 2 px, in the surface's own dark colour, on some edges in about 8 of 20 frames; ours measured 7 px). The drawn feel is painted surface detail, where ours has 5 to 13 times less (Laplacian variance: ours 11; Rick 75 to 142 depending on the measurer). His torsos are short and round on long legs (torso 0.72 to 1.05 head widths, legs 0.93 to 1.31); ours are long coats on stubs (torso 1.19 to 1.69, legs 0.11 to 0.17).
>
> Everything else from the research (cutting, captions, mix, poses, FX, script) is in the sections below and in `research/rick-style-spec/new-analysis/`. Verification status of every field: `new-analysis/VERIFICATION_v2_2026-11-19.md`.

Date: 2026-11-19. Written by the "Analyze Rick's newest videos" thread as a proposal for round 5. It does not change script.md, FIXPLAN_round4.md or src/. The VO is the locked Drew take: no word moves. Every new cut below sits on the existing word times (`audio/vo_trim.wav.words.json`).

Sources (all under `research/rick-style-spec/new-analysis/`):
- `COMPARISON_scene-time-and-audio.md` (8 videos measured with the same code: Rick #21 to #25, originals #10 and #14, BF round 3)
- `MUSIC_findings-and-spec.md` (music spec M1 to M9, S1 to S6, C1 to C7, H1 to H6 and the BF level map)
- `PRIORITY-AB_sets-and-bodies_rick-vs-bf.md` and `priority-ab_sheets/` (set surfaces and bodies)
- `24_aD73kaL_PtY/analysis.md` and `22_i4hYq1oSXTg/analysis.md` (frame-by-frame, the two near-10M videos)

Frames are 0-based at 30 fps, as in the BF build. "Rick" = min to max of his 5 newest videos unless stated.

## 1. What the measurements say about BF round 3

| measure | Rick newest 5 | BF round 3 | verdict |
|---|---|---|---|
| Average shot length | 2.65 to 4.54 s (mean 3.36) | 3.65 s | inside the range; the average is not the problem |
| Median shot length | 1.95 to 3.33 s | 3.64 s | too long |
| Shots under 2 s | 20 to 53 % | 6 % (1 of 16) | far too few short shots |
| Shots over 4 s | 20 to 26 % | 50 % (8 of 16) | twice too many long shots |
| Shortest shot | 0.07 to 1.20 s | 1.45 s | no quick insert anywhere |
| First join | inside the first 3 s in 3 of 5 | at 5.55 s | hook holds one picture too long |
| Payoff (last sentence): mean time a shot is visible | 0.93 to 2.98 s | 3.00 s | at the slow edge, just outside |
| Payoff: average length of shots that start in the payoff [row added 2026-11-19] | 1.57 to 5.37 s (4 of 5 videos at 1.57 to 2.40 s) | 6.37 s (one shot) | payoff is the slowest part of our video; Rick's is among his fastest |
| Hard cuts | 0 to 19 of 12 to 22 joins (#22: 0, #24: 13 plus 2 hidden wipes) | 1 of 15 | both styles work; we have no fast joins |
| Dissolve length, median | 6 to 8 f | 8 f | at the top of the range |
| Character / prop / FX motion events per second | 1.49 to 1.78 | 1.25 (73 events) | 27 % too few things happen inside shots |
| Camera events per minute | 64 to 87 | 68 | fine. Our camera is not the gap |
| Caption swaps per word | 0.77 to 0.85 | 0.68 (134 swaps for 198 words) | captions hold too many words too long |
| Caption dwell, mean / P90 | 0.32 to 0.35 s / 0.53 to 0.57 s | 0.43 s / 0.70 s | too long |
| Joins that start within 3 f of a phrase start | 22 to 47 % | 93 % | our cuts are mechanically locked to commas; his float |
| Video end after the last word starts | 0.37 to 0.87 s | 0.92 s | slightly long tail |

Owner hunch 1 ("our scenes stay on screen too long"): confirmed in a specific form. The average is fine. The shape is wrong: no short shots, too many 4 s+ shots, a slow hook and a slow payoff, and too little happening inside each shot.

Important nuance: Rick also uses very long takes (#22: 14.7 s, #25: 15.2 s, #24: 9.5 s). They work because something new happens about every 2 s inside them (#22's 14.7 s take has 10 camera beats). A long shot is allowed when it is packed; ours are long and calm.

## 2. Retime table

New joins are hard cuts (0 f) unless marked. A hard cut inside one set must change shot size or angle clearly (wide to close-up, or front to 3/4), as Rick's do. Existing dissolves: shorten to 6 f (Rick median 6 to 8).

"Events now / target" = character, prop and FX motion events counted by `pacing.py` in round 3 / target at 1.5 per second.

| shot | words (locked) | now | target | change to timing | events now / target | redesign |
|---|---|---|---|---|---|---|
| S01a | "Cops in Philadelphia hated one shopping day so" | 5.55 s (f0-166) | 2.83 s (f0-84) | NEW hard cut at f85 (on "much,"). First join now lands inside the first 3 s. | 8 / 9 (both halves) | Open on motion on frame 0, not a settle. One physical gag on "hated" (f27, 0.90 s). |
| S01b | "much, they named it after a disaster." | | 2.72 s (f85-166) | | | New angle or punch-in on the cop. A prop reacts on "disaster" (4.44 s, f133) within 2 f. |
| S02 | "the day after Thanksgiving, the whole town rushed downtown at once." | 4.27 s | 4.27 s | keep as one take (one of our 4 allowed long shots) | 5 / 7 | Add 2 events: the crowd enters in two waves, on "whole" (f217) and "rushed" (f236). Music rise 1 peaks at f236. |
| S03 | "Shoppers, tourists, and a huge crowd of football fans in for the Army Navy game." | 4.48 s | 4.48 s | keep as one take, but give it 3 camera beats: whip or fast pan from group to group on "Shoppers," (f292), "tourists," (f307), "football" (f355) | 7 / 7 | One word-pop SFX per list item. Each group gets one snap pose on its word. |
| S04 | "cars froze in the streets, thieves had a field day," | 3.17 s | 3.17 s | keep | 4 / 5 | Cars stop on "froze" (f440) in 1 to 2 frames, not an ease. Thief action on "thieves" (f484). Music rise 2, the loudest of the video, here. |
| S05 | "and not one cop got the day off. So they called it Black Friday." | 4.12 s | 4.12 s | keep as one take (the title beat) | 4 / 7 | Add 3 events before the chalk: cop slump on "not one" (f530), calendar or schedule prop on "day off" (f565), then the chalk. Chalk letters land on "Black" (f616) and "Friday" (f622). Music dips -3 dB for the first half, then +6 on "Black". |
| S06 | "The store owners hated it. Who's gonna shop on a day that sounds like a funeral?" | 4.35 s | 4.35 s | keep (lip-sync quote) | 4 / 7 | The owner needs 3 pose snaps on the quote ("Who's" f698, "shop" f707, "funeral" f751). Round 3 had 1 camera event in 4.35 s: add one push-in on "funeral". |
| S07 | "So in 1961, they tried a new name, Big Friday." | 2.95 s | 2.95 s | keep | 3 / 5 | Placard turns on "new name" (f834), per FIXPLAN item 12. "1961" as an in-world prop that lights or flips on the word (f787), as Rick does with facts on props. |
| S08 | "Nobody said it, not once." | 2.27 s | 2.27 s | keep | 2 / 4 | Music at its thinnest (-5 dB). Two beats: silence gag on "Nobody" (f864), a second smaller one on "not once" (f901). |
| S09 | "Each year, the cops said Black Friday louder," | 2.53 s | 2.53 s | keep | 2 / 4 | Three-step build starts: bed +2 dB. Megaphone or shout pose snaps on "louder" (f984). |
| S10 | "the papers printed it bigger," | 1.45 s | 1.45 s | keep (our only short shot today) | 3 / 3 | Bed +4 dB. Sheets carry no legible fake text (draft rule 220). |
| S11 | "and the name spread from town to town." | 2.18 s | 2.18 s | keep | 1 / 4 | The weakest shot for motion: 1 object event and 0 camera events in 2.18 s. Add 3: a hand-off on "spread" (f1069), a second on the first "town" (f1088), a third on the second (f1102). Bed +6 dB. |
| S12 | "Then in 1981, a whole new story showed up." | 3.15 s | 3.15 s | keep | 8 / 5 | Fine. Bed drops to -3 dB at f1120. |
| S13a | "You see, stores kept their books in ink," | 4.72 s (f1214-1355) | 2.10 s (f1214-1276) | NEW hard cut at f1277 (just before "red", 42.64 s) | 10 / 7 (all three) | Wide or medium on the bookkeeper and ledger. |
| S13b | "red when they lost money," | | 1.17 s (f1277-1311) | NEW hard cut at f1312 (on "and", 43.74 s) | | Close-up insert: the RED column. Figure lands on "red" within 2 f. |
| S13c | "and black when they made it." | | 1.45 s (f1312-1355) | | | Close-up insert: the BLACK column, different angle from S13b. Ledger totals stay inside the frame (FIXPLAN item 7). |
| S14a | "So now, Black Friday was the day" | 4.28 s (f1356-1483) | 1.60 s (f1356-1403) | hard cut at f1404, already in round 4 (draft rule 222) | 4 / 7 (both) | |
| S14b | "the books at last went from red to black." | | 2.67 s (f1404-1483) | | | The ink changes colour on "red" (f1451) and "black" (f1464) within 2 f. Small music lift +3 dB. |
| S15 | "Nice story, it just wasn't where the name came from." | 2.55 s | 2.55 s | keep | 3 / 4 | Bed dips to -5 dB (the breath before the payoff). One deadpan pose, then one snap on "wasn't" (f1516). |
| S16a | "But it worked so well that the day the cops dreaded most" | 6.38 s (f1560-1751) | 2.72 s (f1560-1641) | NEW hard cut at f1642 (just before "became", 54.78 s) | 5 / 10 (all three) | Callback to the S01 cop (same angle as S01b if possible). Bed +3 dB and rising. |
| S16b | "became the one day a year" | | 1.43 s (f1642-1684) | NEW hard cut at f1685 (on "we", 56.18 s) | | Crowd surge insert, staggered in depth on a diagonal, 3/4 turns (FIXPLAN item 3). |
| S16c | "we all show up on purpose." | | 2.23 s (f1685-1751) | Optional: end at f1747 instead of f1751 (tail 0.75 s after the last word starts). | | Poster fully visible inside the scene, sharp and true colour (FIXPLAN item 14). Crash push lands on "purpose" (f1724) within 2 f (draft rule 225). Bed peaks +8 dB at f1724 and ends with the last frame. |

Result of this retime (computed from the frame numbers above):

| measure | BF round 3 | BF after retime | Rick newest 5 |
|---|---|---|---|
| shots | 16 | 22 | 13 to 23 |
| average shot length | 3.65 s | 2.65 s | 2.65 to 4.54 s |
| median | 3.64 s | 2.61 s | 1.95 to 3.33 s |
| shortest / longest | 1.45 / 6.37 s | 1.17 / 4.48 s | 0.07 to 1.20 / 7.5 to 15.2 s |
| P10 / P90 | 2.23 / 5.14 s | 1.45 / 4.25 s | 0.87 to 1.52 / 4.74 to 11.77 s |
| shots per minute | 16.4 | 22.6 | 13.2 to 22.6 |
| under 2 s | 6 % | 23 % | 20 to 53 % |
| over 4 s | 50 % | 18 % | 20 to 26 % |
| joins in the first 3 s | 0 | 1 | 0 or 1 |
| payoff: mean visible shot time | 3.0 s (last shot 6.37 s) | 2.13 s | 0.93 to 2.98 s |
| hard cuts | 1 of 15 | 7 of 21 | 0 to 19 |

Notes:
- 22 shots puts us at the fast end of Rick's range (equal to #23). If a split has to be dropped for render cost, drop S13c first (merge it back into S13b), then S16b. Do not drop S01's or S16's first split.
- The retime adds 6 hard cuts and no dissolves, so no overlap frames need rendering. The new angles in S01b, S13b, S13c, S16a, S16b and S16c do need renders.
- Over-4 s shots drop to 18 %, just under Rick's 20 to 26 %. That is intended: our long shots are not yet as packed as his. Once S02, S03, S05 and S06 reach their event targets they earn their length.

## 3. Changes that apply to every shot

Pacing inside shots
- P1. Character, prop or FX motion events: at least 1.5 per second in every shot (targets in the table), 88 or more in the whole video. Round 3 had 73.
- P2. Picture events land on their spoken word within 0 to 2 frames. In #24 the LED number, the sign letters and the beam all react at 0 to +2 f.
- P3. Poses: hold 10 to 40 frames, then change in 1 to 3 frames with at most one in-between. No continuous easing of arms between keys. Re-check (3 characters a side): Rick characters are still 28 to 77 % of the time with holds of 11 to 45 frames; BF characters 0 to 13 % with holds of 0 to 6 frames. Not every Rick character does it (1 of 3 moved almost continuously).
- P4. Do not snap every join to a comma. Rick's joins start within 3 f of a phrase start only 22 to 47 % of the time. Let a join fall on the key word itself (as f85, f1312 and f1685 above do) when the picture change IS the word.

Captions (the word times are locked, so only the grouping changes)
- T1. Swaps per word 0.77 to 0.85: at least 153 caption cards for the 198 words. Round 3 had 134.
- T2. One or two words per card. Mean dwell 0.32 to 0.36 s. P90 at most 0.57 s. Round 3: mean 0.43 s, P90 0.70 s. With our slower voice (3.42 words per s against 3.59 to 3.83) single-word cards will often be needed.
- T3. A card may run past 0.9 s only across a real pause in the voice.

Bodies (owner priority B; numbers from the set-and-body study, H = head width)
- B1. Torso 0.8 to 1.0 H tall (re-check: 0.72 to 1.05, median 0.89), 0.6 to 0.8 H wide, rounded bean, widest in the middle (6 of 6 in the re-check), bottom corner radius at least 0.35 of torso width. Round 3 coats: 1.13 to 1.35 H tall in the study, 1.19 to 1.69 in the re-check, widest at the hem in 4 of 5.
- B2. Visible legs 0.9 to 1.5 H (re-check: 0.93 to 1.31). Round 3 renders show 0.11 to 0.17 H (the 0.33 H in cast.py does not survive to the render).
- B3. Two-part arms and legs with a real elbow and knee. One dark line per segment, 5 to 7 % of H thick, no taper.
- B4. In every held pose: elbow 90 to 135 degrees when the arm is doing something (re-check saw 50 to 95), 155 to 175 hanging. Never 180. Round 3: about 175 in all 5 characters checked.
- B5. Torso tilt: 4 to 10 degrees in ordinary standing poses (re-check); 15 to 25 for effort and 30 to 45 for bending or reaching (study, action poses only, not re-checked). Round 3: 0 to 3 degrees.
- B6. Body outline weight is not the gap. Leave it.
- The owner's Nov 16 rule stands: keep our own characters and faces. B1 to B5 change the build, not the identity.

Sets (owner priority A)
- A1. Do NOT add more or heavier ink to set edges; make the existing hulls thinner and lighter. Two independent samples of Rick's 5 newest videos: a dark line on a set edge in 2 of 24 surface crops (study) and in 8 of 20 frames / 11 of 40 edges (re-check). It depends on the video: #22 has it in 4 of 4 frames, #24 in 0 of 4. Where it exists it is thin (median 2 px, range 1 to 9) and dark brown or navy, never black. BF round 3 has hulls in 8 to 10 of 10 frames at 4 to 8 px (re-check median 7 px, partly widened by blur). Target: set-edge lines 2 to 3 px, in the surface's own dark colour, on masonry, props and signs; none on large clean surfaces such as cars, roads and plain walls.
- A2. The real gap is fine painted detail on surfaces. Fine-detail score (Laplacian variance, 100x100 px wall and ground patches at 1080x1920): Rick median 142 (study) and 75 (re-check, other patches); BF 11 in both. So BF has 5 to 13 times less. Canny 50/150 edge share: Rick 2.0 to 3.6 %, BF 0.45 to 1.3 %. Target: at least 75 on any surface within about 6 m of the camera, 100 or more on hero walls.
- A3. Texture density at least 512 px per metre on near surfaces. Round 3 facades: about 128 px per metre.
- A4. Paint marks must be visible: mid-dark (7 to 40 % darker than the surface), 2 to 5 px. Siding dashes, bark strokes, wobbly cracks, grit. Round 3 strokes: alpha 60, 2 px.
- A5. Masonry: 3 to 7 px dark joint, a 2 to 3 px lit lip on each block, block sizes varying up to 1.7x, mottled faces.
- A6. Depth of field is NOT the main cause (re-check: BF patches near the focus plane score 23, far ones 31; the surfaces are flat because the textures are flat). Fix A2 to A5 first. Then, as a smaller step, try f/8 to f/11 in medium shots and keep the set at least 0.35 times as sharp as the head (round 3: f/5.6, ratio 0.22). [the 0.35 ratio is from the study only, not re-checked]
- A7. Set surface saturation 0.15 to 0.50. Round 3 median 0.51; Rick 0.39.
- A8. Test one frame at 64 samples with no denoise against the current 8 samples with denoise, and compare the fine-detail score, to see whether the denoiser is erasing texture. [open question from the study]

Music and sound: build to `MUSIC_findings-and-spec.md` section 6, with the BF level map in its section 7. The rise and dip times there match the table above.

## 4. Status of these numbers

- Pacing, join and audio numbers were re-measured by a second agent on all 8 videos: all pacing stats agree.
- The set and body study was re-measured by a second agent with its own frames and code (`PRIORITY-AB_verification.md`): 19 of 23 quantitative claims confirmed. The 4 not confirmed are corrected above: set-edge ink in Rick is "thin and on some edges", not "rare" (A1); the detail gap is 5 to 13 times, not a firm 13 (A2); depth of field is not the main cause (A6); large torso tilts were seen only in action poses (B5).
- Per-shot "events" come from an optical-flow detector, the same for every video. They are comparable between videos; they are not a hand count.

## 5. Corrections and status after the 99 % verification run (2026-11-19; appended)

Changed above: the payoff row in section 1 was split into its two measures (old text: "3.0 s, and the last shot runs 6.37 s" in one row). A core-findings block was added under the title. The retime table in section 2 is unchanged: every pacing number it rests on was re-confirmed (141 of 141).

- Payoff, stated correctly: mean time a shot is visible during the last sentence 3.00 s (Rick 0.93 to 2.98 s); average length of shots that start in the payoff 6.37 s (Rick 1.57 to 5.37 s; 4 of 5 videos at 1.57 to 2.40 s). Target for round 5 stays: 2 to 3 shots in the payoff, each under 2.4 s.
- Music: recompose "in a minor key" stands as the default (minor confirmed for 4 of 7 Rick beds, none confirmed major; ours F major). "92 to 100 BPM" is guidance from method 1, [uncertain], not a pass/fail check. The level map (gap 14.5 to 17 dB, swing 11 to 15 dB, lifted open and end, no ducking) is verified and is the hard part.
- B6 (body outline weight): unchanged, leave it. Head outline guidance, [uncertain]: 2.5 to 3.5 % of head width.

BF measures still outside Rick's range. Last version measured with these tools: round 3 (rounds 4 and 5 are not yet measured with them; this is the list round 5 must close). 26 of 41 outside:
- Shot-length shape: median 3.64 s (Rick 1.95 to 3.33), shortest 1.45 s (0.07 to 1.20), longest 6.37 s with no packed long take (7.50 to 15.17), P10 2.23 s (0.87 to 1.52), share under 2 s 6 % (20 to 53 %), share over 4 s 50 % (20 to 26 %), payoff mean visible shot time 3.00 s (0.93 to 2.98), payoff shots 6.37 s (1.57 to 5.37).
- Events and captions: character/prop/FX events 1.25 per s (1.49 to 1.78), visual changes 158 per min (169 to 213), caption cards per word 0.68 (0.77 to 0.85), caption dwell mean 0.43 s (0.32 to 0.35) and P90 0.70 s (0.53 to 0.57), joins within 3 f of a phrase start 93 % (22 to 47 %).
- Narration and tail: 3.42 words per s (3.59 to 3.83; locked take), end 0.92 s after the last word starts (0.37 to 0.87).
- Mix and music: mix -14.3 LUFS (-14.1 to -14.0), true peak -3.4 dBTP (-2.1 to -1.7), voice minus music 19.1 dB (14.4 to 18.5), bed level range 5.65 dB (7.8 to 15.0), ducking 1.4 dB (-0.3 to 0.9), energy under 250 Hz 42 % (56 to 69 %), percussive to harmonic 0.32 (0.51 to 1.42). Key (F major against 4 confirmed minor beds) and tempo (120 against method-1 92 to 100) stay listed as outside, but both Rick ranges are [uncertain].
- Look: set surface detail 11 (75 to 142), torso 1.19 to 1.69 head widths (0.72 to 1.05), visible legs 0.11 to 0.17 (0.93 to 1.31).
The Black Friday thread reports its round-5 plan already targets these (21 shots, a D minor bed about 16 dB under with a 13 dB swing); that is its plan, not a measurement.
