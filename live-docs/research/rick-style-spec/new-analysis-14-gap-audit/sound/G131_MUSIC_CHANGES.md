# G131 MUSIC CHANGES (Dec 7 15:58Z) - WITHDRAWN 15:59Z, G73/T017 STANDS
**Correction (15:59Z):** the "one cue, no swaps" reading below is WRONG. G73 (Antigravity T017: 8 videos including #21 and #24, judged by ear plus a mid/side music extraction) found 4-5 cues per video with 3-4 instant swaps on tone or time cuts. On #21, T017 swaps sit at 15.5, 31.8, 43.2 and 54.5 s. My full-mix bass-chroma probe found none of them. Cues share a similar low register, VO masks the rest, and 3 s windows blur instant swaps. So the low novelty means the probe is blind, not that there is one cue. The #21 bass break at 44.1 s ('Then, one rainy morning') is the T017 swap at 43.2 s, i.e. part of a swap, not a separate stop-time device. Rule 622 (G73) stands unchanged. The rvk4c 26.2 s change is consistent with a swap, so keep it and follow 622 (4-5 cues). Lesson: do not judge cue structure from full-mix chroma; use T017's by-ear and mid/side method.

--- original text (kept, append-only) ---
Question: does Rick's bed change cue, drop out or stinger, and where do those changes sit against the words?
There are no separated stems locally, so I used the bass band of the full mix, where the VO is weak.
- Cue swaps: bass chroma novelty (<220 Hz CQT chroma, 3 s before vs after, cosine distance). Script /root/g131/mc.py.
- Drop-outs: <150 Hz RMS more than 12 dB under the median for at least 0.3 s. Script /root/g131/drop.py.
Videos: Rick #21, #23, #24, #25 (newest tier) and ours rvk4c. INFERRED; this is the full mix, not a stem.

## Cue swaps: none
- Rick's novelty is low throughout: median 0.018-0.033, p95 0.053-0.068. The peaks are weak (0.09-0.12), 1-3 per video.
- So each video is ONE loop/cue from frame 0 to the end, with no swap to a new cue. This matches the guide (section n.3: never stops, starts frame 0).
- The weak peaks sit at sentence starts or on the turn word: #24 9.85 s 'But somehow' (-5 f), #23 22.4 s before 'But', #25 49.8 s 'So, instead' after a [music] gap, #21 59.3 s on the ending. They look like chord or loop-section changes inside the same cue, not new cues.
- Ours (rvk4c): one stronger peak (0.14) at 26.2 s. That suggests a real section or cue change in our score; check it against the script.

## Short drop-outs (stop-time breaks)
- Rick: 0, 0, 2 and 5 per video (median ~1 per minute), each 0.30-0.50 s long.
- They land on a sentence-opening discourse word within -4..+7 f: 'Sir,' (+1 f), 'Then,' (+0 f), 'So,' (-4 f), 'Well,' (+5 f), plus a breath before a reveal ('10,000 samurai' +7 f, '[music]' gap +4 f). The bass stops for a beat while the narrator turns the story, then the loop resumes.
- #25 (an explainer with a question-and-answer rhythm) uses them most (5). Quiet narrative videos #23 and #24 use none.
- Ours rvk4c: 3 (14.7 s, 38.7 s, 57.0 s), not yet matched to words because rvk4c has no captions json.

## Rules of thumb for our score
1. Use one cue for the whole video. Do not swap to a new track at the turn; the existing rise/step rules (+3..+11 dB on events, 396a swing) carry the turn.
2. Optional stop-time: 1-2 bass breaks of 0.3-0.5 s on a sentence-opening turn word ('So,', 'Then,', 'Well,', 'But'), starting -4..+5 f from the word. Use them more in question-and-answer explainers.
3. Any loop-section or chord change should land at a sentence start or on 'But', never mid-sentence.
