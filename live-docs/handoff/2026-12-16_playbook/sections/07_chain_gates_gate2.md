# 07 BUILD CHAIN, VERIFIER GATES, ASSEMBLY, GATE 2
Draft Dec 16 2026, from what ran for Reykjavik pilot v6-v10 (mvp-media `claude/project-thread-5kt6vs`, `render-test/rvk7/`). Nothing new; conflicts are in section 8.

## 1. Steps (inputs / command / outputs / PASS-FAIL)
**1. PC preflight (every chain).** `nvidia-smi --query-gpu=power.limit --format=csv` must read ~170 W (startup task 'MVP GPU cap 170W'; RC shell is not elevated, so if wrong the owner runs `nvidia-smi -pl 170`). `powershell "[math]::Floor((Get-PSDrive D).Free/1GB)"` must be >= 200 (v10 chain guards at 210). FAIL: write nothing to D:, tell the coordinator.

**2. Cast-sheet gate (rules 329/330), before any scene is built.** Whole-body sheets at final ink beside >= 2 Rick frames; missing-limb check (head, torso, arm/hand/leg L+R parented, render-visible, in frame), measures per 329(a) with the 691 bean body. Same side-by-side sheet for every NEW prop and set (330). Outputs `CAST_SHEET_CHECK.md` (PASS + date), `REFERENCE_SHEETS/`; coordinator looks himself. FAIL = no render, no pack, no owner preview.

**3. Style-frame lookcheck (owner rule Dec 1 2026).** `lookcheck.py shot.json --stage stills --out DIR` (a76lkz `engine/cartoon-3d/render/lookcheck/`; mount `shared-rig/lookcheck/`) plus apicheck on the 2K style frames (`--frames DIR`, rule 488). PASS = 26 of 28 rows; only the 2 rows that need the finished video may wait. Iterate style rounds until then; no finished-video render before.

**4. Write the chain** = copy `chain_rvk7n.bat`; change JOB, the marker it waits on, blend names, shot lists. Every pass is vendored in `render-test/rvk7/` on 5kt6vs; the chain runs `git pull --rebase` in the worktree first (late .py drop-ins land; the .bat is already loaded). Card sets come out by pinned sha: `git archive --format=tar -o X.tar <sha> costumes16 render-test/rvk3/... && tar -xf`, sentinel `<sha>.ok`. Never FETCH_HEAD, never a sha as fetch ref.

**5. Launch detached, WMI, hidden.** `wmic process call create "cmd /c D:\AI\MVP-render\rvk7\chain_rvk7n.bat"` (or `Invoke-CimMethod Win32_Process Create`, ShowWindow=0, or `wscript //B D:\AI\tools\hidden.vbs`). Never `start "" /B` from the RC shell (child of Claude; died on an app update, Stockholm Dec 3). Queued chains are launched at once; each polls every 60 s for `GPU_FREE_<prev>.txt` containing "<prev> done" and no blender.exe. PASS (5-min check): `chain_7n.log` grows past CHAIN_START into rvk7faces; cmd + blender PIDs alive.

**6. Post-pass chain** (section 2; ~60-75 min for 3 blends). In: `rvk7_{day,interior,night}.blend` (rvk6p base tegld4 9ef26b5, sha 9a1bce73; a fresh cloud rebuild is not reproducible from git). Out: `rvk7n_*.blend`. Resume-safe: if `rvk7n_night.blend` exists the chain jumps to `:render`; to redo passes, rename (never delete) old blends.

**7. Cloud stills (DEFAULT_BUILD step 6), before the PC render.** `FAST=0 PCT=25 SPP=8 blender -b X.blend -P stills7.py -- OUT SHOT:frame ...` (FAST=0 = CPU compositor). PASS: lettering checked 2x, no owner-noted fault, characters not white.

**8. In-chain gates** after nofs + `HP_MODE=fit headpass`: `blender -b X.blend -P clipgate.py -- gate_7n_<mode>.json S..` (day S04 S06 S07 S08 S11, interior S09 S10, night S12). Any fail -> `GATEFAIL=1`, `CLIPGATE_BLOCKED` in log and `GPU_FREE_<job>.txt`, exit 3, no render. clipgate (rule 692 draft) blocks: CLIP (hand / seated leg / held-prop SURFACE > 2 cm in a set mesh or moving machine part), FLOAT, AIR (hem > 4 cm over seat), GRIP (> 9 cm from every hand), JUMP (1-frame hand outlier > 3.5 cm), BOB (> .10 HW p-p or > 3x shot median), CAMPOP (step > 4x both neighbours and > 8 cm / 2.5 deg, or out-and-back spike), SHADOWCARD (visible CS_* / *_shadow plane), FRAME_PAIR / FRAME_EDGE (framecheck v2: two-shot midpoint outside .42-.54 W; principal head outside .05-.95 W on > 25 % of frames). CAMONLY=1; first/last 3 f of joins skipped. WARN only, pushed with clips: `GATE=warn clipgate_t097.py` (Codex T097 CROSS, support CLIP) and `limbread.py -- limb_7n_<mode>.json`. Fix the pass that caused a fail; never raise a tolerance without the owner.

**9. Render / encode / push / marker / cleanup (in chain).** `blender -b rvk7n_day.blend --threads 8 --python D:\AI\MVP-render\rvk3\pcrender.py -- frames_7n S04 ...` (OPTIX, 16 spp, ~6 s/f, use_overwrite False + placeholders, 0-byte placeholders removed, prints ALL_DONE) -> `blender -b --python pcencode.py -- frames_7n clips_7n` (`<shot>_<first>_.mp4`, <= 60 f chunks, H.264 PERC_LOSSLESS, 1440x2560 30 fps) -> copy clips + gate/t097/limb json + log tails to `prev_7n` -> write `GPU_FREE_rvk7n.txt` ("rvk7n done") -> commit, push x4 (pull --rebase, 20 s waits) -> `rmdir /s /q frames_7n` -> `CHAIN_DONE <sha>`. Push only with `D:\AI\tools\PortableGit\cmd\git.exe` from the worktree (fresh clones / MinGit 403).

**10. Verifiers on the finished render** (section 3). **11. Assembly** (section 4). **12. Eye pass + Gate 2** (section 5). **13. Doc loop** (section 6).

## 2. Pass order, chain_rvk7n.bat (v10, Dec 15)
Pins (chain header): motion 7vfm7p 137ae1ae (+seatbeat); camera alpiq3 93d23fb (camrick v16.1, framecheck v2); sets yzrarr 6a71f892 (rickfinish a3acceee, propclear faed9935, harbourlift, storyprop, fgdress); faces/costumes ygfz4h bbe12c42 (`c16n`); the rest are 5kt6vs pilot passes. D/I/N = day/interior/night blend; call form `blender -b F -P pass.py -- F`.

| # | group | pass | blends | env / args | purpose |
|---|---|---|---|---|---|
| 0 | load | git archive c16 c16k c16m c16n | - | ac5add2, 908b0bbd, aa395a95, bbe12c42 | face2cards, look16, bodycards16b, face2 skin/ink |
| 1 | faces | rvk7faces | all | FACEDIR LOOKDIR BODYDIR BEAN16=1 KIDS=S11_boy C16 C16HATS CASTJSON WORDS | cards, 3D hats |
| 2 | bodies | beanpass, csoff | all | | bean body 691; hide CS_ shadow planes |
| 3 | sets | propsettle, nojoins | all | | props onto real surfaces; no J* wipes |
| 4 | motion | sitfix, s12fix, s12calm, seatlegs | N | SITDIR=BODYDIR | seated; seatlegs AFTER s12fix |
| 5 | motion | feetlock, walkcad, posepass | all | WALKBOB=0 | planted feet, cadence, poses |
| 6 | motion | tests/pairstage | D | `S06 S06_bookseller S06_fishwife 320` | depth two-shot |
| 7 | motion | leverfix (I), insertfix (all), pressinsert (I), hatsleak (all) | | | lever; DOF f/16 + no MB; insert; hat leaks |
| 8 | camera | camkick, camrick6 (v16.1) | all | KRANGE=177-893 KICKS=S11:746 | whips; Rick framing |
| 9 | motion | walkrig | all | | legs/3-4 side after final camera |
| 10 | motion | actpass | N then I | ACTS=S12_dad:read:771-834:N_journal,S10_printer:read:652-700:G_journal; READWITH (N only) | read actions |
| 11 | motion | listenpass, pairturn, reactpass, eyeline (`apply F LOOKDIR`), turnpass | all | | listeners, turns, eyelines |
| 12 | motion | gestsnap, gesthold | D | | gestures |
| 13 | motion | gestphrase, posebeat, seatbeat, propkeep, throwfix, elbowpass, armclear, walkarms, handsmooth, idlefloor, snaphold | all | ACTS | speech gestures .. idle |
| 14 | faces | headpass | all | HP_MODE=drift | head drift/roll |
| 15 | bodies | costumes16/arms/mitt16 | all | | mittens |
| 16 | sets | rickfinish_post | D day; I, N interior | PLANKC1/2; `MODE= SAVE=F` | sky, grade, lights |
| 17 | sets | harbourlift (D), storyprop (D/I/N MODE), fgdress (D, I), propclear (all) | | `SAVE=F` | harbour, story prop, fg, clearance |
| 18 | look | skinside; hat3d_rick STREAK; shade/bodypass | all | SK_E .88 SK_B .06 SK_G .22 BP_E 1.1 | skin side, hat streak, body shade |
| 19 | prep | nofs | all | INKSHDIR, INKSH_AUTO=1 | Freestyle off + bypass C16_hatink_over; inkshadow |
| 20 | prep | headpass | all | HP_MODE=fit | LAST motion pass: bob cap by gate metric |
| 21 | gate | clipgate (block); clipgate_t097, limbread (warn) | per mode | GATE=warn | step 8 |
| 22 | render | pcrender | per mode | FAST=1 PCT=100 SPP=16 | frames_7n |
| 23 | encode/push | pcencode; copy; marker; push x4; rmdir frames | | | step 9 |

## 3. Verifiers on the finished render (rule 365)
1. apicheck on the 2K master (rule 488): `python3 engine/cartoon-3d/render/apicheck/apicheck.py --video MASTER.mp4 --n 24 --rules lookcheck_rows.json --label NAME --out out/` (r3q5v0 8b281f3, key `MVP_CLAUDE_KEY`). Fix or explain each blocking FAIL; REPORT.md in build folder; Gate 2 prints OVERALL + spend.
2. `lookcheck.py shot.json --stage gate2 --video MASTER.mp4 --kinetic-json k.json [--verifier --probes]` judges the last 2 rows.
3. Independent verifiers (task prompt step 5): visual, shots, text, payoff, audio + ledger (`round9/verify/COMMON.md`); coordinator reads reports and watches the video, then signs off or sends back.
4. Swarm audit (Dec 15 pattern, `handoff/2026-12-15_swarm/` SHOT_AUDIT/WALK_SPEC/BODY_SPEC): shot map + rhythm vs Rick, join grammar (one grammar; <= 2 fg wipes / 60 s; no full-frame slide wipes), captions present, saturation, head size/position in W; plus Codex/Antigravity bridge stills-vs-Rick tasks (T095, T113).
5. Mix: -14 LUFS, bed ~-40 dBFS, no ducking; rule 628 `period.py` <= .05, `low.py` kick <= .10 (periodicity moves +-.005 with 1-f hit offsets: try 3-6 seeds).
6. Decide by rule 365: full re-render only for render-level criticals; smallest unit first (post step > shots > video); approvals during a render batch into the fix round or the next video; never queue on a predicted fault.
7. Append a gap-report entry (section 6).

## 4. Assembly
1. **Concat:** `python3 asm7.py PREV OUT AUD` joins `prev_7x` chunks, trims to rule-630 starts `ST`, ends at `END` (893 pilot). Shots in `DISS` (S04 S09 S12 S15 S19 S20 S24) open with a 6 f xfade dissolve; all other joins are hard cuts (each shot is rendered 6 f past the next start). libx264 crf 16 yuv420p 30 fps; prints ANIMATIC_OK. Check rule 630 with `btn_ours.py` (hard cuts -3..+4 f of the sentence's first word; dissolves 4-8 f).
2. **Mux + captions in one pass (the v9 way):** `python3 captions567.py ANIM.mp4 sound/vo_v2_narrator690.words.json -5.695 Poppins-Bold.ttf OUT.mp4 mix.wav 5.9` (mix sliced from 5.9 s = frame 177; asm7 ignores its audio arg). Rule 567 look: white Poppins Bold, stroke .0072 W, x-height .0205 H, centre .703 H, no box/shadow, swap 1 f before the word. PASS: CAPTIONS_OK; `captions.py` + `capxh.py` on 1 fps stills: centre .691-.706, stroke 3.8-4.6 px @540.
3. **Master = platform file (rule S4):** 1440x2560, 30 fps, crf 16, AAC 320k, same full-quality file to YouTube Shorts, TikTok, Reels, Pinterest video Pin; rule 434 adds GOP <= 15 f.
4. **Final check sheet (in STATE.md):** clipgate PASS per blend; lookcheck 28/28 or explained; apicheck OVERALL; verifier criticals closed; eyepass; captions gate; LUFS + 628; 55-70 s; no Rick frames in any output.

## 5. Gate 2 and posting
1. Owner's-eye pass (rule 378): a non-builder runs `engine/cartoon-3d/render/eyepass.py` (2 fps contact sheets + hand/prop/foot crops) and answers pass-through, feet, steps, held objects, tools, camera, shadows per shot.
2. Gate 2 (rule S1, memory mvp-video-approval-gate): show the signed-off video in the thread; nothing goes into Buffer, Metricool or Pinterest before the owner approves THAT video; script approval never covers posting; ask him to name the YouTube and Pinterest Schedule clicks (S7).
3. Schedule (method `handoff/2026-11-23_detroit-post-text.md`): YouTube 4 PM, TikTok 6 PM, Instagram + Facebook 7 PM Central. Text = SEO title, description, tags, buyer hashtags (FB keeps the Etsy link; set the Buffer video title). Pinterest video Pin LAST (section W), up to 10 tagged topics.

## 6. Doc loop after every render (rule 330(d), task prompt step 6)
Coordinator is the single writer; re-read each file and check its sha first. (i) back up `RULES_CONSOLIDATED.md`, append the rule fix (cause, rule, probe, adjust); (ii) new gap-report ledger entry, append only; (iii) versioned guide addendum: old text byte for byte, copies in `versions/` and `PROTECTED-COPY ledger-snapshots/<date>/` and repo `rick-spec/master-guide/`, new sha256 in RESUME.md + `SHA256SUMS.txt`; (iv) change report for the next render; (v) numbered entry in `lessons-log/PC_RENDER_NOTES.md`; (vi) a memory line. Never shrink, overwrite or compact the guide or gap report. No sign-off while the loop is open.

## 7. Lessons that cost hours
- Disabling the hatink layer made every character blank WHITE (v2, Dec 9): its Freestyle socket feeds white into `C16_hatink_over`. nofs.py turns Freestyle off AND bypasses that node (Freestyle also cost ~4.5 min/frame on CPU).
- listenpass crashed in v4: `keyframe_points.insert` returns None on hide_render curves in 4.2. Every post-pass key insert needs a None fallback (86f4750c).
- Curve tubes with object motion blur rendered as beaded arms: every new tube sets `cycles.use_motion_blur = False` (nofs TUBENOMB 521f8ef9); insertfix 5f38f2c turns render motion blur off (Rick is sharp).
- rvk7f failed on `git archive FETCH_HEAD` in a worktree: archive a pinned sha. v10 died Dec 14 22:14 PC on a sha-as-ref fetch (removed in a4ef81c).
- Windows Update restarts killed rvk7g and cut the v6 encode. Owner: leave updates alone, just relaunch (resume-safe); recheck 170 W after a reboot.
- `start /B` chains died with the Claude app: WMI only; after any drop confirm PIDs and a rising frame count.
- Never set `.location` on an animated object in a post-pass; shift its fcurve keys. Flat props sit >= 10 mm above their surface (z-fight). Seated characters hold still.
- seatlegs runs after s12fix/s12calm (s12fix re-holds h3/b3 keys and erases lap hands). headpass fit runs last, after idlefloor + nofs (v6 day gate 4 fails -> PASS with handsmooth TOL .025).
- Gates sample prop SURFACES, not bbox corners (page crossed the press bed mid-face). CS_ contact planes = rectangles + haze: csoff after beanpass.
- A chain pulls .py only at its start: v8 night actpass ran old code because the fix landed late. Push drop-ins before the slot.
- Sidecars in `D:\AI\MVP-render\rvk7` (sk_e, facerelink, inkshadow_off, expoadd, framecheck_warn) silently change a running chain; v10 renames them `.v9` (keeping expoadd would double the exposure lift).
- PC git auto-repack ate ~9 GB RAM: `git config gc.auto 0` on that clone; never kill a running repack. Copy only the files you mean to push (a glob once staged 1000 mattes).

## 8. Known open faults
1. v10 renders pilot S04-S12 only; memory (Dec 16) says relaunched ~01:30Z with passes on every shot. The rest of the video (S02 S03 S15-S17 S19-S21 S23-S27, ~1100 f of END 1786) needs `chain_rvk7r.bat`, which is not in the repo yet; night exteriors need MODE=night, not interior.
2. asm7.py hard-codes the pilot `ST` / END 893 / `/tmp` and ignores its audio arg; the full video needs ST from `rvk6_shotplan.json`.
3. captions567 writes AAC 192k and default x264 GOP (S4 wants 320k; rule 434 GOP <= 15 f): re-mux or patch.
4. captions567 groups up to 3 words / under 10 chars; rule 567 says one word per card, two only if <= 7 chars together.
5. limbread and clipgate_t097 are WARN only (v9 night LIMBREAD_FAIL 18: PROPHID S27 readbook, S12 pen).
6. v9 passed FRAME_PAIR (S06 .29, S11 .58 W) only via the framecheck_warn sidecar; v10 blocks on it again.
7. `PC_JOB_CHAIN.md` and section AZ still say `start "" /B`; follow the WMI rule (memory mvp-pc-chain-detach) until amended.
8. Cloud rebuild not reproducible from git; SFX rate 45/min vs Rick 10-35 (v4 33.7); mixed join grammar (SHOT_AUDIT).
9. lib.rigcheck (rules 354b/367a/373, SLIDE) is not in the rvk7 chain; clipgate covers shadow cards and pops only.

## 9. Sources
5kt6vs a4ef81c `render-test/rvk7/`: DEFAULT_BUILD.md, chain_rvk7n.bat, V9_QUEUE.md, README.md, clipgate.py, clipgate_t097.py, framecheck.py, asm7.py, captions567.py, nofs.py, stills7.py, sound/README.md, gate_7m/. tkrtgf: RULES_CONSOLIDATED.md (S1 S4 S7 329 330 365 378 434 488 567 628 630 691), render-test/rvk3/pcrender.py + pcencode.py. thursday-task-prompt.txt (lines 12, 19; steps 5/6/8; sections W, Z, AZ, AN). RESUME.md (Dec 9-16). shared-rig/PC_JOB_CHAIN.md. handoff/2026-12-15_swarm/SHOT_AUDIT.md. Memory: mvp-resume-dec8, mvp-pc-chain-detach, mvp-pc-d-drive-200gb, mvp-pc-rc-parked, mvp-style-rows-before-video, mvp-video-approval-gate, mvp-lookcheck-tool, mvp-full-reykjavik-dec16.
