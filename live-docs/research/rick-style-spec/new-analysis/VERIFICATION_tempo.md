# Verification of music tempo (independent re-measurement)

My estimators (scratch: /root/work/verify_tempo/est.py, mk.py, probe.py; numbers: /root/work/verify_tempo/mine.json, mine_raw.json) were written and run before the recorded file was read. Onset envelope: 40-band mel STFT (2048 window, 5 ms hop), log-compressed positive spectral flux, detrended. Methods: (A) unbiased autocorrelation, peaks 60-180 BPM with parabolic interpolation; (B) Fourier tempogram (zero-padded FFT of onset envelope, 0.05 BPM grid), plain and harmonic-summed (HPS: f + 0.5*f(2x) + 0.33*f(3x)); (C) folded-comb score over 60-200 BPM in 0.1 BPM steps (peak-minus-mean of the beat-phase-folded envelope, best phase). Strengths are relative to each method's best peak. Stems are music plus SFX, ~58-67 s.

## Per stem: my results

| Stem | ACF best (top3) | Tempogram plain (top3) | Tempogram HPS (top3) | Comb (top3) |
|---|---|---|---|---|
| 21_e9NoHjAXYIY | 70.2 (1.0), 154.0 (0.72), 98.3 (0.64) | 97.6 (1.0), 76.0 (0.95), 133.6 (0.91) | 97.7 (1.0), 133.9 (0.81), 126.5 (0.78) | 97.6 (1.0), 73.7 (0.62), 84.0 (0.61) |
| 22_i4hYq1oSXTg | 75.4 (1.0), 113.2 (0.95), 101.0 (0.6) | 151.0 (1.0), 75.3 (1.0), 131.9 (0.61) | 75.4 (1.0), 150.8 (0.86), 113.1 (0.75) | 75.4 (1.0), 113.1 (0.91), 150.8 (0.69) |
| 23_TRUkQ1wbV2E | 100.1 (1.0), 171.2 (0.68), 70.8 (0.51) | 94.0 (1.0), 99.6 (0.88), 117.3 (0.85) | 99.7 (1.0), 134.6 (0.79), 66.5 (0.63) | 99.7 (1.0), 149.6 (0.54), 134.5 (0.43) |
| 24_aD73kaL_PtY | 69.1 (1.0), 106.1 (0.68), 163.5 (0.68) | 169.9 (1.0), 83.7 (0.89), 178.0 (0.88) | 170.0 (1.0), 177.4 (0.92), 81.0 (0.85) | 163.2 (1.0), 63.7 (0.87), 88.6 (0.87) |
| 25_R-mWVMM-LAs | 91.7 (1.0), 61.0 (0.69), 117.8 (0.62) | 152.4 (1.0), 109.3 (0.95), 119.5 (0.92) | 91.6 (1.0), 119.3 (0.83), 114.4 (0.72) | 91.7 (1.0), 137.6 (0.55), 119.3 (0.43) |
| 10_GM9UKnZ6JFw | 66.8 (1.0), 175.3 (0.8), 99.7 (0.72) | 165.8 (1.0), 109.7 (0.7), 155.8 (0.68) | 100.0 (1.0), 66.6 (0.86), 166.1 (0.82) | 66.5 (1.0), 99.8 (0.92), 133.0 (0.87) |
| 14_VS1Z_Q-Klt8 | 96.4 (1.0), 104.4 (0.74), 62.1 (0.68) | 122.0 (1.0), 163.0 (0.96), 105.1 (0.95) | 96.5 (1.0), 128.6 (0.99), 105.1 (0.98) | 96.6 (1.0), 105.1 (0.78), 64.4 (0.75) |
| BF_round3_small | 119.7 (1.0), 79.8 (0.56), 63.5 (-0.08) | 119.8 (1.0), 179.6 (0.38), 112.5 (0.31) | 119.7 (1.0), 179.6 (0.4), 79.8 (0.37) | 119.7 (1.0), 179.6 (0.42), 79.8 (0.39) |

## Comparison with recorded tempo_fine.json (acf_peak hop512 / 256 / 128)

| Stem | Recorded ACF BPM | My best per method (ACF / tempogram / HPS / comb) | Agree (within 1.5%) | Basis | Ambiguity notes |
|---|---|---|---|---|---|
| 21_e9NoHjAXYIY | 98.02 / 97.91 / 97.95 | 70.2 / 97.6 / 97.7 / 97.6 | yes | 97.6 vs 98.0 (-0.4%); direct, 3 of 4 methods | Methods disagree: ACF best 70.2 (ratio to 97.6 = 0.72, not a listed relation); other three 97.6-97.7; 133.6 (x4/3) is a 2nd candidate. Moderately confident in ~97.7. |
| 22_i4hYq1oSXTg | 75.65 / 75.57 / 75.56 (beat-regress ~113.1) | 75.4 / 151.0 / 75.4 / 75.4 | yes | 75.4 vs 75.6 (-0.3%); direct, 3 of 4 methods. Ambiguous with 113.2 (x3/2) and 151 (x2) | Strongly ambiguous: 75.4 / 113.2 (x3/2) / 151 (x2). Relative strengths (ACF 1.0/0.95; HPS 1.0/0.75; comb 1.0/0.91); tempogram plain peaks at 151 (1.0) = 75.3 (1.0). Prefer 75.4 (3 of 4 methods best, 113 clearly secondary) - mild preference, not decisive. |
| 23_TRUkQ1wbV2E | 99.89 / 99.94 / 99.96 | 100.1 / 94.0 / 99.7 / 99.7 | yes | 100.1/99.7 vs 99.9 (<0.3%); direct | Low: ~99.7-100.1 consistent; 134.6 (x4/3) minor; plain tempogram 94.0 outlier. |
| 24_aD73kaL_PtY | 86.10 / 86.08 / 86.06 (beat-regress 118.3-120.9) | 69.1 / 169.9 / 170.0 / 163.2 | no | no candidate in my top 3 of any method is within 1.5% of 86.1 (nearest 83.7 = -2.8%, 88.6 = +2.9%). Only a loosely related one: 170 is -1.3% from 2x86.1=172.2 (marginal, not counted) | No stable tempo: four methods give 69.1 / 169.9 / 170.0 / 163.2 as best, all weak and mutually inconsistent. Direct probe at 86.1: tempogram 0.56, comb 0.83 of peak, ACF 0.023 (vs 0.071 at 172). At ~119: tempogram 0.81, comb 0.73, ACF 0.050. Neither 86.1 nor ~119 is preferred; ~170 (x2 of 86 / x1.43 of 119) has the strongest tempogram. [uncertain] verdict: unresolved. |
| 25_R-mWVMM-LAs | 92.05 / 91.92 / 91.85 | 91.7 / 152.4 / 91.6 / 91.7 | yes | 91.7 vs 92.05 (-0.4%); direct, 3 of 4 methods | Moderate: 91.7 vs 117.8 (pooled 2nd, not a listed ratio) and 152.4 (x5/3, plain tempogram only). Prefer ~91.7. |
| 10_GM9UKnZ6JFw | 99.35 / 99.49 / 99.56 | 66.8 / 165.8 / 100.0 / 66.5 | yes | 99.7-100.0 vs 99.35 (+0.4..0.7%); direct via tempogram-HPS and pooled #2; but ACF and comb prefer 66.5-66.8 (= 2/3 of 99.7) | Ambiguous 2:3: 66.5-66.8 (ACF, comb) vs 99.7-100 (HPS, tempogram-HPS); 133 (x2 of 66.8, 4/3 of 100) also appears. Prefer 99.7 only mildly [uncertain] (agrees with record); strengths 66.8:99.7 about 1.0:0.93. |
| 14_VS1Z_Q-Klt8 | 97.37 / 97.28 / 97.10 | 96.4 / 122.0 / 96.5 / 96.6 | yes | 96.4-96.6 vs 97.37 (-0.8..-1.0%); direct, 3 of 4 methods (within 1.5%) | Moderate: 96.4-96.6 in 3 methods; 104.4-105.1 (ratio 1.09, unrelated) is close second in comb (0.78) and HPS (0.98); 122-128 weaker. [uncertain] between 96.5 and 105. |
| BF_round3_small | 120.07 / 120.10 / 120.10 | 119.7 / 119.8 / 119.7 / 119.7 | yes | 119.7 vs 120.07 (-0.3%) | Unambiguous: 119.7-119.8 strength 1.0; 79.8 (x2/3) and 179.6 (x3/2) are weak harmonics (0.3-0.56). |

## 120 BPM accuracy check (BF_round3_small, known 120.0)

Best estimates: ACF 119.7, plain tempogram 119.8, HPS tempogram 119.7, comb 119.7. Error about -0.3 BPM (-0.25%; ACF/HPS/comb -0.3, tempogram -0.2), all within 0.1-0.3% of truth. The recorded ACF (120.07-120.10) is within +0.1% of truth; mine is slightly lower, which is likely due to my 5 ms hop quantisation of lag (lag 0.5 s = 100 hops, so one hop is 1%; parabolic interpolation reduces but does not remove bias) [uncertain]. Method accuracy on clean material is therefore about 0.3 BPM; on the real stems expect no better than ~0.5-1 BPM.

## Counted/agree: 7/8

Agree: 21, 22, 23, 25, 10, 14, BF. Disagree: 24 (no support for 86.1 from my methods; my methods also do not support ~118-120 and give no stable tempo).

## The two ambiguous records

- 22_i4hYq1oSXTg (75.6 vs ~113): my methods prefer 75.4 (best in ACF, HPS, comb; plain tempogram ties 75.3 with 151). 113.2 is the x3/2 candidate with strengths 0.95 (ACF), 0.75 (HPS), 0.91 (comb). Preference for 75 is mild, not decisive.
- 24_aD73kaL_PtY (86.1 vs ~118-120): neither is preferred. At 86.1 the tempogram is at 0.56 and comb 0.83 of their peaks; at 119 tempogram 0.81 and comb 0.73. The ACF has no real peak near either (0.023 / 0.050). Methods peak instead near 170 (tempogram, HPS), 163 (comb), 69 (ACF). Verdict: unresolved [uncertain]; the recorded 86.1 is not corroborated.

Caveat: 'top 3' lists use a 4% minimum separation; pooled cross-method clusters (mine.json 'pooled') merge within 1.5% and can bias (e.g. stem 14 pooled merged 104.4 and 105.1 clusters).
