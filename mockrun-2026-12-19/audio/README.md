# Mock run 2026-12-19, track A (fix 10): ElevenLabs SFX + music, rule 704 mixer, audio gate

Package `rickaudio/` (python3, numpy/scipy/soundfile/pyloudnorm/librosa, ffmpeg):
- `sfxplan.py OUT contacts.json [--cuts cuts.json]` -> sfx_edl.json + sfx_prompts.json (dedupe 2 f, footstep thinning >30/min, group gains, prompt keys).
- `elbank.py` -> picks the EL take closest to Rick's class median (rule 703), prep = mono, LP 6 kHz (705), onset trim, class caps; fallback chain key -> kind_surface -> kind -> group -> CC0.
- `mixer.py mixplan.json OUT` -> bed (150 ms xfades, width 0.6 M/S, -3 dB duck, +6 dB gap swell, dropouts), SFX per rule 704 (peak 6 dB under VO p99.9, Haas 6 ms x0.3, auto-trim to >= 8.5 dB under VO in 400 ms), bed calibrated to VO-minus-bed 20.8 dB, master -14 LUFS / -1.5 dBTP. Writes mix.wav, stems, mix_report.json.
- `audiogate.py` -> L1-L5 loudness, W1 width, S1-S5 SFX sync/coverage/rule 704, B1-B4 bed, K1 music key. `--rick DIR` runs the mix-level checks on Rick (rule 698). Exit 2 on fail.
- `sfxdist.py MIX sfx_edl.json` -> mean SFX distance to Rick (round-2 method; shipped v2f = 9.39, matches the 9.40 reported).
- `keyest.py` -> Krumhansl key per 6 s window (from round 2).

Rick calibration (`rick_mix_bands.json`, 35 mixes): I p50 -14.12 LUFS, tp max -1.29, 3 s spread p95 2.63 LU, side-mid p10/p50/p90 -32.4/-30.2/-27.0 dB.
Gate on Rick: L1 35/35, L2 35/35, L3 34/35, L4 35/35, L5 35/35, W1 28/35 (p10-p90 band by design); S2 Rick-level PASS on 4/4 measured videos.

Bench (`bench_v2f/`, Reykjavik v2f VO, 30 contacts): GATE PASS. L1 -14.0, tp -1.5, W1 -30.05, S1 30/30, S2 100 % (median 0 f), S5 30/30, B1 20.78, K1 pass. WARN: S4 30.2/min, B3 13.3 (Rick 6.5-8).
SFX distance: 7.28 new mixer vs 9.39 shipped CC0 (round-2 EL one-off 6.47). Bed width sweep: 0.25 -> 5.95 but too narrow (-35.3 dB), 0.6 -> 7.11 at Rick's median width (chosen), 0.75 -> 7.81.

Music key check (rule 702): naming the scale and chord loop in the prompt is what makes takes minor (m1c 100 % D minor, m2a 100 % E minor; un-named prompts 22-60 %).
`lisbon/`: SFX plan for the Lisbon story (35 events, 30.3/min, 21 prompt keys).

## 22:55 update
- mixer: bed width is now calibrated per mix to Rick's median side-mid (-30.2 dB) unless `bed_width` is set. Fixed 0.6 gave -30.05 on the bench but -33.2 (W1 FAIL) on Lisbon, whose EL cues are narrower. Auto: bench -30.05, Lisbon -30.37.
- elbank: foley takes get a tone-match high-pass (0/150/300/500/800/1200 Hz, the one closest to Rick's foley centroid + low share). Lisbon SFX distance 8.12 -> 7.70, bench unchanged 7.28. Same on clicks made both worse, so it is foley only.
- Lisbon draft mix (locked VO take1_final, rough pre-VO contact times): AUDIOGATE PASS, -14.0 LUFS, tp -2.3, W1 -30.4, S1 35/35, S2 100 %, S5 35/35, B1 20.8, K1 m1 67 % D minor (3rd take; first two 22 % and 56 %), m2 100 % D minor. WARN S4 31.3/min. Main remaining gap: foley/steps/crowd still 4-7 MAD darker and longer than Rick in the mix (music bed in the side channel); A1 worker measures Rick per-class levels to settle it.
- Music prompt rule (candidate): name the key, the scale and the chord loop ("D minor (D natural minor scale) ... Dm - Gm - A7 - Dm, never major"). Un-named prompts: 22-60 % minor windows; named: 5 of 6 takes passed (one named D-minor take came out 0 % minor, D major), so the 2-take key check stays mandatory.

## 2026-12-20 02:35Z update (Q6 + re-timed contacts on VO take 2)
- Q6 (track Q, 10 Rick videos): sync median 0 f, 34/57 picture matches within +-1 f; Rick sounds 0-7.2 visible contacts per minute; 0 footsteps among 103 detected Rick SFX (T122 46 + Q6 57; detection keeps top 16 peaks per clip, so density is a lower bound).
- sfxplan: footsteps are quiet texture now (INFERRED from the above): only first + last step of each walk, STEP_DB -8 dB. S4 counts prominent SFX only (steps excluded), warn > 30/min. sfxdist skips steps.
- mixer: B2 guard lifts bed windows > 13.5 dB under the p95 (not dropouts). Lisbon take 2 B2 14.58 FAIL -> 13.82 PASS; bench B2 12.1.
- Lisbon on re-timed contacts (take2 words), m1 0-50.4 s, dropout 50.1-50.5, m2 50.4-65.84: AUDIOGATE PASS (L1 -14.0, W1 -30.3, S1 35/35, S2 100 %, S5 all, B1 20.8, B2 13.8, K1 both minor; WARN B3 8.96). SFX distance 7.41 (bench 7.03, both without steps).

## 2026-12-20 21:10Z update (A1 Astra result, proxy)
- A1 (Codex Astra, 12 Rick videos, side-channel proxy; demucs blocked: no htdemucs weights on PC + RAM probe denied in sandbox): ours 'after' thud now close to Rick (tone -0.7 MAD); clicks +1.8 MAD louder and +2.7 MAD longer; foley far more bassy (proxy, bed leaks into the side channel); ours have NO whooshes, Rick's side channel is full of them.
- camwhoosh.py: one whoosh per whip join in track K's camera_plan.json (onset 4 f before the join). Lisbon long-take plan: 8 whips. Gate PASS with them (S1 43/43, S2 100 %).
- Click -5 dB / 100 ms cap tested: sfxdist clicks got worse (7.62 -> 8.18; cap alone 7.96). The two proxies disagree, so click level/length stay as they were until A1 runs on stems (needs htdemucs weights in D:\AI\mockrun-a\torch\hub\checkpoints).

## 2026-12-20 22:10Z: SFX "pop" (owner: Rick's SFX pop more than ours) - CONFIRMED
- sfxpop.py (full mix, no stems): pop = loudest 10 ms in [t-20, t+120 ms] minus median of [t-600, t-50 ms]. Rick T122 46 events: median 5.4 dB (p10 2.0, p90 8.6); level before his hits = typical mix level (-0.1 dB), hit peak +5.3 dB over typical. Ours (Lisbon take 2): 3.3 dB, peak +3.0. PC check on bench (same idea): Rick 46 % of hits jump >= 6 dB, ours 40 % (shipped 27 %); Rick lands hits in small VO gaps, ours almost never (1/30).
- Cause: rule 704's 8.5 dB-under-VO trim caps every hit; raising all SFX breaks B2 (bed+SFX range) and S5. Fix = HERO hits: contacts may carry "hero": true (story hits: hook, gags, turn, pre-reveal; ~7/min, = Rick's 0-7 sounded contacts/min, Q6). Hero hits get +8 dB and a 2 dB VO margin (hero_boost_db, hero_under_vo_db); others keep rule 704. New gate S6: hero pop median >= 4.5 dB (Rick 5.4). B2 guard strengthened; ending cue m2 +3 dB.
- Lisbon take 2 with 8 hero hits: AUDIOGATE PASS, S6 4.9 dB (was 3.3-4.4). Files: /mnt/project-files/mock-run-2026-12-19/audio/draft_lisbon/lisbon_mix_take2_heropop.* + heropop_AB_8hits_before_then_after.m4a.
- Still open: VO micro-pauses (0.2-0.3 s) at hero hits (script/VO track), and confirming Rick's VO margin on stems (A1 rerun tonight).
