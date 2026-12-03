# Amsterdam (Sinterklaas steamboat, poster 0200) - STATE
Updated 2026-12-03 11:55Z by thread "Build Amsterdam Sinterklaas video". Posts Sun Dec 6 (moved from Sat Dec 5 by owner). Not scheduled; Gate 2 needs the owner.

## Doc hashes read for this build (from research/rick-style-spec/RESUME.md, last entry 2026-12-02 7:10 AM CT)
- Guide v1.53 sha256 7d8a812a339e5fa6fb123c4ea79a321db808e8362dc386eabad7f1f96a8305f7
- Gap report (entry AE) sha256 383adbcb0db38f8a3dd3976cef735c1fd6624c669796723e91ac7c179165c988
- RULES_CONSOLIDATED.md (through 448) sha256 eb4e219863d962fba137c167a7e5fc637f4b4bbc21227cb767e9e51542201b9e (mvp-media claude/project-thread-idjjf0 455227e)
- Task prompts section AW: sunday 91e37b9a843eebf43540341abaf4c63963c7edd8ba68cc6db124857fb81d3fd7, thursday b092463ef361f2e0d4ecde2a51c8c8e47135097482cbd40907a5fdb67f238d6e
- Lookcheck checker: mvp-media claude/project-thread-a76lkz 3fa403b (+ lookcheck_mask overlay)

## Current round
Master v2 (ams2v2) checked; fix round v3 for the verifier/owner's-eye render faults. Partial re-render package ams3 (S10, S11, S16) pushed, queued on the PC after Stockholm sth4 (Lyon is rendering until ~09:15Z, then Stockholm ~3.7 h).

## Next step
ams3 runs as an unattended PC chain (owner rule Dec 3, shared-rig/PC_JOB_CHAIN.md): D:\AI\MVP-render\ams3\chain_ams3.bat, scheduled task MVP_ams3_chain (interactive logon), REPO D:\AI\MVP-render\wt-ams, waits for GPU_FREE_sth5.txt + no blender.exe, renders S10+S16 GPU / S11 CPU, encodes, pushes render-test/ams3/clips, writes GPU_FREE_ams3.txt. ETA ~17:00Z. Then: post_ams.py into master v3 (halves one at a time), lookcheck gate2, flashcheck, kineticcheck, verifier recheck rows 13/17 + owner's-eye S10/S16, hand off to the run lead for Gate 2.

## Master v2 results (cloud /root/ams/final/ams2v2_2k.mp4, 1941 f; small preview ams2/ams2v2_small.mp4 here)
- lookcheck gate2 21/28 (FAIL 1, 7, 10, 19, 23, 27, 28). flashcheck PASS. propcheck PASS 0. kineticcheck 4 LOW (move 66.8 %, burst 8.7 %, p90 14.7, longest still 3.23 s; guidance).
- Fresh verifier 7/10: FAIL 11 (S01 no warm rim), 13 (S16 horse purple blob; kids' shadows read as starting on the cobbles), 17 (S11 soot ~50 f).
- Owner's-eye pass: S10 horse floats 27-31.5 s + jumps at 911->912 (old ridge_hop); S16 lamp cap behind the saint's mitre ~54.5 s.

## v3 fixes (blend sha 2f150d3f5344a050ff2f30e1e3dea04751caf28bb2156ed4058bf7975b47a762, mvp-media hipiwl 7a9f6d5 render-test/ams3)
- S10 ridge_hop rewritten: hooves land on ridges (36 contact frames), max 0.21 m/f, keys every frame.
- S11 soot puffs 12 f each with gaps.
- S16 + S10 horses: directional sun twin, blob removed (stills checked); C2_lamp3 hidden 1597-1648 only.
- propcheck on v3 blend PASS 0. Kids' S16 shadows checked: leg shadows do start at the feet on the deck, body shadow falls on the cobbles beyond the deck edge (geometry, not a fault).

## Where things are
- Style frames: final round r18 = 21/28 (owner said render Dec 2 01:26Z even below 26/28). Frames + LOOKCHECK in REFERENCE_SHEETS/style_frames_r18/; page https://claude.ai/artifact/6RXwPz37AEYrTJMCCfKrnK (v4).
- Render package: mvp-media claude/project-thread-hipiwl render-test/ams2 (package 49b7bfa, scripts ba7314d, blend sha 98f0e4506f056a385d968488c2743e08e72c1a30ee787b8782165c284192caf0). PC render DONE Dec 2: 12 shots GPU path (A/B vs CPU reference passed), 6 shots (S08 S11 S14 S15 S17 S18) CPU reference path; clips pushed 32ac2a8 (42 mp4). PC frames D:\AI\MVP-render\ams2\frames. GPU handed to Stockholm.
- Cloud post (grade + captions + mix /root/cc/audio/mix.wav) running into /root/ams/final/ams2_2k.mp4 (cloud container, not durable until copied here).
- Source: cloud /root/cc/src (scene_ams.py, shots_ams.py, cast_ams.py, lib.py, post_ams.py, stills_ams.py); style tools /root/ams/sty/tools.

## Open faults (all known, none hidden)
0. Not fixed in v3 (cost vs time before Dec 6): row 11 S01 rim; S16 sky banding / cloud edge / white spire in the sea; dad's dark box prop 52-53.5 s; caption scrim reads as a floating shadow; calendar "5" ~0.4 s; S15 whistle steam ~1 s; row 23 chroma bleed; row 27 temporal grain; kinetic LOWs.
1. Lookcheck row 7 outline width: 6 of 19 shots out of band (S01 shadow 6, S02 lit 10, S06 1/2.5, S09 shadow 3, S15a shadow 41, S16b lit 9).
2. Row 10 torso falloff: 12 of 19 shots outside 10-15 % (S01 8.0, S02 8.7, S04 23.8, S05 17.4, S06 8.2, S07 15.2, S09 5.7, S10 0.9, S12 25.6, S14 6.2, S15a 3.8, S16b 28.1).
3. Row 16: S06 fg blur 14.5 px at f/2.0 (band 6-14); video uses f/2.2, NOT re-measured.
4. Row 19 skin: S10 saint G/R 0.757 B/R 0.542 (moonlit, blue); S13 teach 0.971/0.909 (pale).
5. Row 28 legs: S01 16.7, S06 16.0, S17b mum 28.7 px per 200 px head (band 12-15; mum's skirt edge counted).
6. Row 6 passes on video; row 23 fails on Cr chroma bleed only (GOP fixed with -g 15).
7. All video checks ran on master v2 (above); rerun on v3.
8. Minor (r13 verifier): faint doubled lines inside friendB's trouser legs on zoom (S14).
9. GPU vs CPU path A/B: S18 p99.9 22 of 255 on GPU (visually identical); those 6 shots were rendered on the CPU path, so no effect on the master.
10. VO tempo deviation (FINDINGS F1): take E time-stretched 1.05 to reach 3.43 w/s; run lead noted it.
