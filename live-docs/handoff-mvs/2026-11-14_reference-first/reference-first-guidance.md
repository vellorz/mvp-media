# Reference-first method (owner, Nov 14 2026)
Rick's reference videos are the SOLE master guide for how our cartoon shorts look and move. The 140 rules are a safety net, not the method. Chicago v21 is the house benchmark for transitions and scene flow, because it is the one built closest to the references.

## Why NYC and Munich went wrong (my analysis)
1. I built them as 3D worlds (a bridge, streets, a meadow) and checked them against the rulebook, not against the reference frames. The references use hand-painted flat backdrops on parallax cards, with 3D only for hero props. A modelled 3D bridge is exactly where the glitching textures, see-through decks, floating lamps and floating animals came from.
2. Both were built in parallel under deadline, from the Chicago code but not with Chicago's shot grammar. Transitions and pacing drifted.
3. QA was technical (black and frozen frames, loudness, edge density, a dropout scan), and those checks passed. Nobody watched the full video in motion next to a reference before Gate 2. Sheets of stills hide floating, texture shimmer and camera paths.
4. The cast generator reused a small set of faces and outfits, and crowds were laid out in rows.
5. The task prompts list the teardowns as "read if needed", 117 rules deep. The reference method got diluted by the checklist.

## The method from now on (rule 141, applies to every video)
A. Before writing shot lists: open the reference teardowns (research/reference-teardown-dragon, research/reference-teardown-bell; private, never published) and Chicago v21. Pick for every planned shot the reference shot it is modelled on, and write that in the shot list ("shot 4 = dragon shot 9: painted backdrop, close-up prop, dissolve on the jar").
B. Build each set the reference way: a painted flat backdrop plus 3D hero props. A big modelled structure (bridge, stadium, street) is only allowed when the reference does the same thing.
C. Every still sheet and the final video get a side-by-side page: our frame next to the matched reference frame (kept private), with a one-line verdict on detail, grounding, faces and lighting.
D. Before Gate 2, watch the full 2K video in motion (ffmpeg contact strips every 3 frames for each shot), not just still sheets. Check grounding, attachment, textures, the camera path and the picture matching the VO.
E. If a shot can't match its reference, redesign it. Don't ship it. Say so in the Gate 2 note.
