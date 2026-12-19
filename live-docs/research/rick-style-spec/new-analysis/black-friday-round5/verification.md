# Verification (blind re-measurement), BF round 5

## Methods

- A: ffmpeg-free OpenCV decode (cv2), frames resized to 180x320 (INTER_AREA); d[i] = mean abs diff of frame i and i+1 (0-based, all 3 channels). Hard cut = isolated spike at pair (s-2,s-1) 0-based; ratio = spike / median of 3 neighbours each side. Other d>35 runs elsewhere (1b frames 129-138, 206-211, 234-246, 465-469, 480-486, 1573-1581) are multi-frame runs, not isolated, so not cuts.
- A dissolve: for each candidate (first blended a, length L) endpoints A=F[a-1], B=F[a+L]; each frame from a-3 to a+L+2 projected onto line A->B (alpha = (F-A).(B-A)/|B-A|^2); mean squared error of alpha vs model (0 before, 1 after, inside smoothstep((t-a+1)/(L+1))) minimised over a in nominal-5..+5, L 2..18. Smoothstep chosen because the clean case (293) matches smoothstep to 3 decimals; linear-profile best fit also listed. Camera motion in both shots contaminates the projection, so long/low-contrast dissolves are less reliable (see NOT CONFIRMED rows). Tolerance start +/-2, len +/-2.

## A

| listed start | listed len | type | found start (1-based) | found len | linear-profile fit | MAD at cut / ratio | verdict |
|---|---|---|---|---|---|---|---|
| 89 | 0 | hard | 89 | 0 | / | 66.94 / 20.2 | CONFIRMED |
| 164 | 8 | dissolve | 163 | 9 | 165/6 |  /  | CONFIRMED |
| 293 | 6 | dissolve | 293 | 6 | 294/4 |  /  | CONFIRMED |
| 427 | 7 | dissolve | 425 | 12 | 428/4 |  /  | NOT CONFIRMED (outside tolerance) |
| 521 | 9 | dissolve | 520 | 10 | 522/7 |  /  | CONFIRMED |
| 644 | 10 | dissolve | 644 | 10 | 639/3 |  /  | CONFIRMED |
| 776 | 7 | dissolve | 776 | 7 | 777/5 |  /  | CONFIRMED |
| 868 | 0 | hard | 868 | 0 | / | 80.11 / 144.6 | CONFIRMED |
| 932 | 8 | dissolve | 932 | 9 | 933/5 |  /  | CONFIRMED |
| 1009 | 6 | dissolve | 1009 | 7 | 1010/4 |  /  | CONFIRMED |
| 1052 | 7 | dissolve | 1052 | 7 | 1053/5 |  /  | CONFIRMED |
| 1115 | 12 | dissolve | 1114 | 16 | 1116/12 |  /  | NOT CONFIRMED (outside tolerance) |
| 1211 | 9 | dissolve | 1210 | 10 | 1212/7 |  /  | CONFIRMED |
| 1283 | 0 | hard | 1283 | 0 | / | 54.23 / 8.1 | CONFIRMED |
| 1320 | 0 | hard | 1320 | 0 | / | 45.95 / 22.1 | CONFIRMED |
| 1353 | 8 | dissolve | 1355 | 5 | 1355/5 |  /  | NOT CONFIRMED (outside tolerance) |
| 1405 | 0 | hard | 1405 | 0 | / | 61.38 / 5.6 | CONFIRMED |
| 1482 | 7 | dissolve | 1482 | 7 | 1483/5 |  /  | CONFIRMED |
| 1557 | 10 | dissolve | 1558 | 7 | 1559/6 |  /  | NOT CONFIRMED (outside tolerance) |
| 1647 | 0 | hard | 1647 | 0 | / | 57.25 / 4.9 | CONFIRMED |
| 1689 | 0 | hard | 1689 | 0 | / | 72.85 / 8.5 | CONFIRMED |

## B

Shot boundaries = join midpoints (start_frame-1+len/2, 0-based), first shot at 0, last ends at 1752 (58.4 s). Percentiles numpy linear. Sentence ends at . ? ! ; payoff = last sentence start to end. Shots overlapping/starting use boundary times. 'Shots starting in' counts the first shot (start 0) for the hook.

| field | value |
|---|---|
| n_shots | 22 |
| mean_shot_s | 2.6545 |
| median_shot_s | 2.5917 |
| min_shot_s | 1.2333 |
| max_shot_s | 4.4833 |
| p10_s | 1.405 |
| p90_s | 4.2517 |
| duration_s | 58.4 |
| shots_per_min | 22.6027 |
| share_lt2s | 0.2273 |
| share_gt4s | 0.1818 |
| joins_total | 21 |
| joins_per_10s | 3.5959 |
| joins_len_le3 | 7 |
| joins_len_gt3 | 14 |
| median_len_joins_gt3_f | 8.0 |
| n_sentences | 15 |
| last_sentence | But it worked so well that the day the cops dreaded most became the one day a year we all show up on purpose. |
| payoff_start_s | 51.94 |
| payoff_dur_s | 6.46 |
| payoff_joins | 3 |
| payoff_cuts_per_min | 27.8638 |
| payoff_shots_overlapping | 4 |
| payoff_mean_visible_shot_s | 1.615 |
| payoff_avg_len_of_shots_starting_in_s | 2.1222 |
| payoff_n_shots_starting_in | 3 |
| hook_start_s | 0 |
| hook_dur_s | 3 |
| hook_joins | 1 |
| hook_cuts_per_min | 20.0 |
| hook_shots_overlapping | 2 |
| hook_mean_visible_shot_s | 1.5 |
| hook_avg_len_of_shots_starting_in_s | 2.7833 |
| hook_n_shots_starting_in | 2 |
| n_words | 198 |
| first_word_start_s | 0.0 |
| last_word_start_s | 57.48 |
| words_per_s | 3.4179 |
| last_word_to_end_s | 0.92 |

shot_lengths_s: [2.9333, 2.6333, 4.2667, 4.4833, 3.1667, 4.1167, 4.35, 2.95, 2.2667, 2.5333, 1.45, 2.1833, 3.15, 2.25, 1.2333, 1.2333, 1.6, 2.6833, 2.55, 2.8333, 1.4, 2.1333]

## C

Loudness: ffmpeg ebur128=peak=true. Windows: pyloudnorm 0.x Meter(44100).integrated_loudness on 3 s windows, hop 0.5 s (111 windows; BS.1770 K-weighting with its gating). Music silent = window < -70 LUFS (none). Voice active = vocals window level >= median-20 dB (all 111 are, so the ducking depth by the stated definition is undefined; the vocals stem is continuously loud, about -14 LUFS, ~ the original). Gap = vocals LUFS - music LUFS per active window. Energy share <250 Hz = FFT power (mono mean, whole file). HPSS = librosa.effects.hpss defaults on STFT (n_fft 2048), ratio of sum|P|^2 / sum|H|^2. Tempo: music resampled to 22050 Hz; beat_track default hop and hop 256; feature.tempo hop 256. Key: chroma_cens (22050 Hz) mean over time, Krumhansl-Schmuckler (Krumhansl-Kessler profiles) Pearson correlation over 24 keys.

| field | value |
|---|---|
| n_windows | 111 |
| music_silent_windows | 0 |
| music_level_min_LUFS | -38.850394748758816 |
| music_level_max_LUFS | -25.008452060410324 |
| music_level_range_dB | 13.841942688348492 |
| vocals_window_median_LUFS | -14.362096358756597 |
| voice_active_windows | 111 |
| voice_gap_windows_(>20dB under median) | 0 |
| vo_minus_music_mean_dB | 18.321303561347104 |
| vo_minus_music_min_dB | 11.497878486756324 |
| vo_minus_music_max_dB | 24.584120038707024 |
| ducking_depth_dB_stated_definition | None |
| supp_words_coverage_min | 0.6466666666666668 |
| supp_words_active_windows | 111 |
| supp_words_gap_windows | 0 |
| music_energy_share_below_250Hz | 0.5567224222402631 |
| hpss_percussive_over_harmonic_energy | 0.08661574870347977 |
| hpss_perc_share | 0.07971147447824478 |
| beat_track_bpm | 95.703125 |
| beat_track_bpm_hop256 | 95.703125 |
| feature_tempo_bpm_hop256 | 95.703125 |
| feature_tempo_bpm_hop256_from_y | 95.703125 |
| key_best | [0.6344132320307698, 'F major'] |
| key_second | [0.6071166381695957, 'C major'] |
| key_third | [0.4741629113387596, 'G major'] |
| chroma_cens_mean | [0.3533, 0.2172, 0.3101, 0.1481, 0.1638, 0.2823, 0.1757, 0.3302, 0.2751, 0.2743, 0.2629, 0.2207] |
| ebur128 | {'original': {'I_LUFS': -14.1, 'LRA_LU': 2.6, 'true_peak_dBFS': -1.8}, 'vocals': {'I_LUFS': -14.2, 'LRA_LU': 2.5, 'true_peak_dBFS': -1.7}, 'music': {'I_LUFS': -30.1, 'LRA_LU': 10.9, 'true_peak_dBFS': -13.6}} |

music level curve (LUFS, window starts 0,0.5,...): [-27.21, -29.08, -29.99, -31.06, -31.77, -32.23, -32.43, -32.22, -32.01, -31.09, -30.37, -29.61, -28.78, -28.7, -28.51, -28.46, -28.52, -28.68, -28.9, -29.04, -29.22, -29.3, -29.29, -29.64, -29.08, -28.04, -27.13, -26.63, -26.74, -26.85, -28.27, -29.82, -32.84, -37.18, -37.85, -35.18, -33.28, -32.12, -31.97, -32.07, -32.68, -33.87, -36.29, -37.87, -37.93, -37.39, -37.65, -37.56, -37.86, -37.96, -38.85, -38.47, -37.3, -37.56, -37.63, -37.24, -37.45, -38.38, -38.67, -37.06, -34.47, -32.99, -30.98, -30.3, -29.21, -28.13, -27.9, -27.96, -28.34, -28.93, -30.8, -32.17, -34.32, -37.51, -38.11, -37.83, -37.81, -37.36, -37.3, -37.3, -37.17, -37.34, -37.55, -38.24, -38.27, -37.32, -37.23, -36.11, -35.47, -34.61, -33.7, -32.78, -32.05, -32.29, -32.75, -33.33, -34.13, -35.43, -35.07, -33.09, -31.14, -30.34, -29.05, -28.77, -28.18, -27.47, -27.31, -26.74, -26.42, -25.65, -25.01]