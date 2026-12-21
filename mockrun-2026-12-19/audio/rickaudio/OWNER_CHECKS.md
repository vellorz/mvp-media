# Owner's sound complaints as standing checks (Dec 21 2026)
Both run by themselves at the end of every `mixer.py` mix (printed and saved in mix_report.json `owner_checks`) and are hard gates V1 and K2 in `audiogate.py`.

## 11 Narrator sounded like a bad microphone: voicecheck.py
Five signs: thin at 160 Hz, harsh at 5 kHz, constant edge at 5-9 kHz, no air at 16 kHz, squashed level. Two or more = FAIL.
- Old finished voice (owner's complaint): FAIL, 5 of 5 signs, both on the stem and split out of the finished mix.
- New voice: PASS, 1 sign, and only just (160 Hz 4.77-4.8 against a limit of 4.8).
- Rick: limits come from 7 videos (04 10 12 22 24 34 35). The other 28: 28/28 pass; 21 show no sign, 7 show one.
- Honest note: "two or more" was chosen after seeing that 7 of the 28 show one sign. Cross-check with 500 random choices of the 7 limit videos: at least 26 of the other 28 pass every time (median 28), old voice caught 500/500, new voice passes 499/500.

## 12 Knock barely audible: knockcheck.py
Is each knock louder than voice + music in at least one band between 250 Hz and 4 kHz (best band >= -6 dB)? At least 2 of 3 knocks must be.
- **knocklevel.py could not catch this.** It measures the whole mix with the voice in it; the mix before the fix (lisbon_mix_take2_whip) reads -1.8 / -0.7 / +0.7 dB there, a clean pass. Keep it only as an upper limit (knock not too loud).
- That mix (newest one before the complaint, so taken as the one heard): FAIL. Split -21 / -22 / -29 dB, 0 of 3 heard; our own stems -7.0 at the single planned hit, only 1 dB under the limit.
- richfx_v3: PASS, 3 of 3 (split +6.0 / +6.0 / +5.5). richfx_v4: PASS, 3 of 3 (split +11.8 / +11.8 / +6.3; own stems +20.0 / +14.3 / -3.7).
- CORRECTION 23:00Z: the first version (commit 4a9a678) picked the moment by full level, landed on our bass layer under the third knock and called it hidden in v3. That was a fault of the check. Fixed; all numbers here are from the fixed check.
- The number for one knock can move by several dB between own stems and split, so the 2-of-3 rule matters more than any single value.
- Rick, 25 videos not used while setting the limit, three loudest effects each: 23/25 pass (#08 and #09 fail). These are loud effects, not hand-labelled knocks.
- Limit: only mixes whose knock contacts carry "knock" in key/what are judged.
