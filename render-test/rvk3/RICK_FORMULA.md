# RICK_FORMULA - what a Rick video is, measured (owner order Dec 6 2026 10:17Z)

Owner order: copy EVERYTHING Rick does: graphic design, narration, scripts, character movement, every component. We tell different stories and add one payoff scene at the end; otherwise it is the same product.
This resolves the open scope of S9: the copy covers look, narration style, script structure, shot grammar and motion. Only the story content and the final payoff scene are ours. S8 (no logos, real people, implied endorsement) and S10 (never publish Rick frames, videos or transcripts) stay in force: this file holds measurements and paraphrased patterns only, no quoted lines.
Evidence = my own viewing of contact sheets (one frame at every narration segment of videos 01, 13, 23, 28) plus speech-to-text of all 33 reference videos (faster-whisper small.en, local) and ffmpeg cut detection. Numbers are MEASURED unless marked INFERRED.

## 1. Length and pace of the narration (33 videos)
- Duration: median 59.6 s, range 31.0 to 77.9 s (most 55-66 s).
- Narration runs from 0.00 s to within 0.4 s of the end. No intro, no silence at the start, no outro card.
- Speed: 3.7 words per second (range 3.36 to 4.07). About 215-245 words for a 60 s video, 110-160 words for a 30-45 s one.
- Sentences: median 15 per video, mean 14 words per sentence (median 13). Beats are short clauses of 3-9 s of speech.

## 2. Script shape (every video)
1. HOOK = sentence 1, spoken at 0.0 s: one bizarre or absurd action, past tense, concrete nouns, no setup (median 14 words). Openers: "He ..." 12 of 33, "If ..." 7, "A ..." 4, "They ...", "The ...", "There's ...".
2. WHY/EXPLAIN pivot "You see, ..." in 23 of 33 videos (median at 25% of the runtime, range 0 to 87%). It explains the real mechanism in plain words. Alternative pivots: "Wait, ...?" asked by a character, "Well, ...", "Apparently, ...".
3. ESCALATION: 8-12 short beats of cause and effect (setup, rival or doubter, complication, a character says a short line of dialogue in quotes-style speech, a visible reaction).
4. TWIST/REVEAL in the last 25-30% of the runtime: the mechanism pays off in a way the viewer did not expect.
5. LAST SENTENCE = the payoff line (median 18 words, longest sentence of the video); begins with "So" in 13 of 33. It restates the surprising result in one sentence.
- Dialogue is a character line inside the narration ("Hey, mirror man, maybe try wiping it."), delivered by the same narrator voice, a beat of 2-4 s.
- Style: plain spoken English, a dry deadpan joke every 3-4 beats, numbers stated flatly (5, 60, 10 years), no filler greeting, no call to action.
OUR ADDITION: after the last Rick-style payoff sentence, ONE payoff scene (our product moment). It is added; it never replaces the reveal.

## 3. Picture follows words (the rule our animatic broke)
- A NEW PICTURE FOR EVERY CLAUSE: about 20-24 distinct pictures in 60 s (a change every 2.5-3.5 s), and each picture SHOWS what the words at that second say. Not a stock image: the named person, place or object of that clause.
- Narration subject = on screen at the moment of the word (hook: the hooked person doing it at 0.0 s; "the officer" = an officer fills the frame; "a rich guy" = a rich guy in a white suit; "magnifying glass" = a macro of the flat flake; "dynamite" = the stick of dynamite).
- Picture changes mostly by CUT or by a camera move inside one set; hard cut detection on 1080x1920 at threshold 0.18 gives only 0-3 cuts in about half the videos because the cuts are between similar warm-lit sets, so count pictures by contact sheet (every clause), not by cut detector.
- EXPLAINER INSERTS (cutaway to a macro or diagram, no character): in 01 a car on a hairpin road and a loop diagram; in 23 a macro of a gold flake; in 05 the mirror flash. About 1 in 8 pictures.
- Reaction beats: a 1-2 s close on a face when something is said ("That's insane!" -> the speaker's face fills the frame).

## 4. Shot grammar (INFERRED from sheets; sizes are by eye until Antigravity T012 returns)
- Characters are almost always FRONT-ON to camera. 3/4 views appear, side-on almost never. Even walking or turning shots are shot from the front or a high 3/4.
- Subject size: single speaker = 45-90% of frame height (head and torso, often cropped at the knees); two-shot = 40-60% each; wide establishing = 15-30% with a very clear silhouette. Never a tiny figure in a large empty scene unless the sentence is about the place.
- Camera: eye level to the character's face, mild push-in during a beat, a slow drift on the establishing shots. Lens is wide enough to see the room (looks like 28-35 mm), shallow depth of field on props.
- Sets are 3D, lit warm and saturated (orange wood mine, teal and yellow kitchen, night blue exterior). Props are large, hand-modelled and readable at phone size (rifle, fridge, banner, key).

## 5. Captions
- Word-by-word burned-in captions on every video: bold white capitals/lowercase with a thick black outline, centred horizontally, at about 70% of frame height, one to three words at a time, switching on the spoken word.
- Their position never covers the face (they sit below the speaker's chin in close shots, in the lower third in wide shots).

## 6. Characters in motion (MEASURED by view; to be tightened by the limits table)
- Egg head, thick outline, bean torso, long thin legs, rubber-hose arms. Idle: tiny sways and weight shifts; talking: one arm gesture per clause (point, shrug, hand to chest, hand up); big body moves only on action words.
- Arms stay in front of or beside the torso; hands are never below the hip on a talking gesture, never over the head, never reaching the feet.
- The face is the acting: eyes and brows change on every clause (see RICK_EXPRESSION_ADDITIONS_2.md).

## 7. What our rvk3d animatic did against this (frames viewed Dec 6)
- Shot 1 was an aerial over roofs while the narration said a bookseller and kids; subject 1-5% of the frame; characters edge-on.
- 23 shots cut by frame ranges, not by clause; several shots held a place while the narration was about a person.
- Arm roots floating above the head; hands reaching the feet; arms too long.
- No word-by-word captions (INFERRED: check the build).

## 8. Build checklist derived from this (every video, enforced before a preview)
B1 One shot per narration clause; shot start = first word of the clause, within 0.1 s.
B2 The clause subject is on screen and centred at the moment of that word; subject height 45-90% of frame (close/medium) or 15-30% only for an establishing line about the place.
B3 Characters face the camera within 30 degrees at every frame of a shot; if a story action needs a turn, reshoot with the camera, not by rotating the flat card.
B4 Hook picture at 0.0 s shows the hook action.
B5 Pivot ("You see") gets an explainer insert (macro/diagram) when the mechanism is visual.
B6 Reveal shot is a close/medium on the reacting character, then the payoff line.
B7 Arm length 0.26-0.32 of body height; root on the torso, never above the neck base; hands never in the thigh/knee/foot zone during talk.
B8 Word-by-word captions on every frame.
B9 Look at one frame per second of the preview, and the first frame of every shot, before calling it done.
B10 Final shot = our payoff scene.
