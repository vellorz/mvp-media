# London Trafalgar tree video: STATE (posts Thu Dec 3 2026, poster 0245)
Updated 2026-12-02 23:05Z by thread "Build London Trafalgar tree video". Copies: handoff/2026-11-29_sunday-run/thu-london/STATE.md and mvp-media claude/project-thread-dkaisr render-test/style1/STATE.md.

## Current round
- Video round v30. It holds the owner's Dec 2 11:35Z/11:37Z review fixes, built on the round-22 style (owner: the style is mandatory).
- Code is style_v1.py section 30 (NXVIDEO=1), pinned at commit 0840b45.
- The PC re-rendered only the six fix shots: S05, S09, S10, S12, S16, S18 (792 frames, clips30, commit 39a4613). The other shots are the v22 clips (clips22).
- Grade: /root/ldn/vid/gradevideo.py with RECIPE v22/recipe.json, then concat and the mix.wav mux.
- Master: /root/ldn/vid/v30/ldn_v30_2k.mp4 (1867 f, 62.23 s, 582 MB). It is in the cloud only, because it is too large for the mount.
- Small and preview copies, plus fix_check_sheet.jpg, are in thu-london/v30/.
- Owner approved v30 at Gate 2 (Dec 3 05:49Z). Scheduled Dec 3 (CT): YouTube Short 4 PM via API (https://www.youtube.com/shorts/dAxqam_MwoY), Facebook reel 5 PM, TikTok 6 PM, Instagram reel 7 PM via Buffer (ids 6b110c26d3dcc50e95200e49, 6b110c2729c7a3183cd7c125, 6b110c285b599d9ceab57332). Media = raw link to render-test/style1/post/ldn_trafalgar_tree.mp4 on dkaisr: KEEP the branch and file until posts publish. Pinterest video Pin scheduled 6 PM CT Dec 3 (board Architecture & City Travel Prints, 7 of 10 topics; owner said 'Yes, click schedule on the London pin'). All five platforms done. Post text: handoff/2026-12-03_london-post-text.md.

## Next step
- Nothing left to schedule. Keep dkaisr branch + post/ files until the posts publish; check they published. (Owner Gate 2 on v30 passed.)
  - If approved: hand the files to the run lead for scheduling. The full-quality master has to reach them by a route the mount accepts (the PC has the frames in D:\AI\MVP-render\v30\frames and v22\frames, or push it in parts).
  - If there are new notes: fix them and re-render only the affected shots (rule 365), after the queued PC jobs (Amsterdam, then Stockholm ~3.6 h).

## Open faults (known, not fixed)
1. S09 years tick past one per tree, about 9-15 frames readable each. propcheck lists this as DWELL. It is claimed as the timeline exception to V2 (rule 444). Flagged to the owner.
2. S05 and S16 camera: the style dolly still re-solves every frame (propcheck CAMJUMP). This is the same as v22 and the owner did not flag it. Freezing the camera changed the composition, so it was left as it is.
3. KINETIC (v22): the move score is 66.7, which is LOW. Burst, p90 and hook all PASS. Not re-run on v30.
4. Lookcheck is 19/28 at round 22 (failing rows 7, 9, 10, 11, 12, 18, 28). The owner allowed the render below 26/28 on Dec 1 at 23:34Z.
5. The sky shows vertical banding in S09, S12 and S16. It was there before and the owner has not flagged it.
6. The owner's-eye pass (eyepass) has not been re-run on v30. flashcheck on v30 passes, and the fix-point frames were checked by eye.

## Fixed in v30 (owner review)
- Years no longer jitter.
- The saw strokes with the hands on the handles (0 px).
- The ship tree sits on cradles and is roped; the mast is removed.
- The "21 m" text holds through the whole line.
- The gold flash is removed.
- The spy novel rests on the floor.
- The S18 ending ends on the poster with its full border.

## Hashes
- Guide v1.53 rick-master-guide.md: 7d8a812a339e5fa6fb123c4ea79a321db808e8362dc386eabad7f1f96a8305f7
- Gap report 05_gap-report.md (entry AE): 383adbcb0db38f8a3dd3976cef735c1fd6624c669796723e91ac7c179165c988
- RULES_CONSOLIDATED.md (through 448), idjjf0 455227e: eb4e219863d962fba137c167a7e5fc637f4b4bbc21227cb767e9e51542201b9e
- research/rick-style-spec/RESUME.md: 176a12b7d189765c7f8f959b9d1e10e4d205e8e9aa0eb61ffb363c7ae61f0268
- Build code: dkaisr 0840b45 (render pin), clips30 39a4613. Checks are in render-test/style1/checks/ (propcheck, flashcheck).
