# G95 GROUPS and crowds (Rick, 30 fps + earlier notes)
Dec 7 2026 ~12:12Z. Bursts /root/g61/gp95 (g05 = #05 58.5 laughing regulars; g05c = head crop; g08 = #08 25.3 bench elders, not read; g02 = #02 8.0 guards, not read). Earlier group traces: G78 startle stagger, G80 turn stagger, G88 #09 bystanders, G94 listeners. Catalog: #08 24-27 "small head turns, bodies still", #05 22-23.5 "one leans forward, back", #06 52.5 crowd ring.

## #05 58.5-60.0 "...is still LAUGHING, the wire starts" (4 regulars, two-row group)
- All four hold LAUGH faces (eyes closed, open mouths) for the whole 1.5 s. Bodies stay still, and the camera pushes in slowly.
- Each head BOBS on its own: the back man (flat cap) and the right man (bowler) bob up and down every ~4-6 f, out of phase with each other. The front two barely move. It is head-only motion on ones, with the faces fixed.
- On "starts" (59.97) ONE member breaks off: the right man's head moves and his face changes (59.87-59.97, from -3 f). The others keep laughing.

## Group grammar (with G78/G80/G88/G94 and catalog)
1. A group shares ONE state (laughing, startled, listening) and keeps one face type, held.
2. Individual life comes from head-only motion: bobs out of phase for laughter, small head turns for watchers (#08). Bodies stay still.
3. When the group reacts together, members are staggered 2-5 f (startle 3-4 f, turns 2-5 f). Nobody moves on the same frame.
4. One member breaks off on the next beat word (-3..0 f) to carry the story; the rest stay in the group state.
5. Bystanders in a reveal (pull-back) give side-eye looks at the main action, with face swaps only (G88 #09).
6. Crowds in wide shots are tiny and static (#10 line, #06 ring); only the featured member moves.

## Ours vs Rick
- motion_combos has laugh_bob and laugh_lean_back (MEASURED), but they are single-character; no group helper phases members apart. Our earlier group shots used the same combo on the same frame for several characters, or lib.alive drift (now off under RULE608).
- GAP: a group(state, members, stagger 2-5 f, bob phase offsets, breakaway member on word) helper. It fits next to plan92 (planner) as group_plan. Candidate PS10.

## Code (12:14Z): plan92/groupplan.py (tkrtgf 2a9bcbd): group_plan(members, state, f_react, breakaway) gives laugh bobs with 4-6 f periods (one member in three stays still), a 3-4 f startle stagger, small head turns for watchers, and a breakaway at word -3..0 f.
