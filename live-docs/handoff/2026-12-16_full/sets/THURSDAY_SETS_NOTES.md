# Sets notes for Thursday's run (sets thread, Dec 16 ~22:40Z)
1. S09/S10 print press scale (capture: lever knob ~1.7 m vs 1.1 m characters; Rick arm reach <= .32 body, AG T206).
   Measured in rvk7r_interior_v3: press sides z 0..1.90, top 1.86-2.04, bed .79-.91, G_leverpivot z 1.70, knob 1.27-1.42 at f560.
   Proposal: scale G_press* + G_lever* + G_leverpivot by ~.65 about the floor (pivot -> ~1.10 m, top ~1.33 m, bed ~.56 m) so the
   knob sits at shoulder height of a 1.1 m bean and the pull stays inside Rick's reach. Needs the motion/capture thread to re-key
   the printer's hand target (h3) on the new handle + clipgate re-run (page/insert paths ride the bed height). Not for tonight.
2. Light (v4/v4b/v4c delivered, DROPINS): interiors now inside Rick's T197 bands; remaining = night still ~.5 stop dark (S20),
   day streets read dark from dark saturated facades + low-res ink, NOT ambient (ambient x2 blew S11).
3. Day sky (AG T213 cobalt->cream, clouds, lavender haze): visible day sky is the WORLD camera ramp + fog cards (W_fog4 covers
   S07 sky), not the *_sky_grad cards; a ramp rewrite of the cards had no visible effect. Thursday: edit world camera ramp
   (Color Ramp in world nodes) + add cloud cards, with stills.
4. Texture: texsoft.py (yzrarr, opt-in) calms the sea (S07 tex 10.4 -> 6.8). rickcheck tex is not a valid gate (gap thread).
5. Dressing density (AG T203: Rick ~12 props/frame, fg edge occluder 78 % vs ours 33 %): extend storyprop/fgdress per shot.
6. v5sets.py (yzrarr d557410c), Thursday candidate, run after v4sets on all blends: 500 set/prop ink hulls off (Rick newest tier has no set ink; AG T218 mailbox outline), falling flakes x.4 (T225 "floating white orbs" 2/33/53 s), day world fill x1.5 (Codex T221; only +.01 p50 on stills: background albedo >= .25 is the real lever). Stills sets/v5sets_day_before_after.jpg (top v4, bottom v5).
   Still open from T225: smooth beige snow mounds, flat yellow window fills, untextured red booth, 3-cone tree + 2D gift decals, blank slabs behind the S27 poster, cloned crates / three identical 1944 charts, desk/hat/boxes blown at 48 s.
7. v5sets c2960726 adds S27 bookcases (V5BOOKS=1): blank brown slabs behind the poster -> filled bookcases. Still sets/v5_S27_bookcases.jpg. Self-contained, S27 only: safe as a single-shot re-render if a slot opens tonight.
8. v5sets 0e7da00a adds V5PLANK (hutred: red booth painted planks, sets/v5_booth_planks.jpg: v4 | v5 | v5 f200). Thursday whole-run only (booth is in S04 + S20).
9. v5sets db30dfbf adds V5WIN (painted facade windows read as lit rooms; S25 before|after, S11 before|after in sets/v5_windows_before_after.jpg). Yellow-painted facades (facR1/facRN1) are skipped by a size guard (guard added after that test; re-check S11/S17 stills on Thursday).
