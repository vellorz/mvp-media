# 05 SHOT PLAN, CAMERA, TRANSITIONS/JOINS, CUT RHYTHM

Status (Dec 16): the v10 chain (`chain_rvk7n.bat`) carries this stack but **never ran** (died on the PC 22:14 Dec 15 before any pass; not relaunched, owner pause; 5kt6vs a4ef81c). Newest **measured** render = pilot v8 (camrick v11); v16.1 numbers come from previews and the bench only.

Repos: `vellorz/mvp-media`, three branches.
- A = `claude/project-thread-alpiq3` @e965f76. This is the camera thread: `render-test/rvk7/camrick.py`, `cam2/`.
- B = `claude/project-thread-5kt6vs` @a4ef81c. This is the pilot chain: `render-test/rvk7/`.
- R = `claude/project-thread-tkrtgf` @b033b0e. It holds the rules and the kit: `engine/cartoon-3d/RULES_CONSOLIDATED.md`, `gap-audit/kit/`.

File hashes are sha256 prefixes, the same convention the threads use.

## 1. Steps

**1. Shot plan from the narration** (rules 533, 564, 630, 655; 532 is RETIRED by 572/572a).
- In: narrator words json (`WORDS`) + sentences split into clauses tagged subject, place (same/new), objects, tone.
- Tool: R `gap-audit/kit/shot168/shotplan.py` (`plan_script(sents)`). It imports `plan92/camplan.py`.
  - A join goes only where the PLACE or the TIME changes, or on a beat that adds a new verb, object, place or character (533).
  - A new subject in the same place is reached by a camera move, not a cut.
  - A sentence under 2 s is never split. A sentence over 5 s gets one cut, on its second noun (564). A sentence of 7 s or more always has a join (G168 S6).
  - About 3 framings per sentence (DEFAULT_BUILD step 2; G168 mean 2.6), mostly reached by camera moves.
  - First framing: person = M, group/place = W, insert = I, reaction = C.
- Out: a shot list with `join_in` (cut, dissolve or carry), framings with anchor words and frames, and scene starts (`ST`).
- GATE:
  - Every cut names its earning word (533); joins 2.0-3.6 per 10 s (564).
  - Hard cuts land -3..+4 f from the first word of the next sentence. A turn word (So/But/Then) gets its cut 3-6 f BEFORE the word (630).
  - A narrated time jump gets a 9 f dissolve centred on the time word (655).
  - The plan picks ONE join style for the whole video, dissolve-led or cut-led (655).
  - FAIL = a cut with no earning word, or a join rate outside the band. Re-plan before you build.

**2. Shot cameras at build.** Each shot needs `cam_<S>` + `tgt_<S>`, cast heads `<S>_<name>_hp`, and `scene['shots']` = {S: [a, b]}.
- Plan the move budget HERE (a post-pass cannot remove pans the shot design needs): about 4 push : 1.5 pull : 2 pan : 1.5 tilt; a pull reveal every 3rd-4th shot; a tilt following any falling object; walks tracked by push or hold, not lateral pan.
- Lens 0.7-1.1 m high, level or slightly up (568/572).
- Action windows: rule 634 camera per action class. Where Rick has no measurement for a class, the camera gets NO invented move.
- GATE: none yet. Rule 306's joincheck has no script in the repos (see Faults).

**3. camkick (optional whip), BEFORE camrick.**
- Use B `render-test/rvk7/camkick.py` (sha bfaa9373). The A copy (209e7e7b) has NO KICKMAX cap, so do not use it.
- Env:
  - `KICKS="S:landframe[:ang[:dur[:push]]]"`, strongest beat first. Defaults are 24 deg, 10 f, 0.10 push, landing on a stressed word.
  - `KRANGE=a-b` = the rendered span.
  - `KICKMAX`: the default -1 means auto, `KICKBASIS=newest` gives max(1, round(sec x 0.1/10)), i.e. about 1 whip per video. 0 = no cap.
  - `CAMKICK=0` = off.
- Command (v10): `set KRANGE=177-893` / `set KICKS=S11:746` / `blender -b X.blend -P camkick.py -- X.blend`, on every blend.
- Out: `KICK` lines. The frame where each move starts is the whoosh cue (395/586).
- GATE: `CAMKICK cap` printed; more than 1 whip per ~60 s = FAIL (T100, T112).

**4. camrick v16.1 (the Rick camera grammar), right after camkick.**
- File: A `render-test/rvk7/camrick.py` (alpiq3 93d23fb, sha 71674a53). It is byte-identical to B `camrick6.py` minus a duplicated wrapper (B sha 10620b5f).
- Command: `blender -b X.blend -P camrick6.py -- X.blend`.
- Must run BEFORE walkrig, listenpass and eyeline (walkrig picks the near leg and the 3/4 side from the final camera).
- Env — always set these three explicitly:
  - `SHOTS=S..,S..` — the wrapper otherwise injects the PILOT shot lists for any blend whose name contains day/interior/night.
  - `KICKS` — the same string as camkick, to protect its windows. The default is the pilot list.
  - `KEEP='S:a+b,...'` — the story-critical heads that must stay in frame. The default is the pilot `S12:dad+grandma`.
- Other env (defaults OK): `LAT TLAT TILT_H PULL SIZE(SIZETGT .22) HEADW HMAX(.66) CRASH(CRASHL 30) PUNCH(PUNCHL 22) DIVE(DIVEL 28) CENTER KEEPLEAD TAIL`; `CAMRICK=0` = off.
- What it does, per blend:
  - **Plan:** `tiltfollow` where a non-cast prop drops >= 0.25 m; pans kept on about 18 % of shots (whips count against this), the rest become `ray` pull/push; `pull` until about 1 shot in 4 pulls (a head-anchored reveal); the first shot gets a `crash` entry push (1.6-3x distance over 30 f); every 2nd free shot gets a `punch` (mid-shot snap push onto the lead face, 22 f), tried first as a DIVE (late push into the named face, ending .55 W).
  - **Every shot:** chain of 12-30 f moves (snap/in-out/build), 14 f holds (~11 % of frames), lateral damp, one tilt, SIZE floor (lead head -> .22 W), CENTER (pair mid .48; lead + far figure at .35/.65), KEEP, TAIL damp after kicks.
  - **Guards:** heads stay in frame (5 % margin), line of sight every 6 f, lens not inside geometry; a failed try falls back step by step to the untouched base.
- Out: per-frame LINEAR `cam_/tgt_` location keys, `X.blend.camrick.json`, log lines `CAMRICK_PLAN`, `CAMRICK <S> mode`, `CAMRICK_WARN`, `CAMRICK_OK`.
- GATE:
  - `CAMRICK_OK` is printed.
  - No `CAMRICK_WARN whips`.
  - Each shot's mode is not `untouched`. If a shot is untouched, name it at Gate 2.
  - The plan has at least 1 pull per 4 shots and at least 1 crash or dive per blend.

**5. framecheck v2 (BLOCKING), inside clipgate on the finished chain blend.**
- Files: B `render-test/rvk7/framecheck.py` (sha 887b6c63, equal to A `cam2/framecheck.py`), imported by B `clipgate.py` (`FRAMECHECK=1` default).
- Command: `blender -b X.blend -P clipgate.py -- gate_X.json S04 S06 ...` (in v10, `GATEFAIL=1` → `CLIPGATE_BLOCKED`, exit 3, no render).
- Standalone: `blender -b X.blend -P framecheck.py -- fc.json [SHOT..]`.
- Faults:
  - `FRAME_PAIR`: the median midpoint of the two nearest in-view heads is outside `.42-.54` W (on shots with a pair on 30 % or more of the frames).
  - `FRAME_EDGE`: the principal head is outside `5-95 %` W on more than 25 % of its frames.
  - `FRAME_LEAD`: warn only, for a spread over .5 W.
  - Sampling: `FSTEP 4`; `SKIPEND 6` (6 f ignored at each shot end).
- The sidecar `framecheck_warn.txt` next to the blend turns the faults into warnings. v10 renames it to `.v9`, so do NOT recreate it.
- GATE: zero FRAME_PAIR/FRAME_EDGE = PASS.

**6. CAMPOP (BLOCKING), same clipgate run.**
- A camera position or aim step that is more than 4x both neighbouring steps AND more than 8 cm / 2.5 deg, or an out-and-back one-frame spike.
- Whips and crash snaps that ramp in pass. Joins (the first/last 3 f) are skipped.
- Env: `TOL_CAMP .08`, `TOL_CAMA 2.5`, `CAMPOP_K 4`.
- GATE: 0 CAMPOP. The fix is in camrick (v9 kick-window blend), never a gate loosen.

**7. Joins in the blend: nojoins.**
- Run B `render-test/rvk7/nojoins.py` (sha 03d8d517) right after propsettle: `blender -b X.blend -P nojoins.py -- X.blend`. `NOJOINS=0` = off.
- It hides every scene-build J* wipe object (`J<n><x>[_k]` and its children) for render.
- GATE: `NOJOINS_OK hidden N` is printed, and no J* crate/paper panel is visible on any join frame.

**8. Render, then assemble the joins.**
- Use B `render-test/rvk7/asm7.py` (sha f12e4dd2): `python3 asm7.py PREVDIR OUT.mp4 AUDIO.wav`. Clips are named `<S>_<frame>_.mp4`.
- Hard cut at every join except scenes in `DISS`, which START with a 6 f `xfade=fade` (render each shot 6 f past the next start). `ST`/`DISS`/`END` are HARD-CODED for the pilot (S04-S12, f177-893): edit per video from step 1.
- Rick: mostly hard cuts on story beats; dissolves only for time/place shifts, 4-8 f (630), 9 f on time words (655). Every-join dissolve (137/180) RETIRED by 572.
- GATE:
  - `JOIN` lines match the plan.
  - R `gap-audit/scripts/rickcheck.py OUT.mp4` prints hard cuts 0.46-2.7 per 10 s (564).
  - No push-in on both sides of a join (last/first 20 f never both move toward camera, 306); by eye until a joincheck exists.

**9. SFX at cuts.**
- About none on plain cuts: Rick puts about 1 SFX in 20 on a plain cut (BA.1, T122 INFERRED 80 %).
- A whoosh goes on a join only when the camera or a prop moves through it (586).
- Every camkick whip and every dive or portal gets a whoosh that leads the peak by 20-180 ms (394/395).
- GATE: the cue list has no whoosh on a static hard cut (section 06 owns the mix).

**10. Verify the render against Rick (cam2 bench).**
- Copy A `render-test/rvk7/cam2/*.py` to `/root/cam` first: `moves.py` hard-imports `analyze` from `/root/cam`.
- Commands:
  - `python3 measure.py OUR.mp4 /root/m/OUR.npz` (270x480, caption band masked, measurers A = ORB edges and B = dense flow);
  - `python3 moves.py m.json "/root/m/*.npz" --auto-cuts`;
  - `python3 stats.py m.json . any > st.json`.
- Camera-only bench: `blender -b X.blend -P synthproj.py -- /root/syn/V S04,...` then `bash bench.sh V`; previews `prev.py -- OUTDIR SHOT a b`; head x `headx.py VIDEO`.
- GATE: compare A and B against section 2. FAIL when any family is outside the band on BOTH measurers, or when push p90 is under +80 %. Report both measurers.

## 2. Rick targets

| target | value | grade |
|---|---|---|
| Camera moving (frames) | ~90 % (A/B 90/85 on #34/#35; 90/87 on 24 videos); never handheld (jitter = tracker noise) | GUIDANCE (91-92 % A/B agreement). Codex T091 reads 72 % moving (66 % #21-25) at its own threshold; rule 565 band 16-41 % uses a third threshold. Quote the probe with the number |
| Family mix of moving frames | push 30-44, pull 11-18, pan 19-30, tilt 12-20, roll 3-12 % | GUIDANCE (78-84 %; 3 measurers, newest five + #34/#35 held out, AY.15/AY.19) |
| Push size | p50 +13-17 %; p90 +80-145 % | MEASURED (T091 +144 %, T100 mid-shot +151 / shot-start +67 %); target GUIDANCE |
| Big pushes / dives (+60 % or more) | 0.85 per 10 s (#34 1.5), 23 f p50, gain p50 +198 %; 0/21 end within 3 f of a cut; 94 % start mid-shot | MEASURED (T145, T100) |
| Moves per 10 s; move length | 11-13 (#34/#35 A/B 13.3/11.4); p50 17-20 f (p10 8, p90 41-46) | GUIDANCE (77-79 %); Codex 9.3-10 per 10 s, p50 14-15 f |
| Holds | p50 14-16 f, p90 30-45; after a push median 4 f, 29 % flow straight on | GUIDANCE / MEASURED (T100) |
| Enters moving / moving at join | 88-94 % / 80-83 % | GUIDANCE |
| Whips | 0-1 per video (newest five 0; #34/#35 0.3 per 10 s) | MEASURED (T100, T112) |
| Lead head width | p10/50/90 .10/.22/.38 W; close-up cap about .66-.72 W | MEASURED (T146, 440 samples / 7 videos) |
| Two-shot | heads .27/.66 W, midpoint .48, spacing .33; spread over .5 W in 16 % of frames; single head at x .51 | MEASURED (T146) |
| Joins per 10 s | 2.0-3.6 (newest median ~3.1); hard cuts 0.46-2.7 per 10 s | GUIDANCE (564) |
| Join type | newest five ~2/3 hard cuts; dissolves ~8 f (4-16), 4-8 f at sentence joins; place changes 18 dissolve / 17 cut; time words 9 f dissolve (6/7) | GUIDANCE (564, 630, 655) |
| Join placement | sentence onset ~35 %, key-noun onset ~37 %, clause ~16 %; cuts median +0.3 f from a word onset; no cuts on commas | GUIDANCE (564) / INFERRED (G168, by eye) |
| Shots per sentence | 1.46 (verified joins, n 173); no mid-sentence join under 2 s, 89 % at 2-3 s, 38 % at 5-7 s, 0 % at 7 s or more | MEASURED (G168 verified joins) |
| Framings per sentence | mean 2.6; 69 % of one-shot sentences still reframe by a move | INFERRED (G168, one reader) |
| Shot length | median ~2.5 s (T156) / ~1.6-2.0 s (T157); range 1-4.5 s | INFERRED (4-5 fps strips, small n). T158 cut-rhythm census: ack only, NO answer in outbox |
| Long scenes | over 5.5 s carry a continuous move and 2-4 action beats (585) | GUIDANCE |

## 3. Known open faults

1. **v10 never rendered.** camrick v16 / v16.1 (DIVE, SIZE, CENTER, KEEP) has no full-render measurement. The last render (v8, camrick v11) had push p90 +44/+34 % vs Rick's +80 % or more, and pan 36/23 %.
2. **Pilot defaults are baked in** (camrick wrapper SHOTS by blend name, `KICKS`, `KEEP`, asm7 `ST`/`DISS`/`END`). Forget to set them and a new video silently gets pilot shot names.
3. **asm7.py reads AUDIO but never muxes it.** Its output is picture only. Mux in the mix step (section 06/07).
4. **asm7 uses one fixed 6 f dissolve.** Rules 630/655 want 4-8 f, and 9 f on time words. Set D per join by hand.
5. **DIVE conflicts with Rick's dive timing.** camrick DIVE runs "DIVEL f into the cut", but Rick ends 0/21 dives within 3 f of a cut (T145). Combined with the next blend's CRASH entry push, this can also break 306 (a push on both sides of a join). No joincheck script exists in the repos (rule 321 names it; only rvk3 `devices3.py` mentions it).
6. **The pan share stays high on walk tracks** (shot design). Fix the budget at build (step 2); camrick cannot.
7. **framecheck SKIPEND 6 ignores shot ends.** The end-frame framing is unchecked (AY.24 fixed this for keyframes only).
8. **Probes are hard-wired:** cam2 `moves.py`/`stats.py` expect `/root/cam` and a fixed transcript path; R `plan92/btn_ours.py` (the 630 gate) hard-codes `/root/gap/ours/rvk4c.mp4` and an old words file. Edit the paths before use.
9. **Measurers disagree on "moving %"** (90 vs 72 vs 16-41 %). Always compare ours and Rick with the SAME probe.
10. **Owner pivot (Dec 15)** to keyframes -> image-to-video: `GEN_CAMERA_SPEC_v1.md` (kfplan/camclip/leadtrack) applies on top; out of scope for a pure Cycles build.

## 4. Sources

- Camera study: `modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/camera/` (CAM2_TWO_MEASURER.md, GEN_CAMERA_SPEC_v1.md, G168_SHOT_PATTERN.md, cam2/).
- Gap report `research/rick-style-spec/05_gap-report.md`: AY.16-AY.27 (lines about 1707-2040), AT.8 (v10 contents).
- `handoff/2026-12-10_camera/` (reels, sheets, `rick_new/`).
- mvp-media A `render-test/rvk7/camrick.py`, `cam2/*.py`; B `render-test/rvk7/` (chain_rvk7n.bat, camkick, camrick6, framecheck, clipgate, nojoins, asm7, DEFAULT_BUILD.md, V9_QUEUE.md); R rules 302-322, 384-396, 532-535, 564, 565, 568, 572/572a, 585, 586, 630, 634, 655, `shot168/shotplan.py`, `scripts/rickcheck.py`.
- mvp-bridge outbox: T091, T100, T112, T145, T146 (Codex results), T156/T157 (Antigravity results), T158 (ack only).
