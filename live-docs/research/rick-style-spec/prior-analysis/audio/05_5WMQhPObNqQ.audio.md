# Audio analysis: 05_5WMQhPObNqQ.wav

Format: 44100 Hz, 2 ch, 64.13s. Stems by Demucs htdemucs (separation is approximate).

## Loudness (EBU R128)
| track | integrated LUFS | LRA LU | true peak dBTP |
|---|---|---|---|
| mix | -14.0 | 2.6 | -2.1 |
| vocals | -14.1 | 2.6 | -2.2 |
| bed (music+sfx) | -34.7 | 5.5 | -8.5 |
| drums | -35.8 | 24.7 | -8.9 |
| bass | -43.1 | 4.4 | -27.1 |
| other | -36.1 | 4.9 | -14.2 |

## Stereo image (L/R correlation; 1.0 = mono, centered)
- mix: corr=0.999, side-vs-mid level=-32.2 dB
- vocals: corr=1.000, side-vs-mid level=-40.2 dB
- bed: corr=0.916, side-vs-mid level=-13.6 dB

## Voice-over-bed balance (RMS dB, 0.5s windows)
- Median voice minus bed while speaking: 21.3 dB (p10 17.3, p90 24.8)
- Bed level while voice speaking: median -38.5 dBFS; while voice silent: n/a (voice never silent)
- Fraction of 0.5s windows with speech: 100%
- Correlation voice level vs bed level: 0.10 (strongly negative suggests sidechain ducking)
- Timeline t: voice/bed dB: 0.0:-16/-38 0.5:-17/-35 1.0:-15/-36 1.5:-16/-36 2.0:-16/-39 2.5:-15/-38 3.0:-18/-40 3.5:-16/-40 4.0:-15/-38 4.5:-17/-40 5.0:-17/-40 5.5:-16/-40 6.0:-17/-44 6.5:-18/-39 7.0:-17/-40 7.5:-18/-40 8.0:-20/-38 8.5:-16/-41 9.0:-21/-40 9.5:-19/-40 10.0:-14/-38 10.5:-21/-37 11.0:-23/-38 11.5:-14/-41 12.0:-22/-42 12.5:-19/-40 13.0:-19/-41 13.5:-18/-39 14.0:-17/-43 14.5:-15/-41 15.0:-18/-41 15.5:-16/-39 16.0:-17/-40 16.5:-18/-39 17.0:-15/-43 17.5:-16/-38 18.0:-21/-38 18.5:-17/-41 19.0:-17/-38 19.5:-19/-42 20.0:-16/-40 20.5:-17/-40 21.0:-16/-39 21.5:-18/-39 22.0:-19/-38 22.5:-19/-38 23.0:-15/-36 23.5:-15/-37 24.0:-16/-38 24.5:-20/-39 25.0:-15/-38 25.5:-18/-36 26.0:-18/-41 26.5:-19/-42 27.0:-14/-36 27.5:-18/-38 28.0:-18/-35 28.5:-17/-36 29.0:-16/-34 29.5:-17/-34 30.0:-14/-35 30.5:-13/-36 31.0:-16/-39 31.5:-14/-35 32.0:-18/-35 32.5:-17/-41 33.0:-21/-39 33.5:-16/-38 34.0:-17/-41 34.5:-17/-39 35.0:-17/-40 35.5:-19/-37 36.0:-15/-35 36.5:-18/-35 37.0:-15/-38 37.5:-14/-39 38.0:-14/-38 38.5:-20/-39 39.0:-17/-41 39.5:-18/-39 40.0:-18/-41 40.5:-17/-40 41.0:-22/-39 41.5:-21/-39 42.0:-18/-37 42.5:-17/-38 43.0:-16/-38 43.5:-21/-39 44.0:-18/-35 44.5:-19/-34 45.0:-20/-43 45.5:-19/-34 46.0:-18/-38 46.5:-16/-42 47.0:-18/-39 47.5:-17/-38 48.0:-16/-39 48.5:-17/-37 49.0:-18/-38 49.5:-16/-39 50.0:-19/-38 50.5:-16/-42 51.0:-18/-43 51.5:-19/-42 52.0:-18/-39 52.5:-17/-39 53.0:-16/-43 53.5:-17/-43 54.0:-20/-43 54.5:-16/-36 55.0:-14/-39 55.5:-14/-38 56.0:-17/-37 56.5:-17/-36 57.0:-15/-33 57.5:-20/-35 58.0:-16/-38 58.5:-18/-32 59.0:-19/-35 59.5:-17/-37 60.0:-19/-35 60.5:-19/-34 61.0:-18/-36 61.5:-15/-34 62.0:-16/-33 62.5:-17/-40 63.0:-19/-39 63.5:-19/-39

## Spectral balance (share of energy per band, dB relative to total)
| band Hz | vocals | bed | mix |
|---|---|---|---|
| 20-80 | -23.4 | -5.0 | -20.3 |
| 80-150 | -10.3 | -7.5 | -10.3 |
| 150-300 | -3.3 | -13.9 | -3.3 |
| 300-800 | -5.6 | -7.7 | -5.6 |
| 800-2000 | -11.6 | -9.4 | -11.6 |
| 2000-4000 | -16.8 | -10.2 | -16.6 |
| 4000-7000 | -16.1 | -14.1 | -16.0 |
| 7000-12000 | -15.1 | -20.9 | -15.1 |
| 12000-20000 | -22.2 | -29.8 | -22.2 |
- Voice spectral centroid (speech frames): median 2726 Hz; 99% rolloff median 13781 Hz
- Voice energy <80Hz relative to 150-300Hz: -20.1 dB (very low => high-pass filtered)

## Voice dynamics (50 ms RMS while active)
- Spread p10..p90: -26.8..-13.7 dBFS (range 13.1 dB; < ~10 dB = heavily compressed)
- Crest factor (peak/RMS of active voice): 14.4 dB

## Narrator pitch (first 40s)
- median F0 207 Hz, p10 131, p90 306 Hz, spread 14.7 semitones

## Speech timing (auto-caption word starts)
- 244 words over 63.3s = 3.85 words/s (231 wpm)
- First word at 0.00s; last word starts 63.32s; video ends 64.13s
- Gaps between word starts > 0.5s: 18; > 0.8s: 0; longest 0.72s at 35.44s

## Music bed
- Tempo estimate: 152.0 BPM (157 beats tracked)
- Key estimate: D major (r=0.71), runner-up G major (r=0.68)
- Drums stem share of bed energy: -10.1 dB; bass: -6.0 dB; other: -2.4 dB
- Bed present from 0.0s; level over time is listed in the timeline above. Bed level change > 6 dB between adjacent 0.5s windows at: 45.0s(-8), 45.5s(+8), 54.5s(+7), 62.5s(-6)
- Strong off-beat transients in bed (SFX candidates — whooshes/hits/pops; check against visual cuts): 0.98s, 12.99s, 16.17s, 17.00s, 18.96s, 26.10s, 33.99s, 41.38s, 43.12s, 44.27s, 44.40s, 44.68s, 45.44s, 47.81s, 49.30s, 49.42s, 50.27s, 50.46s, 51.06s, 51.93s, 52.18s, 52.23s, 55.45s, 60.07s, 60.52s, 62.11s

Images: rick-reference\analysis\audio\05_5WMQhPObNqQ_spectrogram.png, rick-reference\analysis\audio\05_5WMQhPObNqQ_levels.png (red lines = SFX candidates)
