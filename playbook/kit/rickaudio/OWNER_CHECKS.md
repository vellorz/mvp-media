# Owner's sound complaints as standing checks (Dec 21 2026)
Both run by themselves at the end of every `mixer.py` mix (printed and saved in mix_report.json `owner_checks`) and are hard gates V1 and K2 in `audiogate.py`.

## 11 Narrator sounded like a bad microphone: voicecheck.py
Five signs: thin at 160 Hz, harsh at 5 kHz, constant edge at 5-9 kHz, no air at 16 kHz, squashed level. Two or more = FAIL.
- Old finished voice (owner's complaint): FAIL, 5 of 5 signs, both on the stem and split out of the finished mix.
- New voice: PASS, 1 sign, and only just (160 Hz 4.77-4.8 against a limit of 4.8).
- Rick: limits come from 7 videos (04 10 12 22 24 34 35). The other 28: 28/28 pass; 21 show no sign, 7 show one.
- Honest note: "two or more" was chosen after seeing that 7 of the 28 show one sign. Cross-check with 500 random choices of the 7 limit videos: at least 26 of the other 28 pass every time (median 28), old voice caught 500/500, new voice passes 499/500.

### Echo and hiss (added 23:10Z after Q's independent damage test showed both were missed)
Each one alone = FAIL. Hiss: quietest 5 % of 5-12 kHz must stay 44.5 dB under loud speech. Echo: strongest repeat of the voice at 7-13 ms <= 5 %, at 13-80 ms <= 3.8 %.
- Rick: 28/28 of the videos not used for limits still pass the whole check (set videos: hiss max -47.5, near 3.4 %, far 1.9 %). The margins were chosen after seeing all 35 (highest of the other 28: -48.1, 3.4 %, 3.3 %).
- Damage added to all 35 Rick voices: hiss 45 and 50 dB under peak 35/35 caught, weak three-reflection echo 35/35, stronger echo, short echo (3-11 ms) and small/large room (0.3 / 0.6 s) all over the limits.
- Not caught: hiss 55 dB under peak or lower; echo that is only shorter than 7 ms (outside the search range); mains hum (no test yet).
- New voice passes; the old voice has no echo or hiss, it fails on the five tone signs.

## 12 Knock barely audible: knockcheck.py
Is each knock louder than voice + music in at least one band between 250 Hz and 4 kHz (best band >= -6 dB)? At least 2 of 3 knocks must be.
- **knocklevel.py could not catch this.** It measures the whole mix with the voice in it; the mix before the fix (lisbon_mix_take2_whip) reads -1.8 / -0.7 / +0.7 dB there, a clean pass. Keep it only as an upper limit (knock not too loud).
- That mix (newest one before the complaint, so taken as the one heard): FAIL. Split -21 / -22 / -29 dB, 0 of 3 heard; our own stems -7.0 at the single planned hit, only 1 dB under the limit.
- richfx_v3: PASS, 3 of 3 (split +6.0 / +6.0 / +5.5). richfx_v4: PASS, 3 of 3 (split +11.8 / +11.8 / +6.3; own stems +20.0 / +14.3 / -3.7).
- CORRECTION 23:00Z: the first version (commit 4a9a678) picked the moment by full level, landed on our bass layer under the third knock and called it hidden in v3. That was a fault of the check. Fixed; all numbers here are from the fixed check.
- The number for one knock can move by several dB between own stems and split, so the 2-of-3 rule matters more than any single value.
- Rick, 25 videos not used while setting the limit, three loudest effects each: 23/25 pass (#08 and #09 fail). These are loud effects, not hand-labelled knocks.
- Limit: only mixes whose knock contacts carry "knock" in key/what are judged.
- 23:10Z, after Q's test: in our own mixes the check now listens to the knock alone (`stem_knock.wav`, written by mixer.py) against everything else, and the loaded file must be a knock file. v4: +20.5 / +9.8 / -3.7, PASS. Wrong file FAIL, knocks removed FAIL (also with all other effects 12 dB louder), knocks turned down 6 or 12 dB still PASS on 2 of 3 (12 dB: +8.5 / -2.2 / -15.8, with a warning for the hidden one). With `--stems` (split mixes, Rick) any loud effect still counts, so there it proves loudness, not that it is a knock.

## After Q's rerun (23:10Z)
- Q's verdict: voice PROVEN with its limits; knock works on our mixes, not proven on Rick.
- Knock rule in our mixes is now EVERY knock >= -6 dB. v4 passes; the same knocks 6 dB quieter fail. This replaces "2 of 3" above for our mixes.
- Rick, visible hits labelled from the picture (thud, impact, knock, clink; Q16 labels): 13 of 14 heard, but only 6 videos, so still short of the 7 the rule asks for. Unlabelled-contact doors: 1 of 2 heard.
- Hum/rumble sign added: quietest 5 % of 40-250 Hz must stay 36.8 dB under loud speech (set videos max -39.8, other 28 max -39.1). 60 Hz hum at 35 and 45 dB under the voice peak fails; at 55 dB it passes.
- Still missed on our voice: pink noise at -45 dB, white hiss at -50 dB (Q's test; our own -50 file was caught, so -50 is the edge), echo only shorter than 7 ms.

## Seventh labelled video, Rick 12 (23:12Z, labels by Q from the picture)
- 1.20 s fist on the button -6.4 dB, 1.65 s man and chair land -6.3 dB: both just miss the -6 limit. The limit was NOT moved to let them in.
- Total for visible hits, mostly not knocks: 13 of 16 heard; 5 of 7 videos have every hit heard (#12 and #32 do not; #32 = shoe plant at 6.66 s, -31.6).
- Not independent: the -6 limit was picked after the Q16 events of these same videos (12 24 28 29 30 31 32 33 34 35) had been looked at. So knockcheck stays NOT PROVEN on Rick. It is a rule for our own planned knocks, stricter than some of Rick's hits.
- Hum sign: tested by Q on 3c8ba59 (50 + 150 Hz hum fails, clean voice passes).
