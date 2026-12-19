# Common context for every verifier, Nuremberg round 1 (nb1)

These inputs are read-only. Write ONLY your own report file, in /root/nb/verify/r1/.

## The video
- **Video under audit:** /root/nb/out/nb_r1_2k.mp4. It is 1440x2560, 30 fps, 1906 frames (0-1905), about 63.5 s. A small copy, nb_r1_small.mp4, sits next to it.
- **Frame samples:** every 6th frame at 360x640 in /root/nb/out/r1/f6/f_NNNN.png (frame number = NNNN). Contact sheets: /root/nb/out/r1/sheet_*.jpg, labelled with frame numbers. Extract any other frame yourself with ffmpeg (select=eq(n\,F)). Use full 2K frames when you measure.
- **Story:** "The Ink Blot Birthday". Nuremberg planned the Christkindlesmarkt's 400th birthday (1628-2028) from the oldest proof of the market, a small wooden box with a note whose third digit is a smudge. The church burial and marriage books show the giver's parents married in 1651, and the recipient was not yet born in 1628, so the year is 1678: the market turns 350. The Christkind opens it again from the church balcony this week. Payoff: the shop's Nuremberg poster at the prints stall, landing on "short" (~f1878).

## Shots (all joins are HARD CUTS; there are no dissolves)
| Shot | Frames | Set | Shot | Frames | Set |
|---|---|---|---|---|---|
| S01 | 0-129 | market at dusk, 400 JAHRE banner | S10 | 1062-1157 | St. Johannis graveyard, grave No. 54 |
| S02 | 130-192 | museum macro, box underside | S11 | 1158-1245 | church-book page (macro) |
| S03 | 193-331 | museum vitrine | S12 | 1246-1333 | imagined market "1628 ?" |
| S04 | 332-504 | party office (quoted line, lipsync) | S13 | 1334-1403 | party office, banner string snaps |
| S05 | 505-667 | macro, note lines and smear | S14 | 1404-1519 | museum vitrine, eureka |
| S06 | 668-724 | macro, 2 / 7 tried on | S15 | 1520-1587 | macro, the 7 shows: 1678 |
| S07 | 725-814 | party office, sagging banner | S16 | 1588-1675 | 1678 market, the gift |
| S08 | 815-934 | museum photo corner | S17 | 1676-1799 | market, Christkind on balcony, 350 JAHRE banner |
| S09 | 935-1061 | archive stacks | S18 | 1800-1905 | prints stall, poster payoff |
Hard cuts at 130, 193, 332, 505, 668, 725, 815, 935, 1062, 1158, 1246, 1334, 1404, 1520, 1588, 1676, 1800.

## Script, sources, brief
- Script, fact table with 2 sources per fact, shot list: /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/run-a/fri-nuremberg/script.md (and SCRIPT_GATE.md, VO_PACE.txt beside it).
- Brief: ../../BRIEF_fri-nuremberg.md. Builder findings: ../FINDINGS.md (F1-F6). Cast gate: ../CAST_GATE.md; reference sheets ../REFERENCE_SHEETS/.
- Real shop poster: /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/run-a/posters/nuremberg.png. Scene copy /root/nb/poster_2k.png. Poster corners per S18 frame: /root/nb/bridge/posterquad.json (post pastes the file at true colour there).

## Sources and render
- Builder sources: /root/nb/src/ (scene_nb.py, cast.py, cast.json, lib.py, expressions.py, paint_nb*.py, post_nb.py, music_nb.py, mix_nb.py and the probes). Repo mirror: /home/user/mvp-media/engine/cartoon-3d/render/blender/nb/ (branch claude/project-thread-7rv8u4).
- Render: PC GPU RTX 3070, Cycles 8 spp, OptiX denoise. All shots except S04/S07 from package nb1 (/root/nb/pack/nb.blend, repo render-test/nb1, commit af00beb, clips 0bbe711). S04 and S07 from fix package nb1b (/root/nb/pack/nb1b.blend, render-test/nb1b, 0169202, clips d71a0ab): partyC stubble band fixed (FINDINGS F6). Probe each shot on the blend it came from; open blends read-only, never save.
- Post record: /root/nb/out/nb_r1_2k.mp4.post.json (captions with frame ranges, grade per shot). In S17 f1746-1762 the caption moves off its line so the 350 JAHRE banner stays readable as the camera cranes (post_nb.py capdy); score T1 for those frames as a deliberate exception and say whether you agree.
- Blender: /home/user/tools/blender-4.2.3-linux-x64/blender.

## Audio
- Final mix /root/nb/audio/mix.wav at -14 LUFS (mix_nb.py 14.5: bed gain -15.3 dB, SFX levelled per event into sfx_lev.wav, gain +2.7 dB). Stems bed.wav, sfx.wav, sfx_lev.wav, sfx_events.json in /root/nb/audio/. Music: /root/nb/src/music_nb.py (level MAP, stop-times at f1565 and f1878).
- VO /root/nb/vo/vo_trim.wav; word times vo_trim.wav.words.json as {w,s,e} seconds before the +0.1 s mix delay. Drew q0IMILNRPxOgtBTS4taI, eleven_v4, take A (FINDINGS F1: raw 3.18 w/s under the 3.25 raw floor, accepted by the run lead; trimmed 3.449 w/s).
- Builder's numbers: fri-nuremberg/verify/AUDIO_nb1.txt.

## Builder probes before render (re-run any you rely on)
contactcheck_nb PASS (526 set meshes, 27 characters); lib.rigcheck 0 faults all 18 shots (S01/S08/S18 re-run after the last edit); castcheck 13/13; eye pass on 27 stills (rule 378) found 1 critical (S18 floating candles), fixed and checked on stills. Known minors left: candle prop reads small, the dashed "not born yet" outline in S12 is faint, the photographer's chest camera.

## Spec (where documents differ, the later one wins)
- Master guide (READ ONLY): /mnt/project-files/modern-vista-social/research/rick-style-spec/rick-master-guide.md (v1.34, sha256 a399538a...). THREE CORE FINDINGS at the top; later addenda win; >=99 % = rule, 75-98 % = guidance, [uncertain] = report only.
- Render specs: research/rick-style-spec/new-analysis-3/RENDER_SPEC_v1.4.md and new-analysis-5/RENDER_SPEC_v1.5.md (v1.5 wins). Clone rules new-analysis-3/RULES_CLONE_v2.md.
- Rulebook through 379: /root/nb/verify/RULES_CONSOLIDATED_idjjf0.md (copy of idjjf0 b18e384). Use it, not the older repo copy. Read the Rick-clone revision section first. [C] = critical.
- Verifier addendum (rule 336 body lengths): /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/VERIFIER_ADDENDUM_2026-11-22.md.
- Scorecard: /home/user/mvp-media/engine/cartoon-3d/rick-spec/SCORECARD_ITEMS.md (clone rules win on conflict; say so).
- Rick reference frames (private; never copy anywhere, never into /home/user/mvp-media): /mnt/project-files/modern-vista-social/research/rick-style-spec/frames/

## Rules for you
- You are INDEPENDENT: judge only from evidence you produce (a measurement, a frame number you looked at, a quoted line). Never PASS without evidence; when in doubt FAIL and say why.
- Touch nothing else: create only your own report. /mnt/project-files is a network mount: open known paths, never search it.
- Tools: python3 with numpy, scipy, PIL, cv2; ffmpeg; Blender (above). Copy any probe to /tmp/claude-verify-<you>/ to adjust paths; never edit /root/nb/src.
- Memory: 15 GB shared with other verifiers; never hold more than ~200 full 2K frames at once; stream.

## Report format
ID | PASS/FAIL | evidence (frame numbers, numbers). Then a short list of other defects with frame numbers. Mark each FAIL **[C] critical** if it breaks a [C] rule, an owner must-have, or makes the video unpostable. End your final message with the same table and a count.

## Owner must-haves (score each as a row with numbers)
1. Scene time: shots under 2 s 10-53 %, over 4 s 20-47 %, median shot 1.93-3.97 s, camera moving on >= 85 % of frames with no still run over 1 s.
2. Music bed: mean 14.4-18.6 dB under the VO at -14 LUFS, no ducking, bed std 2.3-4.0 dB, bed louder into the payoff than at the start. Owner brief: melodic house / UK garage feel, punchy bass, clean VO, smooth constant bed, no pumping.
3. Sets and bodies: rule 336 addendum bands; curved noodle arms, mitten hands, no fingers; ink dark plum/maroon/navy not black; outline thin toward the light.
Story items: no real person's likeness; the Christkind is a generic costumed girl; no logos; 1628 appears only as the planned (wrong) year and the reveal must read 1678 and 350; the poster is shown whole with its border inside the payoff scene, never "on your wall".
Rules 329-336, 353-379 apply (faces from the library only, 14+ distinct faces and 4+ per featured character, turned heads, coordinated combos only from the approved list, one shadow system, contact/no gliding, nameable props, owner's-eye items).
