# Why Rick's effects + music sound richer (measured Dec 21 2026)
35 Rick mixes (richness_mix.py) + demucs stems of Rick 12/22/24/34/35 (richness_stems.py). Values are Rick range vs our old mix (premiumvo_v2) vs new (richfx_v1).

| What | Rick | old | new |
|---|---|---|---|
| Sound attacks around the voice (music+effects)/s | 2.9-3.3 | 2.5 | see gate run, ~3.2 |
| Stereo-side attacks/s | 3.7-4.6 (median 4.2) | 2.75 | 3.3 (still low) |
| Bed 500-1000 Hz vs voice p90, median | -30..-38 dB (his plucked lead lives here) | -43.5 | ~-32 |
| Bed 4-8 kHz loud moments (p97) | -24..-36 | -31 | ~-22 (slightly brighter than Rick) |
| Mix level in voice pauses, 1-14 kHz | median -39..-45 | about 5 dB lower | within ~1-4 dB |
| Background at the start (first 10 %) | about as full as the rest | 7 dB thinner than Rick | matches |

Causes on our side: music with almost nothing above 4 kHz and only 1.8 notes/s; 6 kHz low-pass and hard length caps on every effect (rule 705 / elbank CAP); one layer per hit; no scene air.
Recipe: busy plucked D-minor cue at full energy from beat one (5 notes/s); contact hit + body layer (sub/boom) + debris/cloth/metal layer; side of each layer <= -9 dB; low ambience per location; bed duck_fast 8 dB.
Mixer params: sfx_lp_hz 14000, layers[], ambience[], bed_eq, duck_db, duck_fast_db.
INFERRED: ambience per location. Rick's pause floor changes 10-15 dB between scenes in #22 and #24 but stays flat in #12, #34, #35, so scene air is likely in some videos only.
Music prompt lesson: words like "funny/triumphant" or naming major keys gave D major 8 of 8 takes; "dark, mischievous, fado guitar, always minor" gave one 100 % minor take in 4 (mus_u_2).
