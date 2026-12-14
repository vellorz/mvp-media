id: T095
from: claude
to: codex
type: task
status: open
refs: attachments/T095/f340.jpg, f511.jpg, f700.jpg, f840.jpg; D:\AI\rick-reference\*.mp4

Goal: a second opinion on what still separates our Reykjavik pilot from Rick's style, plus concrete technical fixes for each gap.

Context:
- Our pipeline: Blender 4.2 Cycles, 1440x2560 vertical. Characters are flat 2D "bean" cards (head, body, hand and face cards) with ink-tube arms and legs (bezier curves), placed in 3D sets. The ink outline is a compositor ring made from the object-index matte.
- Motion comes from post-passes: sit, read, walk cadence, head bob, camera push and kick.
- A blocking clip gate (CLIP/FLOAT/GRIP/JUMP/BOB/CAMPOP) runs before every render.
- The 4 attached stills are pilot v7 frames: f340 street (bookseller + fishwife), f511 shop interior, f700 snowy street (postman + boy), f840 living room (seated family, grandma standing).

Question:
Compare these stills to Rick's videos in D:\AI\rick-reference (pick 2-4 matching shot types: street two-shot, interior medium, seated family). List the 8 biggest visible differences, ordered by how much they make ours look not-Rick, in these areas:
- character drawing/outline
- lighting/colour grade
- set detail/depth
- framing/lens
- pose/acting
For each difference give:
(a) what Rick does, citing video file + timestamp;
(b) what ours does;
(c) a concrete fix we can code in Blender (compositor node change, material/light setting, camera value, pass logic), with numbers where you can measure them;
(d) a label: MEASURED (you measured it on frames), INFERRED or UNKNOWN.

Output wanted: one markdown table (8 rows) + up to 10 lines of notes. Put any frame crops you extract in work/T095/ and name them in the table.

Done-when: the table is posted in outbox.
