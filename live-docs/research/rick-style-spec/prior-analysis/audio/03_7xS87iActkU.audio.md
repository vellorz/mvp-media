# Audio analysis: 03_7xS87iActkU.wav

Format: 44100 Hz, 2 ch, 65.22s. Stems by Demucs htdemucs (separation is approximate).

## Loudness (EBU R128)
| track | integrated LUFS | LRA LU | true peak dBTP |
|---|---|---|---|
| mix | -14.1 | 3.2 | -2.2 |
| vocals | -14.1 | 3.3 | -2.4 |
| bed (music+sfx) | -32.9 | 6.8 | -12.0 |
| drums | -36.7 | 25.0 | -14.4 |
| bass | -42.5 | 3.5 | -27.4 |
| other | -34.7 | 6.2 | -13.9 |

## Stereo image (L/R correlation; 1.0 = mono, centered)
- mix: corr=0.992, side-vs-mid level=-23.9 dB
- vocals: corr=1.000, side-vs-mid level=-37.3 dB
- bed: corr=0.703, side-vs-mid level=-7.6 dB

## Voice-over-bed balance (RMS dB, 0.5s windows)
- Median voice minus bed while speaking: 20.3 dB (p10 14.8, p90 23.8)
- Bed level while voice speaking: median -37.5 dBFS; while voice silent: n/a (voice never silent)
- Fraction of 0.5s windows with speech: 100%
- Correlation voice level vs bed level: -0.01 (strongly negative suggests sidechain ducking)
- Timeline t: voice/bed dB: 0.0:-17/-40 0.5:-17/-30 1.0:-13/-30 1.5:-16/-39 2.0:-17/-37 2.5:-14/-34 3.0:-17/-32 3.5:-16/-36 4.0:-15/-42 4.5:-15/-39 5.0:-15/-39 5.5:-15/-40 6.0:-17/-39 6.5:-14/-36 7.0:-16/-37 7.5:-17/-37 8.0:-16/-38 8.5:-14/-38 9.0:-17/-39 9.5:-19/-36 10.0:-17/-37 10.5:-15/-39 11.0:-16/-40 11.5:-16/-39 12.0:-15/-40 12.5:-14/-38 13.0:-20/-38 13.5:-15/-37 14.0:-18/-41 14.5:-18/-39 15.0:-19/-36 15.5:-17/-39 16.0:-14/-38 16.5:-17/-36 17.0:-14/-40 17.5:-18/-36 18.0:-19/-39 18.5:-17/-39 19.0:-17/-36 19.5:-19/-37 20.0:-17/-42 20.5:-17/-37 21.0:-13/-37 21.5:-17/-38 22.0:-16/-41 22.5:-18/-37 23.0:-17/-40 23.5:-20/-31 24.0:-20/-36 24.5:-17/-36 25.0:-18/-37 25.5:-22/-33 26.0:-19/-37 26.5:-19/-40 27.0:-19/-39 27.5:-16/-37 28.0:-18/-36 28.5:-19/-33 29.0:-18/-34 29.5:-19/-33 30.0:-19/-32 30.5:-16/-34 31.0:-17/-36 31.5:-18/-37 32.0:-18/-39 32.5:-19/-39 33.0:-18/-40 33.5:-24/-33 34.0:-16/-37 34.5:-20/-38 35.0:-21/-37 35.5:-24/-39 36.0:-18/-40 36.5:-18/-38 37.0:-23/-37 37.5:-17/-39 38.0:-19/-39 38.5:-20/-41 39.0:-19/-40 39.5:-19/-37 40.0:-14/-37 40.5:-18/-40 41.0:-17/-36 41.5:-18/-40 42.0:-17/-37 42.5:-19/-34 43.0:-18/-38 43.5:-19/-38 44.0:-17/-37 44.5:-19/-40 45.0:-18/-38 45.5:-17/-36 46.0:-19/-39 46.5:-17/-36 47.0:-14/-38 47.5:-19/-42 48.0:-16/-43 48.5:-18/-41 49.0:-19/-41 49.5:-17/-38 50.0:-19/-37 50.5:-16/-31 51.0:-16/-31 51.5:-15/-40 52.0:-19/-27 52.5:-16/-29 53.0:-19/-39 53.5:-16/-37 54.0:-19/-35 54.5:-19/-39 55.0:-18/-38 55.5:-14/-36 56.0:-16/-38 56.5:-17/-38 57.0:-16/-38 57.5:-18/-38 58.0:-17/-38 58.5:-15/-36 59.0:-19/-39 59.5:-18/-38 60.0:-17/-37 60.5:-19/-37 61.0:-18/-36 61.5:-18/-25 62.0:-17/-34 62.5:-17/-37 63.0:-17/-35 63.5:-18/-36 64.0:-14/-31 64.5:-17/-32

## Spectral balance (share of energy per band, dB relative to total)
| band Hz | vocals | bed | mix |
|---|---|---|---|
| 20-80 | -26.4 | -6.4 | -21.5 |
| 80-150 | -9.6 | -8.8 | -9.7 |
| 150-300 | -3.5 | -9.1 | -3.5 |
| 300-800 | -5.4 | -5.5 | -5.4 |
| 800-2000 | -12.6 | -7.7 | -12.4 |
| 2000-4000 | -16.3 | -13.8 | -16.2 |
| 4000-7000 | -15.0 | -19.8 | -15.0 |
| 7000-12000 | -14.9 | -27.3 | -15.0 |
| 12000-20000 | -22.1 | -38.1 | -22.2 |
- Voice spectral centroid (speech frames): median 2874 Hz; 99% rolloff median 13803 Hz
- Voice energy <80Hz relative to 150-300Hz: -22.9 dB (very low => high-pass filtered)

## Voice dynamics (50 ms RMS while active)
- Spread p10..p90: -27.8..-13.3 dBFS (range 14.6 dB; < ~10 dB = heavily compressed)
- Crest factor (peak/RMS of active voice): 14.1 dB

## Narrator pitch (first 40s)
- median F0 208 Hz, p10 138, p90 315 Hz, spread 14.3 semitones

## Speech timing (auto-caption word starts)
- 216 words over 64.5s = 3.35 words/s (201 wpm)
- First word at 0.08s; last word starts 64.56s; video ends 65.22s
- Gaps between word starts > 0.5s: 11; > 0.8s: 0; longest 0.72s at 19.04s

## Music bed
- Tempo estimate: 117.5 BPM (128 beats tracked)
- Key estimate: E minor (r=0.82), runner-up B minor (r=0.64)
- Drums stem share of bed energy: -10.7 dB; bass: -7.1 dB; other: -2.2 dB
- Bed present from 0.0s; level over time is listed in the timeline above. Bed level change > 6 dB between adjacent 0.5s windows at: 0.5s(+10), 1.5s(-9), 23.5s(+9), 33.5s(+6), 50.5s(+7), 51.5s(-8), 52.0s(+13), 53.0s(-11), 61.5s(+10), 62.0s(-9)
- Strong off-beat transients in bed (SFX candidates — whooshes/hits/pops; check against visual cuts): 0.23s, 1.83s, 3.25s, 13.35s, 15.72s, 22.84s, 23.86s, 25.52s, 29.40s, 29.45s, 30.39s, 30.94s, 34.47s, 39.62s, 39.66s, 41.46s, 48.81s, 52.50s, 52.86s, 53.35s, 55.09s, 58.57s

Images: rick-reference\analysis\audio\03_7xS87iActkU_spectrogram.png, rick-reference\analysis\audio\03_7xS87iActkU_levels.png (red lines = SFX candidates)
