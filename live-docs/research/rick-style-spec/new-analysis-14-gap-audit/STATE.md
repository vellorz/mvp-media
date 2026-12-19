# STATE: overnight Rick gap audit (thread "Close every gap to Rick's style"), started 2026-12-06 10:27Z
Owner asked (Dec 6 4:27 AM CT): >= 10 h on every gap vs Rick, fixes, rules only after his approval, approval package by morning.
Split: thread "Build Reykjavik Christmas book flood video" owns rvk v4 fixes (rig yaw bug, lean hands, probe4, beat table). This thread audits + feeds findings + builds opt-in fixes. PC GPU: Reykjavik first (its job rvk4 -> D:\AI\MVP-render\GPU_FREE_rvk4.txt).

## Done
- Reykjavik asks 1-5 answered (scene vs clause, abstract lines, hand/root heights, subject size, camera swing INFERRED).
- Look/motion measure: data/LOOK_COMPARE.md (24 Rick vs sth8/ldn30/ams2v2/lyn3/rvk3v3). Loudness: data/loudness.txt (all -14 LUFS; our LRA 2.4-3.5 vs Rick 1.7-3.2).
- Antigravity T013 queued in mvp-bridge inbox (surfaces, graphics, sound layering). T011/T012 open from Reykjavik.
- Environment kit kit/rickenv.py + kit/phfetch.py (Poly Haven CC0 HDRI sky, sun, PBR, GN grass scatter, glTF trees, mist haze, grade). Cloud test kit/test_street.py renders in ~1 min at 540x960 on 4 CPU.
  Lessons: a WORLD or box volume blocks the sun and blacks out the HDRI sky in Cycles -> haze via mist pass only, masked off the sky by Depth. Portrait 24 mm sees only ~+-3 m at 9 m: keep set dressing within that. GN instances of an excluded collection render; don't hide_render the source objects.

## Findings so far (measured unless marked)
1. Sets: Rick = stylised-realistic 3D (PBR stone/brick/plaster/roof tiles, 3D grass, trees, HDRI cloud sky, sun, DOF). Ours = flat boxes + procedural grit (visual, all 3 sheets).
2. Surface noise: our non-edge Laplacian 6.3-10.3 vs Rick 3.6-5.7: our grit is NOISIER, not more detailed (Rick's detail = real texture + DOF blur).
3. Highlights: Rick p98 0.98-1.00; ours 0.96, rvk3v3 0.71. Colourfulness Rick 54-84; sth8 42, lyn3 31, rvk3v3 41.
4. Cut rate: Rick joins 2.0-3.6 /10 s; ours 4.5-6.
5. Camera: Rick moving 16-41 % of frames, fast 1-12 %; sth8 62 % / 27 %: kinetic rules 384-396 overshot.
6. Captions: Rick one word, white heavy sans, thick black stroke, no box, ~70 % down; sth8 uses a grey pill box.
7. Abstract lines: diegetic signs/props (sign boards, certificates, counters), cutaway diagrams, POV shots; never an empty frame.

## Next
- audio (demucs running: sep/, scripts/audio_stats.py) -> VO-bed gap, bed range, SFX onsets.
- caption measurement + fix module; grade fix; character comparison sheet; before/after renders; approval artifact.

## Checkpoint Dec 6 11:25Z
Done since last: sign kit (kit/signs.py, street_sign.png); grade switch found (Standard + Medium High Contrast); captions module (kit/captions_rick.py, Poppins Bold); heads.py head size/position/colour probe; rickenv.slab calm ground (street_g5 in Rick band); interior test room_g2 in band; PROPOSED_RULES.md P1-P10 (held for owner). mvp-media claude/project-thread-tkrtgf 70d58e9. Package images in /root/gap/pkg (env, grade, room, captions, framing).
Open: demucs 10/15 -> audio_stats.csv -> P10 numbers; gapkit1 on PC after rvk4 (Reykjavik thread launches); Antigravity poller still silent (asked Reykjavik PC session to check); package page; doc loop.
## Checkpoint 11:50Z
Page https://claude.ai/artifact/PcEtfBmEruBhHFZqhp51DC (G20 section added). Decision card posted: which Rick to copy (recommended: aim newest five, gate on 24). rickcheck.py b7fc909. G21 DOF + P12 added (page not yet updated with P12). PC: rvk4 rendering since 11:23Z, ETA 12:50-13:20Z; gapkit1 launched waiting on GPU_FREE_rvk4; Antigravity T012 running since 10:01Z, T011/T013 queued. Check-in scheduled 12:12Z.
## Checkpoint 12:25Z
G22 camera move types (small gap, roll a bit high), G23 head outline weight (ams/ldn heavy) added. P12 on page (v 1796559194-53ea). T012 alive on PC (files every few min), rvk4 half done; gapkit1 after. Next check ~13:15Z.
## Checkpoint 13:20Z
gapkit1 returned kit 2K tests only (rickify step failed, asked Reykjavik PC session for logs). rickify v2 pushed 430d59a. Next: gapkit2 chain (rickify v2 on rvk3d.blend + kit v2 street/room at 2K) once logs explain the failure; must queue behind any Reykjavik job.
- 13:35Z owner chose: aim at newest five, gate on all 24 (A1 decided).
- 13:40Z protected ledger snapshot ledger-snapshots/2026-12-06 (gap report 25ab3cb5, guide v1.62 aad80096). Repo copy on 4n9bof not refreshed (this thread may only push to tkrtgf).
- 14:30Z Dec 6: faces topic 1 done (FACES_DYNAMICS.md, G24, PF1-PF6 proposed). T014 queued on bridge (7999f46). Flagged to coordinator: 376 Rick frame crops in public mvp-media tegld4 render-test/rvk3/rick_chars + rick_faces_new.
- 16:30Z (14:32Z real clock) Dec 6: G25 sound tags, G26 shot colour, faces addendum (word sync weak), face_timing_demo.mp4, review page v5 (round-2 section). gapkit3 failed on a stale worktree (1adde07, 'auto9' unreadable); the Reykjavik thread is relaunching it via the PC session (rvk4b done). Antigravity queue: T011 T012 T013 T014 (faces 2nd measurer) T015 (FX layer).
- AGENDA next: (1) gapkit3 results -> package + FINDINGS; (2) fold T011-T015 as they land; (3) PF card answer -> rules 573-578 + kit into lib (finish/lipsync) on approval; (4) per-shot colour gate line in rickcheck.py; (5) head drift / listener motion vs ours; (6) owner-taste card 435/474/475 still open.
- 15:25Z Dec 6: OWNER chose "Retire them, follow Rick" -> rule 572a (474, 475, 435 retired), tkrtgf 7bef23e, rulebook sha 8108cbb9; prompts BI.1; RULES_559-572.md appended.
- 15:30Z: rules 573-578 (PF1-PF6 approved) tkrtgf d0e1675 sha 3d428aad; guide v1.63; gap AP.2; prompts BI.2.
- 16:30Z Dec 6 (owner resting, full permission 15:39Z): Antigravity restarted 15:34Z. T012 folded (G28, PT1-PT3 held). Face rules tested on the real rig (G29): talkfaces.py + lipsync by held expression + swap_all (tkrtgf e5685d5); Reykjavik thread folding it. T016 expression frequency queued (bridge 5eaab55). Guide v1.64 9d858386, gap AP.3 5dbd062f.
- NEXT: (1) fold T011/T013/T014/T015/T016 as they land; (2) listener / head-drift motion vs ours; (3) churn8 face-change interval vs Rick (~1 swap per 4.8 s per face); (4) review page round 3 section; (5) PT1-PT3 + 182/190/398-400-415 approval card when owner is back.
