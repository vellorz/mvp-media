# Proposed rules 230+ (from the analysis of Rick's 5 newest videos, 2026-11-19)

> **THE THREE CORE FINDINGS (owner: must be stated in every document; re-confirmed against the source tables on 2026-11-19).** BF = our Black Friday test video, round 3. Rick = his 5 newest videos, #21 to #25.
> 1. **SCENE TIME.** Our average shot length is fine (3.65 s; Rick 2.65 to 4.54 s). The shape is wrong: 6 % of our shots are under 2 s (Rick 20 to 53 %) and 50 % are over 4 s (Rick 20 to 26 %). Our ending is slow on both measures: a shot is visible for 3.00 s on average during the last sentence (Rick 0.93 to 2.98 s), and shots that start in the payoff average 6.37 s (Rick 1.57 to 5.37 s; 4 of 5 videos at 1.6 to 2.4 s). [Corrected 2026-11-19: an earlier summary line paired our 6.4 s with Rick's 0.9 to 3.0 s, which are two different measures.]
> 2. **MUSIC.** Rick's bed sits 14 to 18 dB under the voice (mean gap 14.4 to 18.5 dB) and swings 8 to 15 dB with the story (level range 7.8 to 15.0 dB). Ours is 19.1 dB under and flat (5.65 dB). The old rule "constant, about 20 dB under" was our measuring error and is superseded. Key: two independent tools that pass known-answer tests confirm a minor key for 4 of 7 Rick videos (#21 E minor, #22 D minor, #23 D minor, #10 D minor); the other 3 are not confirmed either way and none is confirmed major; ours is F major. [Corrected 2026-11-19: "minor key" was first stated for all of them from one tool.]
> 3. **SETS AND BODIES.** Rick's newest sets carry little edge ink (thin lines, median 2 px, in the surface's own dark colour, on some edges in about 8 of 20 frames; ours measured 7 px). The drawn feel is painted surface detail, where ours has 5 to 13 times less (Laplacian variance: ours 11; Rick 75 to 142 depending on the measurer). His torsos are short and round on long legs (torso 0.72 to 1.05 head widths, legs 0.93 to 1.31); ours are long coats on stubs (torso 1.19 to 1.69, legs 0.11 to 0.17).
>
> Everything else from the research (cutting, captions, mix, poses, FX, script) is in the sections below and in `research/rick-style-spec/new-analysis/`. Verification status of every field: `new-analysis/VERIFICATION_v2_2026-11-19.md`.

Status: PROPOSAL. Not yet in `RULES_CONSOLIDATED.md`. The rulebook's last rule is 215; the Black Friday thread holds draft rules 216 to 229 (`final/round4/rules_216_draft.md`), so these start at 230. The Black Friday thread folds them in after its own. Overlaps with its drafts are marked.

Evidence base: Rick #21 to #25 (published Nov 8 to 17, 2026; #22 at 9.2M and #24 at 10.1M views analysed frame by frame), originals #10 and #14 re-measured with the same tools, and Black Friday round 3. Files: `research/rick-style-spec/new-analysis/` (`COMPARISON_scene-time-and-audio.md`, `MUSIC_findings-and-spec.md`, `PRIORITY-AB_sets-and-bodies_rick-vs-bf.md`, `PRIORITY-AB_verification.md`, per-video `analysis.md`). Check tools: `new-analysis/_tools/pacing.py`, `audio.py`, `tempo_fine.py`, `strict_design.py`.

"Range" = min to max of Rick's 5 newest videos. Each rule ends with how to check it.

## Scene time and cutting

230. SHOT-LENGTH SHAPE. Median shot length 1.9 to 3.4 s. At least 20 % of shots are under 2 s. At most 26 % are over 4 s. 13 to 23 shots per minute. The average alone is not a target (BF round 3 had an in-range average of 3.65 s and still failed: 6 % under 2 s, 50 % over 4 s). Check: `pacing.py` on the true shot ranges.
231. LONG TAKES MUST BE PACKED. A shot may run 4 to 15 s only if something new happens at least every 2 s inside it: a camera beat, a gag, a pose snap or a prop event (#22: 14.7 s take with 10 camera beats; #25: 15.2 s; #24: 9.5 s). A calm shot ends by 4 s. Check: event list per shot.
232. HOOK MOVES AT ONCE. Motion starts on frame 0, and inside the first 3 s there is either a join (3 of 5 videos) or at least 3 separate picture events. Never one settled picture for the first 3 s. Check: first join time; events in f0 to f89.
233. PAYOFF IS FAST. During the last sentence a shot is visible for 3.0 s at most on average (range 0.93 to 2.98 s), with at least one join inside the sentence (5 of 5 videos have 1 to 3). The last shot is not the longest shot of the video. Related to draft rule 225. Check: `pacing.py` section "payoff".
234. HARD CUTS ARE NORMAL JOINS. Replaces the old "at most 5 fast joins". A video may be mostly dissolves (#22: 18 of 18) or mostly hard cuts (#24: 13 of 19; #23: 19 of 22). A hard cut must do one of three things: change the set, change shot size or angle clearly, or match an object in the same screen spot. Dissolves are 3 to 13 f, median 6 to 8 f. Related to draft rule 222. Check: join list with type and length.
235. HIDDEN WIPES AND PUSH-THROUGHS: at most 2 per video. The foreground object that wipes must have been seen in the scene earlier (#24 shows the wiper 4 times before it becomes the wipe at f1742). Check: join list.
236. JOINS ARE NOT LOCKED TO COMMAS OR BEATS. Only 22 to 47 % of Rick's joins start within 3 f of a phrase start, where BF round 3 had 93 %. Let a join land on the key word when the picture change is that word (#24: hard cuts at 0 to +2 f on "drives", "especially", "And"). Never move a join to a music beat: beat sync is at chance level in every video. Honest limit: joins within 2 f of any word onset are 53 to 84 %, and chance is about 62 % because words are dense, so word-locking is clear in 3 of 5 videos (#22, #24, #25) and absent in 2. Check: `pacing.py` join alignment; phrase-start share 50 % or less.
237. THINGS HAPPEN INSIDE SHOTS. At least 1.5 character, prop or FX motion events per second in every shot (range 1.49 to 1.78; BF round 3: 1.25), and at least 170 visual changes per minute not counting captions (range 169 to 213; BF: 158). Check: `pacing.py` events per shot.
238. PICTURE EVENTS LAND ON THEIR WORD within 0 to 2 frames: a number lights up, a sign glows, a prop reacts (#24: f742, f1333, f1429 all at 0 f). Check: event frame against word time.
239. FACTS LIVE ON PROPS. A number or name the narrator says appears on an in-world object that reacts on the word (LED counter, sign, chalk mark), not as extra overlay text. Check: script fact list against shot list.
240. IN-SHOT RELIGHT. A change of time or mood may happen inside a shot as a lighting change of 10 to 20 frames instead of a dissolve (#24: f441-460, f892-905, f972-984). It counts as a visual event, not a join. Check: no join detector false alarm is "fixed" by adding a cut.

## Captions

241. CAPTION GROUPING. 0.77 to 0.85 caption cards per spoken word. Mean dwell 0.32 to 0.36 s; 90 % of cards are on screen 0.57 s or less. One or two words per card when the voice is slower than 3.6 words per second. Check: `pacing.py` captions block.
242. NOT ADOPTED FROM RICK: captions over faces (#22 shot 11 and final shot) and shipped caption typos (#22 "card" for "cart"). Our rules against both stay.

## Music and sound (details and numbers: MUSIC_findings-and-spec.md section 6)

243. THE BED RIDES WITH THE STORY. Replaces "constant bed about 20 dB under the VO". Mean voice-to-music gap 14.5 to 17 dB. 3 to 5 rises of +4 to +10 dB, 2 to 5 s each, each on a named physical story event, coming within 6 to 10 dB of the voice. Steps down 2 to 6 dB under explanation. Level range over the video 11 to 15 dB. Check: `audio.py` gap curve and level range.
244. NO DUCKING, NO BEAT-CUTTING. Music level in voice gaps stays within 1.2 dB of its level under the voice. Check: `audio.py` ducking block.
245. OPEN LIFTED, END LIFTED. First 1 to 3 s at +2 to +6 dB over the bed's median with no intro. Last 3 to 5 s at +5 to +10 dB, ending with the last frame. The bed never stops. Check: `audio.py` first-3-s block and level curve.
246. BED CHARACTER. [Amended 2026-11-19 after the 99 % verification run. Old text: "Minor key. 92 to 100 BPM (never 120)."] Do not default to a bright major loop; compose in a minor key unless the story calls for something else (two validated tools confirm minor for 4 of 7 Rick beds: #21 E minor, #22 D minor, #23 D minor, #10 D minor; the other 3 are unconfirmed, none is confirmed major). Tempo is guidance only, NOT a hard check [uncertain]: 92 to 100 BPM (method 1, 7 of 8 videos agree; two-tool values #23 100.0, #14 96.8), and not 120. 55 to 70 % of energy under 250 Hz, under 4 % above 4 kHz, a clear low pulse (percussive to harmonic 0.5 to 1.4), timing humanized. Original composition only; never a chart song, never an imitation of a Rick track. Check: `audio.py` timbre and key, `tempo_fine.py`.
247. TWO SFX LAYERS, BOTH SOFT. Word-pops: 15 to 30 per 60 s on list items, numbers and key nouns, at least 0.5 s apart, none in quiet dialogue stretches. Action sounds: 5 to 8 clusters, each 0 to 2 frames after its picture event. Rule 192 still governs level and tone (at least 8 LU under the voice, low-passed, nothing screechy). Check: `sfxcheck.py` plus the event list.
248. FINAL MIX. -14.0 LUFS plus or minus 0.2, true peak -1.7 to -2.2 dBTP, LRA 2.1 to 2.9 LU. Check: `ffmpeg ebur128`.

## Sets (owner priority A)

249. PAINTED SURFACE DETAIL. Any wall or ground within about 6 m of the camera scores at least 75 on the fine-detail test (Laplacian variance of a 100x100 px patch at 1080x1920; Rick 75 to 142, BF round 3: 11), 100 on hero walls. Get it from texture content: at least 512 px per metre, visible mid-dark strokes of 2 to 5 px (siding dashes, bark strokes, cracks, grit), masonry with a 3 to 7 px dark joint and a 2 to 3 px lit lip. Overlaps draft rule 226 (painted grain): this adds the number. Check: patch score on 2 patches per shot.
250. SET-EDGE LINES ARE THIN AND COLOURED. 2 to 3 px, in the surface's own dark colour, never black, on masonry, props and signs. None on large clean surfaces (cars, roads, plain walls). BF round 3 hulls measured 4 to 8 px. Do not add ink to sets to "look drawn". Check: luma profile across 2 set edges per shot.
251. DARK SCENES ARE ALLOWED WHEN THE STORY IS DARK. Night or mine shots may go down to mean luma 0.13 to 0.30 with blacks near 0.01 to 0.03 (#22 f960, #23 f970, #24 f1588-1597), as long as the main face stays bright (face highlights 0.85 or more). Day scenes keep the old grade band. Check: frame luma and face highlight per shot.

## Bodies (owner priority B; H = head width)

252. BODY PROPORTIONS. Torso 0.7 to 1.05 H tall and 0.6 to 0.8 H wide (0.9 to 1.2 H for heavy characters), a rounded bean that is widest in the middle. Visible legs 0.9 to 1.5 H. BF round 3: torso 1.2 to 1.7 H, legs 0.11 to 0.17 H. Overlaps draft rule 226 (bean silhouette): this adds proportions. Check: measure every cast member on a full-body frame.
253. JOINTED LIMBS, ALWAYS BENT. Arms and legs have a real elbow and knee. One dark line per segment, 5 to 7 % of H thick. In a held pose an arm in use bends to 135 degrees or less; a hanging arm sits at 155 to 175; never 180. Check: pose sheet per shot.
254. LEAN. Torso tilts 4 to 10 degrees in standing poses and 15 to 45 degrees in effort or reach poses, at least once in every action shot. Never a perfectly upright card for a whole shot. [the 15 to 45 range comes from one analyst and was not re-checked] Check: pose sheet.
255. HOLD, THEN SNAP. A pose holds 10 to 40 frames and changes in 1 to 3 frames with at most one in-between. Arms do not ease continuously between far-apart keys. Faces and mouths keep moving during the hold. Check: per-character motion signal; still share at least 25 %.
256. IMPACT FX LAYER (allowed, sparing). Flat, stepped-colour 2D FX on impacts: screen shake of 6 frames or less, a shockwave ring, anger marks, a 1-frame smear (#22 f776-782, f1138). At most 3 shake moments per video. Check: FX list.

## Measuring and verifying (process)

257. ONE STRICT METHOD FOR HAND MEASURES. Cap height, head width, outline width and camera-move counts are measured only with `strict_design.py` and the written definitions (`_agent-prompts/verify-definitions.md`). "Unreadable" is a valid result. A number typed in by eye is not.
258. VALIDATE A TOOL ON A KNOWN ANSWER FIRST. Before trusting an estimator on a reference video, run it on our own video where the true value is known (tempo: our 120 BPM bed read as 117.5 on the coarse estimator and 120.0 on the fine one).
259. VERIFY THE STUDY THAT STEERS A REBUILD. Any finding that will change the build is re-measured by a second agent with its own frames and code before it becomes a fix item (the first set study said set ink was "rare" at 2 of 24; the re-check found 8 of 20 and corrected the instruction).
260. REFERENCE BY RECENCY. When the newest videos differ from older ones (set-edge ink: 5 of 8 crops in #10 and #14, far fewer in #21 to #25; hard cuts: 1 to 2 in the originals, up to 19 now), the newest videos win, and the guide records both with dates.

## Added 2026-11-19 after the 99 % verification run (record: `research/rick-style-spec/new-analysis/VERIFICATION_v2_2026-11-19.md`; guide v1.2 sections r to v)

Changed above: rule 246 (key and tempo wording; old text kept inside the rule). A core-findings block was added under the title. Rules 230 to 245 and 247 to 260 are unchanged: their numbers were re-confirmed (pacing 141 of 141, audio levels 66 of 66, sets and bodies re-measured).

Wording fix for anyone quoting rule 233: BF's payoff has two measures, both slow: mean visible shot time in the last sentence 3.00 s (Rick 0.93 to 2.98 s) and average length of shots starting in the payoff 6.37 s (Rick 1.57 to 5.37 s, 4 of 5 at 1.57 to 2.40 s). Never pair 6.4 s with 0.9 to 3.0 s.

Guidance that is NOT a rule (fields under 99 % after three methods; owner decision Nov 19: mark uncertain, include method 1 values):
Method 1 values, kept at the owner's request (highest agreement of the three methods, still under 99 %, so [uncertain] and not rules):
- Head outline width (ring scans, 17 of 18 heads = 94.4 %): medium shots 7 to 12 px, wide shots 4 to 5 px, close-ups 12 to 18 px (n = 2) at 1080 px frame width; 2 to 3.5 % of head width. Later methods (two tools, 48 heads): about 2.5 % of the head's skin-fill width (3 px small, 6 to 7 px medium, 10 to 11 px close). Working guidance: 2.5 to 3.5 % of head width, never under 2 %.
- Tempo (beat tracking on the music stem, 7 of 8 videos = 87.5 %): #21 98.0 BPM, #22 75.6 (or about 113), #23 99.9, #24 86.1 (not corroborated), #25 92.0, #10 99.4, #14 97.3; ours 120.1. Later two-tool values: #23 100.0, #14 96.8, #10 66.7 (the same 7.2 s loop counted as 8 beats instead of 12), ours 120.0. Working guidance: 92 to 100 BPM, not 120.
- Bed loop length [uncertain as a field]: Rick's beds loop every 5 to 10 s (two-tool values 4.96 to 9.82 s); ours 8.00 s.
- Instruments, genre, mood, SFX types: [uncertain]; three listening routes failed their known answers.

## Measuring and verifying (process), continued

261. KNOWN ANSWERS MUST CARRY THE SOURCE'S ARTEFACTS. A known-answer set for audio has a voice on top at the real level (about 15 dB over the bed); for picture it has the sharpening halo and compression of the real videos. Two tools passed clean known answers and still failed on the videos. Check: the known-answer generator's settings are recorded next to the result.
262. TWO TOOLS AGREEING IS NOT PROOF. Agreement counts only after both tools pass the known answers (both outline tools agreed on about 2 px and both were reading the sharpening halo).
263. DEFINITIONS FIRST. Definition, tolerance and pass mark are written before measuring; every amendment is recorded with reason and time; hard samples are never dropped to pass. File pattern: `_agent-prompts/definitions_v2_2026-11-19.md`.
264. THREE METHODS, THEN ASK. When a field fails three different methods, stop, show the owner the three results, and keep the value out of the rules, tagged [uncertain].
265. CHECK SUMMARY SENTENCES AGAINST THEIR TABLE ROWS before sending them on (the payoff sentence paired two different rows).
266. PREFER PHYSICAL QUANTITIES that tools can read (loop length in s, level in dB, width as a share of head width) over labels (genre, "tempo" at an assumed beat level).
