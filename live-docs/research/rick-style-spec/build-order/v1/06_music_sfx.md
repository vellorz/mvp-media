# 06 MUSIC AND SFX MIX

Default = **mix v2b recipe** (plan_v2b.json + rickmix2.py). Retired: mix A (dead space), v3 (too busy), synth beds (v8).
`M=/mnt/project-files/handoff/2026-12-15_music` `T=$M/tools` `W=<this video's work dir>` (write only in $W).

## 1. Procedure

**S0. Environment.** In: fresh cloud container.
`pip install numpy scipy librosa soundfile pyloudnorm demucs` (+ `torch transformers` only for S3 AST re-ranking); ffmpeg/ffprobe on PATH.
Gate: `python3 -c "import pyloudnorm,librosa,demucs"` exits 0.

**S1. Library.** - SFX kit: `cp -r $M/checkpoint/sfx_kit /tmp/sfx_kit; export SFX_KIT=/tmp/sfx_kit` (236 CC0 wav, 11 classes; licences in `sfx_kit/catalog.json`). Extra CC0 one-shots: `/mnt/project-files/handoff/sfxbank_cc0/` (`_loops/` = ambiences, not hits).
- Music, auditioned: `$M/assets/music/*.flac` (19 FreePD cues). Full catalog (79 cues): `$M/checkpoint/music_catalog.json`, key/tempo/low-end per cue `$M/libkey.json`, AST ranking `$M/checkpoint/ast_rank.json`.
- Re-download a catalog cue: `curl -sfL -o "/tmp/lib/music/freepd/<file>" "<source_url from music_catalog.json>"` (archive.org FreePD mirror). OpenGameArt cue: `bash $M/checkpoint/scripts_sfx/oga_page.sh <slug>` prints the licence + file URLs. Full rebuild: copy `$M/checkpoint/scripts/` to `/tmp/lib/scripts/`, fetch each `freepd_pick.txt` line (`<path>|<style>`) to `/tmp/lib/music/freepd/`, run `python3 -I /tmp/lib/scripts/build_catalog.py`; key/tempo: `python3 -I $M/checkpoint/key.py list.txt libkey_new.json`.
- New SFX: `python3 -I $M/checkpoint/scripts_sfx/fs_search.py "<query>" <maxdur> <n>` (freesound CC0 filter) -> results.jsonl -> `fs_fetch.py results.jsonl /tmp/lib/dl/fs "" ""` (re-checks the CC0 link on each sound page, skips others) -> `process.py` (48 kHz wav, leading silence trimmed, writes catalog). pixabay and kenney.nl return 403 from the cloud: use the OpenGameArt Kenney packs instead.
- Gate: every file you will use has `licence_url` = `.../publicdomain/zero/1.0/` in a catalog. FAIL (do not use) for: anything CC-BY-only (`sfx_kit/cc_by_candidates_not_downloaded.txt`), chart/commercial songs, FreePD "page 2" cues (`note` field; Townsville, Urban Confused Mystery, Cartoon Pizzicato) until the licence is verified.

**S2. Inputs.** `$W/vo.wav` = final narration on the video timeline (same t=0 as the picture), word timestamps (from the VO section), the narrative blocks with their turn words (time cuts "Then, in 1944", "That night", "But here's the thing", "You see", "Today"; the punchline line), and the assembled silent render `$W/video.mp4`.
Gate: `ffprobe` VO duration = video duration +-0.1 s.

**S3. GENRE STEP (owner, every video) + cue choice.**
1. Name the video's genre/setting in one line (story mood, era, place). Pick a Rick mode per block: **Mode 1** quirky dramedy/caper (pizzicato, upright bass, marimba/pluck, light brushes, ~110-125 BPM) or **Mode 2** doc suspense (cello drone, staccato strings, sparse piano, ~90-120). Most stories: Mode 1 setup/payoff, Mode 2 for the "But here's the thing" / reveal block.
2. Shortlist from `music_catalog.json` (`style_guess`) filtered with `libkey.json`: minor key (`key` ends in `m`), tempo in the mode's band (beat_track may read double: 240 -> 120), `low250` >= .4, `hi4k` <= .03. Rank by `ast_rank.json` (higher = closer to Rick's AudioSet instrument profile; top: Fancy Family .679, Spring Chicken, Silly Boy, Bass Meant Jazz). Prefer cues with internal sections (Rick's 8-10 s movement comes from inside cues, BA.5): `TH=0.055 python3 $T/cues.py <cue>.wav` should list >= 1 novelty peak per ~10 s.
3. Avoid: bright holiday/bell pop (v2 middle cue), synth loops, 1-4 kHz lead melodies, a steady hat/shaker grid under VO (rule 628).
4. Proven v2b set (Reykjavik dramedy): Fancy Family (marimba, Em) -> Bass Meant Jazz (upright bass + marimba caper, Bbm) -> Magic in the Garden (clarinet/marimba; reads G major) -> Attic Secrets (orchestral Dm, Mode 2) -> Magic in the Garden payoff.
Gate: each cue has a `why` line naming the genre/setting fit and its mode; all CC0 per S1.

**S4. Plan json.** `cp $M/mixes/plan_v2b.json $W/plan_base.json` and edit:
- `vo` = `$W/vo.wav`; `sfx` = `[]` (S6 fills it).
- `cues[]`: `{file, start, end, in, fade_in, fade_out, why}`. Swaps sit on turn words, instant (0.005 s fades). One 0.5 s crossfade into the "But here's the thing"/"You see" block (prev `fade_out` 0.5, next `fade_in` 0.5, next `start` = prev `end` - 0.5). Last cue `fade_out` 1.5 and `end` = VO end + ~0.5. `in` = a bar start after the cue's intro (v2b used 4.3-6.5 s; a later section, e.g. 40.05 s, for a reprise). Hold each cue >= ~10 s, never swap before the hook settles (v3 failed with a swap at 6 s). v2b shape: 5 segments in 57 s (15.7 / 14.1 / 9.3 / 11.2 / 7.7 s).
- `dips`: one `{t0, t1, db:-12}` of 0.6 s ending right before the punchline word (v2b 14.35-14.95 before "That's homework."). Never a silent drop-out.
- Keep v2b values: `vo_over_bed_db 18.0` (this parameter reads ~20.2 dB on the demucs probe), `sfx_under_vo_db 8.0`, `lufs -14`, `hishelf_target 0.02`, `width 0.6`, `duck_db 3.0`, `pocket_db -3.0` (2.5 kHz), `low_db -4.0` (110 Hz), `max_gap 1.0`, `stems true`. Add `sfx_hishelf_db` only in 0..-2 (BA.3; -6 overshoots).
Gate: JSON loads; cues cover 0..VO end with no hole; every swap time = a word timestamp +-0.1 s.

**S5. SFX EDL from the render's contact frames.**
1. `python3 $T/events.py $W/video.mp4 $W/events.json 0` lists `cut` and `pop` events (frame-difference detector; only finds hard pops, not soft contacts).
2. Step through the render and write `$W/edl.json` (`{fps, seed, video_t0, clips:[{id, t0, speed, actions:[{t, kind, what}]}]}`, format = `$M/mixes/edl_example.json`). For AI clips: `t0` = clip start on the VO timeline, `speed` = speed-up, `t` = seconds inside the generated clip before speed-up. For a straight render use one clip per shot with `speed 1`. List **every visible contact** at its contact frame: kinds `contact/put_down/drop/fall/impact` (thud; paper/book/letter/page in `what` -> paper), `face_swap/pop_in/press/sign_pop/click` (click), `page/paper/tear/write`, `step` (visible feet only), `door`, `coin/cash`, `crowd/cheer`; `whoosh/whip/throw` rarely. Plain cuts get nothing.
Gate: actions >= 20 per minute of VO (target 20-30); 0 entries whose only reason is a cut.

**S6. sfxsync.** `SFX_KIT=/tmp/sfx_kit python3 $T/sfxsync.py $W/edl.json $W/plan_base.json $W/plan.json --video $W/video.mp4 --auto-pops`
Out: `plan.json` with `sfx[]` (t on the action frame, 0 f offset; class gains thud 0, click -2, step -4, door -1, crowd -6, whoosh -4 dB; pan +-0.3; auto pops -3 dB, skipped within 4 f of an EDL action). Prints `N sfx placed; K auto pops`.
Gate: N/VO-minutes in 20-30; listen to every auto pop and delete false ones.

**S7. Mix.** `python3 $T/rickmix2.py $W/plan.json $W/mix.wav`
Out: `mix.wav` (48 kHz 16-bit stereo, VO + 0.5 s), `mix_bed.wav`, `mix_sfx.wav`, per-cue `_gain_db`/`_shelf_db`.
Gates (printed): `GAPCHECK PASS []` (no stretch >= 1.0 s with the bed 15 dB under its median; FAIL -> move/shorten the dip or replace a cue with internal silences, as Cartoon Pizzicato in mix A). `SFXDENSITY PASS` (>= 18/min; WARN -> back to S5).

**S8. Same-pipeline measure (Rick was measured this way).**
`python3 -m demucs -n htdemucs -o $W/sep $W/mix.wav` then `python3 $T/prof.py ours $W/mix.wav $W/sep/htdemucs/mix`.
Gates: `vo_over_bed` 19.9-21.4 dB (Rick IQR 19.9-22.0, median 20.95; rule 571 17.4-21.4; v2b 20.2); `bed_low250` .49-.66; `bed_hi4k` .01-.037; `bed_swing` 6-10. Music-change count: sum `other+bass+drums` stems to `$W/sep/htdemucs/mix/music.wav`, `TH=0.055 python3 $T/cues.py $W/sep/htdemucs/mix/music.wav` (report only; BA.4 [uncertain]).

**S9. Loudness.** `ffmpeg -nostats -i $W/mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12`
Gate: integrated -14.0 +-0.5 LUFS, true peak <= -1.0 dBTP (Rick -14.1 LUFS / -2.1 dBTP; v2b peak -2.5..-3.1). rickmix2 normalises to -14 and caps sample peak at .97.

**S10. Mux.** `ffmpeg -y -i $W/video.mp4 -i $W/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest $W/final.mp4`
(as pilot_mix_v2b.mp4) Gate: re-run S9 on `final.mp4` (-14 +-0.5 LUFS); A/V offset 0 (first VO word on its frame).

**S11. Licence log.** Write `$W/LICENCES_used.json`: one entry per distinct cue and SFX file in `plan.json`, copied from `music_catalog.json` / `sfx_kit/catalog.json` (same fields as `$M/LICENCES_used.json`: file, title/description, artist, source_url, licence, licence_url, licence_source, tier, note). Gate: count = distinct files in the plan; every `tier`/licence CC0; credit Kevin MacLeod tracks anyway (note field).

**S12. By-ear check.** A/B reel (Rick clip / ours) to the owner or Antigravity, scored like T180. Gate: no block scored "least like Rick"; owner OK before publish.

## 2. Rick targets

| target | value | label |
|---|---|---|
| loudness | -14.1 LUFS, TP -2.1 dBTP (T127/T121) | MEASURED |
| key | minor in 97 % of windows (Dm, Gm, Em common) | MEASURED (T121) |
| VO over bed | demucs median 20.95 dB (IQR 19.9-22.0, 26 videos); Codex bed -18.5 dB | MEASURED |
| bed spectrum | <250 Hz share .58 (IQR .49-.66), >4 kHz .019, centroid 553 Hz | MEASURED |
| stereo | side -48.7 dBFS during VO (target -49..-46) | MEASURED (T121) |
| bed tempo | 99-117 BPM IQR | MEASURED (prof) |
| instruments / modes | produced library cues; Mode 1 pizz/upright bass/marimba 110-125, Mode 2 cello/staccato 90-120; organ, keys, glockenspiel in AST tags | INFERRED by ear (T123) + MEASURED AST tags |
| cue hold | 15-30 s per cue, 2-3 shifts + 1 drop-out per 60 s, drop-out 0.3-1.5 s before punchline, 0.3-1 s crossfade into "You see..." | INFERRED by ear (T123, T180) |
| music changes/min | 5.9/min incl. sections (one detector) vs 2-3 cue shifts by ear | [uncertain] (BA.4/BA.5, T178 open) |
| SFX density | 32.6 bursts/min median (p25 20.4, p75 46.5) | MEASURED (BA.3); GUIDANCE rate 20-30/min |
| SFX timing / classes | 0 f on the action (19/25 within +-1 f); thud 32-42 %, click/pop 38 %, foley 13-21 %, whoosh 7-9 %; ~1 in 20 on a plain cut; no boings | INFERRED 80 % (T122) |
| SFX tone | burst centroid 642 Hz, >4 kHz .010 | MEASURED (BA.3) |

## 3. Known open faults
- **T180 fixes not built:** drop-out on the setup line (~1 s earlier) or held to after the follow-up line; crisp final cadence on the last line instead of a soft tail; duck release 150-250 ms (rickmix2 uses 350 ms); -1.5..-2 dB at 1.5-3.5 kHz on clarinet cues (Magic in the Garden); +1 dB bed lift in 0.5 s sentence gaps; softer re-entry transient after the dip; 2-3 more diegetic hits.
- SFX density: v2b had 13 SFX (~13/min). No motion-based contact detector exists: T179 (Codex review + detector for generated video) is unanswered; events.py misses soft AI-clip contacts, so S5 is manual.
- T178 (Codex re-measure of v2/v2b, swaps vs sections per minute) unanswered; T124 (Rick SFX by ear) re-queued. Music changes/min stays [uncertain].
- Rule 622 (4-5 cues, 1-3 stingers) and BA.5/T180 (2-3 cues, holds 15-30 s) disagree; v2b (4 cues, 5 segments, no stinger) is the owner/AG-ranked default.
- AST ranking: the script that wrote ast_rank.json was not checkpointed (log-prob correlation to Rick's mean only approximates it). CLAP (`clap.py`) is broken in current transformers (~0.998 for everything): do not use it.
- Magic in the Garden reads G major on key.py; Bass Meant Jazz key confidence .47.
- `bursts_per_min` in prof_rick.jsonl (median 16.4) and the BA.3 count (32.6) use different detector settings: compare ours to Rick only with the same tool. prof_rick LUFS (-17.1) is a stem-pipeline value; use T127 -14.1 for the target.
- rickmix2 normalises sample peak, not true peak; check S9.

## 4. Sources
`$M/RECIPE.md`, `$M/tools/`, `$M/mixes/plan_v2b.json` + `edl_example.json`, `$M/checkpoint/`, `$M/LICENCES_used.json`, `libkey.json`, `prof_rick.jsonl`; `/mnt/project-files/handoff/sfxbank_cc0/LICENSE_SOURCES.md`; gap report BA.1-BA.5 (`modern-vista-social/research/rick-style-spec/05_gap-report.md`); bridge outbox T121, T122, T123, T180 (T124 ack only; T178/T179 inbox only, unanswered); mvp-media branch claude/project-thread-tkrtgf `engine/cartoon-3d/RULES_CONSOLIDATED.md` rules 571, 590, 591, 622, 628.
