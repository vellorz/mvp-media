# Verification run v2 (2026-11-19): head outline, tempo, key, listening

Owner standard for this run: every measured field needs at least 99 % agreement between two independent, blind measurements (separate frames or audio, separate code); every tool must first pass a known-answer set; definitions and tolerances are written before measuring; nothing unverified enters a guide, rule or plan except tagged [uncertain].

Definitions (with every amendment and its reason, time-stamped): `_agent-prompts/definitions_v2_2026-11-19.md`.
Evidence (frozen tools with sha256, known-answer answers, results): `v2_2026-11-19/`. Known-answer generators, truths and scorers: `v2_2026-11-19/known_answer_sets/`.
Reference use only: no footage, characters, lines or music copied; music described by attributes.

## 0. Result in one table

| field | known-answer test | blind agreement on the videos | verdict |
|---|---|---|---|
| Three core findings (shot-length shape, bed level and swing, sets and bodies) | re-checked against source files, see section 1 | first run: pacing 141/141, loudness, gap and level range 66/66; sets and bodies re-measured by a second agent (19 of 23 claims confirmed, corrections applied) | STAND, with two wording corrections (payoff measure, minor key) |
| Bed loop length (new field) | A 18/18; B 17/18 on tempo, loop found 18/18 | 6 of 8 within 0.5 % (5 of 7 references plus our video) | NOT at 99 %. Two-tool values for #21, #22, #23, #10, #14 and ours |
| Tempo | method 1: A 9/9, B 9/9 (clean set); method 2: A 18/18, B 17/18 | method 0 (first run): 7 of 8; method 1: 5 of 8; method 2: 4 of 8 | FAILED three methods. Two-tool tempos only for #23 (100.0 BPM), #14 (96.8), ours (120.0) |
| Key signature | A 18/18, B 18/18 (with narration) | 6 of 8 (75 %) | NOT at 99 %. Two-tool signatures for #21, #22, #23, #24, #10 and ours |
| Tonic and mode | A 18/18, B 18/18 | 5 of 8 | NOT at 99 %. Two-tool result: #21 E minor, #22 D minor, #23 D minor, #10 D minor, ours F major |
| Head outline width | set 1: A 99/100, B 100/100 (set had no sharpening halo, results void); set 2 with halos: A 98/100, B 98/100 (pass mark 99) | method 0 (ring, first run): 17/18 = 94.4 %; v2.2: void; v2.3: 55 of 71 = 77.5 % | FAILED three methods. On the 48 heads where both tools agree: 2.5 % of head fill width |
| Instruments in the bed | earshot: 0 of 8 testable questions pass; stems plus measurements: 1 of 14 (choir, weak) | not run (no validated tool) | FAILED two routes, third route in section 5 |
| SFX type | earshot 9 classes: 58.7 % clean, 23.8 % under music; 3 measured classes: 60.5 % clean, 14.1 % under music | not run | FAILED |
| Genre, mood | earshot calls them "unvalidated hints"; no known-answer pass | not run | hints only, [uncertain] |

Plain reading: the standard exposed that four of the audio-visual fields cannot be read by any tool we have at 99 %. They stay [uncertain] and are not rules. What did pass, and what changed in the documents, is listed in section 6.

## 1. The three core findings, re-confirmed against their source files

Source for 1 and 2: `COMPARISON_scene-time-and-audio.md` (generated tables). Source for 3: `PRIORITY-AB_sets-and-bodies_rick-vs-bf.md` and `PRIORITY-AB_verification.md`.

1. SCENE TIME. Mean shot length: ours 3.65 s; Rick's 5 newest 2.65 to 4.54 s (fine). Share of shots under 2 s: ours 0.06; Rick 0.20 to 0.53 (row 25). Share over 4 s: ours 0.50; Rick 0.20 to 0.26 (row 26). Payoff, CORRECTED: the earlier sentence "our payoff shot runs 6.4 s (Rick 0.9 to 3.0 s)" mixed two rows. Row 46, mean time a shot is visible during the last sentence: ours 3.00 s, Rick 0.93 to 2.98 s. Row 47, average length of shots that start in the payoff: ours 6.37 s, Rick 1.57 to 5.37 s (4 of 5 at 1.57 to 2.40 s). Both rows say the same thing: our ending is slow. Rule 233 and the retime plan already use row 46.
2. MUSIC. Mean voice-to-music gap: Rick 14.44 to 18.48 dB, ours 19.10 (row 126). Music level range: Rick 7.75 to 15.01 dB, ours 5.65 (row 132). The v1.0 rule "constant, about 20 dB under" stays superseded. Key, CORRECTED: "minor key" was stated for all Rick videos from one tool. That tool type fails known answers on relative major/minor pairs. With two tools that pass the known answers under narration, minor is confirmed for 4 of 7 references (#21 E minor, #22 D minor, #23 D minor, #10 D minor); #24, #25 and #14 are not confirmed either way; none is confirmed major. Ours is F major (known from source, both tools right).
3. SETS AND BODIES. Painted surface detail (Laplacian variance): study Rick 142, ours 11 (13 times); second measurer Rick 74.6, ours 11.05 (6.8 times; 4.9 times on non-blank patches). So "5 to 13 times less" covers both measurements; our value is exact in both, Rick's absolute value differs by about 2 times between the two measurers, so rule 249's threshold (75) is the lower, safer of the two. Set-edge ink: thin (median 2 px), coloured lines on some set edges in 8 of 20 frames (all 4 frames of #22, none of #24); ours measured 7 px median. "Little edge ink" is right as a direction; "none" would be wrong. Bodies: Rick torso 0.72 to 1.05 head widths (median 0.89), legs 0.93 to 1.31; ours torso 1.19 to 1.69, legs 0.11 to 0.17 (confirmed by the second measurer).

## 2. Head outline width

Method 0 (first run, 72-scan ring): 17 of 18 = 94.4 %, 3 of 9 "ok" heads contaminated by hair or wall.

Method v2 to v2.2 (two half levels, lower side arcs, lowest mode): passed known set 1 (A 99, B 100 of 100). On the 71 real heads BOTH measurers, independently, reported that nearly every value was 1.25 to 3.5 px and was not the ink line. Cause, checked on raw pixel rows (#23 shot 5, frame 525): the reference videos carry a sharpening halo, a 1 to 2 px undershoot (luma 0 to 14) at each edge of the ink, while the ink body sits near luma 30 for about 18 px. The rule locked onto the undershoot. Known set 1 had no halo. Results void. Lesson: two tools can agree and both be wrong; the known-answer set must contain the artefacts of the real source.

Method v2.3 (ink level = median of the dark run; known set 2 with halos): A 98/100, B 98/100, the same two items missed (a dark background within 12 levels of the ink; ink merged with dark hair on one side). Pass mark is 99, so the tools do not pass. Real heads: same status and within 1.0 px on 55 of 71 = 77.5 %. Where they agree they usually agree to 0.25 px (for example 25.25 and 25.25 px on #21 shot 1). Where they disagree it is the choice of mode on heads with an uneven line or dark masses on the lower sides (2.25 against 14.75 px on #21 shot 15), or a different fill region (signboard, spectacle lens, windscreen).

Why a per-head number is hard: (a) the line is not one width around a head (for example #23 shot 4: about 5 px on one side, about 16 px on the other); (b) hair, hats and collars are drawn in the ink colour and touch the line; (c) sharpening halos.

What two tools agree on [uncertain: field not at 99 %]: on the 48 heads where both tools give the same width (within 1 px) and the same fill (within 5 %), outline width / fill width has median 2.47 %, quartiles 2.25 to 2.98 %, 10th to 90th percentile 2.05 to 3.87 %. By shot size: small heads (fill under 15 % of frame width, n=11) 2.42 %, 3.0 px; medium (15 to 35 %, n=32) 2.68 %, 6.7 px; close (35 % and over, n=5) 2.35 %, 10.9 px. By video the medians are 2.28 to 2.70 %. Some of the thickest agreed values (#21 shot 1, #23 shot 8) are ink plus a dark mass by measurer B's visual check, so the upper tail is contaminated; the median is not affected. This matches v1.0's "2 to 2.5 % of head width" and replaces v1.1's wider ranges as the best estimate. It is still tagged [uncertain].

## 3. Tempo and loop length

Known answers: 9 synthetic beds with known tempo and key (`kt`), and the same under a real narration at 14.5 to 18 dB with level rides and noise effects (`kv`).

- Method 0 (first run, autocorrelation on the music stem): 7 of 8.
- Method 1 (two estimator families plus stability windows; A on Demucs drums and bass, B on its own filters without a separator): both pass the clean known answers 9/9; on the videos they agree on 5 of 8. Under the stability rule most references read "no stable tempo".
- Method 2 (loop length first, tempo only among loop-commensurate candidates): A passes 18/18. B passes 17/18 on tempo (one 3:4 miss), so B's tool is not valid by the pass mark. Videos: tempo class and value agree on 4 of 8.

Loop length is the robust part (A / B, seconds): #21 9.823 / 4.928 (x2), #22 6.349 / 3.175 (x2), #23 9.601 / 9.597, #10 7.199 / 3.602 (x2), #14 4.958 / 2.482 (x2), ours 8.001 / 3.999 (x2; true value 8.000 for 4 bars at 120). #24: 11.039 / 2.752 (x4, outside the allowed factor). #25: 10.451 / 24.82 (no agreement).

Tempo that two tools agree on: #23 100.0 BPM; #14 96.8 BPM; #10 66.7 BPM (the first run read 99.4, which is the 12-beats-per-loop reading of the same 7.2 s loop: a 2:3 ambiguity); ours 120.0. Not agreed: #21 (97.7 or 73.3 from the 9.82 s loop), #22 (75.6 or 113.4 from the 6.35 s loop), #24 (87.0 or 130.4 from an 11.04 s loop), #25 (A only: 91.9 if 16 beats in 10.45 s).

Consequence: v1.1's "92 to 100 BPM in 5 of 7" is verified for 2 references (#23, #14), compatible with 3 more as one of two readings (#21, #10, #25), and not supported for #22 and #24. No reference has a two-tool tempo near 120 (the first run did list 118 to 120 as one candidate for #24, so "never 120" is also [uncertain]). Tag: [uncertain].

## 4. Key

Both tools (A: Demucs bass and other stems; B: open-unmix bass and other stems, loop-folded tonic rule) pass all 18 known answers on signature and tonic. On the videos: signature agrees on 6 of 8 (#21 G major / E minor; #22, #23, #24, #10 and ours F major / D minor), not on #25 and #14. Tonic agrees on #21 E minor, #22 D minor, #23 D minor, #10 D minor, ours F major; not on #24. B itself flags that 6 of its 8 videos read the same signature, which is suspicious. Tag: [uncertain] for everything except the per-video two-tool results listed.

## 5. Listening (genre, instruments, SFX types)

Route 1, earshot (github.com/Leonxlnx/earshot, commit 4ac3d2a, reviewed before install: local CPU models, pinned safetensors weights, network use only to fetch models; its optional upload command was never used). Known answers: our own bed rendered layer by layer (38 items) and its 252-sound bank. Result: it names single layers alone, but in a full mix the melody hides kick, hats and bass, and it gives false yes answers; 0 of 8 testable instrument questions pass. SFX in 9 classes: 58.7 % clean, 23.8 % under music. Its tempo and key (`measure`) also fail (octave errors, relative major/minor). Not used for any field.

Route 2, Demucs 6-stem separation plus measured onsets, levels and CLAP on stems (55 known items): only "choir or vocal pad" passes (on synthetic stand-ins, and it is unstable with speech). Bass 54/55, kick 44/47, the rest lower. SFX as three measured classes: 60.5 % clean, 14.1 % under music. Nothing usable.

Route 3: see the addendum at the end of this file when it is complete.

Unverified hints are kept in `v2_2026-11-19/listenA/hints_unverified.json` (every entry [uncertain]).

## 6. What changes in the documents because of this run

- Stand, verified: shot-length shape, payoff (with the corrected pair of measures), bed level gap and level range, no ducking, mix loudness, sets detail gap, body proportions.
- Corrected: payoff sentence; "minor key" from "all" to "4 of 7 confirmed, none confirmed major"; "92 to 100 BPM" from a finding to [uncertain] with the two-tool list; outline width to "about 2.5 % of head fill width [uncertain]"; loop length added.
- Not a rule until verified: tempo number, key, instruments, genre, SFX types, outline width in px.
- Process rules added: known answers must contain the real source's artefacts (voice level, sharpening); agreement between two tools is not proof without a known-answer pass; write tolerances first.

## Addendum A (2026-11-19): owner decisions and naming

- Owner decision (3:50 AM CT): outline width and tempo are marked [uncertain], no rule; verified findings go into the documents now.
- Owner request (later the same morning): include the method 1 values because that method has the highest agreement. In the table shown to the owner, "method 1" is what this file calls "method 0" (the first run): ring scans for outline width (17 of 18 = 94.4 %) and beat tracking on the music stem for tempo (7 of 8). Those values are now in every document as best available guidance, tagged [uncertain], not as rules.
Method 1 values, kept at the owner's request (highest agreement of the three methods, still under 99 %, so [uncertain] and not rules):
- Head outline width (ring scans, 17 of 18 heads = 94.4 %): medium shots 7 to 12 px, wide shots 4 to 5 px, close-ups 12 to 18 px (n = 2) at 1080 px frame width; 2 to 3.5 % of head width. Later methods (two tools, 48 heads): about 2.5 % of the head's skin-fill width (3 px small, 6 to 7 px medium, 10 to 11 px close). Working guidance: 2.5 to 3.5 % of head width, never under 2 %.
- Tempo (beat tracking on the music stem, 7 of 8 videos = 87.5 %): #21 98.0 BPM, #22 75.6 (or about 113), #23 99.9, #24 86.1 (not corroborated), #25 92.0, #10 99.4, #14 97.3; ours 120.1. Later two-tool values: #23 100.0, #14 96.8, #10 66.7 (the same 7.2 s loop counted as 8 beats instead of 12), ours 120.0. Working guidance: 92 to 100 BPM, not 120.

Listening route 3 was still running when the documents were updated; its result is appended below as Addendum B when complete.

## Addendum B (2026-11-19): listening route 3, result: FAILED

Route 3 = music taggers trained for instrument tagging (Essentia discogs-effnet with the MTG-Jamendo instrument head; the AudioSet AST tagger), tested on real, human-labelled music: OpenMIC-2018 (CC BY 4.0), 350 clips, 16 present and 16 absent per question, our own narrator mixed 16 dB over the music, then Demucs non-vocal stems. Question map, seeds and rules were written before scoring (`v2_2026-11-19/listenA/route3/route3_forms.py`). Tagger and threshold were chosen on one half and scored once on the held-out half. Pass mark 99 %.

| question | clean | under narration (non-vocal stem) |
|---|---|---|
| bass | 58.6 % | 75.9 % |
| plucked string | 97.9 % | 87.2 % |
| mallet | 75.0 % | 65.6 % |
| piano / keys | 90.0 % | 90.0 % |
| strings | 91.2 % | 79.4 % |
| brass | 83.3 % | 76.7 % |
| woodwind / flute | 61.3 % | 48.4 % |
| drum kit | 96.3 % | 92.6 % |
| cymbals | 84.6 % | 96.2 % |
| synthesizer | 90.6 % | 84.4 % |
| sung voice | 80.0 % | 68.0 % |

Best result 96.2 %; no question passes. Kick, snare, hi-hat, pad, synth lead, electric guitar and choir have no matching label and were not testable. Held-out halves are small (20 to 47 clips). Genre and mood heads have no known-answer test and stay hints.

Why all three routes fail: the narrator sits about 15 dB over the bed, separation leaves voice residue and removes part of the music, and the taggers were trained on music without speech. Instruments, genre, mood and SFX types stay [uncertain]. Unverified hints: `v2_2026-11-19/listenA/route3/hints3_unverified.json`. Ways that could settle it: the owner listens to two videos and names what he hears, or a bed without narration is obtained.
