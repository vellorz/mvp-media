# Method 2, measurer B (written BEFORE any method-2 run)

Route: no neural separator for loop and tempo (own DSP). Key only: open-unmix umxl (not Demucs), stems bass+other.

## Loop period P0 (own DSP)
- Audio: ffmpeg, mono, 44.1 kHz.
- Feature: log(1+1000*|STFT|/max) , n_fft 2048, hop 1102 samples (25 ms), Hann. Bins kept: 30-250 Hz and 3400-12000 Hz ONLY (300-3400 Hz speech band excluded). No harmonic/percussive split for the loop feature.
- Each bin: subtract its moving average over 10 s (slow trend), then divide by its global std; frames with ~zero norm get zero.
- Similarity: s(lag) = mean over t of cosine(x_t, x_{t+lag}), lags 0..28 s (hop steps).
- Curve trend: curve c(lag) minus its running median over a 6 s window (detrended curve). Median absolute level = median(|c|) over lags 2-26 s.
- Peaks: scipy find_peaks on c in 2-26 s, min distance 0.3 s, parabolic sub-frame interpolation. H = highest peak (lag L_H).
- "No loop" if H < 3 x median|c|.
- P0 = smallest-lag peak with height >= 0.6 H such that L_H / lag is a whole number (within 1 %).
- Reported: P0 (3 dec), highest-peak lag, peak strength = H / median|c|.

## Tempo from loop
- Candidates T = n*60/P0, n in {4,6,8,12,16,24,32,48}, kept if 60 <= T <= 180.
- Onset envelope: unchanged from the frozen method-1 tool (5 ms hop, HPSS percussive part; bands 30-200 Hz, 3.4-6 kHz, 6-16 kHz; speech band excluded), then the same pulse-train fold ("comb") estimator evaluated only at the candidate tempos (24 phases, 7.5 ms smoothing).
- Score = max(0, fold peak value - mean of smoothed envelope); normalised by the best.
- Primary = best score. Another candidate that is not an exact double/half of T (within 1 %) with score >= 0.85 best -> "ambiguous pulse", pair reported. If all scores are 0: tempo_class "loop found, no pulse". No loop -> tempo_class "no loop".
- n_beats = n of the primary candidate.

## Key (separator allowed)
- openunmix umxl, targets vocals/drums/bass/other, niter 1, CPU; mix = bass + other (mono 44.1k).
- Then the method-1 key code (own HPSS, tuned 36-bin CQT, 110-2000 Hz chroma for signature, 40-250 Hz bass chroma for first sustained root + duration share) on that mix. Tonic rule may be redesigned once, using the 18 known files only.

## Amendments made on the 18 known files BEFORE freezing (videos not yet run)
1. Loop feature bands changed from 30-250 + 3400-12000 Hz to 40-200 Hz only: with narration (kv files) the high band made the loop curve noise-dominated (kv00 gave P0 22.9 s instead of 4.0 s).
2. Tonic rule redesigned once: root of the bass chroma folded modulo the loop length (highest-peak lag) at loop phase 0.1-0.6 s, plus duration share (method-1 first-sustained-root failed when narration hid the first chord, e.g. kv00, kv05). Without a loop the method-1 rule is used.
3. Left unchanged (definition): no-loop threshold 3 x median |detrended curve|; kt07 (2.7) and kt08 (2.9) fall just under it and are reported "no loop" - a known-answer failure; not tuned further.
