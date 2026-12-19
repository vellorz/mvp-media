# Rick's faces over time: blinks, talk, swaps, turns, holds (Dec 6 2026, gap audit round 2, topic 1)

Owner 13:44Z Dec 6: "the faces of Rick and his characters, how often they change, if it's every frame or every couple of frames, and the different types of facial expressions ... precision and accuracy". This file answers the timing half. Expression types: section 7.

Grade: GUIDANCE until the second measurer (Antigravity T014, queued 14:20Z, blind on the same 14 clips + 10 new) agrees. Where the hand labels and the automatic detector agree, the rate is printed.

## 1. Method
- `facetrack2.py`: every frame of all 24 Rick videos at 540x960; heads (heads.py) >= 70 px wide seeded every 5 f, followed by template matching (ends on score < .80, a non-face crop, or a cut). 131 tracks, 6,000 frame pairs.
- `facevalid.py`: keeps frames that show two eyes side by side and normal contrast (drops shirts, props, dissolves). 99 face tracks, 3,772 frames = 126 s of close and medium faces in 19 videos.
- Hand labels (measurer 1, Claude): 14 tracks, one per video, 856 frames, every frame viewed at 90 px (label_sheets/sheet00-10.jpg, LABELS.md).
- Automatic detectors, calibrated on the hand labels (measurer 2 for blinks only):
  - `blinks2.py`: the eye pair's height drops to half or less, then recovers. It found 13 of the 14 hand blinks plus 1 one-eye squint (87 % event agreement). Closed length within 1 f on 10 of 13.
  - `talkstats.py`: mouth-height peaks in the lower face.
- Ours: the same probes on the Reykjavik v4 animatic and Stockholm sth8 2K, plus a code read of lib.py (render-test/rvk3/src_v4).

## 2. Blinks
| | Rick | Ours |
|---|---|---|
| rate on open-eye face time | 0.51 per s (58 blinks in 114.7 s), auto | lib.finish: one blink every 34 f + 0-8 f jitter, in every hold longer than ~40 f |
| spacing | clustered: 14 of 33 holds of 1.5 s or more have NO blink; within a hold, 6 of 12 gaps are 3-8 f (double and triple blinks) | metronome, never doubles, never a blink-free hold |
| closed frames | 1 f: 17, 2 f: 28, 3 f: 10, 4+ f: 3 (auto); hand: 1-2 f typical | 2 f |
| in-between frames | about half the hand-labelled blinks on close faces have a half-lid frame going in and/or coming out (01, 03, 06, 09, 10, 21, 22) | none (pop to the 'blink' face) |
| slow blink | 21 f1505: lids lower over 2 f, closed 4 f, half 1 f = 8 f deadpan blink | none |
| glasses | 13 f584: a round-glasses face held 58 f with no blink | same as others |

## 3. Talking mouths
- Rick (auto, 30 talk runs; checked by hand on 04 and 06):
  - The mouth height changes on 73 % of talking frames: it is animated on ones, not held for 3 f.
  - Syllable peaks come every 6 f (IQR 3-8), about 5 per second.
  - It opens in 1 f (55 %) or 2 f (25 %), sometimes in 3-4 f.
  - It closes over 1-3 f, through in-between sizes (04 f390-421: height 7, 9, 15, 16, 17, 15, 14, 14, 16 ... at the same width).
  - Eyes and brows stay still while the mouth talks.
  - Talking covers 11 % of close-face frames.
- Check (15:20Z): the automatic talk finder is only 2 of 7 runs right against the hand labels. The other 5 are head turns, a dissolve or drift. So the 30-run numbers above are loose, and the 11 % talk share is an upper bound.
  - On the hand-confirmed talk only (04 f390-421, 06 f1907-1920 and f1931-1954): peaks every 3-10 f (median 4), rise 1 f on 7 of 10, height changing on 62-81 % of frames.
  - Working band for builds: peaks every 4-6 f, open in 1 f, changing on about 70 % of frames.
- Laugh (23 f1125): the eyes are held closed arcs. The mouth pulses open every 8-15 f, with a small squash bounce.
- Ours (lib.lipsync):
  - 3 fixed shapes (talkA, talkB, talkC) in a strict cycle, one new shape every 3 f, so a 9 f period (3.3 per second).
  - No in-between sizes.
  - Driven by word timing only.

## 4. Expression swaps (hand, 6 swaps in 14 tracks, about one per 4.8 s per face)
- 2 of 6 were hidden under a blink: the eyes close and open on the new face (03 f594, 22 f978).
- 2 of 6 had one in-between frame: a wide laugh mouth before the teeth grin (12 f99), or a mouth change during the blink exit (02 f547).
- 2 of 6 were hard 1 f pops (04 f428, 13 f641).
- No sibling-face flicks were seen: 0 in 856 frames. The only short accent was a 3 f one-eye squint (06 f1921).
- Ours: hard pops only. Rule 502's tooling adds a sibling flick for 4-8 f every 8-16 f inside held faces.

## 5. Head turns
- 6 of 14 tracks show the features sliding across the head over about 8-12 f, on ones, while the expression holds (02 f546-569, 03 f611-634, 10 f1301-1323, 21, 22, 25).
- Rule 353a gives the stepped grammar for big re-angles. These small continuous slides are extra.
- Ours: angle keys '@L1..R3' pop or step. No continuous slide.

## 6. Holds
- Rick faces often hold 1.1-2.4 s with nothing changing but head drift: 25 f1245 71 f; 13 f584 55 f; 21 f1505 60 f with one slow blink; 12 f90 38 f; 04 f428 33 f.
- That contradicts rule 502's line "a face held unchanged for more than about 1 second (blinks aside) fails", and the forced blink in lib.finish that stops any face holding longer than ~1.3 s (rule 185 comment).
- What makes Rick's faces feel alive every few frames:
  - mouths animated on ones while talking
  - continuous head drift and feature slides
  - clustered blinks
  - occasional swaps
- It is not swapping faces every second.

## 7. Expression types
- The catalogue stays as measured:
  - Antigravity T009: 370 tiles; eyes 7, brows 6, mouths 7 component types with sizes.
  - The 51-face library (868 labels).
  - The 40 Rick-cast traced faces (rick_face_traces_dec5.json) plus the 152 new Rick face crops the Reykjavik thread collected.
- New types seen in this pass, to add to the library as dynamic states rather than new still faces:
  - half-lid blink in-between (per eye shape)
  - slow deadpan blink
  - one-eye squint accent (06 f1921)
  - laugh pulse (mouth open/closed cycle with closed-arc eyes)
  - talk mouth as a continuous height (not 3 shapes)
  - sweat-drop pop 1 f before a nervous swap (13 f639)
- Expression frequency per video is next on the faces list.

## 8. Proposed rules (NOT in the rulebook; owner approval needed)
- **PF1 Blinks, irregular.** Close and medium faces average 0.4-0.6 blinks per second, clustered.
  - About 40 % of holds of 1.5 s or more get none.
  - About 1 blink in 4 is a double or triple (next blink 3-8 f later).
  - Closed 1-3 f (2 f most common).
  - On close-ups, a half-lid frame going in and/or out.
  - At most one 6-8 f slow blink per video, on a deadpan beat.
  - Replaces the lib.finish 34 f metronome.
- **PF2 Swaps.** About a third of swaps hide under a blink, a third use one in-between frame, and a third pop.
- **PF3 Talk on ones.** While a character talks, the mouth height is keyed every frame:
  - opens in 1-2 f
  - closes in 1-3 f through in-between sizes
  - peaks every 4-8 f (random)
  - closed between phrases
  - eyes and brows still

  Replaces the 3-shape, 3 f lipsync cycle.
- **PF4 Feature slide.** Small head re-angles slide the features across the head over 8-12 f on ones. Big re-angles keep 353a.
- **PF5 Holds allowed.** A face may hold 1-2.5 s when the head drifts and the mouth or blinks live. Rule 502's "more than about 1 second fails" and its sibling flicks every 8-16 f are amended to that. The owner's intent ("expressions change every few frames, like Rick's") is met by PF1-PF4 frame by frame. 502 is owner taste, so this needs his OK.
- **PF6 Sharp faces.** A featured face is never blurred by depth of field or motion blur (sth8 faces are soft on most frames; Rick faces are crisp in all 3,772 frames).

## 9. Files
- scripts/: facetrack2, facevalid, blinks2, mouth, talkstats, labelsheets, evsheet2, and the earlier v1 tools.
- label_sheets/: Rick frames, kept private here and never put in the mvp-media repo.
- data/: track JSONs and blink outputs.

## 10. Addendum 16:20Z: are face changes locked to narration words?
- Data: the 868 face-change labels from new-analysis-2 (7 videos; labelled by agents to about +-2 f), tested against the word onsets in Rick's auto-captions (100 ms resolution).
- How close each change lands to the nearest word onset, compared with random frames:

  | window | face changes | random frames |
  |---|---|---|
  | +-2 f | 53 % | 45 % |
  | +-3 f | 68 % | 62 % |
  | +-5 f | 88 % | 84 % |

- Median offset: +0.4 f.
- Reading: only a slight lean toward word onsets. Words come about every 7-8 f, so almost any frame is near one. There is no evidence that Rick keys swaps to words as a rule.
- Rule 467 (brow prep on stressed syllables) cannot be tested with this data, because the captions do not mark stress. Keep 467 as it is.
- Guidance: place swaps on story beats and reactions, not on every word.
