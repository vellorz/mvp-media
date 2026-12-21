# Rick's audio blueprint: how voice, music and effects fit together (Dec 21 2026)
Every level is dB against the narrator's p90 20 ms RMS in the same file. Method: finished mixes split into speech / music / effects (sep_cinematic.py, CDX23 weights), then interplay.py. Our mix goes through the same splitter, so numbers compare like for like. Splitter limits: the split is mono and puts some music notes in effects; stereo rows are not usable.

## Rules that follow from the numbers
1. Music is one bouncy tune from first second to last, about 25 dB under the voice. It never stops, and it does not dip for effects or words.
2. The tune lives at 500-1000 Hz (-6.5 dB of the music) over a light 40-120 Hz bass; 120-500 Hz stays thin. Pick takes by melody minus bass, low self-repeat (rep.py idea: harmony change 0.06-0.14) and minor key.
3. Big hits are not louder than the voice: top 8 sit near -9 dB (up to -4). They feel big through a low body and a 0.3-0.5 s tail.
4. Parts arrive in order: low thump first, bright crack about 40-60 ms later. The crack stays out of 1.5-4 kHz while he talks.
5. Between big hits there are many quieter small sounds (steps, cloth, clicks, paper, bubbles), about -17 dB, varied, none repeated back to back.
6. No scene air: the effects track is silent between sounds in the median video. The music carries the pauses.
Recipe in code: example_layers_lisbon_v2.py (plan) + example_run_lisbon_v2.py (settings: hero -3, det -4, space 0.85, vo_over_bed 15.2, sfx_peak -13, hero_boost 6).
INFERRED: how small sounds map to visible actions (chosen from the shot list, not measured). Not verified by ear: word clarity.
Known open: our mix has more effects per minute than Rick's median and longer build-up on the top 8 hits.

## Table (Rick p10 / median / p90, then our v5 = richfx_v2, then t10; * = outside Rick's band)
```
metric                     RICK p10 / median / p90 (n=17)           dm_v5 dm_t10
dur                        37.3 / 60.2 / 67.4                       65.8 65.8
talk_pct                   93.1 / 95.4 / 96.4                       92.4* 92.8*
music_talk                 -27.1 / -25.4 / -20.8                    -23.2 -24.1
music_pause                -25.6 / -22.9 / -20.0                    -21.9 -21.9
music_p10                  -38.6 / -33.2 / -28.1                    -34.4 -31.5
music_p90                  -20.5 / -17.8 / -14.2                    -16.9 -17.8
sfx_med                    -106.9 / -62.2 / -50.2                   -106.5 -106.4
sfx_p90                    -31.7 / -26.3 / -17.6                    -23.6 -19.0
sfx_p99                    -20.1 / -11.1 / -7.2                     -8.3 -4.0*
sfx_floor_p10              -106.9 / -106.4 / -85.8                  -106.5 -106.4
sfx_active_pct             8.3 / 12.8 / 26.9                        17.6 21.2
music_bands 
    p10 [-7.7, -10.3, -14.1, -8.8, -20.2, -21.5, -22.0, -28.0] 
    med [-4.4, -8.8, -12.3, -6.5, -11.7, -16.0, -19.5, -24.8] 
    p90 [-2.7, -6.1, -7.1, -5.3, -9.8, -12.6, -14.6, -19.8]
     dm_v5 [-4.0, -8.7, -9.6, -5.7, -11.7, -21.4, -24.2, -22.6]
     dm_t10 [-8.7, -3.2, -7.1, -9.3, -16.4, -20.5, -19.3, -16.8]
sfx_bands 
    p10 [-19.1, -15.0, -18.0, -18.7, -18.9, -20.3, -19.7, -23.0] 
    med [-4.7, -8.8, -12.8, -12.0, -12.5, -14.1, -16.6, -17.8] 
    p90 [-3.1, -5.3, -7.8, -6.3, -7.2, -9.8, -9.3, -8.9]
     dm_v5 [-3.6, -7.4, -12.0, -10.5, -15.1, -18.6, -17.0, -16.0]
     dm_t10 [-4.3, -8.5, -11.6, -10.4, -11.7, -11.7, -13.4, -15.3]
music_minus_voice_bands 
    p10 [-2.0, -24.6, -26.5, -13.0, -18.7, -24.0, -29.3, -22.1] 
    med [3.2, -20.0, -22.0, -5.6, -13.2, -18.6, -24.6, -20.3] 
    p90 [9.0, -16.3, -15.8, -1.6, -7.5, -13.7, -21.5, -17.0]
     dm_v5 [8.7, -18.0, -20.6, -6.2, -11.3, -24.2, -26.8, -20.6]
     dm_t10 [4.6, -13.0, -18.5, -8.9, -13.9, -21.8, -25.3, -19.0]
music_side_mid             -63.9 / -61.5 / -58.8                    -61.9 -57.4*
sfx_side_mid               -61.7 / -55.0 / -49.3                    -57.2 -63.8*
n_hits                     19.2 / 36.0 / 60.2                       67.0* 86.0*
hits_min                   19.9 / 34.2 / 56.2                       61.1* 78.4*
big_min                    0.6 / 4.6 / 11.2                         10.9 15.5*
hit_lvl                    -20.8 / -17.4 / -14.8                    -18.4 -16.3
hit_pop                    16.2 / 24.9 / 39.3                       67.9* 85.1*
hit_att                    23.0 / 40.0 / 51.0                       40.0 30.0
hit_d10                    44.0 / 70.0 / 112.0                      60.0 50.0
hit_d20                    92.0 / 185.0 / 466.0                     110.0 85.0*
hit_voice_at               -7.7 / -6.0 / -4.9                       -5.6 -5.9
hit_to_pause               314.0 / 475.0 / 698.0                    220.0* 265.0*
hit_over_voice_1_4k        -33.3 / -21.8 / -13.9                    -25.4 -18.6
hit_over_music             1.5 / 6.6 / 10.8                         7.2 8.9
hit_music_dip              -0.5 / 0.2 / 2.1                         -2.0* 0.0
hit_cen                    166.4 / 785.5 / 3169.3                   2042.4 2500.5
hit_low                    -29.7 / -9.2 / -0.7                      -17.4 -19.0
hit_hi                     -28.5 / -21.3 / -9.3                     -12.4 -9.5
hit_subs                   0.6 / 1.0 / 2.0                          1.0 1.0
hit_in_pause_pct           6.8 / 11.5 / 19.8                        10.4 10.5
top8_lvl                   -17.2 / -9.2 / -5.1                      -5.4 -1.0*
top8_pop                   12.4 / 29.6 / 48.5                       36.6 68.5*
top8_att                   20.0 / 35.0 / 50.0                       115.0* 30.0
top8_d10                   33.0 / 100.0 / 222.0                     105.0 200.0
top8_d20                   76.0 / 335.0 / 522.0                     320.0 355.0
top8_voice_at              -8.1 / -6.4 / -3.7                       -4.2 -7.3
top8_to_pause              343.0 / 560.0 / 920.0                    155.0* 240.0*
top8_over_voice_1_4k       -26.7 / -15.5 / -7.2                     -16.6 -1.1*
top8_over_music            6.8 / 16.4 / 24.0                        19.2 29.3*
top8_music_dip             -2.6 / 0.6 / 3.1                         0.6 -3.9*
top8_cen                   117.3 / 460.5 / 3504.5                   167.8 535.7
top8_low                   -32.0 / -3.8 / -0.4                      -1.0 -3.4
top8_hi                    -30.2 / -21.6 / -9.9                     -30.2* -19.1
top8_subs                  0.0 / 1.0 / 2.0                          1.5 2.0
top8_in_pause_pct          0.0 / 12.5 / 25.0                        12.5 12.5
hit_lvl_p90                -15.2 / -9.5 / -5.6                      -7.1 -2.5*
longest_quiet_s            4.6 / 8.1 / 16.3                         4.2* 3.0*
pause_share_pct            3.6 / 4.6 / 6.9                          7.6* 7.2*
worst_mask_1_4k            -10.9 / -4.2 / 0.8                       -5.1 2.8*
music_voice_corr           -0.1 / -0.1 / 0.0                        0.1* 0.0*
music_notes_s              5.4 / 5.8 / 6.4                          5.9 5.7
music_story 
    p10 [-26.1, -27.4, -29.2, -28.6, -26.8, -27.5, -27.2, -27.8, -28.1, -26.8] 
    med [-23.1, -25.2, -25.3, -25.5, -24.6, -24.4, -25.8, -24.3, -24.4, -24.5] 
    p90 [-20.7, -20.3, -19.4, -19.6, -20.0, -19.1, -21.0, -20.0, -19.9, -20.1]
     dm_v5 [-25.4, -23.7, -24.2, -22.6, -23.4, -21.8, -23.0, -22.3, -21.7, -23.6]
     dm_t10 [-25.2, -23.0, -23.9, -21.8, -23.8, -25.0, -23.4, -24.9, -22.7, -29.1]
sfx_story 
    p10 [-31.7, -42.8, -38.7, -34.4, -42.0, -38.3, -33.4, -43.6, -44.5, -47.3] 
    med [-20.2, -21.7, -18.5, -21.7, -25.4, -29.7, -20.7, -29.0, -22.6, -32.5] 
    p90 [-9.7, -12.4, -10.5, -14.8, -12.9, -14.9, -11.3, -15.8, -12.7, -9.3]
     dm_v5 [-14.1, -19.8, -10.1, -15.8, -25.5, -20.4, -15.2, -9.6, -28.9, -28.9]
     dm_t10 [-16.1, -10.1, -8.3, -22.0, -22.5, -16.1, -11.4, -4.8, -17.9, -17.9]
```
