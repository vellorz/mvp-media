# Measuring definitions v2 (written 2026-11-19 06:40 UTC, BEFORE any v2 measurement)

Owner standard: every field needs at least 99 % agreement between two independent, blind measurements (separate frame/audio extraction, separate code). Tolerances below are fixed now and are not changed after results are seen. A tool is used only after it passes the known-answer set. "Unreadable" / "no stable tempo" count only when both measurers reach them on their own under these rules. Nothing is measured by eye or from memory.

Known-answer sets (truth held by the orchestrator only):
- Outline: /root/known/outline/known_outline.mp4 (100 synthetic heads, one per 3 frames; items.json gives item, 0-based frame index, approximate head centre). Pass = at least 99 of 100 within +/-1.0 px of the true ink width.
- Tempo/key: /root/known/tempo/kt00_bf_bed.wav (our own bed) and kt01..kt08.wav. Pass = all 9 tempos within +/-1.0 % (exact double or half allowed but must be said), all 9 key signatures right, all 9 tonics right.
- Listening: our bed and its separately rendered layers (instrument presence known from source code) and the earshot sound bank (effect type known by id).

## 1. Head outline width
- Field: width in px (at 1080 px frame width) of the plain ink line that bounds the head's skin fill, and the same as % of the skin-fill width.
- Items: the registered list /root/work/v2/outline_items.json (every shot of #21 to #25 that has a boxed head: video, shot, 1-based frame, approximate head centre). Each measurer extracts its own frames and finds its own fill; no boxes are shared.
- Scans: at least 72 radial scans from inside the skin fill outward along the local normal, placed on the real fill edge, on a crop upsampled at least 4x. Width of a scan = distance between the two half-level crossings of the dark run next to the fill (half level = midpoint between fill luma and the run's darkest luma), in source px to 0.25 px.
- A scan is dropped if: contrast (fill minus darkest) under 50 luma levels; darkest above 0.55 x fill luma; it lies in the chin sector (normal within 40 degrees of straight down); it lies in the caption band; the dark run is longer than 25 % of the fill width (merged with hair, hat or a dark background).
- What lies beyond the dark run is NOT tested.
- Head value = LOWEST MODE of the kept scan widths: smooth the widths with a 0.75 px Gaussian kernel, take the lowest-width mode that has at least 8 scans within +/-1.5 px of it and at least 15 % of the kept scans; the value is the median of those scans. Rationale: hair, hats and collars only ever make a scan wider, so the thinnest well-populated cluster is the ink line itself.
- Status: "too small" if the fill is narrower than 60 px; "unreadable" if no mode qualifies; else numeric.
- Agreement per item: same status class, and for numeric items both values within +/-1.0 px.

## 2. Tempo
- Audio: each measurer prepares its own percussive/low signal from the video's audio (for example drum and bass stems from a source separator, or harmonic-percussive split, or a band-limited onset signal). Speech must be removed or shown not to drive the result.
- Estimators: at least two different families on an onset envelope with hop 5 ms or finer and sub-bin interpolation (for example comb/fold score and tempogram or autocorrelation), range 60 to 180 BPM.
- Reported: (a) primary tempo T; (b) every other candidate at 0.85 or more of the best strength, with its ratio to T; (c) stability: T re-estimated in 12 s windows every 4 s, searched within +/-6 % of T; "stable" when at least 75 % of windows land within +/-1.5 % of T.
- "No stable tempo" = the estimator families do not agree with each other (not within 1.5 %, and not an exact double/half) AND no candidate passes the stability test.
- Agreement per stem: same class (tempo or no stable tempo); primary tempos within +/-1.5 %, exact double/half allowed and stated (this is the earlier strict definition, unchanged). A 2:3 or 3:4 relation is NOT agreement.

## 3. Key
- Reported: key signature (the 7 pitch classes, named as a relative pair, for example "F major / D minor"), tonal centre (tonic pitch class), and mode.
- Method is free but must use the harmonic content (not drums or speech) and must pass the known-answer set, which contains relative major/minor pairs on purpose.
- Agreement per stem: same signature AND same tonic. If a measurer's tool cannot pass the tonic test on the known answers, tonic and mode are reported [uncertain] and only the signature is a verified field.

## 4. Listening fields (genre, instruments, SFX types)
- Tool: earshot (CLAP + AudioSet tagger, local, CPU). Its own documentation calls genre and mood "unvalidated hints"; they are reported as hints only unless they pass the known-answer set.
- Instrument presence: a fixed question list, asked the same way of every stem: kick drum, snare or clap, hi-hat or shaker, sub or bass line, plucked string, mallet or bell, piano or keys, synth pad, synth lead, strings, brass, woodwind or flute, electric guitar, choir or vocal pad. A question is used only if it gives the right yes/no on every known-answer item (layers present and absent).
- SFX type per event: one of whoosh/swish, impact/thud, pop/click, riser/sweep, bell/ding, foley (cloth, steps, objects), voice/crowd, ambience, other. Used only if the tool types at least 99 % of the known bank sounds correctly in those classes; otherwise reported at the coarser level that does pass.
- Agreement per item: same yes/no, or same class.

## 5. Sampling for the blind check
Outline: every registered item. Tempo and key: every stem (7 references and our video). Listening: every stem for instrument presence; every detected SFX event for type, or at least 100 events spread over the videos.

## Amendment v2.1 to section 1 (2026-11-19 07:05 UTC; made after the first known-answer run, 65 of 100, and BEFORE any real item was measured)
Reason: the known-answer set showed two defects of the v2 rule itself. (a) One half level cannot close an ink line that sits on a background darker than that level, so every such head came back unreadable. (b) The lowest mode locks onto any thin dark line that touches the fill (a hat band) when the real ink line is thicker.
Changes, replacing the matching v2 sentences:
- Two half levels. Inner crossing = midpoint between fill luma and the run's darkest luma. Outer crossing = midpoint between the run's darkest luma and the FAR LEVEL, where the far level is the luma of the first plateau after the dark run (first stretch of at least 2 px where luma stops rising; median of the next 3 px).
- A scan is "merged" and dropped when the far level is less than 12 luma levels above the run's darkest luma, or when no plateau is reached within 25 % of the fill width.
- Head value = DOMINANT MODE: same kernel and the same floor (at least 8 scans and at least 15 % of kept scans within +/-1.5 px), but take the mode with the MOST scans (ties: the lower width).
Everything else in section 1 is unchanged, including the +/-1.0 px tolerance and the 99 of 100 pass mark.

## Amendment v2.2 to section 1 (2026-11-19 07:20 UTC; after the second known-answer run, 96 of 100, still BEFORE any real item was measured)
Reason: the 4 misses were (a) a hat-band line with more scans than the visible ink (3 items) and (b) hair in the ink colour covering more of the edge than the bare ink (1 item). Headwear sits on the top of a head, and hair can only make a scan wider.
Changes:
- Scan region: only the LOWER SIDE ARCS are used. A scan is kept for the head value only when its outward normal points between horizontal and 50 degrees below horizontal, on the left or on the right side (so the top half and the chin sector are both out).
- Head value = LOWEST MODE again (lowest-width mode with at least 8 scans and at least 15 % of the kept scans within +/-1.5 px; value = median of those scans), on the two-half-level widths of v2.1. The merged rule of v2.1 stays.
Unchanged: tolerance +/-1.0 px, pass mark 99 of 100, status rules.

## Record of tempo/key method 1 (2026-11-19 07:45 UTC) and method 2 definition (written before method 2 is measured)
Method 1 result (section 2 and 3 as first written): both tools passed the clean known answers 9 of 9 on tempo, signature and tonic. On the 8 videos they agreed on tempo class and value for 5 of 8 (62.5 %) and on key signature for 6 of 8: FAIL. A harder known-answer set was then built (/root/known/tempo2/kv00..kv08: the same tracks under a real narration at 14.5 to 18 dB with level rides and noise effects). Tool A (Demucs stems) passed it 9 of 9 on tempo, signature and tonic; tool B (no separator) passed tempo 9 of 9 but key signature only 7 of 9 and tonic 3 of 9. Lesson: known answers must contain a voice at the real level.

Method 2 (replaces sections 2 and 3 for the next run; tolerances unchanged):
- LOOP PERIOD P (new verified field). Beds are loops. P = the lag in 2 to 26 s at which the music (voice removed or suppressed) repeats: peak of the mean frame-to-frame similarity of a spectral feature against lag, after removing the slow trend. Report the smallest lag P0 whose peak is at least 0.6 of the highest peak and of which the highest-peak lag is a whole multiple (within 1 %). "No loop" if the highest peak is under 3 times the median absolute level of the detrended curve. Agreement: both "no loop", or P0 values equal within 0.5 % after allowing a factor of exactly 2.
- TEMPO from the loop. Candidates T = n x 60 / P0 for n in 4, 6, 8, 12, 16, 24, 32, 48 that fall in 60 to 180 BPM. Each measurer scores the candidates with its own validated onset-comb estimator (on its own percussive/low signal) evaluated ONLY at the candidate tempos. Primary T = best score. If a candidate that is not an exact double/half of T scores 0.85 or more of the best, the class is "ambiguous pulse" and both tempos are reported as an unordered pair. Classes: "tempo", "ambiguous pulse", "no loop".
- Agreement per stem: same class; tempo within 1.5 % (exact double/half allowed and stated); for "ambiguous pulse" the same pair.
- KEY. As section 3, but a tool counts only if it passes BOTH known-answer sets (kt and kv). Signature and tonic are separate verified fields. A tonic is reported as verified for a video only when both measurers give it; otherwise [uncertain].
- Known-answer pass for method 2: on all 18 files (kt00..08, kv00..08) loop tempo within 1.0 % (double/half allowed, stated), class "tempo", signature right, tonic right.

## Amendment v2.3 to section 1 (2026-11-19 09:00 UTC)
What happened: measurer A ran the 71 real heads with frozen v2.2 and reported that the values (1.25 to 3.5 px on almost every head) are NOT the ink line. Checked by the orchestrator on raw pixel rows (#23 shot 5): the reference videos carry a sharpening halo, a 1 to 2 px undershoot (luma 0 to 14) at each edge of the ink, while the ink body sits near luma 30 for about 18 px. The v2.1 "darkest luma" locked onto the undershoot. The first known-answer set had no sharpening halo, so it could not catch this. All v2.2 real values are VOID and are not used anywhere.
Changes:
- New known-answer set /root/known/outline2/known_outline2.mp4 + items.json (100 new heads, with sharpening halos of random strength, white and coloured skins). It replaces the first set. Pass mark unchanged: 99 of 100 within +/-1.0 px.
- INK LEVEL replaces "darkest luma" everywhere in section 1 and v2.1: the ink level of a scan is the MEDIAN luma of its dark run (the contiguous samples below the inner half level), found by iteration (start from the minimum, recompute the half level from the median until stable). Undershoot and overshoot samples at edges therefore do not set any level. Fill luma is likewise the median of the fill samples 2 to 6 px inside the edge (not the samples next to the edge).
- Far plateau: the first stretch of at least 2 px, after the dark run, whose level is at least 12 luma levels above the ink level and which has stopped rising. A step inside the dark run that is less than 12 levels above the ink level is part of the ink.
Unchanged: scan region (lower side arcs), lowest mode, merged rule, status rules, tolerance, pass mark.
