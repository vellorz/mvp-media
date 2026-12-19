# Method 2 choices (measurer A, written before any run)
Loop feature: mono sum of Demucs drums+bass+other (vocals stem excluded), 22050 Hz, STFT n_fft 2048 hop 441 (20 ms),
64 mel bands 40-10000 Hz, log1p(1e3*P/max P). Per-band mean over the track removed, each frame L2-normalised.
Similarity curve S(L) = mean over t of <f_t, f_{t+L}> (cosine), for L = 0 .. 27 s in 20 ms steps (FFT cross-correlation summed over bands, divided by n-L).
Detrend: subtract a running median of S (window 6.0 s = 301 lags, edge-reflected), computed over lags 0..27 s; evaluated range 2..26 s.
Peaks: scipy find_peaks on the detrended curve in 2..26 s, min separation 0.5 s, no height threshold; lag refined by 3-point parabolic interpolation.
Highest peak = max height. "No loop" if highest < 3 x median(|detrended curve over 2..26 s|). strength = highest / that median.
P0 = smallest peak lag with height >= 0.6 x highest, such that the highest-peak lag / P0 is a whole number within 1 %.
Tempo candidates: T = n*60/P0, n in {4,6,8,12,16,24,32,48}, 60<=T<=180 (n_beats = n).
Score: frozen onset envelope on drums+bass (5 ms hop); ACF comb and DFT comb (frozen code) evaluated at the candidate tempos only; each normalised by median and maximum over the full 60-180 grid of the same track; score = sqrt(nA*nB). Primary = best score.
Ambiguous: another candidate that is not an exact double/half (1 %) of T scoring >= 0.85 of best -> class "ambiguous pulse", pair reported.
Key: frozen key_analysis unchanged (beat grid from the loop-chosen tempo; for "no loop" from the frozen onset-comb tempo).
Frozen after the known-answer run; no changes afterwards.
