# FINDINGS: Lyon (sun-lyon), Sun Dec 6 2026 video
F1 (VO, Nov 30 ~02:20Z). Drew/eleven_v4 read this script at 3.18-3.21 w/s of speech in four takes (two prompts: per-line tags, then merged sentences with only the opening tags); pauses were already short. Rule 338 needs 3.4. Used take B + rubberband tempo 1.18 (pitch/formants kept) -> 61.47 s, 3.416 w/s, plus 0.60 s pause before the turn for the rule-437 dip. Tempo is above Amsterdam's 1.05 (F1 there). Listen-check before the build locks; if it sounds pushed, cut ~15 words and retake. Credits used: 4 TTS takes (~5,180) + 1 transcription (~397).
F2 (lookcheck, Nov 30). Coded shared-rig/lookcheck (see README). London r2 2K reads lap1080 223 vs the 600 hybrid/PBR gate: every Sunday-run build needs set texture well above our current sets.

## F3 (Nov 30, 9 PM CT) look-check measurer fixes asked by Amsterdam and London
- fd5625f: row 26 palette ref = closest-palette Rick frame in the beat's light band; row 10 head/torso on the modal colour only; row 1 no-face dark scenes; row 27 grain by seed pair / temporal noise.
- 513f985: row 7 set ink = thin lines at 360 px inside Rick's same-tier p5-p95 (old 5 % cap passed 6.7 % of Rick); contour = outer silhouette only.
- c343e9b + 996e797: row 28 limb freedom (rule 438), leg width normalised to a 200 px head disc. Owner line is N of 28.

## F4 rule 438 over 331: limbs +20 %
Lyon medium shots measured 9-14 px normalised (centre ~11.6). Lyon's cast.py: LW 30->36, walk/run/turn legs 34->41, AW 50->60. Shared copy untouched (permission check); the three-number diff was sent to London, Stockholm, Amsterdam and the Fold thread (coordinator's call).

## F5 first set tests
- Narrow Vieux-Lyon streets (6 m, 5 floors) shade the whole street when the sun crosses the street: the sun runs ALONG the street axis (yaw ~-62 deg, 68 deg elevation).
- World Generated Z in a world shader is a direction (-1..1): map to 0..1 before the sky ramp, else the horizon reads black.
- A solid wall body behind shop glass hid every shop interior; shops are real recesses now. Shop glass is transparent+gloss (refractive glass needs transmission depth 2+).
- Bare PBR set frames read lap1080 ~300-380; Rick's median is 746, and his detail comes from cast ink, props, signage and captions as well as surfaces.
