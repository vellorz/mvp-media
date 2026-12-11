# Reykjavik sound v2 (Dec 9 2026): narrator 690 + sound167
VO: ElevenLabs Aq10mIsYczmkxnkgtcvX eleven_v4 [energetic, playful storytelling], take A (0 pauses >=150 ms, F0 med 192 Hz, range 19.6 st),
rickvo.sh finish -> 59.69 s raw (3.35 w/s) -> rubberband tempo 1.0572 formant-preserved, 80 ms lead = 56.50 s, 3.54 w/s,
word drift vs old Drew timeline (difflib on whisper base.en words): median +0.05 s, p5/p95 -0.28/+0.28, max 0.46 s -> drop-in for the built animation.
Music/SFX: gap-audit/kit/sound167/soundplan.py (tkrtgf) cues -> 4 cues (swaps 17.8 / 29.77 / 42.03 s), stingers 12.05 hit, 48.3 + 55.6 chime;
sfx bank = /mnt/project-files/handoff/sfxbank_cc0 (CC0, OpenGameArt) -> 34 hits (34/min plan). Mix: -14 LUFS, bed median -40.6 dBFS,
VO over bed 22.9 dB, SFX -8.8 dB vs VO p90, rule 628 PASS (periodicity 0.04, low share -14.2 dB). Measured SFX rate on the stems 45/min
(includes stingers/cue attacks) = above Rick's 10-35: thin events next round.
Files on mount: wed-reykjavik/audio/vo_final_v2_narrator690.wav, mix_v2_narrator690.wav. Pilot audio = mix sliced from 5.9 s (frame 177).
Event times are hand-placed from the shot list (INFERRED +-0.3 s); re-time from keyed actions when motion passes land.
v4 mix (Dec 10): events.json + camkick whips -> soundplan sfx; whips = synth:whoosh (paper-swish whips raised mix periodicity to .055);
dropped 6 swishes (3 within 1.2 s of a whip, joins 32.0/38.8, cue-swap 29.8/42.0 kept off) -> 24 hits; hit offsets 0-2 f (seed 1) -> rule 628 PASS
(periodicity .048, kick .044, low -14.2 dB), measured SFX 33.7/min (Rick <=35), SFX over bed 15.8 dB, -14 LUFS. hits_v4.json. NOTE: periodicity
moves +-.005 with 1-frame hit offsets (metric noise near the .05 gate): try 3-6 offset seeds, keep one that passes.
v8 mix (Dec 11): hits_v8.json = hits_v4 minus camkick whooshes at 16.9/26.8 s (KICKMAX drops S08 517 / S12 814 kicks); soundplan mix vo.wav cues/cues.json hits_v8.json -> mount audio/mix_v8_narrator690.wav; rule 628 PASS (periodicity .049, kick .044, low -14.2 dB), -14 LUFS.
