# Music and sound: findings and spec (Rick's 5 newest + 2 originals vs Black Friday round 3)

> **THE THREE CORE FINDINGS (owner: must be stated in every document; re-confirmed against the source tables on 2026-11-19).** BF = our Black Friday test video, round 3. Rick = his 5 newest videos, #21 to #25.
> 1. **SCENE TIME.** Our average shot length is fine (3.65 s; Rick 2.65 to 4.54 s). The shape is wrong: 6 % of our shots are under 2 s (Rick 20 to 53 %) and 50 % are over 4 s (Rick 20 to 26 %). Our ending is slow on both measures: a shot is visible for 3.00 s on average during the last sentence (Rick 0.93 to 2.98 s), and shots that start in the payoff average 6.37 s (Rick 1.57 to 5.37 s; 4 of 5 videos at 1.6 to 2.4 s). [Corrected 2026-11-19: an earlier summary line paired our 6.4 s with Rick's 0.9 to 3.0 s, which are two different measures.]
> 2. **MUSIC.** Rick's bed sits 14 to 18 dB under the voice (mean gap 14.4 to 18.5 dB) and swings 8 to 15 dB with the story (level range 7.8 to 15.0 dB). Ours is 19.1 dB under and flat (5.65 dB). The old rule "constant, about 20 dB under" was our measuring error and is superseded. Key: two independent tools that pass known-answer tests confirm a minor key for 4 of 7 Rick videos (#21 E minor, #22 D minor, #23 D minor, #10 D minor); the other 3 are not confirmed either way and none is confirmed major; ours is F major. [Corrected 2026-11-19: "minor key" was first stated for all of them from one tool.]
> 3. **SETS AND BODIES.** Rick's newest sets carry little edge ink (thin lines, median 2 px, in the surface's own dark colour, on some edges in about 8 of 20 frames; ours measured 7 px). The drawn feel is painted surface detail, where ours has 5 to 13 times less (Laplacian variance: ours 11; Rick 75 to 142 depending on the measurer). His torsos are short and round on long legs (torso 0.72 to 1.05 head widths, legs 0.93 to 1.31); ours are long coats on stubs (torso 1.19 to 1.69, legs 0.11 to 0.17).
>
> Everything else from the research (cutting, captions, mix, poses, FX, script) is in the sections below and in `research/rick-style-spec/new-analysis/`. Verification status of every field: `new-analysis/VERIFICATION_v2_2026-11-19.md`.

Date: 2026-11-19. Author: orchestrator (merge of agent measurements). Reference use only: this file describes attributes and levels. It contains no melodies, no samples and no names of songs. Nothing here may be used to reproduce Rick's music.

How it was measured (same code for all 8 videos): stems from rea-video (`stems/vocals.wav`, `stems/music.wav`; music.wav = original minus vocals, so it holds music AND sound effects), then `_tools/audio.py` (pyloudnorm BS.1770, ffmpeg ebur128, librosa) and `_tools/tempo_fine.py`. Per-video numbers: `<video>/audio.json`. Cross-video tables: `COMPARISON_scene-time-and-audio.md` sections 7 to 11. Independent re-measurement of loudness, gap, key and level range by a second agent on all 8 videos: all agree (see each `verification.md`).

Limits you must keep in mind:
- No agent can listen. Genre, instruments and "feel" are inferred from numbers and are tagged [uncertain].
- Music and SFX share one stem. A level rise can be music, an SFX hit, or both. Where a rise lasts 2 s or more it is treated as a music/bed move; single hits are treated as SFX. [uncertain]
- Stem separation leaks a little. Absolute music LUFS can be off by about 1 dB; differences between videos measured the same way are reliable.

## 1. The owner's hunch, tested

Hunch: "our music lacks Rick's engaging quality." Result: supported by 6 measured differences. None of them is "louder everywhere".

| # | What | Rick newest 5 | Rick originals #10, #14 | BF round 3 | Evidence |
|---|---|---|---|---|---|
| 1 | Bed is closer to the voice on average (VO minus music, dB) | 14.4 to 18.5, mean 15.8 | 15.9, 16.3 | 19.1 | audio.json `music_to_vo_gap_dB` |
| 2 | Bed MOVES with the story: level range over the video (3 s windows) | 7.8 to 15.0 dB, mean 12.0 | 16.7, 15.5 | 5.65 | `music_level_stability` |
| 3 | At the big story beats the bed comes within 5 to 10 dB of the voice | gap min 5.4, 5.7, 7.3, 9.8 (and 14.3 for #21) | 5.7, 6.1 | 14.2 | gap curves |
| 4 | Mode | minor in all 5 (E minor; D minor; A minor, A minor, D minor with lower confidence) | D minor, D minor | F major | `key` (Krumhansl profile) |
| 5 | Weight: share of stem energy under 250 Hz | 56 to 69 % | 28 %, 67 % | 42 % | `timbre` |
| 5b | Percussive to harmonic energy ratio | 0.51 to 1.42 | 0.18, 0.76 | 0.32 | `timbre` |
| 6 | Sound events tied to words and actions | 11 to 29 labelled hits per video, plus 5 to 8 loud action clusters | similar | 11 events in total | rea-video sound.md, effects stems, BF `sfx_events.json` |

What is NOT different (so do not "fix" it):
- Final loudness: every Rick video is -14.0 or -14.1 LUFS, LRA 2.1 to 2.9 LU, true peak -1.7 to -2.2 dBTP. BF is -14.3 LUFS, true peak -3.4 dBTP. BF leaves about 1.4 dB of peak room unused.
- Ducking: Rick does not duck. Music level in VO gaps minus level under VO is -0.3 to +1.1 dB in all 7 Rick videos, and the VO and music envelopes are uncorrelated (-0.06 to +0.03). BF shows 1.4 dB and correlation -0.18.
- Beat-synced editing: Rick does not cut on the beat. Share of joins within 2 frames of a beat is at chance level in every video (lift 0.6 to 1.1). Caption swaps are at chance too (lift 0.87 to 0.97). The edit follows the story and the voice, not the bed.
- Loop length: Rick's beds loop every 12 to 32 beats (7 to 21 s) [heuristic]. BF loops every 16 beats (8.2 s). Similar.
- Tempo is not the main gap, but ours is at the top of his range (section 3).

### The old guide rule a17 is wrong when measured this way

Guide v1.0 a17 says: "music bed about 20 dB under the VO, constant, no ducking". Measured with separated stems, even the two originals the guide was built on sit at 15.9 and 16.3 dB mean gap, range 15.5 to 16.7 dB, with minimum gaps of 5.7 and 6.1 dB. "No ducking" stands. "Constant" and "20 dB" do not. BF was mixed to the old rule (mix.py: bed about 20 dB under), which is why it measures 19.1 dB and flat.

## 2. How Rick's bed moves (the part ours is missing)

The level changes are slow, hand-made rides that follow story beats. They are not sidechain pumping. Largest step in 0.5 s: 2.8 to 8.4 dB (new 5), BF 3.8.

Level over time, in dB relative to each video's own median music level (one value per second, 3 s windows):

| video | 0-3 s | quiet stretches | rises (time, size, story event) |
|---|---|---|---|
| #24 crash (10.1M) | +2 | -5 to -6 at 5.5-8.5 s (aerial hold), -4 at 22.5-27.5 s, -4 to -5 at 43.5-56.5 s (explanation) | 8.5-13.5 s +4 (crash, counter 7 to 0), 27.5-31.5 s +5 (sheriff rage, axe), 39.5-41.5 s +2, last 1 s back to median on the final crash |
| #22 cart (9.2M) | +2 | -3 to -4 at 9-11 s, 40-43 s, 50-57 s | 24.5-27.5 s +10 (the slap; gap 6.7 dB), 58.5-61.5 s +6 (rockets fire), 63.5 s to end +5 to +8 (explosion chain; still rising at the last frame) |
| #23 mine | +8 to +10 for 3 s (shotgun hook) | -1 to -2 for most of 9-42 s | 6-8 s +9 (gold sparkle), 24-27 s +3, 43-46 s +7 (payout and escape), 53-56 s +9 (explosion) |
| #25 samurai | +2 | -3 to -4 at 4-7 s, 13-15 s, 25-30 s | 17-20 s +4 (gate opens), 31-34 s +7 (sword hits bomb), 39-44 s +6 (swing hits, lightning), last 2 s +8 to +11 (blast) |
| #21 drivers | +3 to +4 | -2 to -3 at 3-10 s, -3 to -4 at 32-41 s | 26-31 s +3 to +4 ("the money" list), 50-54 s +2 |
| #10 bell | +4 | -4 to -5 at 3-6 s | 9-12 s +11, 31-34 s +9, 47-50 s +9 |
| #14 dragon | +1 | -4 to -5 at 8-10 s, 41-44 s | 34-36 s +6, 44-47 s +9, last 3 s +7 to +10 |
| BF round 3 | +4 for 1 s | none | +3 at 13-16 s, +4 at 26-29 s, +2 to +3 at 45-50 s, +3 on the last second |

Pattern (count of videos out of 7):
- Opens above its median for the first 1 to 3 s, with no intro and no fade: 7 of 7 (+1 to +10 dB). Music's first onset is at 0.07 to 0.12 s, and the voice starts at 0.08 to 0.12 s.
- 3 to 5 rises per video, each 2 to 5 s long, each +3 to +11 dB, each on a physical story event (hit, crash, explosion, payout, reveal action): 7 of 7.
- Steps DOWN by 2 to 6 dB under explanation lines and quiet set-ups: 7 of 7.
- Ends rising or at a peak on the final image: 4 of 7 (#22, #25, #14, #23 peaks 5 s before the end then drops for the last line). #24 and #21 end near the median.
- The bed never stops. Share of time more than 12 dB under its own level: 0.6 to 2.3 %. No silences, no breaks, no drops to nothing.

## 3. Attributes of the beds

| attribute | Rick newest 5 | originals | BF round 3 | note |
|---|---|---|---|---|
| Tempo, fine estimate (onset autocorrelation peak; re-measured by a second agent with 3 methods of its own, `VERIFICATION_tempo.md`: 7 of 8 agree within 1.5 %) | #21 98, #23 100, #25 92; #22 75.5 or about 113 (the re-check mildly prefers 75.4); #24 no stable tempo: 86, 118 to 120 and 170 all appear and none is confirmed | #10 99.4 (a 2:3 reading of 66.6 also fits), #14 97 | 120.0 (true value 120; the re-check read 119.7) | 5 of 7 Rick beds sit in 92 to 100 BPM. #22 and #24 are [uncertain]. |
| Tempo changes | none found | none | none | per-10 s readings wobble by one estimator bin only |
| Beat regularity (std of inter-beat interval) | 32 to 40 ms | 39, 43 ms | 13 ms | [uncertain]: part of Rick's spread may be the beat tracker reacting to SFX in the stem. It still says ours is perfectly grid-locked and his is not. |
| Key / mode | all minor | both D minor | F major | key name is [uncertain] for #22, #23, #25; the minor mode is the consistent finding |
| Energy under 60 Hz | 5 to 23 % | 5, 24 % | 7 % | |
| Energy 60 to 250 Hz | 37 to 54 % | 23, 43 % | 35 % | |
| Energy 250 Hz to 1 kHz | 24 to 38 % | 19, 21 % | 41 % | ours sits in the same band as the voice |
| Energy above 4 kHz | 1 to 4 % | 1, 20 % | under 1 % | Rick's beds are dark; nothing bright or screechy |
| Percussive : harmonic | 0.51 to 1.42 | 0.18, 0.76 | 0.32 | ours is mostly sustained tones, his has a clear pulse |
| Onsets per second | 2.8 to 4.3 | 3.5, 3.6 | 4.6 | ours is busier, not sparser |
| Genre | [uncertain] dark, low-register, minor-key pulse underscore ("tense comedy / heist" family) | [uncertain] | bright major-key mallet and pluck loop | by attributes only; nobody listened |
| Instrumentation | [uncertain]; cannot be measured. Guide v1.0 says "plucked bed"; the new numbers neither confirm nor refute plucks, but they show the weight is in the bass register | | mallet, pluck, sub, soft kick, garage hats, pad (music.py) | |

Why the bed can sit closer to the voice without hurting clarity: 56 to 69 % of its energy is below 250 Hz and only 4 to 14 % is in the 1 to 4 kHz speech-clarity band (BF: 16 %). It is loud where the voice is not.

## 4. Sound effects

- Two layers. (a) Small word-pop sounds (rea-video labels them ding, pop, click; labels are the tool's, not checked by ear): 29 in #21 (4.7 per 10 s), 29 in #23. They sit near caption swaps only slightly above chance (45 % within 2 frames, chance 38 %) and almost never on joins (3 %). (b) Diegetic action sounds on picture events (door, crash, snap, blast): 5 to 8 loud clusters per video. In #25, 13 of the 20 loudest SFX peaks match a frame-level picture event within about 3 frames.
- SFX follow picture events and words. They do not mark joins: 1 of 12 joins in #25 and 1 of 19 in #21 has an SFX within 2 to 3 frames.
- Density is uneven on purpose: clusters on lists and action (9 hits in 8 s in #21's money list), none during quiet dialogue stretches (0 hits for 7.4 s in #21).
- Hits never stack: closest pair 0.5 s apart; most are 0.6 to 1.5 s apart.
- Whoosh on a join: rare. Noise-burst candidates: 0 to 2 per video [heuristic].
- Low impacts: the detector failed (returned 0 everywhere, including on visible explosions), so "impacts" is n/a, not zero.
- BF round 3 has 11 events in 58 s (1.9 per 10 s), all soft. That is inside Rick's range for action SFX, but it has no word-pop layer at all.

Owner rule 192 stays in force (sparse, soft, low-passed SFX at least 8 LU under the VO; no screech). Rick's data agrees with it: under 4 % of his stem energy is above 4 kHz.

## 5. Diagnosis: why our track feels less engaging

1. It is flat. Our bed moves 5.65 dB over the whole video; Rick's moves 8 to 15 dB. Nothing in our mix tells the ear "this moment matters".
2. It is far away. 19.1 dB under the voice on average and never closer than 14.2 dB. Rick's is 15.8 dB on average and reaches 5 to 10 dB at the big beats.
3. It is in a happy major key. All 7 Rick beds are minor. A story about chaos, thieves and a name everyone hated is scored with a cheerful loop.
4. It has no weight and no pulse. 42 % of energy under 250 Hz (Rick 56 to 69 %) and percussive ratio 0.32 (Rick 0.5 to 1.4). Its energy sits at 250 Hz to 1 kHz, where it competes with the voice instead of supporting it.
5. It is machine-rigid: every beat on the grid (13 ms spread), one 8.2 s loop, constant level.
6. The picture and the sound do not answer each other often enough: 11 sound events against Rick's 29 word-pops plus action clusters.
7. The payoff does not lift. Rick's last 3 to 5 s sit +5 to +11 dB above median in 4 of 7 videos. Ours rises 3 dB on the final second only.

## 6. Music spec for our videos (hard targets)

Measure every mix with `_tools/audio.py` on rea-video stems before delivery. All ranges are Rick's measured min to max unless marked.

Mix
- M1. Final mix -14.0 LUFS plus or minus 0.2. True peak -1.7 to -2.2 dBTP. LRA 2.1 to 2.9 LU.
- M2. VO stem -14.2 to -14.4 LUFS.
- M3. Music+SFX stem -27.5 to -29.5 LUFS integrated (BF now: -33.0).
- M4. VO minus music gap: mean 14.5 to 17 dB. Median 14 to 17.5 dB.
- M5. Level range of the bed across the video (3 s windows): 11 to 15 dB. Standard deviation 3.0 to 3.5 dB. (BF now: 5.65 and 1.38.)
- M6. Closest approach to the voice: 6 to 10 dB, for 2 to 4 s, only on a physical story event. Never closer than 5.5 dB. Farthest: 19 to 22 dB under explanation lines.
- M7. No sidechain ducking. Music level in VO gaps minus level under VO must stay within plus or minus 1.2 dB.
- M8. Largest level step in any 0.5 s: 8 dB. Rides take 0.5 to 1.5 s to reach their peak.
- M9. The bed never stops and never falls more than 12 dB under its own median for more than 2.5 % of the video.

Structure map (fit to the script; times scale with video length)
- S1. 0.0 s: music starts on frame 1 to 3, no intro, no fade longer than 0.5 s. First 1 to 3 s at +2 to +6 dB over the video's median bed level (hook lift), then settle.
- S2. Set-up and explanation lines: bed at median to -4 dB.
- S3. 3 to 5 rises of +4 to +10 dB, 2 to 5 s each. Each one is tied to one named picture event in the shot list (hit, crash, crowd surge, reveal action). Write the event and frame next to each rise in the mix sheet.
- S4. A dip of -3 to -5 dB for 2 to 8 s directly before the biggest rise or before the twist line.
- S5. Payoff: last 3 to 5 s at +5 to +10 dB, peak on the final image, track ends with the video (no outro, no tail).
- S6. Loop unit 16 to 32 beats. Add or remove one layer at each rise and dip so the loop is never heard the same way three times in a row. [our rule, from finding 5.5]

Composition brief (original music only, composed by us, never sampled)
- C1. Mode: minor. Default tonal centres to try: D minor, A minor, E minor.
- C2. Tempo: 92 to 100 BPM. Do not use 120. (Whether Rick goes faster for action stories cannot be said: the two action videos, #22 and #24, have no confirmed tempo.)
- C3. Register: 55 to 70 % of energy under 250 Hz, with a real bass line and a low pulse. Sub under 60 Hz 5 to 23 %. Keep 1 to 4 kHz at 4 to 14 % and above 4 kHz under 4 %.
- C4. Pulse: percussive to harmonic ratio 0.5 to 1.4. A clear, dry, low drum or muted-string pulse; no bright hats on top.
- C5. Feel: humanize timing by 10 to 25 ms and vary velocity, so no two bars are identical. Target inter-beat spread 25 to 45 ms as measured by audio.py. [uncertain target, see section 3]
- C6. Mood words: tense, sly, forward-moving, a little comic. Not cheerful, not epic.
- C7. Never bake in or imitate a chart song or Rick's tracks. The owner's taste (melodic house / UK garage, punchy and bass-heavy) is compatible with C1 to C5: keep the bass weight and drop the bright hats.

Hit-to-picture rules
- H1. Do not cut on the beat and do not move cuts to the beat.
- H2. Every rise (S3) peaks within 2 frames of its picture event.
- H3. Action SFX land 0 to 2 frames after the picture event, never before it.
- H4. Word-pop layer: 15 to 30 small, soft, low-passed pops per 60 s, placed on caption swaps of list items, numbers and key nouns. Not on every caption. At least 0.5 s between any two. None during quiet dialogue stretches.
- H5. Action SFX: 5 to 8 clusters per video, one per major physical event. SFX stay at least 8 LU under the VO (rule 192), low-passed, no content that reads as a screech.
- H6. No whoosh on ordinary joins. At most 2 per video, only on a hidden wipe or a crash push.

## 7. Applied to Black Friday (locked VO, 58.4 s)

Proposed level map for the new bed, in dB relative to the bed's median. Times come from the locked word times.

| time s | script | bed | why |
|---|---|---|---|
| 0.0-2.8 | "Cops in Philadelphia hated one shopping day so much," | +4 | S1 hook lift |
| 2.8-5.5 | "they named it after a disaster." | +2 falling to 0 | settle |
| 5.5-9.7 | "the day after Thanksgiving, the whole town rushed downtown at once." | 0 rising to +5 at 7.9 ("rushed") | rise 1: crowd surge |
| 9.7-14.2 | "Shoppers, tourists, and a huge crowd of football fans..." | +3 | keep the surge |
| 14.2-17.4 | "cars froze in the streets, thieves had a field day," | +7 peak at 14.7 ("froze"), +5 at 16.1 ("thieves") | rise 2: chaos peak, gap about 8 to 9 dB |
| 17.4-19.4 | "and not one cop got the day off." | -3 | S4 dip before the title |
| 19.4-21.5 | "So they called it Black Friday." | +6 on 20.5 ("Black") | rise 3: the name lands |
| 21.5-28.2 | store owners hated it; "Big Friday" | -2 to -4 | explanation |
| 28.2-31.0 | "Big Friday. Nobody said it, not once." | -5, thinnest layer set | comic flop: the bed steps back |
| 31.0-37.2 | "the cops said Black Friday louder, the papers printed it bigger, and the name spread from town to town." | +2, +4, +6 in three steps (32.2, 34.0, 35.6) | rise 4: three-step build that mirrors the three clauses |
| 37.2-45.1 | 1981, the ledger story | -3 | explanation |
| 45.1-49.3 | "the books at last went from red to black." | +3 on 48.4 to 48.8 ("red to black") | small lift |
| 49.3-52.0 | "Nice story, it just wasn't where the name came from." | -5 | S4 dip before the payoff |
| 52.0-58.4 | "But it worked so well ... we all show up on purpose." | +3 rising to +8 at 57.5 ("purpose"), end on the last frame | S5 payoff lift |

Expected result if built to this map: level range about 13 dB, gap mean about 16 dB, gap min about 8 dB, which sits inside M4 to M6.

Other BF audio changes: recompose in a minor key at 92 to 100 BPM with a bass line and low pulse (C1 to C5); add the word-pop layer (H4) on "Shoppers, / tourists, / football fans", "1961", "Big Friday", "louder / bigger / town to town", "1981", "red / black"; keep the 11 action SFX and check each against H3; raise the final true peak to about -2 dBTP (M1).

## 8. Open [uncertain] items

- Genre and instruments of every Rick bed (no listening).
- Tempo of #22 (75.5 or about 113 BPM) and #24 (no stable tempo found by two independent agents).
- Key names for #22, #23, #25 (mode minor is consistent; the exact tonic is not).
- Whether a given short level peak is music or an SFX hit (one shared stem).
- The beat-regularity gap (finding 5.5) may partly come from SFX in the stem.
- Low impacts: detector unreliable, treated as n/a.
- #10 and #14 music stems both measure -28.58 LUFS. A second agent confirmed the files are different audio (waveform correlation -0.002) and that the separator applies no gain, so the equality is real and probably comes from a fixed mix template [uncertain cause].
- Word-pop SFX counts come from rea-video's labels; type names (ding, pop) are the tool's guess.

## 9. Errata and status after the 99 % verification run (2026-11-19; appended, sections 1 to 8 unchanged apart from the block under the title)

Where this section disagrees with sections 1 to 8, this section wins. Record: `VERIFICATION_v2_2026-11-19.md`.

| where | old | new (2026-11-19) | why |
|---|---|---|---|
| section 1 row 4, section 3 "Key / mode", 5.3 "All 7 Rick beds are minor", C1 | minor in every Rick bed | minor confirmed by two validated tools for 4 of 7: #21 E minor, #22 D minor, #23 D minor, #10 D minor. #24, #25, #14 unconfirmed. None confirmed major. Ours: F major, confirmed | the Krumhansl tool confuses a minor key with its related major on known answers. Two tools that pass 18 of 18 known answers under a narrator agree on signature for 6 of 8 videos and on tonic for 5 of 8: under 99 %, so the field is [uncertain] apart from the four listed |
| section 3 tempo row, C2 "92 to 100 BPM. Do not use 120" | a hard target | guidance, [uncertain], not a hard check. Method 1 values stand as the best available (below) | three methods: 7 of 8, 5 of 8, 4 of 8 videos agree |
| section 3, new row | not stated | the beds are short loops. Two-tool loop lengths: #21 9.82 s, #22 6.35 s, #23 9.60 s, #10 7.20 s, #14 4.96 s; ours 8.00 s (true). #24 about 11.04 s and #25 about 10.45 s from one tool. Field agreement 6 of 8: [uncertain] | found by lag self-similarity in method 2 |
| section 8, genre and instruments | "no listening" | three listening routes tried, none passes its known answers; still [uncertain] | see below |

Unchanged and verified (66 of 66 values): mean voice-to-music gap 14.4 to 18.5 dB (ours 19.1), bed level range 7.8 to 15.0 dB (ours 5.65), no ducking, lifted open and end, mix -14.0 to -14.1 LUFS, true peak. The spec items M, S and H that rest on these stand. C1 becomes "default to minor; never a bright major loop", C2 becomes guidance.

Method 1 values, kept at the owner's request (highest agreement of the three methods, still under 99 %, so [uncertain] and not rules):
- Head outline width (ring scans, 17 of 18 heads = 94.4 %): medium shots 7 to 12 px, wide shots 4 to 5 px, close-ups 12 to 18 px (n = 2) at 1080 px frame width; 2 to 3.5 % of head width. Later methods (two tools, 48 heads): about 2.5 % of the head's skin-fill width (3 px small, 6 to 7 px medium, 10 to 11 px close). Working guidance: 2.5 to 3.5 % of head width, never under 2 %.
- Tempo (beat tracking on the music stem, 7 of 8 videos = 87.5 %): #21 98.0 BPM, #22 75.6 (or about 113), #23 99.9, #24 86.1 (not corroborated), #25 92.0, #10 99.4, #14 97.3; ours 120.1. Later two-tool values: #23 100.0, #14 96.8, #10 66.7 (the same 7.2 s loop counted as 8 beats instead of 12), ours 120.0. Working guidance: 92 to 100 BPM, not 120.

Listening: the owner proposed github.com/Leonxlnx/earshot. It was reviewed before install (safe: local, pinned weights, nothing uploaded) and tested on known answers. Route 1 (earshot): 0 of 8 instrument questions pass in a full mix; SFX type 58.7 % clean, 23.8 % under music; its tempo and key also fail. Route 2 (Demucs 6 stems plus measurements plus earshot on stems): 1 of 14 questions passes (choir, weak); SFX 60.5 % clean, 14.1 % under music. Route 3 (music taggers on real labelled music under a narrator): still running when this text was written; its result is in `research/rick-style-spec/new-analysis/VERIFICATION_v2_2026-11-19.md`, Addendum B. Nothing from it is used unless it passes its known answers.

Consequence for composing: specify a bed by what is measured (level map over the story, 11 to 15 dB swing, 55 to 70 % of energy under 250 Hz, percussive to harmonic 0.5 to 1.4, a loop of about 5 to 10 s) and by the owner's taste rules. Original composition only; describe by attributes; never reproduce a Rick melody.

## Revision 2026-11-26 (append only; thread "Fold Gemini transition findings into render docs"; rules 394-396)
- H3 RETIRED. New: SFX peaks land -130 to +150 ms around the event, 43-47 % before it; whip and portal whooshes lead peak camera speed by 20-180 ms; dissolve arrival pops +15 to +200 ms; impacts on contact 0-2 f after (rule 394). [MEASURED by Gemini, 01-19, n = 521; split INFERRED]
- H6 RETIRED. New: a whoosh (layered with foley or impact where something hits) on every whip >35 px/f, crane dive and portal; expect 6-14+ per video, 8-25 transient peaks per minute (rule 395). Rules 192 and 342 still apply.
- Loudness: -14.0 to -15.1 LUFS, LRA 1.7-2.3 LU, VO about -15.3 dBFS (396).
- NOT adopted, owner decision pending: Gemini reads a bed swing of about 7.6 dB across speech pauses and deliberate 4-15 dB dips before twists (#06 59.9 s, #09 16.9 s, #12 13.3 s, #15 40.2 s). This conflicts with the owner's standing brief "smooth constant bed, no pumping" and rule 342, which win until he decides. Gemini's pause-window bed (-24.5 dBFS, about 9 dB under VO) and our stem estimate (14-19 dB under) are different measures; the bed level target is unchanged.

## Owner decision 2026-11-26 2:15 AM CT
Both pending items APPROVED: story bed dips and swing (rule 396a) and setting-matched instruments (rule 396b). These replace the "NOT adopted" line above.
