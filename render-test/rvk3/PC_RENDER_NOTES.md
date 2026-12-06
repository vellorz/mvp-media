# PC_RENDER_NOTES (render PC lessons, appended 2026-12-05)
- Chain logs: never copy a full render log into the pushed clips folder (render_p.log was 310 MB, GitHub rejected the push; the chain still wrote PUSHED_*.txt). Push a tail only, and write PUSHED only after a successful push.
- Git on the render PC hangs on the system credential helper selector; use GIT_TERMINAL_PROMPT=0, GCM_INTERACTIVE=never and -c credential.helper= -c credential.helper=store.
- Antigravity headless runs can fail with "command permission auto-denied" and still exit 0; the poller relaunches 30 min later. Allow ~45 min per bridge task.
- Rick references (owner Dec 5): arm roots move to the chest/neck on 3/4 and side-on bodies (T010); arms are one stroke with no elbow joint; whole body takes part in a gesture (head lean, leg bend); idle characters bounce slightly on their legs. Owner: this is NOT a rule set, the animator needs creative freedom per action; layered, offset, slightly random secondary motion, not one robotic arm swing.
- Facial hair follows the mouth's face plane (angle and offset), 0-0.05 HH above the mouth (T010).
- Measured files: RICK_HEAD_BODY_MEASURE.md, RICK_HEAD_TRACE.md, RICK_HEAD_TEMPLATE.md/.json, RICK_EXPRESSIONS_ARMS_HEAD_MEASURE.md, RICK_ARM_ROOT_FACIAL_HAIR_MEASURE.md (render-test/rvk3/).
- Owner order Dec 5 2026 23:29Z: every future video copies Rick's characters as exactly as possible (S9 amended, see ADDENDUM_A-2026-12-05a_exact-rick-cast.md, rules 472-477). Renders must use the rebuilt cast (cast.py ca11e2c+); the Dec 4 rvk3b.blend carries the old cast.

- rvk3c preview (Rick cast, 23 scenes, 50 %, 6 spp, RTX 3070 at 170 W): render 00:12:50-01:08:52 CT (56 min, first try, 0 retries), 45 clips (46 MB) in prev_c, chain pushed 4f615fd. Per shot 78-227 s; no crashes. Pull needs no credential workaround through PortableGit with the chain's own retry loop.
