# G98 Low end: bass share and kick regularity (Rick vs ours)
Dec 7 2026 ~12:24Z. Probe kit/sfx97/low.py: energy share of 40-120 Hz in 40-4000 Hz (dB), and the autocorrelation peak (lags 0.3-1.0 s) of the 40-120 Hz onset envelope. A regular kick drum gives a high value.

| source | low share | kick periodicity |
|---|---|---|
| Rick, 11 videos | -13.4 .. -17.6 dB (median -15.9) | 0.038-0.099 (median 0.054) |
| our VO alone | -16.6 | 0.053 |
| our rvk3 mix | -11.7 | 0.473 (lag 0.656 s = 92 BPM) |
| our rvk4 v4c animatic | -14.9 | 0.161 |
| VO + G73 demo bed at 15 dB under | -14.6 | 0.042 |

## Finding
- Rick's low end is moderate, and his kick is barely regular under the narration (median 0.054, the same as VO alone). Bass is present, but no four-on-the-floor kick reads through.
- Our mixes have a clearly audible regular kick: rvk3 is 9x Rick, v4c 3x. rvk3 also has +4 dB more low share.
- The G73 cue-swap demo bed at 15 dB under is already Rick-like (0.042), so the newer music method fixes it as long as no extra kick layer is added.
- Owner note conflict: the Nov 26 standing preference "punchy bass" vs Rick's soft, irregular kick. Rule 604 (Rick overrides owner taste) resolves it toward Rick: keep bass weight (-14..-16 dB share), but no kick grid readable under the VO. Flag to the owner on the next card instead of acting silently.
- Gate proposal (with G97): on the final mix, period.py <= 0.05 and low.py kick <= 0.10 with a low share of -13..-18 dB. Candidate PS13.
- Not done: (b) SFX-event loudness vs VO at Rick's events. Without separate stems for Rick, a reliable number needs a proper source-separation step. Deferred.
