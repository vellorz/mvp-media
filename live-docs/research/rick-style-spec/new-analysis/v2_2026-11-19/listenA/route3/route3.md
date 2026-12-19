# Route 3: trained music taggers validated on real labelled music (OpenMIC-2018)

Pre-registration: `src/route3_forms.py` (written before scoring). Data: OpenMIC-2018 v1.0.0, Zenodo record 1432913, CC BY 4.0 (audio from the Free Music Archive; labels by crowd annotators), used only inside /root/work. Seeds: sampling 0, half split 1, voice-over offsets 2.
Taggers: E = Essentia discogs-effnet + MTG-Jamendo instrument head; A = AudioSet AST (earshot). Per question the tagger and the single threshold were chosen on the TUNE half (narrated, Demucs non-vocal stems), then frozen and scored on the HELD-OUT half.
Narration: our own voice-over (vo_trim.wav) at +16 dB over the clip, random offset. Pass = held-out accuracy >= 99 % on narrated non-vocal stems.

| question | tagger | threshold | tune acc | held-out n (pos) | clean | narrated mix | narrated non-vocal | pass |
|---|---|---|---|---|---|---|---|---|
| bass | E | 0.24066 | 81 % | 29 (12) | 58.6 % | 58.6 % | 75.9 % | fail |
| pluck | A | 0.01027 | 97 % | 47 (36) | 97.9 % | 93.6 % | 87.2 % | fail |
| mallet | A | 0.00088 | 91 % | 32 (14) | 75.0 % | 78.1 % | 65.6 % | fail |
| piano | A | 0.00412 | 88 % | 20 (10) | 90.0 % | 95.0 % | 90.0 % | fail |
| strings | E | 0.06728 | 83 % | 34 (13) | 91.2 % | 73.5 % | 79.4 % | fail |
| brass | E | 0.04508 | 79 % | 30 (11) | 83.3 % | 70.0 % | 76.7 % | fail |
| flute | E | 0.15897 | 80 % | 31 (18) | 61.3 % | 41.9 % | 48.4 % | fail |
| G_drums | A | 0.00701 | 93 % | 27 (11) | 96.3 % | 85.2 % | 92.6 % | fail |
| G_cymbals | A | 0.00033 | 93 % | 26 (12) | 84.6 % | 88.5 % | 96.2 % | fail |
| G_synth | E | 0.22232 | 81 % | 32 (18) | 90.6 % | 75.0 % | 84.4 % | fail |
| G_voice | E | 0.048 | 67 % | 25 (12) | 80.0 % | 56.0 % | 68.0 % | fail |

Untested (no OpenMIC label matches the question): kick, snare, hat, pad, lead, eguitar, choir. G_ rows are coarse groups (drum kit, cymbals, synthesizer, sung voice), not the 14 questions as worded.
Truth caveat: for multi-member questions a clip counts as "absent" when the first member is labelled absent and no member is labelled present; other members may be unlabelled [uncertain]. AST has no "Crash cymbal" class (ignored). Held-out halves are small (about 16 clips per question), so a pass means 0 errors on those clips, not proof of 99 % in general [uncertain].

## Real videos (frozen map, non-vocal stems of original.wav)

| video | bass | pluck | mallet | piano | strings | brass | flute | G_drums | G_cymbals | G_synth | G_voice |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 21_e9NoHjAXYIY | yes 0.26 (0.43)* | no 0.01 (0.0)* | yes 0.02 (1.0)* | yes 0.28 (0.86)* | no 0.03 (0.14)* | no 0.03 (0.0)* | no 0.07 (0.0)* | no 0.00 (0.0)* | no 0.00 (0.0)* | yes 0.32 (0.71)* | yes 0.06 (0.57)* |
| 22_i4hYq1oSXTg | no 0.22 (0.29)* | no 0.00 (0.0)* | yes 0.00 (0.29)* | yes 0.03 (0.43)* | no 0.06 (0.43)* | no 0.04 (0.14)* | no 0.08 (0.0)* | yes 0.01 (0.0)* | no 0.00 (0.0)* | yes 0.29 (0.86)* | no 0.05 (0.43)* |
| 23_TRUkQ1wbV2E | yes 0.26 (0.43)* | yes 0.01 (0.14)* | yes 0.02 (0.57)* | yes 0.01 (0.14)* | no 0.06 (0.29)* | yes 0.06 (0.71)* | no 0.09 (0.0)* | no 0.00 (0.0)* | no 0.00 (0.0)* | no 0.17 (0.43)* | yes 0.07 (1.0)* |
| 24_aD73kaL_PtY | yes 0.36 (1.0)* | yes 0.05 (0.5)* | yes 0.00 (0.33)* | yes 0.02 (0.83)* | no 0.04 (0.0)* | no 0.04 (0.17)* | no 0.06 (0.0)* | yes 0.02 (0.33)* | yes 0.00 (0.0)* | yes 0.25 (0.67)* | yes 0.09 (1.0)* |
| 25_R-mWVMM-LAs | no 0.24 (0.33)* | no 0.00 (0.0)* | yes 0.03 (0.83)* | yes 0.01 (0.5)* | no 0.04 (0.0)* | yes 0.05 (0.5)* | no 0.08 (0.0)* | yes 0.09 (0.17)* | yes 0.00 (0.17)* | yes 0.24 (0.5)* | yes 0.05 (0.67)* |
| 10_GM9UKnZ6JFw | no 0.15 (0.0)* | yes 0.01 (0.0)* | yes 0.01 (1.0)* | yes 0.01 (0.5)* | yes 0.11 (0.83)* | yes 0.06 (0.83)* | no 0.11 (0.0)* | yes 0.01 (0.17)* | yes 0.00 (0.33)* | no 0.18 (0.17)* | yes 0.05 (0.5)* |
| 14_VS1Z_Q-Klt8 | yes 0.26 (0.43)* | yes 0.02 (0.14)* | yes 0.01 (0.86)* | yes 0.09 (1.0)* | no 0.05 (0.57)* | no 0.04 (0.29)* | no 0.07 (0.0)* | yes 0.02 (0.29)* | yes 0.00 (0.29)* | yes 0.27 (0.71)* | yes 0.05 (0.86)* |
| BF_round3_small | no 0.23 (0.5)* | yes 0.03 (0.33)* | yes 0.01 (1.0)* | yes 0.01 (0.67)* | no 0.03 (0.0)* | no 0.02 (0.0)* | no 0.06 (0.0)* | yes 0.01 (0.17)* | no 0.00 (0.0)* | yes 0.41 (1.0)* | no 0.03 (0.0)* |

Cell = answer, score on whole file (share of 10 s windows saying yes). * = question did not pass: hint only [uncertain].

## Genre and mood hints (not validated) [uncertain]

| video | top genre (Discogs-400) | top mood/theme (Jamendo) |
|---|---|---|
| 21_e9NoHjAXYIY | Electronic---Experimental 0.15, Electronic---Ambient 0.08, Electronic---Abstract 0.05 | melodic 0.09, film 0.09, dark 0.09 |
| 22_i4hYq1oSXTg | Electronic---Experimental 0.12, Electronic---Ambient 0.09, Electronic---House 0.05 | film 0.10, relaxing 0.08, dark 0.08 |
| 23_TRUkQ1wbV2E | Folk, World, & Country---Folk 0.09, Rock---Pop Rock 0.06, Electronic---Experimental 0.06 | happy 0.09, film 0.09, energetic 0.08 |
| 24_aD73kaL_PtY | Electronic---Experimental 0.17, Electronic---Abstract 0.06, Electronic---Musique Concrète 0.06 | energetic 0.09, film 0.09, happy 0.08 |
| 25_R-mWVMM-LAs | Electronic---Experimental 0.12, Electronic---Ambient 0.07, Electronic---Abstract 0.05 | film 0.11, happy 0.07, relaxing 0.07 |
| 10_GM9UKnZ6JFw | Electronic---Experimental 0.05, Stage & Screen---Soundtrack 0.05, Folk, World, & Country---Folk 0.04 | film 0.14, melodic 0.08, relaxing 0.08 |
| 14_VS1Z_Q-Klt8 | Electronic---Experimental 0.10, Electronic---Ambient 0.05, Electronic---Downtempo 0.04 | film 0.10, dark 0.09, relaxing 0.08 |
| BF_round3_small | Electronic---House 0.17, Electronic---Ambient 0.12, Electronic---Deep House 0.10 | deep 0.11, melodic 0.10, happy 0.10 |
