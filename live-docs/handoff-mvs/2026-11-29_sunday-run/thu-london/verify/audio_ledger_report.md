# London (thu-london) round 2: AUDIO and SCRIPT/LEDGER verifier report
Verifier: independent, read-only. Video: round2/ldn_r2_2k.mp4 (62.233 s). Audio extracted with ffmpeg to 48 kHz stereo. Tools: ffmpeg ebur128, python (numpy/scipy). 2026-11-30.

## Totals
CRITICAL 0 | MAJOR 2 | MINOR 9

Single worst finding: M1, the payoff ding on the last word ("war", f1841, 61.37 s) is not audible in the final mix.

Limits: only the final mix and the VO file exist. There are no bed or SFX stems, so every bed or SFX number below is measured on "mix minus scaled VO" (a residual that includes SFX and small VO leakage). I cannot listen. Genre feel comes from reading music_ldn.py plus spectra, not from hearing it. I did not re-fetch the Wikipedia or londonxlondon sources. I did not re-run Whisper, so the raw pace (3.281 w/s) and pitch (F0 157.8 Hz, 17.6 semitone swing) in VO_PACE.txt are unverified. The owner music brief is in the guide at the "cy/cz" addendum: smooth constant bed, no pumping, melodic house / UK garage. Rules 396a/396b later allowed a bed that moves with the story, 4-15 dB pre-twist dips, and instruments matched to the setting. Both are used below.

## A. AUDIO (measured)
| ID | Result | Evidence |
|---|---|---|
| Loudness | PASS | ebur128 on the mp4 audio: I -14.0 LUFS, LRA 2.4 LU (low -15.2, high -12.8). Short-term range -16.9 to -11.8 LUFS. |
| True peak / clipping | PASS | TP -2.0 dBFS (limit -1.5 or lower, Rick -1.7 to -2.2). Max sample 0.7875 (-2.1 dBFS). 0 samples at or above 0.999. |
| Duration | PASS | Audio 62.233 s, video 62.233 s (ffprobe). |
| VO continuity | PASS | 213 words, first word to last 61.58 s = 3.459 w/s. Largest gaps between words 0.44 s (after "1947,"), 0.38, 0.38, 0.32, 0.32, 0.32, 0.30. None above 0.8 s. VO is present across the whole span. Tail after the last word 0.55 s. |
| VO start | PASS | First word at 0.00 s in the file, so 0.10 s in the mix (limit 0.2 s). Cross-correlation of the mix vs vo_trim.wav: r = 0.982 at a lag of 4895 samples (0.102 s), so the VO in the video is the chosen take. |
| Start / end click | PASS | First samples -0.00015, -0.0006, -0.0013 (smooth start), level -25.8 dBFS in the first 10 ms. End tapers -26 to -28 to -34 dBFS then zero over the last 20 ms. No audible-click evidence (cannot listen). |
| Bed vs VO, ducking | PASS | Bed-residual level in VO-active 100 ms windows -32.97 dB, in VO gaps -33.37 dB (0.4 dB apart). So there is no ducking on the VO. Correlation of the VO envelope and the bed envelope |r| = 0.141 (round 9 limit 0.15, borderline; on dB values r = -0.005). |
| Bed under VO | UNCERTAIN, low | Residual mean sits 13.1 dB under the VO (includes SFX in the residual). mix_ldn.py default is 16.0 dB under the VO (round 9 band 14.4-18.6), so the real bed is likely in band. Needs the bed stem. |
| Bed variation | PASS by rule 396a, flagged for owner | 3 s window std 2.26 dB (round 9 asked 2.3-4.0, a hair under). The bed rides a level map (music_ldn.py MAP): dips of about 8 dB measured at 42.5-43.5 s (-42 vs -34 dB around) and 48.5-49.3 s (-41.5 vs -33 dB), ahead of the turn (44.06 s) and reveal (49.48 s). Allowed by 396a (4-15 dB pre-twist dips). It is not "constant", so see m4. |
| Bed louder into payoff | PASS | Map rises to +5.6 / +6.2 dB from 59 s; per-second residual from -29/-27 dB at 58-62 s vs -27 to -36 dB in the first 10 s. |
| Music style | MINOR (m5) | 100 BPM, 4 bars = 9.6 s loop (Rick 6-11 s). G minor to G major lift at 44 s, sleigh bells from 25.9 s. Mallet melody, plucks, rounded sine sub-bass, shuffled 16th hats, soft 4-on-floor kick. Residual energy 30-200 Hz = 39 %, 200-800 Hz = 45 %. Setting-matched (396b) and melodic, but not house/garage tempo (garage about 130-135, melodic house about 120-124), and the kick is deliberately "a pulse, not a thump". All synthesized in code, so cleared; no chart song. |
| SFX sync | MINOR (m6) | 26 events. Broadband onset within 0.10 s of the event frame on 15 (e.g. 1296 at 43.20 s, 1324 at 44.15 s, 1680 at 56.00 s, 1718 at 57.27 s, 1740 at 57.98 s). Late by 0.28-0.43 s on 2, 318, 668, 798, 1628, 1708 (a narrow-band check shows the 784 Hz ding does start at 56.85 s, so that one is the detector), 1841. Events whose peak is under 8 dB over the 0.5 s before them in the residual: 150 (2.7), 730 (7.8), 798 (6.5), 1047 (5.3), 1628 (6.4), 1740 (5.9), 1841 (4.2). A6 (8-12 dB over bed) is therefore not reproduced on 7 of 26, but the residual is not a clean bed. |

## B. SCRIPT / LEDGER (checked against vo_trim.wav.words.json)
Every number in VO_PACE.txt matches the word times: 213 words / 61.58 s = 3.459 w/s; "You see," 5.38; quote "a Christmas tree" 12.08; E1 "But one night" 14.08; E2 "When the war ended" 23.38; E3 "Every November" 30.46; turn "Most thank-you gifts" 44.06; reveal "This year's tree" 49.48; last word "war" 61.28. Beat windows on the real audio (runtime 62.18 in the gate, 62.23 in the video):
| Beat | Real time | Result |
|---|---|---|
| Hook, strange concrete act | 0-3 s: "During World War II, a Norwegian commando showed up in London" lands 0-3.26 s (mix 0.1-3.36); the 18-word sentence ends 5.06 s | PASS, thin (m7) |
| "You see," | 5.38 s (3-8) | PASS |
| Doubter | laugh sentence 10.14 s, quote 12.08-13.90 s (8-15) | PASS |
| Escalations | 14.08 / 23.38 / 30.46 s | PASS, E1 sentence starts 0.9 s before the 15 s window (disclosed in VO_PACE) |
| Turn | "Most..." 44.06 s = 70.86 % of 62.18 s (70.96 % of the video); "Not this one" 46.46 s = 74.7 % (both inside 70-75) | PASS, thin margin (m8) |
| Reveal | 49.48 s = 79.6 % (70-90 %) | PASS |
| Payoff on last word | "war." 61.28-61.58 s, no CTA, no "on your wall" | PASS (text); sound see M1 |
| Pace / gaps | 3.459 w/s (3.4-4.1); largest gap 0.44 s | PASS |

Facts. Allowed list (COMMON_LDN): tree since 1947; plaque 1940-45; first Norwegian tree 1942; November cut with ambassador, Oslo mayor, Westminster Lord Mayor; spruce over 20 m; 2026 tree 21 m Jolly Cheery, public vote, felled 20 Nov; lit 6 PM Thu 3 Dec. In the script and the VO:
- In the allowed list: since 1947 every year; Oslo's mayor and officials saw a tree down in November; 21 metres, picked by a vote in Oslo, named Jolly Cheery; lights December third at six. Tree age is skipped (good, contested).
- NOT in the allowed list (sourced by the builder in script.md, which I could not re-verify): the commando bringing "two spruce trees from a raid"; the king in exile and "one tree was a gift for him"; "fancy dinner at the Savoy"; navy spy officers; "wrote spy novels" (Fleming as a role); "local kids sang carols while they saw it"; "sails across the sea"; "right under Nelson, who still gets to look down on it"; "hike into the woods". Dramatised and declared as such: dock laugh and quote; "dragged".
- Not stated but allowed: 1942 and the plaque's 1940-45 text are left out; the plaque is only "still says thanks" (fine).

## Findings
### MAJOR
M1. Payoff ding missing in the mix, f1841 (61.37 s). Evidence: the narrow-band check at 880 Hz (MIDI 81) and 1318 Hz (MIDI 88) shows energy only while the VO "war." plays (61.4-61.7 s), then it falls 20 dB in 50 ms (880 Hz band: -31/-32 dB to -51 dB at 61.75 s) and stays at -51 to -57 dB to the end. A 1.4 s ding cannot stop like that. The earlier ding (f1708, 784 Hz) decays normally over 0.7 s (-28 to -42 dB). mix_ldn.py caps every SFX at 8.3 LU under the local VO, and the payoff sits on the loudest VO word. Rule 319 asks the payoff at least +6 over the bed. Fix is post-level (mix only): re-level the ding to start at 61.37 s and let it ring into the 0.55 s tail.
M2. Facts outside the allowed list (see list above): about 8 claims. COMMON_LDN says only the listed facts are allowed and to flag the rest. script.md cites Wikipedia and londonxlondon for them, and COMMON_BRIEF allows self-sourced facts, so the status is "needs coordinator decision". Not re-verified by me. Highest risk: "the king ... one tree was a gift for him" and "Savoy" (Wikipedia/Times claims on a living-memory-contested story), and "kids sang carols" (one 2026 source). Contested claims: none stated; tree age correctly cut.

### MINOR
m1. SCRIPT_GATE.md is stale. Its timeline table is the v5 draft (turn 72.5 %, reveal 80.4 %, 56.8 s, "doubter quote A Christmas tree? In the middle of a war?"), row 11 still says "PENDING VO". The v6 text, real timings and PASS are only in the appended "GATE v2" (a few lines) and in VO_PACE.txt. The numbers in VO_PACE are correct. Add one line at the top of the file saying which table is current.
m2. SCRIPT_GATE row 9 says real names appear once each; the VO says "Oslo" 3 times (Oslo's mayor, Oslo didn't forget, vote in Oslo) and London many times; "Norway/Norwegian" 3. Row 10 counts 4 numbers; the VO has five (two, 1947, twenty-one, third, six) plus "World War II". Rule text 175/176/337 not re-read by me, so severity capped.
m3. Hook: the 18-word sentence ends 5.06 s; the act is complete at about 3.3 s (mix 3.4 s). Gate row 1 reads "0.0 s ... PASS" and is optimistic. Not a fail under 9-21 words.
m4. Bed is not "constant" (owner brief: smooth constant, no pumping). Allowed by 396a, dips 8 dB measured and VO-independent (|r| 0.14, gap/VO windows 0.4 dB apart), so no pumping. The owner should know it is a ridden bed.
m5. Music vs owner brief: 100 BPM celesta/pizzicato/sleigh-bell setting bed; melodic and garage-shuffled, but not house tempo, soft kick, no clear punchy bass hit. In line with 396b for a 1940s story, but the story turns modern at 44 s. Comments in music_ldn.py are stale: header says "E-minor garage bed, 92 BPM, 4-bar loop = 10.4 s"; code runs 100 BPM, G minor, 9.6 s.
m6. SFX: 7 events not clearly 8 dB over bed (see table), 6 late onsets. Needs the stems to confirm.
m7. Bed std 2.26 dB vs the 2.3-4.0 round-9 guidance; |r| 0.141 vs 0.15: both borderline pass.
m8. Turn margin 0.86 points over 70 %; any VO re-time of more than 0.6 s earlier breaks it.
m9. VO_PACE says "213 words" (Whisper count); vo_text.txt has 211 (hyphenated "thank-you", "20 vs twenty-one" counted differently). Pace holds either way (3.43-3.46). Whisper hears "saw it" for "sawed" (acknowledged in VO_PACE; captions use "sawed").

### Render vs post
- Render-level criticals from this audit: none.
- Post-level fixes: M1 (ding re-level), m1 (gate doc), optionally m6.

## Not checked
Stems; listening; pitch and raw pace; source pages; the visual match of SFX to picture (only to event frames in music_ldn.py); VO artefacts at the 17 trim joints (a click scan was inconclusive because the VO is full-band).
