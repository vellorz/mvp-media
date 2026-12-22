# J5 version 2: S19-S20 (oven, strong box, three bakers)
J5_v2.blend = finished scenes f1357-1509 (cam_S19 for both), contacts and camera plan embedded. J5_v2.contacts.extra.json = own-view hands and sound times.
Built from J5_draft.blend (9j1jvm a35aa549) by full.sh: build.py > gripfix --front > worn.py (KICK=1.98, hat hops at f1387 and f1483) > shadowfix_j5.py (SF_SHARE=.62). checks.sh runs the shared checks.
- perf.py: acting engine. Perf(char, kind, f0, f1, cam): keyed x, y, yaw, lean, hip, head, face, per-arm poses, walks with planted feet; bake() keys every frame.
- shadowfix_j5.py = track S shadowfix 40c203107 plus tube legs (_wleg curves get shadow twins).
- Do not run limbfix.sh or bl_armrest on this blend: the acting is baked, they would flatten it. Paths in the scripts point to /home/user worktrees.
- Render with cycles.use_light_tree off. Keep the delta rotation on cam_S19 at f1396-1405: it is the whip join.
