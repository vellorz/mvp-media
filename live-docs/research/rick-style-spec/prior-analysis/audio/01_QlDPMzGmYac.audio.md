# Audio analysis: 01_QlDPMzGmYac.wav

Format: 44100 Hz, 2 ch, 63.20s. Stems by Demucs htdemucs (separation is approximate).

## Loudness (EBU R128)
| track | integrated LUFS | LRA LU | true peak dBTP |
|---|---|---|---|
| mix | -14.0 | 1.7 | -2.1 |
| vocals | -14.2 | 1.7 | -2.0 |
| bed (music+sfx) | -29.7 | 9.5 | -8.0 |
| drums | -30.4 | 14.1 | -8.2 |
| bass | -41.4 | 9.8 | -28.6 |
| other | -31.8 | 11.1 | -10.9 |

## Stereo image (L/R correlation; 1.0 = mono, centered)
- mix: corr=0.989, side-vs-mid level=-22.7 dB
- vocals: corr=1.000, side-vs-mid level=-38.9 dB
- bed: corr=0.666, side-vs-mid level=-6.9 dB

## Voice-over-bed balance (RMS dB, 0.5s windows)
- Median voice minus bed while speaking: 19.9 dB (p10 11.0, p90 24.0)
- Bed level while voice speaking: median -36.8 dBFS; while voice silent: n/a (voice never silent)
- Fraction of 0.5s windows with speech: 100%
- Correlation voice level vs bed level: -0.10 (strongly negative suggests sidechain ducking)
- Timeline t: voice/bed dB: 0.0:-16/-38 0.5:-15/-28 1.0:-15/-34 1.5:-17/-30 2.0:-20/-22 2.5:-16/-35 3.0:-21/-37 3.5:-18/-39 4.0:-15/-38 4.5:-17/-39 5.0:-20/-37 5.5:-17/-37 6.0:-17/-39 6.5:-24/-34 7.0:-17/-39 7.5:-16/-42 8.0:-17/-39 8.5:-17/-33 9.0:-17/-37 9.5:-19/-37 10.0:-17/-37 10.5:-15/-40 11.0:-18/-37 11.5:-17/-37 12.0:-19/-31 12.5:-19/-30 13.0:-18/-34 13.5:-19/-36 14.0:-15/-36 14.5:-15/-36 15.0:-19/-35 15.5:-15/-35 16.0:-16/-32 16.5:-17/-23 17.0:-17/-24 17.5:-17/-25 18.0:-17/-37 18.5:-17/-41 19.0:-22/-41 19.5:-15/-37 20.0:-22/-40 20.5:-18/-42 21.0:-15/-43 21.5:-18/-37 22.0:-15/-38 22.5:-17/-37 23.0:-20/-35 23.5:-17/-30 24.0:-16/-27 24.5:-16/-26 25.0:-19/-26 25.5:-16/-30 26.0:-19/-36 26.5:-17/-37 27.0:-18/-32 27.5:-20/-37 28.0:-16/-39 28.5:-15/-40 29.0:-18/-40 29.5:-15/-34 30.0:-18/-36 30.5:-20/-38 31.0:-18/-34 31.5:-18/-40 32.0:-17/-43 32.5:-16/-33 33.0:-15/-36 33.5:-17/-31 34.0:-16/-37 34.5:-15/-37 35.0:-18/-37 35.5:-18/-37 36.0:-18/-38 36.5:-16/-37 37.0:-19/-38 37.5:-15/-34 38.0:-19/-36 38.5:-18/-39 39.0:-13/-40 39.5:-18/-39 40.0:-26/-32 40.5:-16/-37 41.0:-16/-36 41.5:-18/-38 42.0:-16/-40 42.5:-16/-39 43.0:-16/-40 43.5:-21/-32 44.0:-17/-36 44.5:-18/-38 45.0:-19/-32 45.5:-19/-29 46.0:-18/-39 46.5:-19/-37 47.0:-17/-35 47.5:-14/-39 48.0:-21/-44 48.5:-19/-40 49.0:-17/-40 49.5:-15/-40 50.0:-16/-37 50.5:-17/-35 51.0:-20/-34 51.5:-17/-36 52.0:-16/-36 52.5:-14/-42 53.0:-14/-42 53.5:-17/-37 54.0:-15/-35 54.5:-17/-33 55.0:-14/-34 55.5:-17/-37 56.0:-20/-50 56.5:-18/-41 57.0:-18/-34 57.5:-19/-40 58.0:-17/-34 58.5:-16/-41 59.0:-18/-41 59.5:-18/-32 60.0:-18/-39 60.5:-18/-40 61.0:-19/-37 61.5:-17/-41 62.0:-20/-26 62.5:-20/-27

## Spectral balance (share of energy per band, dB relative to total)
| band Hz | vocals | bed | mix |
|---|---|---|---|
| 20-80 | -26.9 | -8.1 | -21.4 |
| 80-150 | -9.2 | -7.9 | -9.2 |
| 150-300 | -3.3 | -12.1 | -3.4 |
| 300-800 | -5.9 | -4.0 | -5.9 |
| 800-2000 | -11.6 | -8.7 | -11.5 |
| 2000-4000 | -16.6 | -11.8 | -16.3 |
| 4000-7000 | -14.9 | -17.9 | -14.9 |
| 7000-12000 | -15.7 | -24.3 | -15.8 |
| 12000-20000 | -24.5 | -27.6 | -24.5 |
- Voice spectral centroid (speech frames): median 2794 Hz; 99% rolloff median 13717 Hz
- Voice energy <80Hz relative to 150-300Hz: -23.6 dB (very low => high-pass filtered)

## Voice dynamics (50 ms RMS while active)
- Spread p10..p90: -27.5..-13.1 dBFS (range 14.4 dB; < ~10 dB = heavily compressed)
- Crest factor (peak/RMS of active voice): 14.6 dB

## Narrator pitch (first 40s)
- median F0 197 Hz, p10 136, p90 284 Hz, spread 12.7 semitones

## Speech timing (auto-caption word starts)
- 236 words over 62.6s = 3.77 words/s (226 wpm)
- First word at 0.00s; last word starts 62.56s; video ends 63.20s
- Gaps between word starts > 0.5s: 17; > 0.8s: 0; longest 0.68s at 6.16s

## Music bed
- Tempo estimate: 117.5 BPM (123 beats tracked)
- Key estimate: E minor (r=0.80), runner-up E major (r=0.77)
- Drums stem share of bed energy: -6.3 dB; bass: -10.3 dB; other: -2.4 dB
- Bed present from 0.0s; level over time is listed in the timeline above. Bed level change > 6 dB between adjacent 0.5s windows at: 0.5s(+9), 2.0s(+8), 2.5s(-12), 12.0s(+6), 16.5s(+9), 18.0s(-12), 21.5s(+6), 26.0s(-7), 31.5s(-7), 32.5s(+10), 34.0s(-7), 40.0s(+7), 43.5s(+8), 46.0s(-10), 52.5s(-6), 56.0s(-13), 56.5s(+9), 57.0s(+7), 58.5s(-7), 59.5s(+10), 60.0s(-8), 62.0s(+15)
- Strong off-beat transients in bed (SFX candidates — whooshes/hits/pops; check against visual cuts): 10.43s, 11.89s, 24.23s, 24.81s, 24.90s, 40.24s, 43.84s, 44.25s, 48.12s, 49.77s, 50.54s, 58.11s, 59.97s, 62.24s

Images: rick-reference\analysis\audio\01_QlDPMzGmYac_spectrogram.png, rick-reference\analysis\audio\01_QlDPMzGmYac_levels.png (red lines = SFX candidates)
