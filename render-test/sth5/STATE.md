# Stockholm Nobel video (Fri Dec 4 2026): STATE (builder thread "Build Stockholm Nobel video")
Updated 2026-12-02 10:40 PM CT. Mirror: mvp-media claude/project-thread-uuvbfc render-test/sth4/STATE.md.

## Doc hashes read for this build (from research/rick-style-spec/RESUME.md, last entry 2026-12-02 7:10 AM CT)
- Guide v1.53 sha256 7d8a812a339e5fa6fb123c4ea79a321db808e8362dc386eabad7f1f96a8305f7
- Gap report (entry AE) sha256 383adbcb0db38f8a3dd3976cef735c1fd6624c669796723e91ac7c179165c988
- RULES_CONSOLIDATED.md (through 448) sha256 eb4e219863d962fba137c167a7e5fc637f4b4bbc21227cb767e9e51542201b9e (idjjf0 455227e)
- Task prompts AW: sunday 91e37b9a843eebf43540341abaf4c63963c7edd8ba68cc6db124857fb81d3fd7, thursday b092463ef361f2e0d4ecde2a51c8c8e47135097482cbd40907a5fdb67f238d6e

## Build files (mvp-media claude/project-thread-uuvbfc)
- Sources: render-test/sth_src (r29 b05368d, r29b 9c2258d). Working tree /root/cc/src (cloud, lost on container end).
- sth2 (first full render, 17 shots): package blend sha256 87f88ffc16481b648290ee16c76bcfd66dfb94a47970216ce1b14f76504c9015; clips render-test/sth2/out (e267ae0).
- sth3: superseded, never rendered.
- sth4 (ONE batched rule-365 fix re-render, 16 shots, S15 kept from sth2): blend sha256 10e4b71e5076f6ef0b94675f1c4bd2f18ab7c18d44e86b5ccd3a6f5a116839f1 (214654291 B), commit 7bdde35; scripts fix_r30.py, fix_r31.py, fix_r31_comp.py, fix_r31b.py. PC render started 4:41 PM CT Dec 2 (~6 s/f), ETA ~8:00-8:30 PM CT; output -> render-test/sth4/out.
- Grade cache (cloud): /root/cc/final/grade.pkl (post_sth GRADECACHE; regenerate if lost, ~30 min).
- Fix crop tests: REFERENCE_SHEETS/sth4_fix_tests/.

## Current round
sth5 fix re-render (round r31c; sth4 rendered Dec 2 4:41-8:25 PM CT but UNUSABLE: fix_r30 UV bug squashed card art). sth5 package commit 9209004, blend sha256 dc56002f22c97667b1bb1aa92ded6d4ba842eeec2b7764f0b159d15600227a39 (214716656 B), RENDERED Dec 3 (chain relaunched 8:37 AM CT after the Claude app auto-update killed the start /B chain at S07; ALL_DONE 10:47 AM CT, 1939 frames), pushed b67f14f (render-test/sth5/out: 39 clips, 135 S08 mattes, render.log). Cloud post started 17:47Z (4 RANGE chunks, 2 parallel, GRADECACHE final/grade.pkl, FGMASK sth5 mattes, S15 from sth2out). Earlier: (round r31, after style rounds r29/r29b and the sth2 full render + fresh verifier).

## Status
- Style frames r29/r29b: 15/28 lookcheck rows (owner chose "Quick fixes, then render", Dec 2 01:25Z). NOT yet at Gate 2; nothing scheduled.
- Fixed in sth4 (crop-tested): dotted foot rings (cards below floor), medals hovering 3 cm, beaded/dotted bodies on whips (ID-mask closing 4/opening 2), S07 run strobing (no object MB on rigs), S06 will not in hands (keyed from mitten tips), grey decal rectangle on snow, S01 spark gap f22-29, S13/S06 bin lid.

## Open faults (not fixed; carry to Gate 2 notes or next round)
1. Lookcheck rows failing at r29: 10 (S10 torso stripe, grade loop), 11, 12, 13, 14, 17, 18, 27 (S08 grain), 28 + verifier text_margin/grip items partly fixed in r29b; 13 of 28 mask rows pass + verifier rows 9, 22.
2. Video post torso path (post_sth) differs from the stills gains (row 10 gap).
3. S17 f1855 'PRIZE DAY' sign cut by the left frame edge (minor, verifier).
4. S05 sun body shadow 60-90 px right of the feet, legs cast no linking shadow (minor, verifier).
5. S17 snow 'o' footprint marks may read as stray rings (minor; set texture, not the card fault).
6. S11 CHEMISTRY plaque smeared in camera motion blur during the whip (minor, expected blur).
7. S12 f1240 exposure step = designed POP relight (keep).
8. Post must still run: grade + captions + audio (post_sth, chunks <=600 f, GRADECACHE), then flashcheck, kineticcheck, eyepass, fresh verifier on the finished mp4, then owner Gate 2.
9. propcheck FLOAT flags left as-is (wall/easel/sign props, by design): O_cratelabel, P_pic, T_cal1899, H_plq*, X_hallsign, X_poster.

## Next steps
Post running (A+B ~19:05Z, C+D ~20:25Z, concat+audio -> /root/cc/final5/sth5_2k.mp4) -> flashcheck, propcheck, kineticcheck, eyepass -> fresh verifier on the finished mp4 -> Gate 2 to owner. GPU released (GPU_FREE_sth5.txt 11:23 AM CT; Amsterdam told).
