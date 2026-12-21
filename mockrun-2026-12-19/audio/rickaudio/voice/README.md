# Premium narrator finish (Dec 21 2026, owner: "sounds like a really bad microphone")
Replaces rickvo.sh for the finish. Same voice, same take, same pitch (x0.94), same word timing (locked final: median 2 ms, max 12 ms off).
Run in one folder with raw48.wav (raw EL take, 48 kHz mono) and fin48.wav (locked final): align.py -> rebuild.py (clean.wav) -> vochain.py (n1.wav).
Needs rubberband-cli 3.x (R3 engine), soxr, librosa, pyloudnorm; vochain needs rick_*.wav (measurement only) or rick_vu.npz.
Why the old finish sounded cheap (vs 7 Rick videos, 1/3 octave, speech frames, 0 dB = 400-1250 Hz):
| | Rick | old | new |
|---|---|---|---|
| 160 Hz | +5.6..7.2 | +0.7 | +4.8 |
| 5 kHz | -4.7..-8.6 | -2.9 | -5.2 |
| 5-9 kHz in the median speech frame vs body | -20.4..-24.2 | -17.0 | -22.3 |
| 16 kHz | -20..-24 | -50 | -21.8 |
| level p95-p50 (dynamics) | 5.1-5.9 | 3.2 | 5.6 |
| mix side 1-4 kHz while speaking | -24..-35 | -44 | -31 |
Causes: match EQ clamped at +-9 dB and one curve for vowels and hiss; 4:1 compressor + limiter + loudnorm LRA 3; asetrate + atempo + rubberband in series; no top octave.
New mixer params: presence_side_db -31, bed_bright_db 13 (INFERRED: music alone is dark, bed+SFX was already in Rick's band), vo_over_bed_db 19, bed_range_max_db 7, gap_swell_db 8, hero_boost_db 6.5.
