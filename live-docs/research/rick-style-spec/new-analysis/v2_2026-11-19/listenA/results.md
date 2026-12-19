# Listening A: results on the 8 videos (route 2)

Only one field passed the known answers: the "choir or vocal pad" question (Demucs htdemucs_6s stems, CLAP z >= 2.0 on the other/vocals stem, stem >= -25 dB re mix). The pass rests on 2 synthetic choir items and 53 items with no choir, so it is weak evidence [uncertain]. Speech was not in the known set; the answer is taken on music.wav (voice already removed).

Genre, mood, every other instrument question and every SFX type FAILED validation; their data is in hints_unverified.json, every entry [uncertain].

| video | choir/vocal pad (music.wav) | windows yes | z other / vocals | on original.wav |
|---|---|---|---|---|
| 21_e9NoHjAXYIY | yes | 0.57 | 2.26 / 1.46 | no (0.29) |
| 22_i4hYq1oSXTg | no | 0.14 | 1.42 / 0.66 | yes (0.0) |
| 23_TRUkQ1wbV2E | no | 0.0 | 0.96 / 0.67 | no (0.0) |
| 24_aD73kaL_PtY | no | 0.17 | 1.74 / 1.27 | no (0.0) |
| 25_R-mWVMM-LAs | no | 0.0 | 1.35 / 1.05 | no (0.0) |
| 10_GM9UKnZ6JFw | no | 0.0 | 0.96 / 0.91 | no (0.0) |
| 14_VS1Z_Q-Klt8 | no | 0.14 | 1.53 / 1.32 | no (0.0) |
| BF_round3_small | no | 0.0 | 0.74 / 1.37 | no (0.0) |

## Plain measurements (not validation-gated): Demucs stem levels on original.wav, dB re mix, whole file

| video | drums | bass | other | vocals | guitar | piano | events (timeline) |
|---|---|---|---|---|---|---|---|
| 21_e9NoHjAXYIY | -27.4 | -30.6 | -26.5 | -0.1 | -33.9 | -41.5 | 283 |
| 22_i4hYq1oSXTg | -17.2 | -22.1 | -23.2 | -0.3 | -28.0 | -50.0 | 309 |
| 23_TRUkQ1wbV2E | -15.8 | -20.4 | -24.3 | -0.3 | -32.5 | -36.8 | 293 |
| 24_aD73kaL_PtY | -14.9 | -29.2 | -29.8 | -0.3 | -28.1 | -36.2 | 251 |
| 25_R-mWVMM-LAs | -19.6 | -42.9 | -26.5 | -0.2 | -30.2 | -39.2 | 290 |
| 10_GM9UKnZ6JFw | -25.0 | -27.7 | -18.8 | -0.1 | -53.6 | -53.5 | 275 |
| 14_VS1Z_Q-Klt8 | -16.8 | -27.7 | -27.0 | -0.2 | -31.9 | -57.3 | 306 |
| BF_round3_small | -24.5 | -25.2 | -21.5 | -0.1 | -46.6 | -49.9 | 291 |

Stem levels measure how much energy Demucs put in each stem; the stem assignment itself is not validated (e.g. effects land in drums/other) [uncertain].
