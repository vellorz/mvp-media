# Full Reykjavik sound (Dec 16 ~01:35Z, thread "Match Rick's music and sound")
Timeline: 30 fps, frame 0 = VO start (vo_final_v2_narrator690.wav, 56.50 s), 1786 frames = 59.53 s (= rvk6_shotplan S02 0 .. S27 1786).
- mix_full_v2b.wav: VO + music bed + 30 SFX, 48 kHz stereo, -14.0 LUFS, peak -3.4 dBFS. Lay it at frame 0, no offset.
- mix_full_v2b_bed.wav / _sfx.wav: stems (same length) if you want to re-balance.
- timing_full.json: music cues (start_f/end_f), the 0.6 s -12 dB dip before "That's homework" (f431-449), and all 30 SFX events (frame, shot, kind, what, file, gain, CC0 licence + source).
- Music: v2b bed (Fancy Family / Bass Meant Jazz / Magic in the Garden / Attic Secrets / Magic in the Garden), 4 changes on narration beats. Antigravity T180 ranked v2b best and found a 6-changes-a-minute version (v3) too busy, so v2b is kept. GAPCHECK PASS (no bed gap >= 1 s).
- SFX: 30 events = 30.2/min (Rick median 33, target 20-30), every planned visible contact. Frames are INFERRED from the shot plan (story + props) and must be re-timed on the renders.
- Re-time: edit frames in edl_full.json (also set t = frame/30), then
  python3 ../tools/sfxsync.py edl_full.json plan_full_in.json plan_full.json
  python3 ../tools/rickmix2.py plan_full.json mix_full_v2b.wav          (keep "tail_s": 3.03 in plan_full.json)
  python3 ../tools/timing_export.py plan_full.json edl_full.json timing_full.json mix_full_v2b.wav
- Captions (rule 567), full VO: 5kt6vs render-test/rvk7/captions567.py FULL.mp4 <wed-reykjavik/audio/vo_final_v2_narrator690.words.json> 0 Poppins-Bold.ttf OUT.mp4 mix_full_v2b.wav 0
  (OFFSET 0 for the full video; smoke test OK: 133 cards, 2.23/s; font at research/rick-style-spec/new-analysis-14-gap-audit/kit/fonts/Poppins-Bold.ttf). preview_mix_captions_360p.mp4 = blank picture + captions + this mix, to listen.

## v2c (Dec 16 ~02:35Z) = RECOMMENDED: mix_full_v2c.wav + timing_full_v2c.json (same frames/cues/SFX as v2b)
Codex T178 (35 Rick refs, MAD distances) also ranks v2b best of v2/v2b/v3, and gives numeric fixes. Applied: bed -1 dB (vo_over_bed_db 19), stereo side x0.77 (width .46; side -3.1 dB, target -3.3), low band -1.75 dB (low_db -5.75), SFX -2 dB (sfx_under_vo_db 10), duck +1 dB (duck_db 4). -14.0 LUFS, GAPCHECK PASS. Not applied: +1 LU loudness range (needs a VO-compression change, narrator thread). Re-time with plan_full_v2c_in.json / plan_full_v2c.json in the commands above.

## v2d (Dec 16 ~20:50Z) = RECOMMENDED, fixes owner review "too loud in spots, too quiet in others"
Measured on v2c (momentary 400 ms K-weighted loudness, same method on 26 Rick videos):
- SFX levels spread 50 dB (peak-normalised CC0 files; some files have 0.3-1.0 s lead-in, so the hit landed LATE and soft). Now every effect is levelled by its loudest 100 ms to VO speech loudness -14 LU (spread 4.4 dB) and starts on its hit (lead-in trimmed, hit on the action frame).
- Narration gaps dipped deeper than Rick (p5 -6.2 vs Rick -4.0 LU under median): gap lift duck_db 6 (bed under speech unchanged) -> p5 -3.1.
- The last 3 s after the VO dropped to -18.8 LU (Rick keeps the music up to the last frame, +0.2): bed lifts +18 dB after the VO with a 0.3 s ramp, 0.4 s end fade.
- VO itself is already more even than Rick's (speech p10/p90 -2.1/+1.2 vs Rick -2.9/+2.1): unchanged.
Same frames/cues/SFX list; -14.0 LUFS, GAPCHECK PASS. Files: mix_full_v2d.wav (+ _bed/_sfx stems), plan_full_v2d.json, timing_full_v2d.json, preview_full_v2_video_mix_v2d_phone.mp4 (v2 video + this mix).
Re-time: python3 ../tools/sfxsync.py edl_full.json plan_full_v2d.json plan_full_v2d.json (keeps the v2d settings), then rickmix2.py plan_full_v2d.json mix_full_v2d.wav, then timing_export.py.

## v2d_end (Dec 16 21:10Z) = CURRENT for the v4 assembly: v2d minus the f1770 book-close (S27 now ends on the poster alone, AG T200). 29 SFX. mix_full_v2d_end.wav, plan_full_v2d_end.json, timing_full_v2d_end.json. edl_full.json no longer lists f1770.

## v2f (Dec 16 ~22:00Z) = CURRENT for v4: v2d_end + Codex T240 / Antigravity T241 fixes
- Codex T240: v2d is already more even than Rick through the body (p5..p95 4.7 vs Rick 6.5 LU, no window > +4); only the ending stood out. Antigravity by ear: music solo surges after the last line then fades; wrap tear (f947) and books drop (f1640) too heavy; letter-through-door used a wood knock; "book opens" used a book-close; two wet pops near the end; 0.6 s dip sounded hollow.
- Fixes: tail lift 18 -> 16.5 dB (last 3 s -2.0 LU, max +2.0 vs Rick -0.0 / +2.2), wrap tear -3 dB and 0.8 s, books drop -3 dB, f748 envelope slide, f1090 page turn, f1655/f1676 dry clicks, dip -12 -> -8 dB.
- v2e (minor cues) NOT used: Antigravity prefers its mood but finds Land of Pirates swashbuckling, and the v2e render measured -17.6 LUFS in Codex's check. Minor cues come in for the next video via tools/cuepick.py.
Files: mix_full_v2f.wav, plan_full_v2f.json, edl_full_v2f.json, timing_full_v2f.json. -14.0 LUFS, GAPCHECK PASS, 29 SFX.
