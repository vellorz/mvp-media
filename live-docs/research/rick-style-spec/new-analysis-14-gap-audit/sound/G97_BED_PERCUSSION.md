# G97 Bed percussion brightness: a measurable sound gap
Dec 7 2026 ~12:20Z. Kit: tkrtgf gap-audit/kit/sfx97 (onset.py, period.py). Work dir /root/g61/sfx97.

## Probe
period.py computes spectral flux in 1.5-10 kHz (hop 11.6 ms), then the autocorrelation peak at lags 0.2-0.8 s. A regular hi-hat/shaker grid gives a high peak; speech and one-off SFX do not.
- onset.py (raw transient count) was NOT useful: its adaptive threshold gives ~200 onsets/min for every file, including VO alone. Off-word counts were Rick 24-59/min, VO alone 40, our rvk3 mix 78 and v4c animatic 66. That hints at extra transients in ours but cannot separate SFX from syllables. No conclusion from it.

## Results (periodicity, higher = more regular high-band beat audible in the mix)
| source | periodicity | lag |
|---|---|---|
| Rick, 11 videos (#03 05 07 09 11 13 16 19 21 23 25) | 0.026-0.049 (median 0.032) | varies (no stable grid) |
| our VO alone (rvk vo_final) | 0.027 | - |
| our rvk3 mix | 0.191 | 0.221 s (steady 16ths/8ths) |
| our rvk4 animatic v4c | 0.121 | 0.221 s |
| VO + G73 demo bed, bed 12 / 15 / 18 / 22 dB under | 0.109 / 0.082 / 0.061 / 0.043 | 0.232 s |
| VO + G73 bed 15 dB under, high shelf -6 dB above 3 kHz | 0.052 | |
| VO + G73 bed 15 dB under, high shelf -10 dB above 3 kHz | 0.040 (inside Rick's band) | |

## Finding
- Rick's mixes show no steady high-band beat. Under his narration the bed's hats and shakers are soft or absent, and the mix reads like VO alone (0.03).
- Ours has an audible 16th-note grid in the top end: 4-6x Rick in the mixes, and 2.5x even with the G73 bed at our normal 15 dB under.
- Fix (tested offline, not in a build): keep the bed level rule (14-18 dB under, no ducking) and put a high shelf of -8..-10 dB above 3 kHz on the BED only (or drop the hi-hat/shaker layer under narration). That puts the probe at 0.040, inside Rick's 0.026-0.049. Gate: period.py on the final mix <= 0.05.
- Caveat: our mixes measured here (rvk3, v4c) are older animatic mixes; rvk6 audio is in the Reykjavik container. Candidate PS12 (not carded): bed top end soft (period.py <= 0.05 on the mix).

## Update 12:23Z (Reykjavik per-stem check of the rvk reference mix_v5_rules586)
- Full mix 0.112. With the bed shelved -10 dB above 3 kHz it is still 0.077, so the bed is NOT the main grid source. The bed reads 0.93 at 0.65 s, which is its 92 BPM beat.
- sfx.wav reads 0.368 at 0.197 s, the grid runs through all 57 s, and VO alone is 0.034.
- kit/ambience.py kinds rendered alone all read 0.051-0.074, with lags of 0.36-0.75 s. Ambience is not the grid. The source is some looped texture SFX with a ~0.2 s repeat; the Reykjavik thread is checking.
- Fix stays the same in principle: jitter the repeat times by 30-50 % or drop the loop under narration, and keep the bed shelf. Gate: period.py on the final mix <= 0.05.

## Correction 12:24Z (Reykjavik + re-run)
- period.py and low.py now report only local autocorrelation maxima (tkrtgf 4e15f42). The old lower-bound pick made sustained SFX stems look gridded (sfx.wav "0.368" was a smooth decaying tail, not a peak). The mix and Rick numbers above are unchanged on re-run, because they were real local maxima.
- Source found by the Reykjavik thread: music_rvk3 is in 6/8 at a dotted-quarter of 92, so one eighth = 0.217 s. That is the 0.221 s grid: the eighth-note brushed snare, sleigh bells and celesta/zither eighths in the bed. The shelf alone gave 0.121 -> 0.077. The fix is in music_rvk3: under narration, drop or thin the eighth-note percussion layers and keep the dotted-quarter pulse, then check that bed+VO reads <= 0.05. To be applied at the next mix (after the owner says render). Ambience is cleared (0.051-0.074, no 0.2 s peak).
