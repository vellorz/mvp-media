# 01 SCRIPT, VOICEOVER, CAPTIONS (playbook section, drafted 2026-12-16)

Repo = github.com/vellorz/mvp-media. Branches named by suffix: `5kt6vs` (HEAD a4ef81c), `tkrtgf` (HEAD b033b0e), `y5yn2m` (HEAD df6c42b, rule 690 commit). (shas = branch HEAD at read time.) Worked example: `modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/` (see Sources).

## 1. Steps

**S1 Beat table + script.** In: poster place and a sourced fact table. Write one SCRIPT_GATE.md in the build folder, copying the layout of the Reykjavik SCRIPT_GATE.md: a fact table (claim, source wording, status), then gate rows. Pick the template first (rule 451: A hero gamble / B mystery / C second-person / D escalating system; recipes in `research/rick-style-spec/new-analysis-10-antigravity-scripts-limbs/scripts/SCRIPT_WRITING_RECIPES.md`).
Beat windows, laid on a 3.75 w/s estimate in script_timeline.txt (one line per sentence: start-end s, % of words, word count, text):
| Beat | Window | Rule |
|---|---|---|
| Hook: strange act or impossible rule, sentence 1 from t=0, no date-first/place-first opener, no "did you know" | 0-3 s, 9-21 words | 173, 174, 325, 457 |
| "You see," world rule | 3-8 s (Template A), or Slot A 3.7-14.3 % / Slot B 64.4-86.6 % of words / omitted, named in the gate | 325, 452 |
| ONE protagonist (a role, not a name) with a goal | whole script | 175, 323, 325 |
| Doubter: one quoted mocking line of 6-12 words | 8-15 s (owner gate); 450 accepts 4-19 s, Template A only | 323, 325, 450 |
| 2-3 escalations with time markers / hinges | 15-35 s | 173, 325 |
| Turn | 70-75 % of runtime | 325 |
| Reveal | 70-90 % of runtime (not the older 50-85 %) | 325 |
| Payoff on the LAST word, inside the poster scene; no CTA, never "[place], on your wall"; video ends <= 1.2 s after the last word starts | end | 177, 178, 458 |
Shape and diction (rule 455): 13-18 sentences, sentence median 11-16 words, >= 2 micro-punches of <= 6 words, none over 32 words, never three 20+ word sentences in a row, <= 1.32 syllables/word, Flesch-Kincaid 3.5-6.0, >= 25 % of sentences open on a hinge (So/But/Then/Until/Instead/Yet/You see), 1-4 spoken numbers spelled as spoken, at most one proper name.
Word count: 200-245 words. This is where rule 455's range (160-245) overlaps 55-70 s at the 3.55-3.75 w/s target (Reykjavik: 200 words gave 56.5 s).
Rule 533: every planned cut names the narration word that earns it (a new verb, object, place or character). A line with none gets a camera move inside the current scene, never a new scene. Hand this column to the camera step.
GATE: every row PASS, with the file dated before any VO file (323). Any FAIL means rewrite the script, never widen a window. There is no script_stats tool in the repo, so syllables/FK/hinge counts are computed by hand and printed in the gate.

**S2 Generate ONE take.** In: the gated text. Tool: ElevenLabs (connector `creative_generate_speech`, or the ElevenLabs UI). Voice `Aq10mIsYczmkxnkgtcvX` "MVP Narrator (Rick-style)", model `eleven_v4`. Open the text with the tag `[energetic, playful storytelling]`; keep other tags as before. Spell numbers out ("nineteen forty-four"; rule 459). One take, finished and measured (S3-S5) before the next (690; DEFAULT_BUILD allows 2 takes, keep fewer pauses). Never use Drew `q0IMILNRPxOgtBTS4taI` (retired) or the locked clone `Pq4c50Q2qu1tLhh5sLT5`. Out: `take_A.mp3`. GATE: the file exists and the script text is unchanged.

**S3 Rick finish.** `sh rickvo.sh take_A.mp3 take_A_rick.wav`. Source: `/mnt/project-files/handoff/2026-12-09_narrator/rickvo.sh` (byte-identical copy at y5yn2m `tools/narrator/rickvo.sh`; keep rickify.py and rick_vo_ltas_4096.npy beside it). Chain: rickify.py caps every silence at 0.14 s, match-EQs to Rick's LTAS (clamped +-9 dB), applies highpass 80 Hz, comp 4:1 at -24 dB, limiter and loudnorm -14 LUFS / TP -2. Then `asetrate=44100*0.94,atempo=1.0638`, which lowers pitch and formants about 1 st and keeps the pace. Do NOT use tkrtgf `gap-audit/kit/rickify.py`, which is a different, older file. GATE: output is -14 LUFS and pitch measures per S4.

**S4 Word timings ("forced alignment").** The team has no true forced aligner. Word times come from Whisper word timestamps. Tool: 5kt6vs `engine/cartoon-3d/audio/havasu/tr.py` (faster_whisper small.en, `word_timestamps=True`): `python3 tr.py VO.wav VO.tr.json`. It writes `[{"w","s","e"}]`. Convert that to the build format `[["word", start_s, end_s], ...]` (the format of `render-test/rvk7/sound/vo_v2_narrator690.words.json`), e.g. `python3 -c "import json,sys;json.dump([[d['w'],d['s'],d['e']] for d in json.load(open(sys.argv[1]))],open(sys.argv[2],'w'))" VO.tr.json VO.words.json`. Check the token count and the last tokens against the script, and clamp the speech span to the WAV duration (rule 459). Fix misheard names by hand (captions use this text). GATE: the words file has the same word count as the script.

**S5 Pace and prosody, then retime.** In: take_A_rick.wav plus its words file.
- w/s = words / (last word end - first word start). F0, span and pauses: `python3 vomeasure.py take_A_rick.wav` (mount narrator folder; needs parselmouth). Rule 454 asks for pitch bounds 60-500 and 65-450 both. vomeasure only does 60-500, so the second bound has to be run by hand.
- Rule 338: a take under 3.25 w/s means shorten the script, not the pauses. Reykjavik take A read 3.35 w/s after rickvo.
- Retime to the 3.55-3.75 target with formant-preserving rubberband, tempo kept inside 1.00-1.08 (597): `ffmpeg -i in.wav -af "rubberband=tempo=T:formant=preserved:pitch=1" out.wav` (the call inside tkrtgf `gap-audit/kit/votight.py`; `votight.py IN OUT --target SEC` does tighten + stretch and prints pause counts). Then add the 80 ms head lead so the VO starts at 0.00-0.10 s (457). Reykjavik: tempo 1.0572, 59.69 s -> 56.50 s, 3.54 w/s.
- If the VO drops into an already-built timeline, rubberband to the old length and diff the words (difflib). Drift <= 0.5 s needs no re-time (guide v2.57; Reykjavik median +0.05 s, max 0.46 s).
- Re-run S4 on the FINAL wav. Every downstream time comes from that file.
Out: `vo_final.wav`, `vo_final.words.json`, VO_PACE.txt (copy the Reykjavik layout: voice, takes, raw and final w/s, tempo, longest gap, pause counts raw and final, F0 median and span, beat times on audio).
GATE (all must hold, else re-record, one take at a time):
- 3.4-4.1 w/s (rule 179/324), target 3.55-3.75 (453);
- no gap over 600 ms (453);
- <= 4 silences >= 250 ms (597; the votight.py `p250` count);
- F0 span >= 15 st, aim 18-23 (454);
- doubter 8-15 s, turn 70-75 %, reveal 70-90 %, measured on real word times (324/325);
- length 55-70 s.

**S6 VO timeline / offset.** Convention: blend frame = 30 x VO-file seconds, and VO time 0 is video frame 0 for a full build. The 5.9 s number is the Reykjavik PILOT only. That pilot rendered frames 177-893 (S04-S12), so asm7.py and the music used the mix sliced from 5.9 s (frame 177), and captions on that clip need OFFSET = -5.9 with AUDIO_START = 5.9. A full video uses OFFSET 0, AUDIO_START 0. Write the chosen offset in VO_PACE.txt. GATE: the first caption swap and the first SFX transient land within 2 f of word 1 on the assembled file (457).

**S7 Captions at assembly.** Tool: 5kt6vs `render-test/rvk7/captions567.py` with font tkrtgf `gap-audit/kit/fonts/Poppins-Bold.ttf`:
`python3 captions567.py PICTURE.mp4 vo_final.words.json OFFSET Poppins-Bold.ttf OUT.mp4 MIX.wav AUDIO_START`
It burns white Poppins Bold with a black stroke of 0.0072 W, fill x-height 0.0205 H, centre 0.703 H, with no box, shadow or halo. Swaps are hard, 1 f before the word, at 30 fps. It prints the card count, cards per second and the font size in px.
GATE:
- cards/s inside 2.73-3.06;
- then `python3 rickcheck.py OUT.mp4 --vo vo_stem.wav --bed bed_stem.wav` (tkrtgf `gap-audit/scripts/`, which calls captions.py and capxh.py on 1 fps stills) must report caption centre 0.691-0.706 H, stroke 3.8-4.6 px @540, and x-height in band;
- spot-check 10 cards against the audio: 0-1 f early, never more than 2 f late;
- no face under the caption band (rule 344; a camera-step item).

**S8 Hand-off.**
- To music/SFX (sound step): `vo_final.wav` plus the offset. Run tkrtgf `gap-audit/kit/sound167/soundplan.py`: `cues shots.json --vo vo_final.wav`, `sfx events.json --vo vo_final.wav`, `mix vo_final.wav cues.json hits.json mix.wav` (stems for rule 571; VO untouched).
- To motion/camera: `vo_final.words.json` via env `WORDS=` (5kt6vs rvk7 gestphrase/posebeat/seatbeat/headpass read it; key frame = 30 x word time).
- Also hand over the S1 "earning word" column (533) and the beat times from VO_PACE.txt.
GATE: every consumer reads the same file. Record its sha256 in VO_PACE.txt.

## 2. Rick targets
| Target | Value | Grade |
|---|---|---|
| Caption on-frame timing and text | 3,830/3,834 fields agree, 1,278 events | MEASURED 99.9 % |
| Caption centre y | 0.703 H, 24/24 videos | MEASURED |
| Caption fill x-height | 0.0205 H, 20/24 in 0.0198-0.0208 | GUIDANCE 83 % |
| Stroke / font | ~0.0072 W, crisp, no halo/box; Poppins Bold is the closest open font (fit err 0.028) | stroke MEASURED; font INFERRED |
| Words per card | 1 word in >= 75 % of cards, 2 at p90, 3 as normal max; rate 2.73-3.06 cards/s; dwell median 10 f; hard swaps | GUIDANCE (from the 99.9 % caption set; distribution, not a rule) |
| Swap offset to the word | median -1.0..0.0 f, 77-95 % within +-2 f (ASR times) | GUIDANCE |
| Pace | 3.35-4.08 w/s, 31/33 inside 3.4-4.1, median 3.66; target 3.55-3.75 | MEASURED (rule 453 [R]) |
| Longest speech gap | <= 600 ms (max 560 ms, 33/33) | MEASURED |
| Silences >= 250 ms | Rick 0-4 per video (10 videos, demucs) | GUIDANCE (rule 597, owner-approved) |
| F0 median / span | 190 Hz (p10 169, p90 198), span 19.9 st (17.5-26.6); approved take 200 Hz | GUIDANCE (rule 454 [G], 92-94 % spot check) |
| VO onset + opener transient | 0.00-0.10 s, transient <= 60 ms, 33/33 | MEASURED (457) |
| Ending | <= 1.2 s after the last word starts, no CTA, 33/33 | MEASURED (458) |
| Doubter | present in 15/33 (45.5 %), at 8-15 s in 8/33 | GUIDANCE 45 % (the 8-15 s gate is an OWNER rule) |
| "You see," | 23/33 (69.7 %), Slot A or Slot B | UNCERTAIN < 75 %, used as a template rule |
| Reveal 70-90 %, turn 70-75 % | five-video finding, not blind-checked | INFERRED (owner gate 325) |
| Narrator timbre | voice-print 0.631 vs Rick (same-voice ~0.69) | MEASURED on our take, not a Rick band |
| Poster in the payoff scene | 0/33 Rick | OWNER brand insertion (178/458), not Rick |

## 3. Known open faults / not proven yet
1. captions567.py groups up to 3 words / 14 characters (short function words join the next word) and can break rule 567's "one word, two only if <= 7 characters together". No captioned render has been audited with captions.py/capxh.py yet; the swarm audit called missing captions the top fault (v8). The 2.73-3.06 cards/s check catches over-grouping, so print it.
2. No forced aligner, only Whisper word timestamps (small.en in tr.py; Reykjavik used base.en). Word-start error is unmeasured, and Rick's caption offsets were also measured on ASR times.
3. Rule conflicts: 453 keeps 30-65 breaths >= 150 ms, but rickify caps every silence at 0.14 s (approved take: 0 pauses); 690/597 (newer, owner) win, so 453's breath count FAILS by design. Doubter window: 325 (8-15 s) vs 450 (4-19 s, Template A only) is still pending the owner.
4. Rule 690 is in the rulebook on y5yn2m (df6c42b) but not in tkrtgf's RULES_CONSOLIDATED.md copy. Read both.
5. gaps.py is not a CLI (hardcoded paths). Use votight.py's printed counts for 597. No script_stats tool exists.
6. Raw pace for the new voice is known from one script only (Reykjavik 3.35 w/s after rickvo). DEFAULT_BUILD's "2 takes" and 690's "one VO at a time" are read here as sequential takes.
7. rubberband needs ffmpeg with librubberband; captions567.py assumes 30 fps.

## 4. Sources
- Rules: y5yn2m `engine/cartoon-3d/RULES_CONSOLIDATED.md` (690, l.1083); tkrtgf same file: 173-179, 323-325, 338-339, 449-459, 533, 559-572 (567, 571), 597.
- `/mnt/project-files/handoff/2026-12-09_narrator/` rickvo.sh, rickify.py, vomeasure.py, final/index.html.
- 5kt6vs `render-test/rvk7/` captions567.py, DEFAULT_BUILD.md (step 0), asm7.py (5.9 s slice), sound/README.md, sound/vo_v2_narrator690.words.json, gestphrase/posebeat/seatbeat/headpass.py; `engine/cartoon-3d/audio/havasu/tr.py`.
- tkrtgf `gap-audit/kit/` votight.py, captions_rick.py, fonts/, sound167/soundplan.py; `gap-audit/scripts/` rickcheck.py, captions.py, capxh.py, gaps.py.
- `research/rick-style-spec/` rick-master-guide.md (x.7, bd, 2i-3, v2.55, v2.57), 05_gap-report.md (AT.3, AT.8), phase3/narration-stats.md.
- `handoff/2026-11-22_schedule-redesign/thursday-task-prompt.txt` ("SCRIPT AND VO GATES", line 66; Voice line 44).
- Worked example: `handoff/2026-11-29_sunday-run/wed-reykjavik/` SCRIPT_GATE.md, VO_PACE.txt (Drew-era numbers), script_timeline.txt, audio/vo_final_v2_narrator690.*.
