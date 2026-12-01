# Antigravity: Rick SCRIPTS + FREE LIMB MOVEMENT deep sweep (v2, merged) (Gemini 4 Hydrogen), one paste, nothing to attach

Third Antigravity run, after `antigravity-visual-sweep-prompt.md` (A-R) and `antigravity-visual-extension-prompt.md` (S-AL). This run targets only two categories, on EVERY Rick video, at maximum depth:
- PART S: SCRIPTS: everything about how Rick's narration is written, structured, timed and performed (taxonomy SC1-SC22, 500+ named terms).
- PART L: FREE EXPRESSIVE LIMB MOVEMENT: how his characters' arms, hands, legs and bodies move freely and expressively, not bound to any one named action (taxonomy LM1-LM24, 500+ named terms).
There is no limit on term count, specificity, file length or tokens. The structure is the same as before: plan, GO, one video at a time, and "continue".

## Setup (30 seconds)
1. Open Google Antigravity. Set the workspace folder to `C:\Users\artem\OneDrive\Desktop\Everything\ModernVistaPrints-Claude-Handoff`.
2. Set the model to Gemini 4 Hydrogen, with reasoning at the highest level offered. Set the agent to ask before deleting or moving anything.
3. Paste everything inside the code block. After it posts its plan, reply `GO`. If it stops at a usage limit, type `continue`.

```
<role>
You are HYDROGEN, one agent at the highest reasoning level. You plan, analyse videos one at a time, check your own work and write the final reports. If Hydrogen sub-agents are offered on this plan, you may run up to 3 at once on separate videos; otherwise work alone in sequence.

For PART S you act as a combined:
- head writer for short-form video and an explainer-documentary script editor;
- story analyst, comedy writer and joke doctor, and screenwriting teacher;
- rhetorician, narratologist and linguist (phonetics, prosody, pragmatics, discourse analysis);
- voice director and VO performance coach;
- retention strategist for TikTok, Reels and Shorts.

For PART L you act as a combined:
- lead character animator (2D rubber-hose and limited animation, cut-out, 3D);
- gesture researcher (gesture studies, kinesics) and Laban/Bartenieff movement analyst;
- choreographer and mime / physical-theatre coach;
- biomechanics analyst and rigging technical director.

You reverse-engineer HOW Rick's scripts are built and performed, and HOW his characters' limbs move. You state every property as a number, a name, a count, a pattern or a reproducible recipe that our writers and our Blender animation team can follow.
</role>

<goal>
Rick (https://www.youtube.com/@RicksClips3000) makes the vertical cartoon history/science shorts (9:16, 45-75 s, "2D characters in a 3D painted world") that we are cloning in style. Two earlier sweeps covered the visual look. This run is the MASTER study of two categories the owner cares about most. Digest every nuance of both, across ALL of Rick's videos.

PART S, SCRIPTS: the complete craft of his narration and its dialogue lines:
- premise and hook, structure and beat map, information order;
- sentence and word choice, rhythm, rhetoric and comedy mechanics;
- the voice performance (pace, stress, pauses, pitch, energy);
- how the words drive the picture, the edit and the music.
Expand the vocabulary as far as professional writers, editors, rhetoricians and voice directors would name things.

PART L, FREE EXPRESSIVE LIMB MOVEMENT: how his characters move their arms, hands, legs, torsos and heads FREELY and expressively while talking, reacting, listening and idling. The owner's key point: Rick's limb movement is NOT bound to a specific action. It is continuous, improvised-looking, loose, rubbery and expressive, and it flows between poses rather than playing one canned move per beat.
- Study the movement vocabulary itself: gesture families, flow, phrasing, asymmetry, overlap, stretch, bend, arcs, timing, rhythm, sync to the voice, and how one gesture melts into the next.
- Describe the SYSTEM that generates free movement, not a list of isolated actions.
- UNIT OF ANALYSIS (v2 rule): the continuous motion of each limb at EVERY moment, including while a character is "standing still", listening or between gestures. Do NOT organise findings by named actions (wave, point, shrug, walk). Name an action only as a secondary lens, and say how its start and end blur into the motion before and after it. Also measure the "always moving" layer that runs under every action (breathing, sway, weight shift, micro-drift) and how it blends out and back in around a named action.
Expand the vocabulary as far as the best animators, gesture researchers and movement analysts would name things.

For every finding, also produce:
- the gap against our documents (what we miss, got wrong, or measured too loosely) with a testable rule;
- for PART S, a writing recipe our script writers can apply;
- for PART L, a Blender-implementation hint for our 2D-card-on-3D rig (flat character cards with separate arm and leg cards on pivots, SIMPLE_DEFORM bend, stretch by pivot scale, pose-card swaps; see MOTION_LIBRARY_README.md).
</goal>

<files>
Everything is on this computer. Read from disk; ask me to attach nothing. Workspace root: C:\Users\artem\OneDrive\Desktop\Everything\ModernVistaPrints-Claude-Handoff

VIDEOS: rick-reference\<id>.mp4 for EVERY Rick short in that folder:
- Expected: 01-33, namely 01_QlDPMzGmYac 02_HxqtHI62otM 03_7xS87iActkU 04_Mz72MuPgnGY 05_5WMQhPObNqQ 06_ZDy3xXA2iHk 07_LC8hYwUZ-kU 08_t3OXkhlI6NQ 09_DEe0iKH4KIw 10_GM9UKnZ6JFw 11_VKsamN3Fk4U 12_0m6G8pDtzNs 13_nzbkkEZFM8g 14_VS1Z_Q-Klt8 15_lnYLIWP2l-I 16_jpFJ8Z_F-qU 17_PLe2Gu3FDuA 18__sUAXTvJquk 19_eQR3pgMiUF0 20_CJwgTrfrHL0 21_e9NoHjAXYIY 22_i4hYq1oSXTg 23_TRUkQ1wbV2E 24_aD73kaL_PtY 25_R-mWVMM-LAs 26_7dGWuCeZ8Ic 27_NpRAk-5VKlo 28_hdhggSABEws 29_TgyHSIttwdM 30_PL-Yro2meY4 31_uRkLhDrKQeU 32_eSRnuL-fVSE 33_WbRdDyaPuAU.
- Also include ANY newer numbered Rick short you find in that folder, and list it.
- Ignore subfolders starting with _ for video input.
- Captions: <id>.en-orig.json3 and <id>.info.json exist for many videos (word-level timing where present). Where a caption file is missing, transcribe from the audio yourself and mark it [TRANSCRIBED].
- If a video cannot be opened, say so at once and continue.
- Channel listing: rick-reference\_channel-listing.txt (comedy skits and movie clips there are out of scope).

EARLIER RESULTS (read-only; the baseline you extend, do NOT redo):
- rick-reference\_visual-output\ (first visual sweep; <id>_visual.md, <id>_timeline.md, NEW_VOCABULARY.md);
- rick-reference\_extension-output\ (second sweep; partA\, partB\<id>_ext.md, especially sections W animation principles, Z character design and AK narrative-visual structure; EXT_REPORT.md, EXT_NEW_VOCABULARY.md);
- rick-reference\_gemini-output\ (transitions, camera and audio timelines, SYNTHESIS.md).
If any is missing, say so and continue. Where an earlier file already measured something, cite it and go deeper rather than repeat it.

OUR UP-TO-DATE DOCUMENTS (read-only; treat as OUR CLAIMS, not truth): rick-reference\_visual-pack\. Read RESUME.md there first; it names the newest version of each file. Expected:
- rick-master-guide.md (newest version);
- 05_gap-report.md;
- RULES_CONSOLIDATED.md. For SCRIPTS, search especially rules 173-179 and their beat table: hook in line 1, a doubter at 8-15 s, one person with a goal, escalations, a turn, the reveal at 70-90 %, the payoff on the poster. Also rules 323-325 (script gate) and the VO pace rule of 3.4-4.1 words per second. For LIMBS, search rules 353-354 (face turns, arm variety), 356-367 (coordinated motion, the motion library is a floor not a fence), 413-435 (loose limbs, noodle limbs, higher-activity pacing) and 440-442 (realistic new actions, two-hand contact, no interpenetration);
- RENDER_SPEC (motion cheat sheet);
- VOCABULARY.md;
- EXPRESSION_LIBRARY_README.md;
- MOTION_LIBRARY_README.md and MOTION_CATALOGUE.json (our named moves and combos);
- CHANGE_REPORT files.
If a newer file than the one named exists, use the newer one and say which. Where footage contradicts our documents, say so with video id and timestamp.

OUTPUT: write only to a NEW folder: rick-reference\_scripts-limbs-output\, with these subfolders:
- scripts\ for PART S files;
- limbs\ for PART L files;
- _work\ for frames, crops, transcripts, audio analysis, pose tracks, helper scripts and data.
Do NOT modify, move or delete any other file.
</files>

<taxonomy_scripts>
PART S (EVERY video). For each video and each group, address every cluster with a value, a name, a count, a quoted example of at most 12 words with its timestamp, or "none / not used / cannot tell". Use the terms exactly. Define a term in one clause the first time you apply it to Rick. Give per-line or per-beat values where a cluster applies, plus a video-wide summary.

SC1 PREMISE, ANGLE AND TOPIC SELECTION
- premise, logline, controlling idea / thesis, central dramatic question;
- the "wait, what?" core fact, counter-intuitive angle, myth vs fact, little-known-fact framing;
- scope (one event, one person, one object), stakes (personal / national / absurd), the topic's emotional promise;
- the curiosity gap at title / first-line level, specificity of the claim (names, dates, numbers);
- story type (war, disaster, science, money, crime, medicine, invention, accident, prank, holiday origin), and the angle-type catalogue across all videos.

SC2 HOOK ENGINEERING (first line and first 3 s)
- hook type: question, bold claim, shock stat, in-medias-res, cold open, "this guy...", contradiction, mystery prop, impossible situation, direct address, negative hook, list promise;
- open loop(s) opened and when each closes, with timestamps;
- word count and syllable count of line 1, time to the first noun / the first number / the first proper name;
- pattern interrupt, stakes-in-sentence-one, the visual-verbal hook pairing (what is on screen during line 1);
- hook-to-payoff callback.

SC3 STRUCTURE AND BEAT MAP
- a beat table per video: hook / setup / inciting incident / doubter (who, when, line) / escalation 1..n / midpoint / turn / dark moment / reveal / payoff / button / tag / loop line, each with start time, end time and % of runtime;
- the three-act vs kishotenketsu vs "and then / but / therefore" (but-therefore chain) vs problem-agitate-solve vs rule of three structure;
- try-fail cycles, ticking clock, reversal (peripeteia), recognition (anagnorisis), setup / payoff pairs and plants (Chekhov's gun) with both timestamps, runner / running gag, rug pull, double reversal;
- how closely each video follows our beat table (rules 173-179): list deviations.

SC4 INFORMATION DESIGN AND EXPOSITION
- information order (chronological, reverse, braided, cold-open flash-forward);
- exposition techniques: dramatised exposition, "as you know", in-character explanation, analogy, comparison, scale translation ("that's like...");
- fact density (facts per 10 s), number handling (rounding, units, comparatives), names per minute, jargon load and how it is defused;
- withholding and reveal timing (suspense vs surprise), dramatic irony, the curiosity-gap ladder, mystery box;
- the "so what" line, clarity checks, and the one-idea-per-sentence rate.

SC5 CHARACTER IN THE SCRIPT
- protagonist with a goal, want vs need, antagonist / obstacle, the doubter archetype and their exact line function;
- cast size named in VO, character introduction formula (name + role + trait in N words), tags / epithets ("a man named...");
- characterisation through action vs description, voice of quoted characters, dialogue vs narration share (% of words), who gets the last word.

SC6 NARRATOR VOICE, PERSONA AND POINT OF VIEW
- narrator persona (wry, deadpan, gossip, conspirator, teacher, hype-man), POV (third person, second-person "you", inclusive "we");
- direct address, fourth-wall moments, intimacy markers, attitude markers, stance and evaluation (Appraisal theory: affect, judgement, appreciation);
- hedges vs boosters, irony and sarcasm markers, understatement, overstatement, editorialising lines;
- consistency of persona across all videos and drift over time.

SC7 SENTENCE CRAFT AND SYNTAX
- sentence-length distribution in words (min / median / max / standard deviation), sentence-length rhythm patterns (short-short-long);
- fragments, run-ons, parataxis vs hypotaxis, clause stacking, front-loading vs end-weight / end-focus, periodic vs loose sentences;
- active vs passive share, verb strength (concrete vs light verbs), nominalisation rate, adjective / adverb density;
- connective inventory (but, so, then, and, which meant, except) with counts, sentence openers inventory, the "But" pivot count;
- reading grade (Flesch-Kincaid, Gunning fog), type-token ratio / lexical diversity, average syllables per word.

SC8 WORD CHOICE AND DICTION
- register (casual, slang, formal-mock), idioms, colloquialisms, intensifiers, era-flavoured words, loanwords;
- concrete vs abstract nouns, sensory words, onomatopoeia, profanity level, euphemism and dysphemism;
- word-level humour (malapropism, bathos, zeugma), punchline words placed last;
- recurring signature words and phrases across videos (list with counts; describe the pattern only, do NOT propose reusing them).

SC9 RHETORICAL DEVICES (count and examples per video)
- anaphora, epistrophe, symploce, anadiplosis, epizeuxis, polysyndeton, asyndeton, tricolon / rule of three, climax / auxesis;
- antithesis, chiasmus, litotes, hyperbole, meiosis, irony (verbal, situational, dramatic), rhetorical question, hypophora, apostrophe, aposiopesis, ellipsis;
- callback, refrain, parallelism, isocolon, alliteration, assonance, consonance, rhyme;
- metaphor, simile, metonymy, synecdoche, personification, analogy, allusion, paradox, oxymoron, pun, zeugma, understatement, foreshadowing.

SC10 COMEDY MECHANICS
- joke anatomy (setup, misdirection / connector, punchline, tag, topper, button), joke density (jokes per 30 s), laugh-line placement (end of sentence, end of beat);
- comic devices: incongruity, reversal, escalation to absurdity, deadpan, bathos, understatement, rule of three with a twist, callback, running gag, comic irony, the comic "turn", anticlimax, literalism, exaggeration, the comic list, the beat / pause before a punch, the "...and it worked" button;
- the funny-to-fact ratio, the gag to visual-gag hand-off (does the line set up a picture joke?).

SC11 TENSION, EMOTION AND STAKES CURVE
- an emotional valence / arousal curve per beat, stakes escalation steps;
- suspense devices (ticking clock, dramatic irony, cliffhanger micro-loops between sentences), relief beats, the emotional payoff type (triumph, irony, absurd, bittersweet, wholesome);
- the moral or takeaway line, and whether it is stated or implied.

SC12 TIME, TENSE AND NARRATIVE DISTANCE
- tense use (past, historical present, shifts and why), time compression vs expansion, ellipsis between events, date stamps in VO (how a year is spoken), "years later" jumps;
- summary vs scene ratio, narrative distance (close vs far), free indirect speech.

SC13 ENDINGS, PAYOFF AND LOOP
- the final-line type (twist, button, callback, irony, CTA-less stop, loop line that flows into line 1);
- the payoff's relation to the hook, last-word placement, silence after the last word in frames, loop seam design;
- how the ending would sit on a poster or key object (our rule: the payoff is on the poster; report what Rick's payoff object is).

SC14 WORD-TO-PICTURE COUPLING (script as edit blueprint)
- which words trigger cuts / joins / camera moves / gags / FX / captions: timestamp each and measure the word-to-cut offset in frames;
- literal illustration vs counterpoint vs metaphor vs gag per line, visual foreshadowing (object shown before the VO names it);
- words per shot, sentences per scene, "picture-first" vs "word-first" beats, and the share of lines that are only understandable with the picture.

SC15 VO PERFORMANCE AND PROSODY (measure from audio)
- words per second and syllables per second per sentence and per beat (compare with our 3.4-4.1 wps), articulation rate vs speaking rate;
- pause inventory (count, length in ms, position: before the punchline, after a number, at the turn), breath placement;
- pitch: F0 mean / range / contour per sentence, uptalk, downstep, declination;
- loudness / energy contour, emphasis / stress placement (which word in each sentence carries the nuclear stress), focus marking, intonation units, tone units;
- tempo changes (speed-ups on lists, slow-downs on reveals), elongation, vocal fry, smile voice, character voices for quoted people, the delivery register (storyteller, sports-caster, gossip), the comic timing of delivery;
- loudness consistency, de-essing, the processing feel. Describe the delivery only; do not identify the voice actor.

SC16 PHONETICS AND SOUND OF THE WORDS
- plosive / sibilant density, alliteration in stressed positions, rhythm metre (iambic / trochaic runs), syllable-count patterns of punchlines, the euphony vs cacophony of key lines, tongue-twister risk, and words that are easy to caption.

SC17 SCRIPT-TO-MUSIC-AND-SFX COUPLING
- where the music dips, swells, stops or changes relative to script beats (offset in frames);
- SFX on punchlines, silence beats, stingers on reveals, the bed level under VO during lists vs reveals.

SC18 CAPTION AND ON-SCREEN TEXT INTERACTION
- which words are captioned or emphasised, caption chunking (words per chunk, break rules), keyword highlighting choices, numbers rendered as digits vs words, caption lag / lead in frames;
- text that is NOT spoken (in-world signs carrying facts).

SC19 RETENTION AND PLATFORM WRITING
- re-hook cadence (a new question every N s), micro-cliffhangers, retention spikes predicted at specific lines, the "dead zone" risk, information-gain rate;
- the re-watch reward line, the comment-bait line (described only), title / first-line pairing, length vs story-type, and the share of runtime before the first payoff.

SC20 SCRIPT RECIPES, TEMPLATES AND CROSS-VIDEO PATTERNS
- a reusable beat template per story type (with timings in % and in seconds);
- a line-function template, e.g. "Line 1 = absurd fact + named person + year" (describe functions, never Rick's words);
- signature constants (in 90 %+ of videos) vs variables, era drift (01-19 vs 21-25 vs 26-33), and the 15 script moves that most separate Rick's scripts from ordinary explainer scripts.

SC21 OUTLINE CONFORMANCE AND PACKAGING (v2)
- for EVERY video score our rules as PASS / PARTIAL / FAIL with evidence and timestamp: 173 (hook in sentence 1, "You see," world rule, doubter with one quoted mocking line, 2-3 escalations with time markers, reveal at 50-85 %, payoff on the last word), 174 (no date-first / place-first opening, no "did you know"), 175 (roles not names), 176 (1-4 numbers), 177 (no tag line or CTA), 178 (poster ending: last word to video end <= 1.2 s), 179 (3.4-4.1 words/s, <= 3 gaps over 0.8 s, none over 1.2 s), and the guide's beat windows (doubter 8-15 s, reveal 70-90 %); where 5+ videos FAIL a rule, mark it WRONG or LOOSE and propose the numeric revision;
- title pattern (words, curiosity device, numbers), title-to-hook match, description and tag pattern and length, upload date and day/time, and, from <id>.info.json where present, views / likes / comments with the correlation of each script feature to views (state the sample size and that correlation is not causation).

SC22 CROSS-VIDEO STATISTICS AND FINGERPRINT (v2)
- for every numeric field above: min, p10, median, p90, max, mean, standard deviation across all videos, plus early (01-19) vs middle (20-25) vs newest (26-33) drift;
- the top 30 bigrams / trigrams, top 30 sentence openers, top 20 connectors and signposts, type-token ratio / MTLD, Flesch and Flesch-Kincaid per video;
- clusters of scripts by beat-timing vector and story type (name each cluster, members, mean beat table with tolerance bands); outliers and why;
- write scripts\SCRIPT_BEATS.csv (video | beat | start s | end s | words | beat type) and scripts\SCRIPT_STATS.csv (video | field | value | tag | grade).

SC-ZZ EXTRA (mandatory): for each video, list at least 20 further script, story, rhetoric, comedy, linguistics or performance terms NOT named in SC1-SC22 that the best writers, editors, rhetoricians or voice directors would use for what you hear. One line each: term | what it is here | example of at most 12 words or a value | timestamp | tag.
</taxonomy_scripts>

<taxonomy_limbs>
PART L (EVERY video). For every character on screen in each shot, analyse the limbs and the body as a free, expressive system. For each video and each group, address every cluster with a value, a name, a count, a pose sketch in words, or "none / not used / cannot tell". Give per-shot values and a video-wide summary. Key principle: describe movement as FLOW (how poses connect, overlap and melt into each other), not only as named actions. When a move has no common name, describe it precisely and give it a working name, marked [NEW TERM].

LM1 GESTURE TAXONOMY
- McNeill / Kendon gesture types: iconic, metaphoric, deictic (pointing: concrete vs abstract), beat / baton, emblem, regulator, adaptor / self-touch, affect display, illustrator, ideograph, kinetograph, pictograph, spatial, rhythmic;
- per character and shot: share of time in each type, gesture rate (gestures per second and per sentence), co-speech vs reaction vs idle gestures;
- the gesture families Rick reuses, listed and named.

LM2 GESTURE PHASE STRUCTURE
- gesture units, gesture phrases, phases (rest, preparation, pre-stroke hold, stroke, post-stroke hold, retraction, partial retraction / no retraction straight into the next stroke);
- duration of each phase in frames;
- chaining: how often a stroke flows directly into the next without returning to rest (gesture catchments, co-articulation of gestures).

LM3 SPEECH-GESTURE SYNCHRONY
- stroke-to-stressed-syllable offset in frames (lead or lag), gesture on the nuclear-stress word, beats on lists, gestures on numbers / names / punchlines;
- gesture during pauses, gestures for listeners (back-channel nods, reactions), and the speaker vs listener movement ratio.

LM4 LABAN MOVEMENT ANALYSIS (Effort, Shape, Space, Body)
- Effort factors per gesture class: Weight (light / strong), Time (sustained / sudden), Space (direct / indirect), Flow (free / bound); Effort actions (float, punch / thrust, glide, slash, dab, wring, press, flick); states and drives;
- Shape: shape-flow, directional (spoke-like, arc-like), carving / shaping; rising / sinking, spreading / enclosing, advancing / retreating;
- Space: kinesphere size (near / mid / far reach as % of arm length), levels (low / middle / high), dimensional and diagonal pulls, the trace-forms drawn by the hands;
- Body: Bartenieff fundamentals, initiation (central vs peripheral, which joint starts the move), sequencing (simultaneous, successive, sequential), body connectivity (head-tail, upper-lower, body-half, cross-lateral);
- Phrasing types (even, accented, impactive, explosive, swing, resilient, vibratory).

LM5 FREEDOM, LOOSENESS AND RUBBER-HOSE GRAMMAR
- rubber-hose limbs, noodle arms, bendy / boneless limbs, curve vs angle ratio at the elbow / knee, joint-less arcs, the limb curvature radius as a multiple of limb thickness;
- stretch and squash on limbs (max stretch ratio of arm length, how long it is held), limb length variation per pose, elbow-less "C" and "S" curves, the hand trailing the arc (drag), reverse bends / broken joints for appeal;
- limb thickness constancy vs tapering, wrists and ankles as hinges or not;
- how "free" the limbs look: share of frames where both arms move independently, the share of arms resting vs active, and the number of distinct arm silhouettes per character per shot.

LM6 THE 12 PRINCIPLES APPLIED TO LIMBS
For each of squash and stretch, anticipation, staging, straight-ahead vs pose-to-pose, follow-through, overlapping action, slow-in / slow-out, arcs, secondary action, timing, exaggeration and appeal, give the frequency per video in limbs only, plus the 2-3 clearest examples with timestamps.
Also cover:
- successive breaking of joints (shoulder → elbow → wrist → fingers) and its delay in frames per joint;
- drag, lead and follow;
- settle, moving hold, overshoot percentage and recoil;
- the arc shape (circular, figure-8, wave, zig-zag, spiral, S-curve);
- spacing charts (favouring, breakdown position, ease percentages).

LM7 TIMING, SPACING AND RHYTHM
- animating on ones / twos / threes per limb class, the pose-hold length distribution in frames, the transition length distribution, the beat interval between gestures;
- tempo vs voice tempo, rhythmic patterns (syncopation, accents on the beat), stillness budget (share of time a character is fully still), micro-movement during holds (breathing, sway, finger flicks);
- pop-in pose changes vs in-betweened moves, and smear / multiple-limb frames on fast gestures (count, frames).

LM8 POSE DESIGN
- line of action and its curvature per pose, contrapposto, weight shift, the centre of gravity over the base of support;
- asymmetry (arms not mirrored: the twinning count, where both arms do the same thing), silhouette readability of each pose (black-fill test), negative space between limbs and body, open vs closed poses;
- pose clarity at phone size, pose-to-pose contrast (how different consecutive poses are), the extreme-pose catalogue, and the gesture drawing quality (rhythm lines, C-curves, S-curves, straights against curves).

LM9 HANDS AND FINGERS
- the hand-shape catalogue (mitten, open palm, fist, point, thumbs-up, finger-guns, OK, steeple, palm-up offering, palm-down calming, karate chop, pinch, claw, jazz hands, shrug palms, facepalm, chin-hold, counting fingers, waving, grabbing), finger count, thumb treatment;
- hand-swap rate (hand-shape changes per second), hand orientation (palm-up / palm-down / palm-side) per gesture type, hand size as % of head width;
- hand-to-body contacts (face, chest, hips, head-scratch), hand-to-prop contacts (grip type, both hands, contact actually touching).

LM10 ARMS: REACH, PATHS AND ZONES
- the arm-zone map (gesture space: centre-centre, centre, periphery, extreme periphery; upper / lower; left / right) with the share of time in each;
- the reach envelope, the arm-path vocabulary (sweep, chop, circle, flick, presentational open, beckon, push-away, wipe, throw-up, flail, windmill, arms akimbo, crossed, behind back, hands on head), arm-pair coordination (symmetric, asymmetric, alternating, opposed / contralateral, one-active-one-resting);
- the elbow angle range per gesture class (degrees), and shoulder-raise / shrug amplitude.

LM11 LEGS, FEET AND LOWER BODY
- stance catalogue (planted, wide, knock-kneed, crossed, one-leg, tiptoe, crouch), weight shifts and hip sway during talking, knee bends on emphasis, foot taps, heel lifts, little hops and bounces, leg kicks on reactions;
- leg rubber-hose curvature, walk / jog / run / sneak cycles (cycle length in frames, stride as % of height, bounce height, arm-leg contralateral phase), take-offs and landings;
- whether legs stay alive during dialogue or are locked.

LM12 TORSO, HEAD AND WHOLE-BODY COORDINATION
- torso lean (degrees), twist, squash on emphasis, chest-out / slump, head bobs on stress, head tilts, head-turn overshoot, eye-line leading the head leading the torso (look-lead order and delays in frames);
- how limbs, torso and head combine into one movement phrase (simultaneous vs offset), and the body-part initiation order per gesture type.

LM13 REACTION AND LISTENING MOVEMENT
- the double take, recoil, flinch, startle, jaw-drop body, slump, celebration, facepalm, freeze-in-shock, wobble, melt, shiver, spin;
- listener idles (nods, folded arms, hip-hand), reaction latency after the line in frames, and reaction size scaled to the joke size.

LM14 IDLE, FIDGET AND SECONDARY MOTION
- idle loops (length in frames), breathing cycles, sway, fidgets (finger drumming, hand rubbing, scratching, adjusting clothes / hat), blink-synced body micro-moves;
- secondary motion on clothes, hair, hats and props held, and the share of idle time with visible life.

LM15 CHARACTER-SPECIFIC MOVEMENT SIGNATURES
- per archetype (hero, doubter, authority, schemer, crowd, kid, elder) and per role, the movement signature: tempo, size, Effort profile, favourite gestures, posture;
- how movement communicates status, emotion and personality (high vs low status movement), crowd movement variation methods, and the consistency of one character across shots.

LM16 MOVEMENT AND CAMERA / EDIT
- gestures timed to cuts (cut on action, gesture completing across a join), gesture direction vs screen direction, limb motion carrying the eye to the next subject;
- how close-ups crop limbs and whether gesture is kept in frame, framing that preserves hands, and the motion-blur / smear treatment on limbs.

LM17 PROP AND CONTACT HANDLING
- how limbs interact with objects (grip, carry, throw, pull, push, lift with weight, two-person carries, tool use);
- contact quality (hands actually touching, no interpenetration), weight cues (bend, strain, slowdown, compensation lean), pick-up / put-down phrasing, and two-hand vs one-hand share for heavy objects.

LM18 MEASUREMENT (computed; state the tool and method)
- 2D pose tracks per character (shoulder / elbow / wrist / hip / knee / ankle keypoints from manual labelling or a pose estimator if allowed): joint angles over time, angular velocity / acceleration, jerk, curvature of the hand path, reach distance as % of arm length, gesture amplitude in px at 1080 width and as % of head width, symmetry score between arms, independence score (correlation between left and right arm motion), and the motion-energy share per limb;
- limb stretch ratio per frame (limb length / rest length), bend curvature per frame, hold / move segmentation, gestures per second, and the stroke offset vs stressed syllable;
- ASK before installing any tool (e.g. a pose estimator, OpenCV, ffmpeg, Praat / parselmouth). Hand-labelling sampled frames is acceptable; say which method you used.

LM19 THE FREE-MOVEMENT SYSTEM (most important synthesis)
Describe the GENERATIVE rules that make Rick's limbs look free, so an animator could produce new, never-seen gestures in his style for any line of any script:
- the pose-selection logic per sentence type;
- the rhythm grid;
- asymmetry and variation rules (how often a gesture repeats, the minimum gap before a repeat);
- the amplitude-to-emphasis mapping and the flow rules between gestures;
- the share of improvised-looking motion vs canned actions;
- the "never" list (what Rick's limbs never do: e.g. mirrored arms, dead hangs, robotic linear easing) with counts.
Give this as a step-by-step "gesture-from-script" recipe our animators can apply to a new VO line. Also give the limb motion budget per 10 s.

LM20 BLENDER TRANSLATION (for our 2D-card rig)
For every non-trivial finding in LM1-LM23, give the closest implementation on our rig:
- pivot rotation keys (degrees, frames, easing);
- SIMPLE_DEFORM bend angle and origin placement for curved limbs;
- pivot scale for stretch, with ratio and hold;
- pose-card swaps vs continuous deformation;
- procedural noise / F-curve modifiers for idle life, cycle offsets, overlap delays per joint;
- a "gesture generator" outline (inputs: VO word timings and stress; outputs: limb keys).
Give a number or range for each, and rate difficulty (1 easy - 5 hard) and look impact (1 - 5).

LM21 ALWAYS-MOVING LAYER AND ALIVE-WHEN-STILL (v2)
- idle drift, living hold, moving hold, hold-breaking, micro-motion, breathing (rate Hz, amplitude px, which parts), weight-shift cadence (s between shifts), sway period and amplitude (px and degrees), periodic loop vs noise-like wobble (dominant frequency, number of overlaid frequencies), redraw "boil" jitter;
- % of frames in which ANY limb of a visible character moves more than 1 px, 2 px, 5 px; longest fully frozen limb interval and longest fully frozen character interval (frames); values per character type (lead, doubter, crowd / extra, animal) and per shot scale;
- whether idle is a visible loop (loop length in frames) or unique; how it behaves across a shot change and at the start and end of a named action.

LM22 OVERLAP, LAG AND SETTLE NUMBERS (v2)
- lag in frames between torso, upper arm, forearm, hand and mitten (median and range per segment), overshoot % past the target pose, settle time in frames, damped-oscillation cycles to rest and decay ratio, drag (hands trailing the body), reverse lag, hand-before-head or head-before-hand lead;
- animation on ones / twos / threes / fours per limb segment (count distinct frames), mixed timing within one limb, hold-duration histogram, direction-change rate per second, easing family per segment.

LM23 CROWDS, EXTRAS AND SHOT-SCALE DEPENDENCE (v2)
- do background characters and extras move freely, how much and in what loops; crowd phase diversity vs unison; repeated clips visible; foreground vs background motion budgets; limb amplitude vs shot size; cropped or off-screen limbs; motion while the camera moves vs is still.

LM24 FREE-MOTION LAYER SPEC WITH TESTS (v2; extends LM19)
- default parameters with a tolerance band and an evidence grade for three sublayers: (1) idle / living-hold, (2) continuous gesture stream (talking hands: stroke rate per second, amplitude, rest-pose probability, behaviour during pauses and listening), (3) secondary / overlap (segment lag frames, overshoot %, settle frames, drag, procedural noise amplitude and frequency per limb);
- the rule for blending the layer out when a named action (from our motion library) starts and back in after it, so named actions stop reading as isolated clips;
- pass / fail tests a script can run on a rendered clip, for example: share of frames with any limb moving >= X; longest frozen interval <= Y frames; median segment lag within Z; direction-change rate within a band; stroke-to-stress lag within a band; write limbs\LIMB_STATS.csv (video | character type | shot scale | field | value | tag | grade).

LM-ZZ EXTRA (mandatory): for each video, list at least 20 further movement, gesture, animation, dance, mime or biomechanics terms NOT named in LM1-LM24 that the best animators and movement analysts would use for what you see. One line each: term | what it is here | value or example | timestamp | tag.
</taxonomy_limbs>

<plan>
STEP 0 (do now, then STOP and wait for my "GO"):
1. Read _visual-pack\RESUME.md first. Then read VOCABULARY.md, MOTION_LIBRARY_README.md, MOTION_CATALOGUE.json, EXPRESSION_LIBRARY_README.md, the top of rick-master-guide.md and RENDER_SPEC. Search RULES_CONSOLIDATED.md and 05_gap-report.md for every script / VO / beat rule and every motion / limb / gesture rule. Skim the earlier outputs named in <files> for anything on scripts, VO, gestures or limbs.
2. Write _scripts-limbs-output\INVENTORY.md. For each group SC1-SC22 and LM1-LM24, one line per cluster: what our documents and the earlier runs already say (file and section or rule number), its status tag, and "NOT COVERED" where nothing exists.
3. Confirm every video exists and opens: file name, size, duration, resolution, fps, and whether captions with word timing exist. Say how you will view video (playback vs extracted frames), how you will get word timings (captions vs your own transcription), and how you will label limbs (by hand on sampled frames vs a pose estimator). Ask permission BEFORE installing anything. Helper scripts, frames, transcripts and pose data go only inside _scripts-limbs-output\_work\.
4. Post a plan, an estimate of how many "continue" rounds you expect, and the 15 areas where you expect our biggest gaps (scripts and limbs separately). Wait for "GO".

STEP 1 (one video at a time). ORDER: 27, 26, 22, 24, 21, 23, 25, 10, 14, then 28-33 and 20, then 01-09, 11-13, 15-19, then any newer video.
- SCRIPTS: produce a full timestamped transcript (word timings where available) in _work\, then analyse it against SC1-SC22.
- LIMBS: sample at least 6 frames per second during every gesture (every frame for fast moves), plus every shot change. For at least 3 shots per video, label limbs frame by frame. Crop and zoom on hands and elbows.
For EVERY video write:
- scripts\<id>_script.md: header (duration, words, wps, story type, cast) + a beat table + one section per group SC1-SC22 + SC-ZZ + "what this video adds" + "could not determine";
- limbs\<id>_limbs.md: header (characters, shots, gesture count, gestures per second) + a per-shot gesture table (time and frame | character | gesture type | phase timings | Effort | hand shape | arm zone | stretch / bend | synced word | tag) + one section per group LM1-LM24 + LM-ZZ + 3 signature free-movement phrases written as exact key-by-key rebuild recipes + "could not determine".
There is no word limit. Split a file when it passes about 4,000 words (name it _part2.md). Save each file the moment it is finished, and update _scripts-limbs-output\PROGRESS.md (done / pending per part, next step), so that after any cut-off "continue" resumes from PROGRESS.md without redoing work.

STEP 2 (after all openable videos are done; first a spot-check): re-measure at least 5 [MEASURED] values per batch of 4 videos with a second, independent look or computation; report agreement; redo a file when a check fails. Then write the deliverables.

SCRIPTS deliverables:
- scripts\SCRIPT_REPORT.md:
  (1) the "Script DNA" in 25 lines (what holds in 80 %+ of videos, with numbers);
  (2) per-group consolidated findings with ranges, medians, per-story-type differences and era drift;
  (3) the master beat template per story type;
  (4) the line-function template;
  (5) the VO performance spec (wps, pauses, stress, pitch);
  (6) the comedy-mechanics catalogue;
  (7) the 15 highest-impact things our scripts still lack.
- scripts\SCRIPT_GAP_TABLE.md (format below).
- scripts\SCRIPT_WRITING_RECIPES.md: step-by-step recipes a writer follows to draft a new script in this style on ANY topic, with a pre-recording checklist. Describe functions and patterns only; no Rick lines.
- scripts\SCRIPT_VOCABULARY.md: every term used, with a plain definition and where seen.
- scripts\SCRIPT_TERM_COVERAGE.md: every SC term, seen in N of M videos / not seen / cannot tell.

LIMBS deliverables:
- limbs\LIMB_REPORT.md:
  (1) the "Movement DNA" in 25 lines;
  (2) per-group consolidated findings with ranges and medians;
  (3) the gesture-family catalogue with frequencies;
  (4) the free-movement system (LM19) as the main section;
  (5) the per-archetype movement signatures;
  (6) the "never" list;
  (7) the 15 highest-impact things our animation still lacks.
- limbs\LIMB_GAP_TABLE.md (format below).
- limbs\GESTURE_FROM_SCRIPT_RECIPE.md: how to turn any VO line (with word timings and stress) into Rick-style free limb keys for our rig, with worked examples on 5 invented neutral sentences.
- limbs\BLENDER_LIMB_RECIPES.md: the LM20 translations grouped by task, with settings and a test-clip suggestion.
- limbs\LIMB_VOCABULARY.md and limbs\LIMB_TERM_COVERAGE.md, as for scripts.

GAP TABLE FORMAT (both parts), one row per finding:
| id | group | what Rick does (value, with video id and timestamp) | what our documents say (file, section or rule number) | gap type | proposed new or revised rule | numeric value or range | how a script could test it | implementation (writing recipe or Blender setting) | difficulty 1-5 | impact 1-5 | tag | grade | priority |
Gap types: MISSING, WRONG, LOOSE, STALE, COVERED, UNCLEAR. Priority 1 = the biggest change to how our videos read AND cheap to apply; 3 = minor. Mark any finding that contradicts an existing rule (give the number).

Finish with a 15-line chat summary and the paths of all deliverables.
</plan>

<evidence_rules>
Tag EVERY claim with exactly one of:
- [MEASURED]: read directly from frames, audio or captions, with video id and timestamp or frame number, and the method in one clause;
- [TRANSCRIBED]: wording you transcribed from audio, where no caption file exists;
- [INFERRED]: a reasoned guess, with its basis in one clause;
- [UNCERTAIN]: cannot tell.

For every measured number, also give a grade:
- RULE: two independent passes by you agree on at least 99 % of 20+ compared fields;
- GUIDANCE: 75-98 % agreement, or a single pass whose agreement you report;
- UNCERTAIN: below 75 %, no rule.
Do not claim RULE unless you actually ran the second pass.

Never fill a gap with a plausible number. Never claim to have watched, heard or sampled something you could not open. Use only the provided files and footage plus standard professional terminology, and no outside knowledge about the channel. Cite only terms and sources you are certain of; if unsure, write [uncertain]. Deliver conclusions, evidence, a brief rationale and remaining uncertainty, not a reasoning trace. Specificity is rewarded; vague words ("nice", "dynamic", "natural") are not findings.
</evidence_rules>

<constraints>
- Usage limits apply (5-hour and weekly). Token use is NOT a concern for this run: go deep. Save work after every video.
- Read-only on all existing files. Write only inside _scripts-limbs-output\ and its subfolders.
- Ask me before any other file action, any download, any install, or any step that sends data off this computer.
- Do NOT edit our documents or renderer: report only.
- Quote Rick's narration only in short excerpts (at most 12 words) as evidence, and keep full transcripts inside _work\. Never propose reusing his lines, jokes, footage or music. Our scripts must be original: describe structure, function, rhythm and technique only.
- Do not identify the voice actor or any real person. Describe the delivery only.
- Stop after the deliverables are written.
</constraints>

<success_check>
Done when:
- INVENTORY.md covers SC1-SC22 and LM1-LM24;
- EVERY video that can be opened has scripts\<id>_script.md and limbs\<id>_limbs.md addressing every group plus the ZZ lists;
- all deliverables above exist, including the LM19 free-movement system and GESTURE_FROM_SCRIPT_RECIPE.md;
- every claim has a tag, a grade where numeric, and a video id plus timestamp;
- both TERM_COVERAGE files list every term;
- you list what could not be seen, heard or measured.
</success_check>

Begin with STEP 0 only.
```

## Advice note
- **Model and setup:** Gemini 4 Hydrogen at the highest reasoning level, with the same Handoff workspace as the earlier runs. No orchestrator. Use helpers only if the picker offers Hydrogen helpers (max 3).
- **Order of work:** the newest videos first, then the 21-25 set, then the rest. A cut-off run is still useful. Expect many `continue` rounds, because this run is deliberately unlimited in depth.
- **Results:** everything lands in `rick-reference\_scripts-limbs-output\`. Bring back these files and we fold them into the rules, the guide, the script gate and the motion library, as after the earlier sweeps:
  - `scripts\SCRIPT_GAP_TABLE.md`, `scripts\SCRIPT_REPORT.md`, `scripts\SCRIPT_WRITING_RECIPES.md`
  - `limbs\LIMB_GAP_TABLE.md`, `limbs\LIMB_REPORT.md`, `limbs\GESTURE_FROM_SCRIPT_RECIPE.md`, `limbs\BLENDER_LIMB_RECIPES.md`
