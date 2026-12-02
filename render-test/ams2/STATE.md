# Amsterdam (Sinterklaas steamboat, poster 0200) - STATE
Updated 2026-12-02 23:05Z by thread "Build Amsterdam Sinterklaas video". Posts Sun Dec 6 (moved from Sat Dec 5 by owner). Not scheduled; Gate 2 needs the owner.

## Doc hashes read for this build (from research/rick-style-spec/RESUME.md, last entry 2026-12-02 7:10 AM CT)
- Guide v1.53 sha256 7d8a812a339e5fa6fb123c4ea79a321db808e8362dc386eabad7f1f96a8305f7
- Gap report (entry AE) sha256 383adbcb0db38f8a3dd3976cef735c1fd6624c669796723e91ac7c179165c988
- RULES_CONSOLIDATED.md (through 448) sha256 eb4e219863d962fba137c167a7e5fc637f4b4bbc21227cb767e9e51542201b9e (mvp-media claude/project-thread-idjjf0 455227e)
- Task prompts section AW: sunday 91e37b9a843eebf43540341abaf4c63963c7edd8ba68cc6db124857fb81d3fd7, thursday b092463ef361f2e0d4ecde2a51c8c8e47135097482cbd40907a5fdb67f238d6e
- Lookcheck checker: mvp-media claude/project-thread-a76lkz 3fa403b (+ lookcheck_mask overlay)

## Current round
Style round 18 final (21/28); video render ams2 done on the PC; cloud post running.

## Next step
Finish the cloud post into the 2K master, then run lookcheck --stage gate2, flashcheck, kineticcheck, eyepass and a fresh independent verifier; fix or document anything found; hand off to the run lead thread for Gate 2. Update this file after each of those steps.

## Where things are
- Style frames: final round r18 = 21/28 (owner said render Dec 2 01:26Z even below 26/28). Frames + LOOKCHECK in REFERENCE_SHEETS/style_frames_r18/; page https://claude.ai/artifact/6RXwPz37AEYrTJMCCfKrnK (v4).
- Render package: mvp-media claude/project-thread-hipiwl render-test/ams2 (package 49b7bfa, scripts ba7314d, blend sha 98f0e4506f056a385d968488c2743e08e72c1a30ee787b8782165c284192caf0). PC render DONE Dec 2: 12 shots GPU path (A/B vs CPU reference passed), 6 shots (S08 S11 S14 S15 S17 S18) CPU reference path; clips pushed 32ac2a8 (42 mp4). PC frames D:\AI\MVP-render\ams2\frames. GPU handed to Stockholm.
- Cloud post (grade + captions + mix /root/cc/audio/mix.wav) running into /root/ams/final/ams2_2k.mp4 (cloud container, not durable until copied here).
- Source: cloud /root/cc/src (scene_ams.py, shots_ams.py, cast_ams.py, lib.py, post_ams.py, stills_ams.py); style tools /root/ams/sty/tools.

## Open faults (all known, none hidden)
1. Lookcheck row 7 outline width: 6 of 19 shots out of band (S01 shadow 6, S02 lit 10, S06 1/2.5, S09 shadow 3, S15a shadow 41, S16b lit 9).
2. Row 10 torso falloff: 12 of 19 shots outside 10-15 % (S01 8.0, S02 8.7, S04 23.8, S05 17.4, S06 8.2, S07 15.2, S09 5.7, S10 0.9, S12 25.6, S14 6.2, S15a 3.8, S16b 28.1).
3. Row 16: S06 fg blur 14.5 px at f/2.0 (band 6-14); video uses f/2.2, NOT re-measured.
4. Row 19 skin: S10 saint G/R 0.757 B/R 0.542 (moonlit, blue); S13 teach 0.971/0.909 (pale).
5. Row 28 legs: S01 16.7, S06 16.0, S17b mum 28.7 px per 200 px head (band 12-15; mum's skirt edge counted).
6. Rows 6 (relights) and 23 (encode): judged on the finished video, pending.
7. Not yet run on the finished video: lookcheck --stage gate2, flashcheck (rule 446/V4), kineticcheck, eyepass (owner's-eye 8 questions), fresh independent verifier. propcheck (rules 443-445) on the built blend: PASS 0.
8. Minor (r13 verifier): faint doubled lines inside friendB's trouser legs on zoom (S14).
9. GPU vs CPU path A/B: S18 p99.9 22 of 255 on GPU (visually identical); those 6 shots were rendered on the CPU path, so no effect on the master.
10. VO tempo deviation (FINDINGS F1): take E time-stretched 1.05 to reach 3.43 w/s; run lead noted it.
