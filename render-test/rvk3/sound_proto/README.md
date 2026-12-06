# rvk4 sound prototype (research request, measurement only, Dec 6 2026)
- SFX: music_rvk3.py + rbr/music_patch3.py unchanged except a keep filter (SFXKEEP): 31 event groups from tkrtgf gap-audit/results/sound_proto/rvk_sfx_keep.json, mapped to our group starts by label/nearest frame (324->318, 712->713, 872->868, 898->893, 1146->1142, 1454->1450, 1684->1676; keep_ours.json). Join whooshes dropped with their groups.
- Ambience: kit/ambience.py with rvk_ambience_plan.json, summed into the bed at -10.0 dB under the bed RMS (4th stem).
- Mix: mix_rvk4.py 19 0 (the v4b settings) -> mix_proto_sound.wav; -14.1 LUFS, LRA 3.5, TP -1.8.
- Rule 571 probe (demucs htdemucs two-stems + audio_stats.py): VO over bed 20.3 dB (p10 12.1, p90 28.7), bed swing 10.2, low250 0.704, hi4k 0.030, strong onsets 8.4/10 s, tempo 92.
  v4b baseline: 19.7 dB, swing 10.0, low250 0.695, hi4k 0.019, strong onsets 9.24/10 s.
- AudioSet foley count (audiotag.py + audsum.py): 1.3 / 10 s (v4b baseline 1.0). New tags: Vehicle, Waves/surf, Ocean (ambience).
- Delivery stems were restored (bed/sfx md5 unchanged).

## proto v2 (Dec 6 19:55Z): v1 + Mixkit lowpass 12 kHz (MKLP=12000 in rbr/music_patch3.mk), kept groups +5 dB (SFXB=5, 8.3 LU VO cap kept), ambience -12 dB under bed
- Rule 571 probe: VO over bed 20.0 (p10 11.8, p90 28.5), swing 10.8, low250 0.690, hi4k 0.042, strong onsets 9.91/10 s, tempo 92.
- AudioSet foley count: 0.3 / 10 s (only "Vehicle"). Worse than v1 (1.3) and v4b (1.0).

## proto v3 (Dec 6 20:05Z): v1 settings + 22 kept groups' main sound replaced by CC0 picks (cc0_picks_v3.json, label-mapped -> cc0_ours.json; one CC0 file per group, lowpass 6 kHz like Mixkit, cut 1.2 s, A6 per-group levelling unchanged), ambience -10 dB
- Rule 571 probe: VO over bed 20.2 (p10 12.2, p90 28.5), swing 10.3, low250 0.712, hi4k 0.038, strong onsets 9.24/10 s, tempo 92. LUFS -14.1, LRA 3.6, TP -2.0.
- AudioSet foley count: 0.8 / 10 s (Vehicle 2, Animal 1, Waves 1, Chink/clink 1). v1 1.3, v2 0.3, v4b 1.0.
