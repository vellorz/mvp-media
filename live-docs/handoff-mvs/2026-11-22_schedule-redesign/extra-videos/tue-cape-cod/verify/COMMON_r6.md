# Common context for every verifier, Cape Cod round 6

**What changed in round 6 (vs round 5):** only five shots were re-rendered (rule 365: smallest unit): S05, S08, S09, S10 and S17 come from the cc6b package; the other 14 shots are the round-5 clips unchanged. The cc6b shots fix the round-5 criticals: faces hidden behind a nearer head (S05 462-510, S08 654-711, S17), S09 hand-back framing (camera no longer dollies onto the pair after f930, both the carrier and the Wampanoag man stay in frame), S10 Nauset close-up face now 'skeptical' (was 'determined'), S10 right Nauset man inside the frame, S05 Pilgrim positions. The cc6b shots also carry the owner-approved coordinated motion combos (rules 356-364, lib.combo; 19 uses of 14 kinds, sheet in tue-cape-cod/round6/combo_*.jpg) and the rule 354b rig fixes; the 14 cc5 shots do not, so score 354b/356-364 on S05/S08/S09/S10/S17 only. Post grade (whole film) is new: the skin mask is narrowed (hue (G-B)/(R-B) 0.22-0.58, sat 0.14-0.55) so sand and wood are graded again (round-5 L2 grey fix), and the crimson pull also takes deep crimson fills (rule 308, S03/S11). Audio unchanged. Rule 367 (close-pair ground shadows stay solid): the only close pair is S03 master+Pilgrim, feet hidden behind the chart table; builder ray-cast check: the chart table hides both blobs and the gap between them on every sampled frame, scored N/A; the two blobs are coplanar (a rule 367a rig fault, hidden here). Check it yourself.

**Newest rulebook (rules through 367a):** /root/cc/verify/round6/RULES_CONSOLIDATED_idjjf0.md (copy of mvp-media claude/project-thread-idjjf0 756d477). Use it instead of the older copy at /home/user/mvp-media/engine/cartoon-3d/RULES_CONSOLIDATED.md. Findings F33-F41 in ../FINDINGS.md.

Not fixed (engine-level gaps, logged): R07 head size, hats from outside the library, rule 336 legs on the low rock camera. Report them honestly; they are known.

These inputs are read-only. Write ONLY your own report file.

## The video

**Video under audit:** /root/cc/out/cc_r6_2k.mp4
- 1440x2560, 30 fps, 1817 frames (0-1816), about 60.6 s.
- A small copy, cc_r6_small.mp4, sits next to it.
- Same bytes are copied to /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/extra-videos/tue-cape-cod/cc_r6_2k.mp4.

**Frame samples:** every 6th frame at 360x640 in /root/cc/out/r6/f6/f_NNN.png (frame number = NNN*6). Contact sheets are /root/cc/out/r6/sheet_0..N.jpg, labelled with frame numbers.

Extract any other frame yourself with ffmpeg (select=eq(n\,F)). Use full 2K frames when you measure.

## Shots

Frame ranges include the dissolve overlaps:

| Shot | Frames | Shot | Frames |
|---|---|---|---|
| S01 | 0-127 | S11 | 1141-1252 |
| S02 | 120-214 | S12 | 1244-1330 |
| S03 | 207-278 | S13 | 1322-1412 |
| S04 | 271-392 | S14 | 1413-1443 |
| S05 | 385-510 | S15 | 1436-1516 |
| S06 | 502-583 | S16 | 1509-1574 |
| S07 | 576-662 | S17 | 1567-1712 |
| S08 | 654-765 | S18 | 1702-1758 |
| S09 | 766-1012 | S19 | 1759-1816 |
| S10 | 1005-1140 | | |

- **Hard cuts:** 766, 1141, 1413, 1759.
- **Dissolves:** every other join. Overlapping ranges are smoothstep dissolves in post_cc.py.

## Story, script and sources

- Script, sources and shot plan: /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/extra-videos/tue-cape-cod/script.md
- Brief: ../BRIEF_tue-cape-cod.md
- The real shop poster file: /mnt/project-files/modern-vista-social/handoff/2026-11-22_schedule-redesign/posters/Cape Cod, Massachusetts.png. The scene copy is /root/cc/poster_2k.png.

## Sources and render

- **Builder sources:** /root/cc/src/ (scene_cc.py, cast.py, cast.json, lib.py, paint_cc.py, post_cc.py, music_cc.py, mix_cc.py and the probes).
  - They are identical to the public repo mirror /home/user/mvp-media/engine/cartoon-3d/render/blender/cc/.
- **Render package (round 6):** S05/S08/S09/S10/S17 from /root/cc/pkg/cc6b/cc.blend (pruned, packed; repo render-test/cc6b, mvp-media claude/project-thread-p4mk68 fe4018c); the other 14 shots from /root/cc/out/cc5.blend. Probe each shot on the blend it came from. Older note: /root/cc/out/cc5.blend, textures packed (the pushed copy is render-test/cc5 in 2 parts, mvp-media claude/project-thread-p4mk68 0ab3a16). The working blend /root/cc/blend/cc.blend is now the cc6 build: do NOT use it for round 6.
  - Rendered on the PC GPU: RTX 3070, Cycles 8 spp, OptiX denoise. Round-5 package cc5 commit 0ab3a16 (sha256 87640cb4), clips on branch claude/project-thread-v5jm25 7c1cc86 (render-test/cc5/clips), all 19 shots in one render.
- **Post record:** /root/cc/out/cc_r6_2k.mp4.post.json (captions with frame ranges, grade per shot).
- **Poster projection per frame:** /root/cc/bridge/posterquad.json.

## Audio

- **Final mix:** /root/cc/audio/mix.wav at -14.0 LUFS. This is the mix used in the video.
- **Stems:** bed.wav, sfx.wav, sfx_events.json.
- **How the mix was made:** `python3 src/mix_cc.py 16.0` (BED_UNDER 16.0; bed gain -17.0 dB). Since round 2 (audio unchanged in round 3): re-timed bed level MAP, payoff stop-time, SFX levelled per event into the stem sfx_lev.wav (gain +1.0 dB; stem written 18 dB low), see mix_cc.py and sfx_lev.json. Cape Cod probe copies: bedcheck_cc.py, sfxcheck_cc.py (reads sfx_lev.wav), audiometrics_cc.py.
- **VO:** /root/cc/vo/vo_trim.wav. Word times are in vo_trim.wav.words.json as [word, start, end] seconds, before the +0.1 s mix delay.
- **Generation record:** ElevenLabs Drew q0IMILNRPxOgtBTS4taI, eleven_v4, flow Ld5gVQ2Oo2WCORoYM5uQ, generation fjwuPUU80W2wFEs3U8wV. Tags are listed in script.md.

## Round 3 changes (see ../FINDINGS.md)

Video re-rendered; audio and VO are unchanged from round 2. Post finish() rewritten: midtone-weighted local contrast (CLAR 0.8, sigma 24 px) plus a plum floor for darks (no crushed blacks); caption dwell capped at 17 f. Scene: waterline stripe fixed (shore sea extended and lowered), hull/deck/sail materials fixed (hull reads brown wood), sky cap camera-only, S01 tourist moved so the caption no longer covers a face, S05 anchor with cable and hop, S09 cB/cC moved off the lens path, S13 crew staggered, S14 crash push lands at 1428 and S15 has no push-in after it, S07/S08 joins reworked (rule 306), S17 elder points and is not cut, S18 carving framed. Verify these claims; do not trust them.

## Probes the builder ran in round 1 (re-run any you rely on; numbers below are round 1)

| Probe | Result |
|---|---|
| armprobe | 0 |
| capprobe | 1 frame: S01 f108, tourist face touches the "second stop." box |
| occprobe | MIN 0.08 gives 2 short partial runs: S09 766-772 (24 %), S10 1107 (1 frame) |
| check_scene | float 0 / walkclip 0. Terrain counts as the walking surface; feet are checked by footprobe.py |
| camcheck_cc | camera moving 98.4 %, no double push across any join (rule 306), pitch never more than 12 deg up |
| camstill | 98.2 %, no still run over 8 f |
| headprobe | medium-shot heads 21-30 % W |

All probe code is in /root/cc/src/.

## Spec (Rick clone; where documents differ, the later one wins)

- **Master guide v1.7** (READ ONLY): /mnt/project-files/modern-vista-social/research/rick-style-spec/rick-master-guide.md, sha256 37670bcf…
  - THREE CORE FINDINGS are at the top.
  - Later addenda supersede earlier sections.
  - Fields marked >=99 % are rules. 75-98 % are guidance (the rate is printed). [uncertain] fields: report the value, never fail on it.
- **Render specs:**
  - research/rick-style-spec/new-analysis-3/RENDER_SPEC_v1.4.md
  - new-analysis-5/RENDER_SPEC_v1.5.md (v1.5 wins)
- **Clone rules:** new-analysis-3/RULES_CLONE_v2.md
- **Rulebook:** /home/user/mvp-media/engine/cartoon-3d/RULES_CONSOLIDATED.md
  - Read the Rick-clone revision section first; it says which old rules are kept, revised or retired. Retired rules are not scored.
  - Rules 306-322 come from BF round 9. [C] marks a critical rule.
- **Scorecard items:** /home/user/mvp-media/engine/cartoon-3d/rick-spec/SCORECARD_ITEMS.md. Where an item conflicts with the clone rules, the clone rules win; say so in the row.
- **Rick reference frames** (private; never copy them anywhere, never into /home/user/mvp-media): /mnt/project-files/modern-vista-social/research/rick-style-spec/frames/

## Rules for you

- **You are INDEPENDENT.** Judge only from evidence you produce: a measurement, a frame you looked at with its number, or a quoted line.
- **Never write PASS without evidence.** Be strict: when in doubt, FAIL and say why.
- **Touch nothing else.** Do not modify, move or delete any file except creating your own report.
- **The network mount.** /mnt/project-files is a network mount: open known paths, never search the whole folder.
- **Tools available:**
  - Python3 with numpy, scipy, PIL and cv2.
  - ffmpeg.
  - Blender at /root/blender-4.2.3-linux-x64/blender. Open blends read-only and never save them.

## Report format

- A markdown table: `ID | PASS/FAIL | evidence (frame numbers, numbers)`.
- A short list of any other defects you noticed in your slice, with frame numbers.
- Mark each FAIL as **[C] critical** if it breaks a [C] rule, an owner must-have, or makes the video unpostable.
- End your final message with the same table and a count.

## Owner must-haves

These are the three core findings with v1.6/v1.7 ranges. Score each as an extra row with numbers.

1. **Scene time.**
   - Shots under 2 s: 10-53 %.
   - Shots over 4 s: 20-47 %.
   - Median shot: 1.93-3.97 s.
   - Camera moving on >= 85 % of frames, with no still run over 1 s.
   - Dissolves: 5-12 f.
2. **Music bed.**
   - Mean 14.4-18.6 dB under the VO, at -14 LUFS.
   - No ducking.
   - Bed level std 2.3-4.0 dB.
   - Bed louder into the payoff than at the start.
3. **Sets and bodies.**
   - Torso about 1.00 head widths.
   - Legs 1.1-1.3.
   - Total 2.9-3.35.
   - Curved noodle arms, mitten hands, no fingers.
   - Ink dark plum, maroon or navy, not black.
   - Outline thin toward the light and about twice as thick away from it.

**Story owner items:**
- Treat the Wampanoag and Nauset people with respect and accuracy: no caricature, no feathers or headdress clichés.
- Use generic Pilgrims, with no real likenesses.
- No logos, uniforms or likenesses.
- The poster is shown whole inside the payoff scene, never as "on your wall".

## New rules after the round-3 render (report only, never fail on them)

Rules 326 (no big beards or bushy mustaches; no dark long-hair slab behind a woman's head), 327 (year or date markers change with the narration and stay in frame) and 328 (bed options) were added after round 3 rendered (rulebook on mvp-media branch claude/project-thread-idjjf0, commit 58e9902). Cape Cod's rendered shots are not reopened for them. If your slice touches them, add an "info" row with what you see; do not count it as PASS or FAIL.

---
## Appended for round 4 (coordinator, Nov 23 2026)
# Verifier addendum, Nov 22 2026 (append to every video's verify/COMMON.md; rule 336)
Body lengths, unit = head WIDTH (print the unit with every number).
- On the straight-on full-body cast sheet (build target, per character): torso height 0.95-1.05, visible legs 1.20-1.30, total 3.2-3.35, torso width 0.6-0.85, limb width 5.5-6.5 % of head width. Robed or dress characters: neck to hem 1.6-2.2, legs exempt.
- On rendered frames (per character): torso 0.72-1.05 and visible legs 0.93-1.31. The median over all full-body characters measured in the video: torso >= 0.90 and legs >= 1.15. A character inside the band passes; a video under either median floor is a FAIL for body length.
- This replaces "torso 1.00, legs 1.25-1.28, total 3.2-3.35" applied to rendered frames. Those are Rick's two-measurer medians and remain the build target.
Also check, from today's rules: all eight body parts present per character (329); skin ratios on rendered frames (335a); library-only faces, hair, facial hair and hats, none banned (333b, 333c, 334); at least 14 distinct faces per video and 4 per featured character (332).
