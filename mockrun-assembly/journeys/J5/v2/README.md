# J5 version 2: S19-S20 (oven, strong box, three bakers)
J5_v2.blend = finished scenes f1357-1509 (cam_S19 for both), contacts and camera plan embedded. J5_v2.contacts.extra.json = own-view hands and sound times.
Built from J5_draft.blend (9j1jvm a35aa549) by full.sh: build.py > gripfix --front > worn.py (KICK=1.98, hat hops at f1387 and f1488) > shadowfix_j5.py (SF_SHARE=.62). checks.sh runs the shared checks.
- perf.py: acting engine. Perf(char, kind, f0, f1, cam): keyed x, y, yaw, lean, hip, head, face, per-arm poses, walks with planted feet; bake() keys every frame.
- shadowfix_j5.py = track S shadowfix 40c203107 plus tube legs (_wleg curves get shadow twins).
- Do not run limbfix.sh or bl_armrest on this blend: the acting is baked, they would flatten it. Paths in the scripts point to /home/user worktrees.
- Render with cycles.use_light_tree off. Keep the delta rotation on cam_S19 at f1396-1405: it is the whip join.

## Final version (Dec 22)
- soot.py paints soot on the face cards: full (S19 f1387-1398) and two leftover smudges (S20). Key on a neck cord (S20_cord_*), goes behind the apron f1467-1470 (S20_bibflap hides it).
- Own-eyes view f1408-1461 (54 frames); push and pull on the lock at most 2.3 % a frame, measured on the box front. camzoom.py leaves the box out because it moves, so its numbers for f1417-1461 are wrong.
- build.py end: pans, lantern, sacks spaced, floating dust off, one ink colour in the faces, details named for planneeds.py. full.sh embeds the contacts and camera plan and writes J5_v2.blend.
- Leg openings (owner, Dec 22 20:47Z): the hip joint sits behind the coat (perf.py, y .034), hem_clean.py cleans the body cards, hipsocket.py --check and legtop.py test it (legtop fails the build at fdf4bf7f, passes this one).
- recipe_monk.png = the drawing on the monk's recipe in J1 (tart, border, lines), with thumbprint and custard stain; its colour is keyed because the lantern bleaches light paper in the own-eyes view.
- A black burst (S19_sootpuff*, f1383-1390) leaves the oven and covers his face while it turns sooty.
- Own view: the right hand leaves the picture f1436-1437 and comes back with the key; key in 1440-1442, turn 1442-1446, out 1449. The room door stands open into the room (168 degrees, turns unseen f1430-1440). Faces with a big painted mouth (hmm_curly, proud) are not used on bakers: they read as a moustache.
