# Change report for the next render (2026-11-26): kinetic camera, joins, SFX
Read with rules 384-396 and RENDER_SPEC_v1.6. Applies to every next build (Sunday Nov 29 run onward).
1. Shot list gets three new columns: camera class (drift / push / pull / whip / crane / follow / portal), peak px/f target, and state-change time. Median gap between state changes <=3.5 s, none over 4 s.
2. Hook: 0-1.5 s tight on the absurd prop; >=40 px/f crane-out or whip by 2.5 s.
3. At least one whip, crane dive or object-follow every 15 s; 12-25 % of frames >=20 px/f overall (floor 8 %).
4. 40-55 % of beats as uncut moves across one 3D stage; build sets wide enough for a whip between two zones.
5. Dissolves default 10 f (5-15), both sides moving; 2+ portals or foreground wipes per 60 s; hard cuts free.
6. Whooshes on every fast move, peak 20-180 ms BEFORE peak camera speed; dissolve pops +15 to +200 ms after the join; impacts 0-2 f after contact. Bed stays smooth (owner brief) until he decides on dips.
7. Before Gate 2: render/kineticcheck.py on the small preview, line in the handoff; eye-pass question 14. Every isolated frame jump is a planned cut or gets fixed.
Unchanged and winning over anything above: rules 306 (no double push across a join), 372 (nothing through anything), 377 (smooth boat camera), 365 (one render per video).
