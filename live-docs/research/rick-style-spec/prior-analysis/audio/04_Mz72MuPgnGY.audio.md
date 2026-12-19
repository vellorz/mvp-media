# Audio analysis: 04_Mz72MuPgnGY.wav

Format: 44100 Hz, 2 ch, 64.62s. Stems by Demucs htdemucs (separation is approximate).

## Loudness (EBU R128)
| track | integrated LUFS | LRA LU | true peak dBTP |
|---|---|---|---|
| mix | -14.0 | 2.4 | -2.1 |
| vocals | -14.1 | 2.4 | -2.3 |
| bed (music+sfx) | -34.2 | 4.5 | -8.9 |
| drums | -33.7 | 18.1 | -9.0 |
| bass | -42.0 | 12.0 | -25.9 |
| other | -37.8 | 5.0 | -20.9 |

## Stereo image (L/R correlation; 1.0 = mono, centered)
- mix: corr=0.996, side-vs-mid level=-27.5 dB
- vocals: corr=1.000, side-vs-mid level=-37.2 dB
- bed: corr=0.816, side-vs-mid level=-9.8 dB

## Voice-over-bed balance (RMS dB, 0.5s windows)
- Median voice minus bed while speaking: 21.4 dB (p10 16.1, p90 25.7)
- Bed level while voice speaking: median -38.8 dBFS; while voice silent: n/a (voice never silent)
- Fraction of 0.5s windows with speech: 100%
- Correlation voice level vs bed level: -0.03 (strongly negative suggests sidechain ducking)
- Timeline t: voice/bed dB: 0.0:-19/-40 0.5:-16/-41 1.0:-15/-34 1.5:-19/-36 2.0:-21/-40 2.5:-20/-42 3.0:-19/-39 3.5:-16/-42 4.0:-19/-43 4.5:-20/-37 5.0:-20/-42 5.5:-20/-41 6.0:-16/-37 6.5:-18/-40 7.0:-17/-48 7.5:-16/-38 8.0:-15/-41 8.5:-16/-46 9.0:-16/-36 9.5:-17/-42 10.0:-16/-45 10.5:-15/-37 11.0:-22/-39 11.5:-18/-46 12.0:-19/-31 12.5:-21/-35 13.0:-14/-41 13.5:-15/-38 14.0:-20/-41 14.5:-14/-41 15.0:-15/-38 15.5:-17/-42 16.0:-19/-40 16.5:-18/-38 17.0:-17/-41 17.5:-18/-42 18.0:-15/-36 18.5:-18/-39 19.0:-17/-39 19.5:-17/-38 20.0:-16/-35 20.5:-17/-41 21.0:-20/-36 21.5:-16/-41 22.0:-16/-39 22.5:-19/-37 23.0:-17/-39 23.5:-17/-43 24.0:-21/-37 24.5:-19/-40 25.0:-15/-43 25.5:-16/-31 26.0:-18/-37 26.5:-17/-36 27.0:-16/-36 27.5:-16/-36 28.0:-18/-34 28.5:-13/-38 29.0:-19/-33 29.5:-17/-33 30.0:-16/-36 30.5:-19/-38 31.0:-14/-39 31.5:-16/-39 32.0:-18/-39 32.5:-15/-38 33.0:-17/-38 33.5:-21/-41 34.0:-18/-37 34.5:-16/-38 35.0:-16/-39 35.5:-14/-38 36.0:-18/-39 36.5:-16/-41 37.0:-19/-38 37.5:-14/-39 38.0:-15/-41 38.5:-16/-38 39.0:-15/-39 39.5:-17/-36 40.0:-17/-37 40.5:-15/-35 41.0:-17/-38 41.5:-16/-39 42.0:-15/-37 42.5:-20/-39 43.0:-19/-31 43.5:-19/-38 44.0:-17/-40 44.5:-17/-41 45.0:-17/-33 45.5:-21/-35 46.0:-19/-36 46.5:-16/-41 47.0:-23/-38 47.5:-16/-42 48.0:-16/-38 48.5:-19/-39 49.0:-18/-43 49.5:-21/-41 50.0:-18/-39 50.5:-21/-40 51.0:-23/-40 51.5:-16/-41 52.0:-17/-41 52.5:-17/-42 53.0:-19/-42 53.5:-18/-42 54.0:-18/-41 54.5:-17/-42 55.0:-15/-44 55.5:-20/-42 56.0:-14/-41 56.5:-16/-37 57.0:-15/-35 57.5:-17/-36 58.0:-18/-36 58.5:-18/-40 59.0:-19/-39 59.5:-17/-38 60.0:-20/-37 60.5:-16/-39 61.0:-16/-40 61.5:-19/-39 62.0:-17/-38 62.5:-17/-33 63.0:-18/-23 63.5:-17/-26 64.0:-19/-27

## Spectral balance (share of energy per band, dB relative to total)
| band Hz | vocals | bed | mix |
|---|---|---|---|
| 20-80 | -25.7 | -4.0 | -20.3 |
| 80-150 | -9.3 | -7.2 | -9.3 |
| 150-300 | -3.3 | -8.8 | -3.4 |
| 300-800 | -5.8 | -7.8 | -5.8 |
| 800-2000 | -12.8 | -11.9 | -12.7 |
| 2000-4000 | -17.6 | -16.8 | -17.5 |
| 4000-7000 | -15.0 | -22.6 | -15.1 |
| 7000-12000 | -13.9 | -26.9 | -13.9 |
| 12000-20000 | -20.8 | -33.4 | -20.8 |
- Voice spectral centroid (speech frames): median 2847 Hz; 99% rolloff median 13867 Hz
- Voice energy <80Hz relative to 150-300Hz: -22.4 dB (very low => high-pass filtered)

## Voice dynamics (50 ms RMS while active)
- Spread p10..p90: -27.7..-13.5 dBFS (range 14.2 dB; < ~10 dB = heavily compressed)
- Crest factor (peak/RMS of active voice): 14.2 dB

## Narrator pitch (first 40s)
- median F0 210 Hz, p10 137, p90 295 Hz, spread 13.3 semitones

## Speech timing (auto-caption word starts)
- 246 words over 63.7s = 3.86 words/s (232 wpm)
- First word at 0.00s; last word starts 63.68s; video ends 64.62s
- Gaps between word starts > 0.5s: 16; > 0.8s: 0; longest 0.64s at 12.20s

## Music bed
- Tempo estimate: 80.7 BPM (69 beats tracked)
- Key estimate: D minor (r=0.78), runner-up A minor (r=0.54)
- Drums stem share of bed energy: -3.7 dB; bass: -8.8 dB; other: -4.9 dB
- Bed present from 0.0s; level over time is listed in the timeline above. Bed level change > 6 dB between adjacent 0.5s windows at: 1.0s(+7), 7.0s(-8), 7.5s(+10), 9.0s(+10), 9.5s(-7), 10.5s(+8), 11.5s(-6), 12.0s(+14), 18.0s(+6), 20.5s(-6), 25.5s(+12), 26.0s(-7), 43.0s(+7), 43.5s(-7), 45.0s(+8), 63.0s(+10)
- Strong off-beat transients in bed (SFX candidates — whooshes/hits/pops; check against visual cuts): 1.27s, 4.76s, 7.87s, 8.03s, 10.21s, 11.54s, 11.63s, 13.11s, 20.56s, 25.60s, 51.12s, 61.54s

Images: rick-reference\analysis\audio\04_Mz72MuPgnGY_spectrogram.png, rick-reference\analysis\audio\04_Mz72MuPgnGY_levels.png (red lines = SFX candidates)
