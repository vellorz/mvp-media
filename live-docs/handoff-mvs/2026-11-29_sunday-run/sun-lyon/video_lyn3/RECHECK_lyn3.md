# RECHECK lyn3 (fresh verifier, lyn3_small.mp4, 1890 f @30fps)

Method: every frame in the ranges below extracted and viewed as contact sheets (step 1-3) plus enlarged single frames; per-frame mean luma and frame-to-frame diff computed for the whole film.

## CRITICAL (render-level, a viewer will notice)
- **S16 f957-1000**: camera sits at cobble level with a kerb/quay-wall edge right against the lens; a dark wedge covers 40-70% of frame, growing to ~70% black at f998-1000 (f1000 mean luma 30/255). Sky is bright white daylight while caption reads "December night". Looks like a camera inside/against geometry.
- **S16 f1001-1068**: frozen camera (frame diff ~0 for 67 frames), no tilt up. Frame mostly black (mean luma ~40), two dark facades flanking a blue/pink sky strip, a black spike-shaped object in the foreground bottom-centre. Not a readable night street shot.
- **S18 f1156-1165**: crane still skims roof planes; at f1160-1165 a large lit gable/wall and roof surface fill the lower-centre frame at point-blank range (camera grazing the building). f1125-1140 also opens with the facade filling the whole frame, very close.
- **S18 f1166-1224**: hard cut mid-move to an unrelated, fully static shot (diff 0 for ~58 frames): quay wall, two trees, river, two large inverted yellow/purple triangles hanging from the top edge with no visible line. Pull-back never resolves; ~2 s slideshow.

## Fix status
1. S16 f957-1068: **NOT FIXED.** Faults above. Cut f1000/1001 is a hard cut from a near-black frame (f1000) to a dark static frame. No broken pixels, but f998-1000 are close to black.
2. S18 f1125-1225: **NOT FIXED.** Grazing f1156-1165 (worst f1163-1165). Plus the static cut at f1166.
3. S05b f300-345: **FIXED.** SEPTEMBER page tilts off f308-314, falls f314-326 and slides out at the bottom edge by f330. No pop. Nit: a corner sliver stays on the bottom edge f330-344.
4. S15 f900-957: **MOSTLY FIXED.** The halves fall from the MC's hand height f912-918 and land, then rest f920-957. Nit: no intact programme is held beforehand. A thin sheet appears edge-on at the hands at f912 (minor pop-in source).
5. S01 f0-60 / S05 f245-300: **OK.** No black or broken frames. The S01 descent clears the walls. S05 cross-dissolve at f260 is clean.

## QUESTIONS.md (changed ranges only)
1. Pass-through: YES in S16 f957-1000 (camera against kerb/wall) and S18 f1156-1165 (camera grazing roof/gable). S15 f899-935: the right character's outstretched arm crosses into the MC's torso (nit).
2. Feet planted: yes (S01, S05, S15).
3. Travelling steps: no travelling characters in these ranges.
4. Held objects nameable: the S15 programme halves are readable ("PROGRAMME") once on the ground. In hand (f912) it is only an edge-on sliver.
5. Tool use: n/a.
6. Structures: OK, apart from the camera intersections.
7. Camera smooth: S18 f1140-1165 is fast with large diffs (26-36). It is smooth but not clear of geometry. S16 second half is locked off.
8. One shadow: OK in S05/S15.
9. Hung objects: S18 f1166-1224 triangles hang from the top edge with no visible line. S01/S15 bunting is on lines.
10. Garment flicker: none seen.
11. Falling objects source/landing: the calendar page has both (exits frame). The programme halves land, with a weak source (f912).
12. Desk: the S05 archbishop stands beside the desk, not at it. OK.
13. Optical tools: n/a.
14. Slideshow >4 s: no single static stretch >4 s in these ranges. S16 f1001-1068 is static for 2.2 s and S18 f1166-1224 for 1.9 s, back to back with the S17 shot between them. kineticcheck.py was not run, because it is not in the eyepass dir.

## Minor nits
- S05b f330-344: page corner lingers on the bottom edge.
- S15 f912: the programme sheet appears without being held first.
- S16 lighting is daytime while the narration says night.
