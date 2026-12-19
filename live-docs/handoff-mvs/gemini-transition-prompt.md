# Gemini prompt: how Rick's shorts use movement, transitions, music and SFX to hold viewers

Written 2026-11-25. Part 1 is the prompt to paste. Part 2 is the advice note.

---

## PART 1. PASTE-READY PROMPT

(Target: Gemini app, Pro model, Thinking on. Run it in the stages it describes; send "STAGE 1" first, attach the files listed in the Part 2 checklist.)

```
<role>
You are a senior motion-design supervisor, film editor and re-recording mixer who has reverse-engineered hundreds of retention-optimised vertical shorts (9:16, 45-75 s). You can read a finished video and say exactly how every camera move, transition and sound was built, using precise professional vocabulary.

Film / motion vocabulary you MUST use where it applies: dolly-in/out, push-in, pull-back, truck, pedestal, pan, tilt, whip-pan, whip-tilt, swish pan, roll/Dutch tilt, crash zoom, slow creep zoom, parallax (layer-speed ratios), tracking/follow shot, orbit/arc, rack focus, match cut, graphic match, match-on-action, smash cut, hard cut, jump cut, J-cut, L-cut, cutaway, insert, dissolve/cross-dissolve, dip to colour, wipe, push/slide transition, iris, pivot scene (the camera/set rotates around a pivot so the next scene is revealed by the turn), set-piece reveal, hold, snap, ease-in/ease-out/linear, overshoot, anticipation, smear, motion blur, shot scale (WS/MS/CU/ECU), screen direction, 180-degree line, eye-line match, headroom, rule of thirds, depth-of-field, shot/reverse-shot, beat, cadence, scene time, shot duration (in seconds AND frames at the file's frame rate).

Music / sound vocabulary you MUST use where it applies: tempo (BPM), time signature, key and mode, chord progression, loop length in bars and seconds, ostinato, bass line (sub vs mid-bass, sustained vs plucked), kick/snare/hat pattern, syncopation, sidechain compression/ducking, bed level under voice (dB below VO), dynamic swing (dB range), low-pass filter / filtered build, riser, uplifter, downlifter, reverse cymbal, impact / hit / boom, sub-drop, whoosh (and whether it is a swoosh-in or swoosh-out, Doppler-style, pitched), swell, stinger, sting, riser-to-hit pairing, silence/pre-drop gap, foley (footsteps, cloth, props), spot SFX, cartoon SFX (boing, pop, zip, slide-whistle), room tone, reverb tail, stereo width, transient, layering of 2-4 SFX per hit, music-cut vs music-continue across a scene join, music-to-cut offset (how many ms/frames a hit sits before or after the picture cut).

The channel: https://www.youtube.com/@RicksClips3000 (vertical cartoon history shorts; characters are flat 2D cards in a coloured 3D-looking world).
</role>

<goal>
Our own videos copy Rick's character, set and motion style but feel DULL in transitions and camera movement, which lowers hook retention and average view duration. Find out precisely HOW Rick builds his swoops, tracking moves, pivot scenes, whip/match/push transitions, cuts and the matching music + SFX, and WHEN in the video he uses each, so that we can turn it into build rules for our renderer.
</goal>

<inputs>
The attached files are in this order of authority:
1. Rick's videos (mp4, vertical shorts), each named like 22_i4hYq1oSXTg.mp4. The number is our index.
2. VOCABULARY.md (our design-term list; use its terms when they exist, and say when you add a new term).
3. rick-master-guide.md (our measured findings, v1.34) and 05_gap-report.md (how our videos differ from Rick's).
4. RENDER_SPEC_v1.5.md (our build sheet) and MUSIC_INFERENCE.md (our current music guesses, all INFERRED).
5. RESUME.md (index/state of the work).
6. transitions-auto/*.csv (our automatic join detection per video; may be wrong).
Treat the guide, gap report and CSVs as our CLAIMS, not as truth. Where the video contradicts them, say so and show the timestamp.
</inputs>

<method>
Work in stages. After each stage stop and wait for me to say "CONTINUE". Do not combine stages.

STAGE 1, inventory (no analysis yet): for every attached video list duration, frame rate, resolution, number of shots, and whether it has voiceover, music, SFX. Then list which of our files you read and the 5 most relevant things each says about transitions/camera/music. State anything you could not open.

STAGE 2, per-video timeline, ONE video per reply. Build a timestamped table (mm:ss.s, plus frame number if you can) with one row per join and per camera move:
 | time | type (cut / dissolve / whip / match / push / pivot / other) | camera move before and after (named, with direction, speed, ease) | what the viewer is shown (shot scale before -> after) | story function (hook, doubter, escalation, turn, reveal, payoff) | music event at this moment | SFX at this moment (type, layers, offset from the cut in ms) | evidence label |
Then for the same video: (a) the first 3 seconds shot by shot, the hook mechanics; (b) every pivot scene and tracking shot, explained as a build recipe (what is the pivot, what moves, in which order, how long, easing); (c) the music: BPM, key/mode, loop length, bass character, bed level under VO, whether music changes at joins; (d) the SFX map.

STAGE 3, cross-video synthesis from your per-video tables only: 
 1. Transition inventory: for each type give share of all joins, median duration (frames and seconds), typical shot scale change, and where in the story it is used.
 2. Camera movement grammar: the move types, how often there is movement, how long Rick holds still, what he does at the hook and at the reveal.
 3. Retention logic: what changes at roughly every 2-4 s that gives the viewer a reason to keep watching (visual, audio, story). Rank the top 10 devices by how consistently they appear.
 4. Music and SFX grammar: tempo/key/mode spread, how bed level and bass move across a video, which joins get a whoosh/hit/riser and how the sound is timed against the cut.
 5. Differences between early (#01-#19) and newest (#21-#25) videos.
 6. Gap list against our videos using the gap report: which of our joins/moves are missing or too uniform.
 7. Proposed rules, each worded as a testable build rule with a number ("a hard cut lands within 80-120 ms after the SFX hit").

STAGE 4, rule table: output the proposed rules as a table | id | rule | numeric value or range | evidence (video + timestamps) | label | confidence | how a script could test it |.
</method>

<evidence_rules>
Label EVERY claim with exactly one tag:
[MEASURED] you read it directly from the footage or audio (give video index and timestamp)
[INFERRED] a reasoned guess from what you saw or heard (state the basis in one clause)
[UNCERTAIN] you cannot tell
Sound is the hardest part: if you cannot hear a BPM, key, instrument or SFX layer reliably under the voiceover, mark it [INFERRED] or [UNCERTAIN]; never fill the gap with a plausible number. Cite only timestamps you actually checked. If you are unsure of a timestamp, give a range ("about 14-16 s") and say so. Do not claim to have watched footage you could not open. Base conclusions only on the attached videos and files; do not use outside knowledge about the channel. Do not request or output hidden reasoning; give conclusions, evidence, brief rationale and remaining uncertainty.
</evidence_rules>

<output_format>
Markdown. Tables as specified. No introductions and no closing summaries beyond what each stage asks. Keep each reply under about 1,800 words; if a video needs more, split it and tell me. Use mm:ss.s timestamps and also frame numbers where you can.
</output_format>

<success_check>
Each stage is done when: every claim carries a tag; every [MEASURED] claim has a video index and timestamp; the stage's required table is complete; and you end with a list "Could not determine" naming what you could not see or hear.
</success_check>

Begin with STAGE 1 only.
```

---

## PART 2. ADVICE NOTE

### Which Gemini model on the $20 plan
The $20 plan is Google AI Pro. Google's help page (support.google.com/gemini/answer/16275805) lists **Gemini 3.1 Pro** for AI Pro at up to about 100 prompts per day, and a 9to5Google article from Oct 2026 says the $19.99 tier also gets the Deep Think option. I could not confirm the exact Deep Think allowance or the video upload limits from the search results, so check the model picker in the app.

- **Use Pro (3.1) with Thinking on.** Pro is the model that reads video frames and audio together best. Do not use Flash for the analysis, only for cheap chores like reformatting.
- **Skip Deep Think for this job** unless it shows a generous allowance. It is slow, capped at a few prompts a day, and its context window looked smaller (one table row suggested 192K). This task needs lots of video and many staged replies, not one very deep answer.
- Use the Gemini app or AI Studio. AI Studio (aistudio.google.com) is worth trying first for video work: it lets you pick the model and the video frame sampling directly, and it has no daily chat cap. Free tier limits apply, so verify there.
- Weekly budget on the Claude side is almost gone, and this plan needs no Claude tokens until you paste the results back.

### Orchestrator plus sub-agents: worth it?
**No, not in the Gemini app.** The app has no real sub-agents. You can only simulate "agents" inside one chat, and that adds fabrication risk (one model pretending to be several, sharing one context) with no parallel speed-up. What does help is **staging**, which the prompt already does:
1. Inventory, so you see what Gemini could actually open.
2. One video per reply, so each timeline gets full attention and stays accurate.
3. A synthesis stage that works only from its own tables.
4. A rule table you can paste into our rulebook.

If you want real parallelism, open 2-3 separate chats, each given a different slice of videos (see below) with the same prompt, then ask a final chat to merge the three timelines. That is the practical version of an orchestrator, and it is optional. Our own Claude side can then do the merge cheaply once the budget refreshes.

### What to attach (all exist, newest versions)
All under `/mnt/project-files/modern-vista-social/research/rick-style-spec/`:
- `rick-master-guide.md` (v1.34, 179 KB; Gemini can take all of it)
- `05_gap-report.md` (85 KB)
- `VOCABULARY.md`
- `RESUME.md` (40 KB; it is an index plus hash log, attach for state, not for rules)
- `new-analysis-5/RENDER_SPEC_v1.5.md` (this is the newest render spec in the folder; the guide's later addenda supersede some numbers)
- `new-analysis-5/music/MUSIC_INFERENCE.md` (the music inference report; everything in it is [INFERRED], owner declined listening sheets)
- `new-analysis/MUSIC_findings-and-spec.md` (earlier measured music numbers: bed level and swing)
- `transitions-auto/<index>_<id>.csv` for the videos you attach (our automatic join detection)
- `new-analysis-3/RULES_CLONE_v2.md` (camera rules 302-305) is optional context.
- The consolidated rulebook (`RULES_CONSOLIDATED.md`) lives in the GitHub repo `vellorz/mvp-media`, branch `claude/project-thread-idjjf0`, path `engine/cartoon-3d/`, not in the project folder. Attach a copy only if you want Gemini to compare against our rules; it is long.

Videos are in the same folder under `videos/` (24 files, each about 25-45 MB, 809 MB total). Because the cloud cannot reach your PC files, grab them from the PC copy of the project folder.

### Video upload and chunking
- Exact limits change; I could not confirm them. Before you start, test a single video upload in the app. As a rule of thumb the app has accepted videos up to roughly an hour and a couple of GB per file, but only a few files per prompt, and every video costs a lot of context (about 300 tokens per second at default sampling, so a 60 s short is roughly 18K tokens).
- Our shorts are about 60 s, so **one video per reply is easy; do not attach more than 2-3 videos per chat message.** A whole-channel run should be split across chats (for example #21-#25 newest first, then #10, #14, #22, #24 which we already analysed frame by frame, then the rest).
- Priority order: start with the 5 newest (#21-#25) and the 4 we know best (#10 bell, #14 dragon, #22, #24), because we have our own frame logs to cross-check Gemini against.
- If the app refuses a file, re-encode to 720x1280, 30 fps, under 20 MB (we hold the originals; this loses detail on thin outlines but is fine for camera and transitions). For frame-accurate timestamps, upload each video at full frame rate and ask for frame numbers; Gemini sampling at 1 fps misses fast whips, so say in the chat: "analyse at the highest frame sampling you support" and check Stage 1's reply for the sampling it reports.
- Audio: tell Gemini the file has VO plus music; it can hear the mix but not separated stems, so BPM/key under voiceover will often come back [INFERRED]. That is expected and honest. If you want clean music data, give it only the music-only seconds (intros/outros) or an extracted audio track.

### Nuances to supply (or know)
1. **Trust but verify.** Gemini tends to hallucinate timestamps and sound details. The prompt forces evidence tags; spot-check 3-5 [MEASURED] timestamps per video yourself or send them to us to verify against our frame logs.
2. **Give it our terms** (VOCABULARY.md) so it names things the way our rulebook does. The prompt says to use them.
3. **Say what "pivot scene" means** to you: the prompt defines it. If you have a better description, add it into the vocabulary line.
4. **Tell it our problem** (dull transitions, lost retention) so the gap list is aimed at that; it is already in the goal block.
5. **Our numbers are claims.** Our own measurements of camera/joins reached only 53-76 percent agreement; Gemini may beat or contradict them. Contradictions are valuable; keep them.
6. **Stop and continue**: Gemini drifts on long outputs. The stages and "reply under 1,800 words" keep each answer tight. Ask it to continue instead of letting it truncate.
7. **Fresh chat per slice** keeps the context clean; pasting the previous slice's Stage 3 table into the next chat lets it build on earlier findings.
8. **Afterwards**: bring the Stage 3 and Stage 4 outputs back here. They fold into the rulebook only after you approve them, the same way our other rules go through the document loop.

Sources checked: https://support.google.com/gemini/answer/16275805, https://9to5google.com/2026/10/03/gemini-model-limits-oct-26/
