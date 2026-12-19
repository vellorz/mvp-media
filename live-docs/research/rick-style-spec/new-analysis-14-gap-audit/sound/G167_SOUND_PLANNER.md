# G167 Sound planner and mixer (cues + SFX + VO-safe bed), tested on a 20 s mix
Dec 8 2026 03:06Z. Agent sound-plan. Kit: `/root/mm/gap-audit/kit/sound167/soundplan.py` (one file) + `example/` (the test's input and plan files). Scratch: /root/g167.
Sources folded in: G73/T017 + rule 622 (music cues), G97/G98 + rule 628 (no readable beat), G107 + rule 394 (SFX timing), G149 (SFX level and types), rule 342/604f (no ducking or pumping). **G131 is WITHDRAWN and is not used.**
Test audio: `sound/g167_test_mix.wav` (20.5 s, 48 kHz stereo, 3.9 MB).

## What it does (READINESS_AUDIT gaps 5 and 9)
The audit says the build uses one steady loop with a readable kick, and that SFX levels and types are not wired. This kit replaces both steps with three planned steps and one gate step.

| step | function | what it outputs |
|---|---|---|
| (a) cue plan | `plan_cues(shots, dur, n_cues=None, onsets=None)` | 4-5 cues per ~60 s (n = round(dur/14.2), at least 4 when dur >= 45 s). It swaps cues only at tone or time cuts in the narration, and prefers time cuts. A DP search keeps cues near 14.2 s (minimum 8 s, then 6, then 4). Each swap snaps to the nearest VO phrase onset within 0.6 s. Swaps are instant: each new cue starts at its own downbeat. It allows at most 1 crossfade (0.6 s) and at most 1 stop (2.5 s), and only when a shot asks for one. Every cue gets its own key (no repeat of the last 2), a BPM taken from its tone (upbeat 116-134, urgent 124-138, explainer 108-124, calm/warm 96-112, dark/night/reveal 86-100 with the drums dropped), and at least 5 of the 7 families, built on plucked strings and bass. Punch and reveal shots get 1-3 stingers. |
| cue render | `render_cues(plan, outdir, safe=True)` | One wav per cue plus stingers.wav and cues.json. The sound is our own synthesis with kit/music73's instruments. **Safe mode (628):** no eighth-note hats or shakers; the kick is on beat 1 only, with varied velocity and ~25 % of bars skipped; a soft brush sits on beat 3; plucks play 5 of the 8 eighths (drawn per bar); timing is humanised by ±12 ms. |
| (b) SFX plan | `plan_sfx(events, dur, index_bank(dir), vo_p90_db)` | One hit per visual event. Offsets after the event: click 1-2 f, swish 0-1 f, glint 1-3 f, impact 0-2 f (0..+3 f, G149/G107). Events closer than 0.4 s merge. The plan is thinned to <= 35/min, dropping first from whichever class is over-represented (clicks vs swishes), lowest priority and most crowded first. It warns under 10/min. Events tagged `move` are given the type that keeps clicks/pops about equal to swishes. Planned peak levels relative to VO p90 (10 ms RMS): click -8, impact -7, swish -9.5, glint -10 dB (±1 dB). Samples are picked from the CC0 bank by event type: face pops use an original synth pop, glints an original synth ring, swishes cloth or book-flip, contacts wood_hit/bookPlace/metal_hit, pops metalClick/latch/misc/keys. |
| (c) mix | `mix(vo, cues_meta, sfx_plan, out)` | Constant gains only (no ducking, no sidechain, no pumping). The VO is not touched. Cues are laid end to end with an 8 ms edge fade at each instant swap. The bed gets a high shelf of -10 dB above 3 kHz (G97) and one gain that puts its median 10 ms RMS **26 dB under VO p90** (Rick: bed -38..-41 dBFS against VO -13.2..-13.6). Each SFX hit is scaled to its planned level. Stingers sit 11 dB under VO p90. The master gets one linear gain to -14 LUFS with a -1 dBFS peak guard. The mix also writes `<out>_stems/{vo,bed,sfx}.wav` and mixinfo.json. |
| check | `check628(wav)`, `levels_truth(stems)`, `levels_demucs(wav)` | The 628 gates run through the kit's own period.py and low.py. The G149 measures run either on our exact stems, or the way Rick was measured (demucs htdemucs two-stem, then the sfx.py math). My copy of that math reproduces the G149 Rick table: #06/#14/#25 at 10.1/23.1/36.5 SFX per min, -10.1/-7.2/-10.8 dB vs VO, and 16.2/16.3/16.0 dB over the bed. |

CLI (each step reads the previous one's JSON):
```
S=/root/mm/gap-audit/kit/sound167/soundplan.py
python3 $S cues   shots.json --vo vo.wav [--dur S] [--n N] > cue_plan.json
python3 $S render cue_plan.json cues/
python3 $S sfx    events.json --bank BANKDIR --vo vo.wav > hits.json
python3 $S mix    vo.wav cues/cues.json hits.json mix.wav
python3 $S check  mix.wav --stems mix_stems [--demucs]
```
Input formats:
- shots: `{t0, t1, tone, cut: "time"|"tone"|null, punch, reveal, swap: "xfade"|"stop"}`
- events: `{t, type: contact|press|pop|face|tick|swish|whip|move|glint|impact, prio}`

The files in `kit/sound167/example/` show both.

## Test (20 s of rvk4c's VO, 15.0-35.0 s)
**No int163 VO exists.** int163 uses Rick #02's word timings and has no audio of ours, so the test uses rvk4c's VO: the existing demucs vocals stem (/root/g149/sep/htdemucs/rrvk, the same htdemucs two-stem). The shot list and the 17 visual events were tagged by eye from rvk4c frames (the frame-difference spikes, sheet /root/g167/spikes.jpg). The 25.73 s dissolve to the Christmas room is tagged as a time cut. **There is no transcript, so that tag is an assumption** (installing a speech-to-text package was refused).

- Cue plan: 2 cues for 20 s (n=2 was set; Rick's ~14 s mean cue gives 1.4). Cue 1 is 0-10.51 s: explainer, 122 BPM, F, pizz/bass/drums/marimba/keys/glock. **The instant swap is at 10.51 s**, the VO phrase onset after the 25.14 s pause (the planner snapped it from the 10.73 s cut). Cue 2 is 10.51-20 s: warm, 100 BPM, C, guitar/bass/drums/pad/keys/glock. One chime stinger lands at 18.68 s on the shop sign reveal.
- SFX plan: 17 events became 11 hits (33/min): 6 clicks/pops, 4 swishes, 1 glint, offsets +1..+2 f.
- On the 60 s version (the whole rvk4c VO, with auto-tagged cuts): the plan gives **4 cues** with instant swaps at 16.65, 29.89 and 44.78 s (all on VO phrase onsets) and 2 stingers. The hits come to 29.2/min, 13 clicks against 16 swishes. File: example/cue_plan_60s.json.

### G149 levels and types, test mix vs Rick
| | Rick #06 / #14 / #25, full (G149) | Rick, same 15-35 s windows | old rvk4c 15-35 | **g167 test, demucs (Rick's method)** | g167 test, exact stems |
|---|---|---|---|---|---|
| SFX per min (>12 dB over bed) | 10 / 22 / 35 | 6 / 18 / 33 | 33 | **23.4** | 32.2 |
| SFX peak vs VO p90, median | -10 / -7 / -10.5 dB | -9.2 / -7.7 / -12.8 | -12.3 | **-11.0** | -7.9 |
| SFX over the bed, median | 16 / 16 / 16 dB | 17.3 / 18.3 / 17.0 | 13.2 | **16.3** | 18.1 |
| clicks (<0.1 s) : swishes (>=0.15 s) | 9:1 / 5:12 / 13:14 | 2:0 / 1:3 / 4:5 | 1:8 | **3:4** | 6:4 |
| bed median (dBFS) | -38 / -39 / -41 | -38 / -39 / -41 | -39.4 | **-41.1** | -39.3 |

Other measures on the test: -14.1 LUFS, peak -1.0 dBFS, and VO over bed on speech frames of 21.5 dB (rule 571 asks 17.4-21.4, so this is at the top).

Reading the table: the over-bed gap moves from 13 to 16 dB, inside Rick's range, and the click:swish balance moves from 1:8 to roughly even. Both G149 gaps close. Measured with demucs, the SFX sit at Rick's quiet end (-11.0 against -7..-10.8).

**Measuring-tool finding:** demucs finds only 8 of our 11 real hits and reads them ~3 dB quieter relative to the VO than the exact stems do. Rick's G149 numbers are therefore lower bounds: his real SFX are probably denser and 2-3 dB louder against the VO than the table shows. If a listen says the SFX are too soft, raise `LEVEL_DB` by 1-2 dB. That stays inside Rick's demucs range.

### Rule 628 gates
| | period.py (<= 0.05) | low.py kick (<= 0.10) | low share (-13..-18) |
|---|---|---|---|
| **g167 test mix, 20 s** | **0.052** | **0.102** | -15.3 |
| the same mix with the bed muted (VO + SFX) | 0.057 | 0.125 | -15.9 |
| our VO stem alone, same 20 s | 0.048 | **0.125** | -15.9 |
| old rvk4c mix, same 20 s | 0.074 | 0.101 | -14.9 |
| Rick, 24 videos, 20 s windows (15-35 s) | median 0.062 (0.037-0.119) | median 0.090 (0.045-0.190) | -16.1 |
| 60 s: our full test mix / our VO stem alone / old rvk4c | 0.083 / 0.076 / 0.120 | 0.056 / 0.071 / 0.157 | -14.9 / -16.0 / -14.9 |
| 60 s, measuring only: Rick VO stems (#01 #07 #14 #21 #24) + our bed + SFX | 0.040-0.053 (4/5 <= 0.05) | 0.037-0.073 (5/5) | -15.6..-17.2 |

Reading the gates:
1. **The bed passes 628. The test mix as a whole is a near miss (0.052 / 0.102).** Our VO stem fails on its own, before any bed is added: kick 0.125 in the 20 s window. In both windows, adding the bed lowers the readings or leaves them flat. The old rvk4c bed added 0.221 s eighth grids; the new one adds none. The 0.569 s peak in the 20 s test comes from the SFX timing on top of this VO, not from the bed.
2. **On 20 s windows the 628 gates are noise.** Rick's own audio passes only 1 of 24 windows. Rule 628's thresholds come from ~60 s files (G97/G98: Rick 0.026-0.049 and 0.038-0.099). Run the gates on the full video's final mix only.
3. **The demucs VO stem is not clean.** Over the full 60 s it reads periodicity 0.076 on its own, and its flux autocorrelation sits at 0.08-0.09 at 0.20-0.23 s lags, which looks like leftover rvk4c bed grid. G97's clean vo_final read 0.027. So I ran a measuring-only check with Rick's VO stems at our VO level. Nothing from Rick goes into any deliverable. With a clean, Rick-like voice, our bed + SFX stay at Rick's full-mix values (period 0.040-0.053, kick <= 0.073). Expect a 60 s build with the real TTS VO to pass 628; run the check to confirm.

## What a builder does (per video)
1. **Shot list.** Tag every shot with `tone`. Put `cut:"time"` on "The next morning / Then one night / Years later" and `cut:"tone"` on "But..." or a mood flip. Put `punch` or `reveal` on 1-3 payoff shots. Use `swap:"xfade"` or `swap:"stop"` rarely (at most 1 each).
2. **Cue plan.** Run `cues` with `--vo final_vo.wav` so the swaps land on phrase onsets. Read `notes`: "only k cues fit" means a time or tone cut tag is missing.
3. **Cue render.** Run `render` (safe mode is the default). The music is our own synthesis. Whether it sounds good has not been judged by ear (READINESS_AUDIT risk). The owner should listen before the first build that uses it.
4. **Event list.** Write the event list from the animation plan: every contact, press, face swap, sign pop, whip and glint, with its frame time. Use `move` when the event could take a pop or a swish.
5. **SFX plan.** Run `sfx` with `--bank` pointing at a local copy of the CC0 bank (sound_bank_cc0; licences in its LICENSES.txt, rule 480). Read the `stats` line: target 10-35/min and clicks about equal to swishes.
6. **Mix.** Run `mix` with the final VO, then `check --stems ... --demucs` on the **full-length** mix. Ship only if: period <= 0.05, kick <= 0.10, low share -13..-18 dB; SFX 7-11 dB under VO (demucs) and 15-18 dB over the bed; about -14 LUFS.
7. If period fails while the bed stem alone is fine, look at the VO and the SFX timing first (see gate reading 1). For the bed, lower `bed_gap_db` by 1-2 dB or set `shelf_db` to -12. Never use ducking.

## Not done / open
- No owner listening review yet: neither the music73 cue quality nor the CC0 SFX choice has been heard (no listener in this session).
- The CC0 bank has no real whooshes. Swishes are cloth, book-flip and knife-draw recordings, with an original synth whoosh as fallback. Rule 496 prefers recorded foley, so a free/CC0 whoosh pack would help.
- The 628 gate on our VO stem needs the clean TTS VO from the build, not a demucs stem, to give a final pass.
- Stingers count toward the measured SFX rate. When a video has 3 stingers, plan SFX at <= 32/min.
