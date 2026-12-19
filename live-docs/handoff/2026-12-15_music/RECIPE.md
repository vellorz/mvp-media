# Rick-style music + SFX mix: recipe v1 (Dec 15 2026, thread "Match Rick's music and sound")

## What was wrong with v8 (two measurers agree)
| item | Rick (26 demucs stems / Codex T121 35 videos) | our v8 | fix in v1 |
|---|---|---|---|
| key / mode | minor in 97 % of windows (Dm, Gm, Em common) | major (F / G, celesta + sleigh bells) | CC0 library cues, all minor |
| sound | produced library cues: bass-led, mallets, pizzicato, woodwinds, light organ | home-made synth loop | FreePD (CC0) real-instrument cues |
| cue structure (rule 622) | 4-5 cues, instant swaps on time/tone cuts | one loop | 5 cues, swaps at 17.96 "Then, in 1944", 29.82 "That night", 38.82 "But here's the thing", 49.76 "Today" |
| stereo | music/SFX wide: side -48.7 dBFS during VO | near mono (-59) | width 0.45 M/S -> side -45..-50 |
| bed under VO | VO over bed median 21 dB (demucs), Codex -18.5 dB | 22 / -22 | VO over bed 19.3-20.0 dB |
| loudness | -14.1 LUFS, TP -2.1 dBTP (T127) | -14.2 | -14.0, peak -2.5..-3.1 dBFS |
| SFX | thuds + clicks on actions/contacts at 0 f; ~1 in 20 on a cut; almost no whooshes, no boings (T122) | more transients, gap bursts louder than VO | 13 action SFX (books, pops on face swaps, paper/page/envelope/tear), 8 dB under VO peak, none on plain cuts |

## Files
- Full-length mixes on the vo_final_v2_narrator690 timeline (same as mix_v8_narrator690, slice offset stays 5.9 s for the pilot): `mixes/mix_A.wav` (recommended), `mix_B.wav`, `mix_C.wav`. 48 kHz stereo.
- Plans: `mixes/plan_*.json` (cue files, in-points, swap times, SFX times/files/gain/pan). Rebuild: `python3 tools/rickmix.py mixes/plan_A.json out.wav` (needs numpy scipy librosa soundfile pyloudnorm).
- `tools/events.py VIDEO out.json OFFSET` lists cuts + local pops in a render (for SFX placement on a new cut).
- `tools/prof.py` Rick-vs-ours stem profile (needs demucs htdemucs stems).
- Pilot with new audio: `pilot_newmix_A.mp4`; A/B reel `ab_reel.mp4` (Rick 34 / old v8 / new A / Rick 35 / new B / new C).
- Licences: `LICENCES_used.json`. All CC0. Caveats: Cartoon Pizzicato (in A, cue 2) is also sold as CC-BY by Kevin MacLeod on incompetech: CC0 via FreePD, credit optional; Townsville + Urban Confused Mystery (in B) come from FreePD "page 2" with weaker licence evidence: do not publish B until checked.

## When the picture changes
SFX times are tied to narration words (books 11.16, laughed/face pops 14.93/15.70/16.13 from the v8 render, list 20.96, home 23.68, page 27.12, picked 27.90, tore 31.58, worked 33.70, paper 45.14, flood 54.66, homework 55.82). If v9/v10 moves a contact frame, move that SFX to the contact frame (0 f offset, Rick T122 median 0) and re-run rickmix.py. Do not add whooshes on plain cuts.

## Open (iterating)
- Antigravity by-ear checks T123 (music genre/instruments per cue) and T124 (SFX census) still queued; cue picks may change after them.
- Similarity model ranking failed (CLAP weights broken in this transformers version); picks are by key/tempo/low-end measures + titles, not by ear.

---
# v2 (Dec 15 2026 ~20:45Z, after owner resume + generator pivot) — USE THIS
- Antigravity T123 by ear (10 Rick videos): produced library score in two modes: (1) quirky dramedy/caper (pizzicato, upright bass, marimba/pluck, light brushes, ~110-125 BPM), (2) cinematic doc suspense (cello drone, staccato strings, sparse piano, ~90-120). 2-3 cue shifts per video on narrative turns; 0.3-1 s crossfades into the "You see..." explanation; 0.5-1.5 s drop-out right before a punchline; vocal pocket (no lead melody in 1-4 kHz); gentle ducking, breathes up in gaps. Our v8 = "bright corporate app-ad loop".
- Mix v2 (`mixes/mix_v2.wav`, plan `mixes/plan_v2.json`, tool `tools/rickmix2.py`): Fake It Til You Fake It (pizz + double bass) 0-13.9 | DROP-OUT 13.9-15.74 under "For Christmas? That's homework." | Comic Game Loop - Mischief (cello/bass caper) 15.74-29.82 | Travelers Notebook (warm strings) 29.82-39.07 | 0.5 s crossfade | Attic Secrets (orchestral Dm intrigue) 38.57-49.76 | Travelers Notebook payoff 49.76-end, 1.5 s tail. Ducking 3 dB, pocket -3 dB @2.5 kHz, -4 dB @110 Hz, width .6, -14 LUFS. All CC0 FreePD (Kevin MacLeod, Rafael Krux, FreePD contributor), main-section licence evidence.
- Same stem pipeline as Rick (demucs + prof.py, full 57 s): VO over bed 20.4 (Rick median 20.95), bass share .65 (Rick .58, p90 .76), >4 kHz .013 (Rick .019), swing 7.7 (Rick 8.35). Mix A read 23.8 (too quiet): v2 replaces A.
- Files: `pilot_mix_v2.mp4`, `ab_reel_v2.mp4` (Rick 34 / old v8 / A / Rick 35 / v2).

## Generator pipeline hook (LTX clips sped up and cut to VO)
`tools/sfxsync.py edl.json mixes/plan_v2.json plan_out.json [--video assembled.mp4 --auto-pops]` then `tools/rickmix2.py plan_out.json mix.wav`.
EDL per clip: t0 on the VO timeline, speed factor, actions with t inside the generated clip (before speed-up) and kind (contact/put_down/drop/face_swap/pop_in/page/tear/step/door/...; "what" picks paper vs thud and the closest file name). Sound lands on the action frame (Rick T122 median 0 f); plain cuts get nothing. Example `mixes/edl_example.json`. SFX kit: `checkpoint/sfx_kit` (236 CC0, catalog in checkpoint/sfx_catalog.json). Music cue times come from the script's time/tone cuts, not from the picture, so they don't move when clips are re-generated.

## v2b (Dec 15 21:35Z): alternative cue set, objectively closer on the instrument profile
`mixes/mix_v2b.wav` (plan_v2b.json, pilot_mix_v2b.mp4): Fancy Family (marimba, Em) -> drop-out 13.9-15.74 -> Bass Meant Jazz (upright bass + marimba caper, Bbm) -> Magic in the Garden (clarinet/marimba, warm) -> Attic Secrets (orchestral Dm) -> Magic in the Garden payoff.
Same pipeline: VO over bed 20.2 (Rick 20.95), bass .59 (Rick .58), >4k .025 (.019), centroid 337 (Rick p10 338), swing 6.1 (8.35). AudioSet instrument-profile correlation to Rick's music stems: v2b 0.78 (Rick self 0.77-0.94), v8 0.774, v2 0.721 (v2 too string-heavy; Rick tags organ/keys/marimba/glockenspiel/piano). Antigravity T180 + Codex T178 judge v2 vs v2b; until then v2b is the recommended mix.

## v2.1 (Dec 15 21:50Z, owner on v9 = mix A: music fit the genre better, but a dead space with no music mid-to-late was too long)
- Cause: mix A cue 2 (Cartoon Pizzicato) has its own sparse breaks: bed >15 dB under its median at 18.5-20.9 and 22.4-24.8 s (2.4 s each = pilot 12.6-15.0 and 16.5-18.9 s). Mix A is RETIRED.
- v2/v2b: the 1.8 s silent drop-out is now a 0.6 s dip to -12 dB (14.35-14.95, right before "That's homework."), cue 1 runs on to 15.74. Rick's drop-outs are 0.3-1.5 s (G131, T123).
- rickmix2.py now prints GAPCHECK: FAIL if the bed sits 15 dB under its median for >= max_gap (default 1.0 s) anywhere inside the cues (flags mix A; v2 and v2b PASS). Gate before handing any mix on.
- GENRE STEP (owner, every video): pick each cue for THIS video's genre and setting first (story mood, era, place: e.g. nostalgic storybook dramedy for Reykjavik), inside Rick's two modes (quirky pizzicato/marimba/upright-bass dramedy; cello/staccato-string doc suspense); log why each cue fits in the plan ("why" field).

## v2.2 note (Dec 15 ~22:00Z): SFX density + brightness (gap BA.3)
- Brightness: keep sfx_hishelf_db 0 to -2 dB (kit reads like Rick inside the mix).
- Density: Rick median ~33 SFX bursts/min (p25 20), ours ~13. Put every visible contact in the EDL (pops, hand contacts, put-downs, visible footsteps, paper, doors). Target 20-30/min. Run sfxsync.py with --auto-pops on the assembled video.

## v3 (Dec 15 ~22:00Z): change the music more often (gap BA.4)
- Rick's bed changes every ~8-10 s (median 5.9 changes/min, 4.6 tonal swaps/min; #34/#35 ~7/min). Ours had 4.2/min.
- Rule of thumb: 5-7 cue changes per minute, each on a narration beat, all inside the video's genre mode. 0.5 s crossfade into "You see..." style explanations, instant swaps elsewhere. Keep GAPCHECK PASS.
- mixes/plan_v3.json + mix_v3.wav = v2b + swaps at 5.75-6.25 ("You see", Urban Confused Mystery, doc-suspense) and 25.15 ("Family sat down", Le Baguette). Preview pilot_mix_v3.mp4.
- Check a mix: tools/cues.py <dir>/music.wav (TH=0.055 on demucs stems), tools/cuekey.py for the tonal test.

## v3 RETIRED (Dec 15 23:55Z, gap BA.5): Antigravity by ear ranks v2b > v2 > v3 (v3 too busy, hook cut at 6 s). v2b is the default bed again. Get the bed's 8-10 s movement from cues with internal sections, not from extra swaps.

## v2d levelling rules (Dec 16, gap BA.8; owner: "too loud in spots, too quiet in others")
- SFX: `"sfx_norm": "loudness", "sfx_under_vo_lu": 14` (loudest 100 ms of each effect = VO speech loudness - 14 LU). Never peak-normalise CC0 files. Onset trim is ON by default: the effect starts at its main hit.
- Gaps: duck_db 6 (Rick's quiet moments sit ~4 LU under the median, not 6).
- Ending: `"tail_lift_db": 18, "end_fade_s": 0.4`: music stays up to the last frame after the VO ends.
- Check: momentary loudness p5 -4..-3, p95 +2..+3, max <= +4.5 LU vs median; no 400 ms window 12 LU under the median before the end.

## Cue picking for a new video (Dec 16): tools/cuepick.py
Write beats.json (one entry per story beat: t0, t1, mood quirky|mischief|suspense|warm|triumphant|wonder, note), run `python3 tools/cuepick.py beats.json --fetch`.
It ranks the 79-track CC0 library by Rick instrument similarity (AST), minor mode (Rick ~97 % minor), tempo window per mood, never repeats a track, penalises sparse cues, and downloads the picks from the archive.org FreePD mirror. Then build the plan (cues at the beat times, rickmix2 v2d settings), run rickmix2 (GAPCHECK must PASS), and have Antigravity judge genre fit by ear. Keep the owner's rule: the music must fit THIS video's genre.
