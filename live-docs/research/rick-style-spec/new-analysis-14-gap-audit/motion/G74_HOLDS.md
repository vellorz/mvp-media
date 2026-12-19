# G74 Held poses: what lives while Rick's body holds (Dec 7 2026, ~10:15Z)

Sample: 12 Rick holds (catalog "held/hold" >= 1 s, one per video plus the 5 static-camera ones):
#03 31.5, #07 18.0, #08 13.0, #08 50.2, #09 14.0, #10 5.0, #11 12.5, #11 40.5, #17 16.0, #22 49.2, #25 29.4, #25 33.6.
Tools /root/g61/hold (hold.py frame diffs, hold2.py ECC camera removal, cam.py camera per hold, camours.py whole-video windows, shake2.py head NCC track, sheets s*.jpg, multi.jpg).

## Findings
1. Body frozen: 12/12. Limbs and torso do not drift during a hold (confirms rule 608). Only exception is the strain tremble (5).
2. Face keeps acting: 10/12 holds swap the expression inside the hold; #09 swaps 4 times in 1.6 s (~0.4 s per face). Matches rules 573-578 cadence.
3. The catalog's "static" label is wrong for all of them: the camera always moves. Per hold: speed 0.07-0.48 % W/f (median ~0.25), push-in on 9/12 (+0.5..+11 %/s, median ~+4 %/s); one crane reveal (#08 13.0, 3 % W/f) and one pull-out (#17).
4. The world keeps moving in 6/12: light sweep across the held face (#08 50.2: cool to warm over ~25 f, the held tapes change colour with it), torch flame and spark (#22), drifting dust cloud (#07), shield glint (#17), rain/light streaks (#08 13.0), a second character acting while the first holds (#22 inventor lights the rope; #11 40.5 people appear in the doorway).
5. Strain/nervous hold = tremble (#25 29.4 bomb, sweat drop on): head x oscillates +-2.5 px at 540 W (~0.5 % W, ~0.017 HW) with a ~6 f period (~5 Hz), on ones; head dips ~0.04 HW as the strain face lands, rises back after ~0.6 s, tremble settles at the same time.

## Ours vs Rick (whole video, 1.5 s windows every 3 s, cam push >= 2 %/s)
| video | push share | push median | speed median |
| rvk4c (ours) | 65 % | +7.3 %/s | 0.58 % W/f |
| Rick #25 | 74 % | +6.5 %/s | 0.56 % W/f |
| Rick #22 | 77 % | +7.0 %/s | 0.73 % W/f |
Camera during holds is NOT a gap (rule 565 already lands it).

## Gaps / proposals
- PH1 (candidate, guidance until more samples): a body hold >= 1 s keeps one ambient mover in frame (flame, dust, glint, light sweep, rain, or a second character acting) in ~half of holds. Our practicals (595) are lit but static; fx3d.py (593) has no idle loops. Next: count ambient movers in our rvk4c holds.
- PH2 (inferred recipe from 1 sample, label INFERRED): strain/nervous tremble = whole character x +-0.5 % W, 6 f period on ones, 0.5-0.7 s, with a 0.04 HW head dip on the strain face; add to rule 614 recipes when a second Rick sample confirms.

## Second shake samples (shake3.py, per-frame head NCC, template follows)
- #07 15.35-16.5 fear (knees knocked, sweat drops x5, fire FX): vertical bounce bursts, head drops 40-75 px at 540 W over 4-8 f then settles, bursts ~16 f apart; mixed with camera shake, so amplitude is an upper bound.
- #04 14.0-15.5 angry captain "shaking": one lateral lunge (+32 px over 8 f) toward the cook, then held; no tremble measured.
Verdict: PH2 stays INFERRED (one clean sample). Fear = bursty bounce, strain = 5 Hz lateral tremble; anger = lunge + hold.
