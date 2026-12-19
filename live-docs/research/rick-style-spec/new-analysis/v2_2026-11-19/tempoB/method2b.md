# Method 2b (written BEFORE running; known files only for design)
Change from method 2: only the LOOP FEATURE. Tempo candidate scoring, P0 rule, 3x threshold, key code (incl. the loop-fold tonic rule) unchanged. No neural separator for loop/tempo.

Loop feature = weighted mean of per-band lag curves. For each band: log(1+1000|STFT|/max) (n_fft 2048, hop 25 ms) restricted to the band's bins; per-bin trend removal (10 s moving mean) and std normalisation; cosine similarity vs lag 0..28 s (mean over frames); per-band detrend of the curve (6 s running median) and per-band scaling by the band's median |detrended curve| over 2-26 s (per-band normalisation). Combined curve = sum w_b * normalised band curve.
Bands (300-3400 Hz left out entirely):
 A 40-200 Hz, w 1.0 (spectrum as is)
 B 200-300 Hz, w 0.5
 C 3400-6000 Hz, percussive part (own median-filter HPSS, 17x17 frames at this hop, soft mask), w W
 D 6000-16000 Hz, percussive part, w W
Candidate W in {0.0, 0.25, 0.5}; the choice is made on the 18 known files by: all 18 strength >= 3.5 (strength = highest peak / median |combined detrended curve|), and P0 equal to the partner's (kt_i vs kv_i, within x2). The smallest such W is frozen. Peak picking, P0 rule (smallest lag peak >= 0.6 of highest, highest-lag a whole multiple within 1 %), 2-26 s range and 3x no-loop threshold are as in method 2.
Output additionally: all candidate tempos with scores for every file.

## Result of the design grid (known files only, before any video)
Grid over weights (B in 0/0.5/1, C and D in 0/0.15/0.25/0.4/0.6; A=1); criterion: strength >= 3.5 on all 18 AND the candidate list n*60/P0 (n in 4,6,8,12,16,24,32,48) contains the partner tempo (kt<->kv pair, tempo from method 1, x2/x0.5 allowed, 1 %). Only one setting met all 18: B 0, C 0, D 0.15 (min strength 3.8). Robust neighbours reached 17/18 (kv03 or kv01 or kv08 wrong P0). Frozen: A 40-200 Hz (w 1) + D 6-16 kHz percussive (w 0.15), per-band normalised. [uncertain: a 75-point grid on 18 files; the selected setting is a knife-edge and may be over-fitted.]
