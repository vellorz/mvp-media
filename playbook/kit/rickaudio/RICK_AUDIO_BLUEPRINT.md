# Rick's audio blueprint: how voice, music and effects fit together (Dec 21 2026)
Every level is dB against the narrator's p90 20 ms RMS in the same file. Method: finished mixes split into speech / music / effects (sep_cinematic.py, CDX23 weights), then interplay.py. Our mix goes through the same splitter, so numbers compare like for like. Splitter limits: the split is mono and puts some music notes in effects; stereo rows are not usable.

## Rules that follow from the numbers
1. Music is one bouncy tune from first second to last, about 25 dB under the voice. It never stops, and it does not dip for effects or words.
2. The tune lives at 500-1000 Hz (-6.5 dB of the music) over a light 40-120 Hz bass; 120-500 Hz stays thin. Pick takes by melody minus bass, low self-repeat (rep.py idea: harmony change 0.06-0.14) and minor key.
3. Big hits are not louder than the voice: top 8 sit near -9 dB (up to -4). They feel big through a low body and a 0.3-0.5 s tail.
4. Parts arrive in order: low thump first, bright crack about 40-60 ms later. The crack stays out of 1.5-4 kHz while he talks.
5. Between big hits there are many quieter small sounds (steps, cloth, clicks, paper, bubbles), about -17 dB, varied, none repeated back to back.
6. No scene air: the effects track is silent between sounds in the median video. The music carries the pauses.
Recipe in code: example_layers_lisbon_v3.py (plan) + example_run_lisbon_v3.py, settings hero -3, det -5.5, space 1.5, crack 1.5, vo_over_bed_db 15.2, sfx_peak_db -14.5, hero_boost_db 8.5 (= richfx_v3). Contacts moved to the built shots: example_contacts_resync_v3.py.
INFERRED: how small sounds map to visible actions (chosen from the shot list, not measured). Word clarity: Whisper small.en reads 233/233 words in the full mix, same as voice alone (word_clarity.py); no human listen yet.
Known open: longer build-up on the top 8 hits (95 ms, Rick 20-60), less silence-free talk time (our pauses 7.5 % vs 3.5-6.5 %, fixed by the voice take).
**Do not use hits_min / n_hits as an effects count.** A control with NO effects (voice + music only) through the same splitter still reads 34.6 'hits' a minute: music notes and consonants leak into the effects stem. Our effects add about 27-29 a minute on top. How much of Rick's 34 is leak is unknown. Use hit level, tone, tail and onsets_like_for_like.py instead (strong onsets per 10 s: Rick 6.7 / 8.7 / 9.7, n=35; richfx_v3 6.8; trimming further went to 6.2, too bare).

## Table (35 videos; Rick p10 / median / p90, then richfx_v3, richfx_v2, t10; * = outside Rick's band)
```
metric                     RICK p10 / median / p90 (n=35)           dm_w5 dm_v5 dm_t10
dur                        40.3 / 60.2 / 66.3                       65.8 65.8 65.8
talk_pct                   93.5 / 95.8 / 96.5                       92.5* 92.4* 92.8*
music_talk                 -27.2 / -25.7 / -21.1                    -22.9 -23.2 -24.1
music_pause                -25.6 / -23.7 / -20.2                    -21.3 -21.9 -21.9
music_p10                  -39.2 / -33.7 / -29.1                    -33.9 -34.4 -31.5
music_p90                  -21.5 / -19.3 / -15.2                    -16.8 -16.9 -17.8
sfx_med                    -106.8 / -57.7 / -49.3                   -106.5 -106.5 -106.4
sfx_p90                    -33.3 / -26.3 / -18.7                    -23.5 -23.6 -19.0
sfx_p99                    -19.1 / -11.9 / -6.5                     -8.4 -8.3 -4.0*
sfx_floor_p10              -106.8 / -106.3 / -57.7                  -106.5 -106.5 -106.4
sfx_active_pct             7.0 / 12.8 / 24.3                        17.2 17.6 21.2
music_bands 
    p10 [-7.8, -10.0, -13.5, -9.7, -17.8, -20.8, -23.4, -27.8] 
    med [-4.7, -8.5, -11.0, -6.6, -12.6, -15.4, -19.6, -24.8] 
    p90 [-2.6, -6.1, -7.0, -5.2, -9.7, -12.7, -14.5, -20.7]
     dm_w5 [-3.9, -8.9, -9.9, -5.9, -11.6, -21.4, -22.8, -21.7]
     dm_v5 [-4.0, -8.7, -9.6, -5.7, -11.7, -21.4, -24.2, -22.6]
     dm_t10 [-8.7, -3.2, -7.1, -9.3, -16.4, -20.5, -19.3, -16.8]
sfx_bands 
    p10 [-17.6, -13.6, -18.4, -18.6, -18.9, -18.7, -21.4, -22.2] 
    med [-4.7, -8.7, -12.5, -11.6, -12.6, -13.2, -16.6, -15.8] 
    p90 [-2.9, -5.5, -8.1, -6.6, -7.3, -9.6, -8.8, -8.7]
     dm_w5 [-3.6, -7.6, -11.8, -10.6, -15.6, -19.0, -16.3, -15.4]
     dm_v5 [-3.6, -7.4, -12.0, -10.5, -15.1, -18.6, -17.0, -16.0]
     dm_t10 [-4.3, -8.5, -11.6, -10.4, -11.7, -11.7, -13.4, -15.3]
music_minus_voice_bands 
    p10 [-2.9, -26.0, -26.7, -12.9, -18.8, -24.8, -29.5, -23.8] 
    med [2.5, -20.7, -22.2, -7.4, -13.0, -20.6, -27.6, -21.1] 
    p90 [8.9, -16.7, -16.6, -1.9, -7.9, -14.0, -21.6, -17.0]
     dm_w5 [9.2, -17.8, -20.4, -6.0, -11.0, -23.7, -26.4, -19.9]
     dm_v5 [8.7, -18.0, -20.6, -6.2, -11.3, -24.2, -26.8, -20.6]
     dm_t10 [4.6, -13.0, -18.5, -8.9, -13.9, -21.8, -25.3, -19.0]
music_side_mid             -63.3 / -61.0 / -58.6                    -62.0 -61.9 -57.4*
sfx_side_mid               -60.7 / -55.7 / -49.8                    -56.6 -57.2 -63.8*
n_hits                     20.4 / 32.0 / 61.6                       70.0* 67.0* 86.0*
hits_min                   24.2 / 34.2 / 57.0                       63.8* 61.1* 78.4*
big_min                    1.0 / 4.5 / 11.3                         10.0 10.9 15.5*
hit_lvl                    -21.0 / -19.4 / -15.1                    -19.3 -18.4 -16.3
hit_pop                    16.3 / 24.9 / 36.0                       81.0* 67.9* 85.1*
hit_att                    22.0 / 40.0 / 50.0                       30.0 40.0 30.0
hit_d10                    47.0 / 70.0 / 115.0                      50.0 60.0 50.0
hit_d20                    94.0 / 165.0 / 526.0                     90.0* 110.0 85.0*
hit_voice_at               -7.8 / -6.0 / -4.9                       -5.6 -5.6 -5.9
hit_to_pause               320.0 / 470.0 / 646.0                    300.0* 220.0* 265.0*
hit_over_voice_1_4k        -34.3 / -21.8 / -15.7                    -29.6 -25.4 -18.6
hit_over_music             1.0 / 6.6 / 10.0                         5.7 7.2 8.9
hit_music_dip              -0.6 / 0.3 / 2.6                         -1.8* -2.0* 0.0
hit_cen                    260.5 / 1114.0 / 3218.1                  2014.9 2042.4 2500.5
hit_low                    -27.9 / -12.1 / -1.1                     -17.4 -17.4 -19.0
hit_hi                     -28.5 / -21.0 / -9.1                     -12.0 -12.4 -9.5
hit_subs                   0.2 / 1.0 / 2.0                          1.0 1.0 1.0
hit_in_pause_pct           5.4 / 10.7 / 20.5                        8.6 10.4 10.5
top8_lvl                   -16.2 / -10.0 / -4.9                     -5.4 -5.4 -1.0*
top8_pop                   13.6 / 25.8 / 42.9                       36.4 36.6 68.5*
top8_att                   20.0 / 40.0 / 60.0                       95.0* 115.0* 30.0
top8_d10                   35.0 / 90.0 / 216.0                      90.0 105.0 200.0
top8_d20                   74.0 / 255.0 / 528.0                     310.0 320.0 355.0
top8_voice_at              -8.4 / -5.9 / -4.1                       -5.9 -4.2 -7.3
top8_to_pause              265.0 / 530.0 / 772.0                    250.0* 155.0* 240.0*
top8_over_voice_1_4k       -36.6 / -15.5 / -7.6                     -19.9 -16.6 -1.1*
top8_over_music            6.5 / 16.0 / 22.0                        17.3 19.2 29.3*
top8_music_dip             -2.9 / 0.4 / 3.8                         1.3 0.6 -3.9*
top8_cen                   103.2 / 460.5 / 3931.1                   153.6 167.8 535.7
top8_low                   -28.9 / -3.0 / -0.3                      -1.1 -1.0 -3.4
top8_hi                    -33.2 / -21.6 / -10.6                    -27.7 -30.2 -19.1
top8_subs                  0.0 / 1.0 / 2.0                          1.0 1.5 2.0
top8_in_pause_pct          0.0 / 12.5 / 25.0                        12.5 12.5 12.5
hit_lvl_p90                -15.5 / -9.7 / -5.3                      -7.2 -7.1 -2.5*
longest_quiet_s            4.9 / 8.4 / 14.5                         4.2* 4.2* 3.0*
pause_share_pct            3.5 / 4.2 / 6.5                          7.5* 7.6* 7.2*
worst_mask_1_4k            -11.6 / -5.2 / 3.3                       -5.2 -5.1 2.8
music_voice_corr           -0.1 / -0.1 / -0.0                       0.1* 0.1* 0.0*
music_notes_s              5.4 / 5.8 / 6.5                          5.9 5.9 5.7
music_story 
    p10 [-26.9, -28.4, -29.7, -30.0, -28.0, -28.0, -27.9, -29.0, -28.3, -26.9] 
    med [-24.4, -26.2, -25.9, -25.6, -25.2, -25.6, -26.0, -25.0, -25.4, -25.8] 
    p90 [-21.5, -20.6, -20.0, -21.0, -20.4, -20.9, -21.2, -20.9, -20.3, -20.6]
     dm_w5 [-24.3, -23.5, -23.8, -22.1, -22.7, -22.0, -22.6, -22.2, -22.1, -23.3]
     dm_v5 [-25.4, -23.7, -24.2, -22.6, -23.4, -21.8, -23.0, -22.3, -21.7, -23.6]
     dm_t10 [-25.2, -23.0, -23.9, -21.8, -23.8, -25.0, -23.4, -24.9, -22.7, -29.1]
sfx_story 
    p10 [-32.2, -41.8, -37.0, -37.6, -39.3, -42.7, -36.1, -44.7, -46.8, -44.7] 
    med [-20.9, -22.8, -22.2, -23.6, -23.6, -28.0, -26.4, -27.9, -23.1, -26.6] 
    p90 [-10.2, -13.0, -11.4, -14.7, -12.8, -16.1, -13.3, -12.9, -13.3, -8.2]
     dm_w5 [-14.8, -17.6, -10.7, -17.2, -25.7, -19.6, -14.4, -10.3, -21.8, -26.6]
     dm_v5 [-14.1, -19.8, -10.1, -15.8, -25.5, -20.4, -15.2, -9.6, -28.9, -28.9]
     dm_t10 [-16.1, -10.1, -8.3, -22.0, -22.5, -16.1, -11.4, -4.8, -17.9, -17.9]
```

## Sharper big hits, fewer medium ones (Dec 22, version 2 prep mix a7)
- `sharp()` in example_layers_lisbon_v4.py holds back 16 dB of whatever a big take plays before its loudest moment. Measured through the splitter: attack of the eight biggest hits 75 -> 40 ms (Rick 20-60), big hits 13.7 -> 10.0 a minute (Rick 1.0-11.3), their level -4.0 -> -4.8 (Rick's loud end is -4.9, still just above).
- Settings: hero -4.4, det -6, space 2.4, bed_range_max_db 10. Changing hero alone can fail gate B2 (range of music + effects), because three or four loud seconds decide it.
- Shots are switched one by one: `V2=S19,S20 DOOR=550 SD=1722 bash example_build_v8.sh NAME ',"space":2.4,"hero":-4.4,"det":-6,"bed_range_max_db":10'`.
- Still outside Rick's middle 80 %: time from a big hit to the next pause, total hit count (the splitter over-reads it), pause share (fixed by the voice take).

## The premium pass (Dec 22, owner: "a more premium feel")
What still separated our mix from Rick's 35 finished mixes (`premium.py`, `gapfill.py`):
1. Between words our 2-12 kHz fell 8-10 dB lower than his. His voice keeps breath, consonant tails and air; ours went dead.
2. Our bass (60-120 Hz) droned steadily under every gap; his pulses.
3. Our music was dull at 2-4 kHz. 4. Our peaks were a little flat. 5. Our effects stopped dead; his ring on a little.

Order of work for every video:
1. `mixer.py` mix as before (`example_build_v8.sh`), giving a folder with stems.
2. `python3 premium_master.py MIXFOLDER OUT` (settings are the defaults: quiet voice detail lifted, bass lower but moving, music 2-7.5 kHz opened, one small shared room for all effects, peaks left alone).
3. `python3 premium.py RICKDIR OUT/mix.wav` = PREMIUM GATE, must say PASS. `rick_premium.json` beside it holds his numbers, so his audio is not needed.
4. `audiogate.py` and the word check again on OUT.

Proof: the version 2 sound FAILS on 5 points (PLR 11.4, move_60 9.7, depth_2000 15.6, depth_4000 19.5, depth_8000 19.1); the new pass PASSES, 0 of 233 words lost, narrator check clean, -14.0 LUFS.
Traps: the settings were tuned on this one mix, so a new video may need vo_slope / vo_ref / sheen_db nudged; lifting the voice above its middle level brings hiss (V1 catches it); a louder shared room pushes the big hits over Rick's; do not open the music above 7.5 kHz (it gets brighter than his). The splitter counts voice breath as music above 8 kHz: check the real music stem.
Still outside Rick's middle 80 %: effect tail (95 ms, his 94-526, short end), hits per minute (60 against 57 at most), short-term peak feel (crest 11.3, his 11.5-12.5).
