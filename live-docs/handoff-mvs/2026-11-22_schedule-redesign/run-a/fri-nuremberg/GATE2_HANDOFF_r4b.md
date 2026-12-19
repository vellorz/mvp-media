# Nuremberg (Fri Nov 27) - Gate 2 hand-off, round 4b (Nov 25 2026, ~05:00 UTC)

Master: fri-nuremberg/nb_r4c_2k.mp4 (1440x2560, 30 fps, 1906 frames, 63.5 s, sha256 ccdb6f5a8bbcda9b...; r4c = r4b + softened S18/S08 ink mask, run lead request)
Small copy: fri-nuremberg/nb_r4c_small.mp4 (720x1280, 9.4 MB)
Sources: mvp-media claude/project-thread-7rv8u4 (renders nb2 2115c31/10d9d27, nb3 4f11053/f175f7f, nb4 94ad212/480fe73; post fix committed with this hand-off).
Composition: S02 S03 S06 S09 S10 S12-S16 from nb2; S01 S04 S05 S07 S11 S17 S18 from nb3; S08 from nb4. One grade (shared cache) for every part.

## Verifier status: 0 critical
- Round 3 owner's-eye + shots/text: 1 critical each, the same one (S08 flash with no hand on the camera, rule 374). Fixed in nb4 (S08 only).
- Round 4 visual + S08 owner's-eye (non-builder, verify/round4/visual_eye_report.md): S08 passes all 8 owner's-eye questions (hand on the camera body f852-882 covering both flashes, camera fully visible, flash at the lens). It found 1 critical: S18 partyA ink pink-red (102,35,55). Fixed in post (r4b): per-shot ink pull, S18 ink now median (45,26,51), inside rule 308; S08 lowered-arm magenta fixed the same way. Checked on the new master by the builder [not yet re-checked by a non-builder].
- Audio, payoff, ledger: 0 render-level criticals since round 2 (unchanged audio and payoff scene).

## S11 church book (run lead condition)
Open book: spread with left cover and facing page, gutter and spine; the shot opens on the spread (f1158-1176) and the page reads down to "getraut 1651" (f1185-1245). Minor: pages flat, spread on screen ~0.6 s before the push-in.

## Skin on graded frames (rule 355/335a): 22 / 22 PASS
Table: verify/round4/SKIN_TABLE_r4_video.txt (r4); S08 and S18 re-measured on r4b: S08 arch 0.829/0.897, photog 0.839/0.890; S18 partyA 0.877/0.925 (B/R, G/R).

## Before/after (eye-pass items)
FIXED: S11 open book; S08 hand on camera at the flashes + camera visible; captions over faces (S01, S07) and over story text (S05, S11, S17); S01 mitten over townB; S04B still camera; S17 crane ease-out; S18 candles leave with her; S18 red ink (stall fill near-white + post ink pull); S07 partyC face clean.
CHANGED (still minor): S07 pencil reads as a match; S18 candles small flames, crayon-like at phone size.
NOT FIXED (minor): S01 no steam/stalls/dusk; S04 box reads as a drum; S04B lone arm at the left edge f430-470; S07 banner does not sag; S08 plant and panel cut at left edge; S17 Christkind framed by the door; S18 exit without clear steps; KUNSTDRUCK sign cut; S18 one-frame arm fragment f1874.
NEW minor (r3/r4): S17 balcony rail over the Christkind's chin f1676-1745 (eyes and mouth clear); S07 still-camera probe 726-757 (tracker: 7 frames truly still); S08 hand drops behind the camera in 3 frames (f882-884); S11 header cut by the top edge.

## Named known exceptions
- R07 head size (run lead: known exception, no full re-render). Head % of frame width per shot: S03 30.8-31.2; S04A 28.3-29.1; S04B 43.4; S04C 21.3-26.6; S07 31-35 (tightened r3); S08 19.0; S09 19.7-26.3; S12 23.8; S13 22.0-25.4; S14 23.0; S16 20.9-24.0; S18 18.9. Rule 309 band 28-36 %.
- Payoff ding +1.9 over the bed (342/192 vs 319); VO raw pace F1; rule 323 record; S9 single source.

## NEW assets for the coordinator to log
- crown3d (NEW, from round 2).
- S08 tripod camera at hand height (scene object A8_*, S08 only).
