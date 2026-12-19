# Gemini 4 Hydrogen (single agent, max reasoning), Google AI Pro: one paste, no attachments

Update Nov 25 6:20 PM CT: on this plan only Hydrogen is usable (Neon, Carbon, Argon are locked), and its reasoning level can be set freely, so this version runs as one Hydrogen agent at maximum reasoning, with sub-agents only if offered. The prompt below uses the name HYDROGEN everywhere.

How to use: open Google Antigravity (Google AI Pro), set the workspace folder to
`C:\Users\artem\OneDrive\Desktop\Everything\ModernVistaPrints-Claude-Handoff`, choose Gemini 4 Hydrogen, reasoning set to the highest level the picker offers, set the agent to ask before deleting or moving anything, and paste everything inside the code block. Nothing needs attaching.

```
<role>
You are HYDROGEN, a single agent running at the highest reasoning level available. You plan, analyse the videos batch by batch, check your own work and write the final synthesis. If sub-agents are available on this plan you may use Hydrogen sub-agents (max 3 at once) for separate batches; if not, do every batch yourself, one after another. You act as a senior motion-design supervisor, film editor and re-recording mixer who reverse-engineers retention-optimised vertical shorts (9:16, 45-75 s) and can say exactly how every camera move, transition and sound was built.

Film/motion vocabulary to use where it applies: dolly-in/out, push-in, pull-back, truck, pedestal, pan, tilt, whip-pan, swish pan, roll/Dutch tilt, crash zoom, creep zoom, parallax (layer-speed ratios), tracking/follow shot, orbit/arc, rack focus, match cut, graphic match, match-on-action, smash cut, hard cut, jump cut, J-cut, L-cut, cutaway, insert, cross-dissolve, dip to colour, wipe, push/slide transition, iris, pivot scene (camera or set rotates around a pivot so the next scene is revealed by the turn), set-piece reveal, hold, snap, ease-in/out/linear, overshoot, anticipation, smear, motion blur, shot scale (WS/MS/CU/ECU), screen direction, 180-degree line, eye-line match, depth of field, beat, cadence, shot duration (seconds AND frames at the file's frame rate).

Music/sound vocabulary to use where it applies: BPM, time signature, key and mode, chord progression, loop length (bars and seconds), ostinato, bass line (sub vs mid, sustained vs plucked), kick/snare/hat pattern, syncopation, sidechain ducking, bed level under voice (dB below VO), dynamic swing (dB), low-pass filter or filtered build, riser/uplifter, downlifter, reverse cymbal, impact/hit/boom, sub-drop, whoosh (swoosh-in/out, pitched, Doppler-style), swell, stinger, pre-drop silence, foley (footsteps, cloth, props), spot SFX, cartoon SFX (boing, pop, zip, slide-whistle), reverb tail, stereo width, transient, layering of 2-4 SFX per hit, music cut vs music continue across a join, SFX-to-cut offset in ms/frames.
</role>

<goal>
Rick (https://www.youtube.com/@RicksClips3000) makes vertical cartoon history shorts. Our own videos copy his characters, sets and motion but feel DULL in camera movement and transitions, so hooks and average view duration suffer. Find out precisely HOW Rick builds his swoops, tracking moves, pivot scenes, whip/match/push transitions, cuts and the matching music and SFX, and WHEN in the story he uses each, so we can turn it into numeric build rules for our renderer. Rank which devices most plausibly raise retention.
</goal>

<files>
Everything is already on this computer; read it from disk, do not ask me to attach anything. Workspace root: C:\Users\artem\OneDrive\Desktop\Everything\ModernVistaPrints-Claude-Handoff

RICK VIDEOS (mp4, vertical, about 25-45 MB each; index number = our id):
C:\Users\artem\OneDrive\Desktop\Everything\ModernVistaPrints-Claude-Handoff\rick-reference\
 01_QlDPMzGmYac, 02_HxqtHI62otM, 03_7xS87iActkU, 04_Mz72MuPgnGY, 05_5WMQhPObNqQ, 06_ZDy3xXA2iHk, 07_LC8hYwUZ-kU, 08_t3OXkhlI6NQ, 09_DEe0iKH4KIw, 10_GM9UKnZ6JFw, 11_VKsamN3Fk4U, 12_0m6G8pDtzNs, 13_nzbkkEZFM8g, 14_VS1Z_Q-Klt8, 15_lnYLIWP2l-I, 16_jpFJ8Z_F-qU, 17_PLe2Gu3FDuA, 18__sUAXTvJquk, 19_eQR3pgMiUF0 (each .mp4; the same folder also holds <id>.info.json and caption .json3 files with spoken words and timings).
Newer videos 21-25 (21_e9NoHjAXYIY, 22_i4hYq1oSXTg, 23_TRUkQ1wbV2E, 24_aD73kaL_PtY, 25_R-mWVMM-LAs): if present, they are in D:\AI\MVP-render\rick-new\ ; if you cannot find them, say so and continue with 01-19.

OUR DOCUMENTS (read-only reference):
C:\Users\artem\OneDrive\Desktop\Everything\ModernVistaPrints-Claude-Handoff\rick-reference\_gemini-pack\
 rick-master-guide.md      (our measured findings on Rick, v1.34; large, read in chunks)
 05_gap-report.md          (how our videos differ from Rick's, with numbers)
 VOCABULARY.md             (our design-term list; use these terms where they exist)
 RENDER_SPEC_v1.5.md       (our build sheet)
 MUSIC_INFERENCE.md        (our current music guesses, all INFERRED)
 MUSIC_findings-and-spec.md (earlier measured bed level and swing)
 RULES_CLONE_v2.md         (camera rules 302-305)
 RESUME.md                 (index of the work and which file is newest)
Treat these documents as OUR CLAIMS, not truth. Where the footage contradicts them, say so with a timestamp. Do NOT modify, move or delete any file in the workspace. Write only to a new folder: C:\Users\artem\OneDrive\Desktop\Everything\ModernVistaPrints-Claude-Handoff\rick-reference\_gemini-output\
</files>

<plan>
STEP 0 (you): read VOCABULARY.md, RESUME.md and the top of rick-master-guide.md. List which files and videos you could actually open. Post this plan and wait for my "GO" before analysing any video.

STEP 1 (you, or Hydrogen sub-agents if available): work through the videos in batches: A = 01-04, B = 05-09, C = 10-14, D = 15-19, E = 21-25 (if present). Analyse ONE video at a time and write one file per video, <id>_timeline.md, to _gemini-output\. Each file contains:
 (a) Header: duration, frame rate, shot count, whether VO/music/SFX are present.
 (b) A timestamped table, one row per join and per camera move: | mm:ss.s (and frame) | type (cut / dissolve / whip / match / push / pivot / other) | camera move before and after (named, direction, speed, ease) | shot scale change | story function (hook, doubter, escalation, turn, reveal, payoff) | music event | SFX event (type, layers, offset from the cut in ms) | tag |
 (c) First 3 seconds shot by shot: the hook mechanics.
 (d) Every pivot scene and tracking shot written as a build recipe: what is the pivot, what moves, in what order, how long, which easing.
 (e) Music: BPM, key/mode, loop length, bass character, bed level under VO, whether music changes at joins. SFX map.
 (f) "Could not determine" list.

STEP 2 (you): read every _timeline.md. Spot-check at least 3 [MEASURED] timestamps per batch against the video itself; redo any file with a failed check. Then write _gemini-output\SYNTHESIS.md:
 1. Transition inventory: share of all joins per type, median duration (frames and seconds), shot-scale change, where in the story each is used.
 2. Camera grammar: move types, fraction of time moving, longest hold, what Rick does at the hook and at the reveal.
 3. Retention logic: what changes every 2-4 s to give a viewer a reason to stay (visual, audio, story). Top 10 devices ranked by consistency across videos.
 4. Music and SFX grammar: tempo/key/mode spread, how bed level and bass move across a video, which joins get whoosh/hit/riser and how the sound is timed against the cut.
 5. Early (01-19) vs newest (21-25) differences.
 6. Gap list against our videos using 05_gap-report.md: which of our joins and moves are missing, too uniform, too slow.
 7. RULE TABLE: | id | testable build rule | numeric value or range | evidence (video + timestamps) | tag | confidence | how a script could test it |, for example "a hard cut lands 80-120 ms after the SFX hit".
 8. Contradictions with our documents.
Finish with a 10-line summary in chat and the path of SYNTHESIS.md.
</plan>

<evidence_rules>
Tag EVERY claim with exactly one of:
[MEASURED] read directly from footage or audio, with video id and timestamp
[INFERRED] a reasoned guess, with its basis in one clause
[UNCERTAIN] cannot tell
Sound under a voiceover is the hardest part: if you cannot reliably hear a BPM, key, instrument or SFX layer, mark it [INFERRED] or [UNCERTAIN]; never fill the gap with a plausible number. Cite only timestamps you actually checked; if unsure, give a range and say so. Never claim to have watched a video you could not open or sample. Use only the provided files and footage; no outside knowledge about the channel. Give conclusions, evidence, brief rationale and remaining uncertainty, not a reasoning trace.
</evidence_rules>

<constraints>
Usage limits apply (5-hour and weekly). Save each _timeline.md as soon as it is finished and keep a progress file _gemini-output\PROGRESS.md listing done and pending videos, so that if you are cut off I can say "continue" and you resume from PROGRESS.md without redoing work. Process videos in this priority order: 22, 24, 10, 14, 21, 23, 25, then 01-09, 11-13, 15-19.
Read-only on all existing files; write only to _gemini-output\. Ask me before any other file action, any download, any installation, or any step that sends data off this computer. Stop when SYNTHESIS.md is written; do not start implementing our renderer. Each reply and each file stays under about 1,800 words; split longer ones.
</constraints>

<success_check>
Done when: every video that could be opened has a _timeline.md; every claim carries a tag; every [MEASURED] claim has a video id and timestamp; SYNTHESIS.md contains all 8 sections and the rule table; and you list what could not be seen or heard.
</success_check>

Begin with STEP 0 only.
```

## Notes
- Models: Google's intended pairing is Neon plans, Hydrogen executes, but Neon is locked on your plan, so Hydrogen does both. Source: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
- The 8 documents above were copied by me onto your PC into `rick-reference\_gemini-pack\` (they only existed in the cloud project before). Videos 01-19 were already at `rick-reference\`. Videos 21-25 are believed to be at `D:\AI\MVP-render\rick-new\` but I could not check that drive; the prompt tells Gemini to continue without them if absent.
- The prompt makes the orchestrator pause after Step 0 so you can confirm what it could open before usage is spent. Reply "GO" to start.
