# videokit: one rig and one set kit for a new video (Dec 22 mock run)
- `rig.py` characters (cards + tubes), painted light, hats with spring, camera, render settings. `sets.py` props and buildings. `timing.py` frame of every spoken word. `mkcards.py` draws hats and recoloured bodies.
- Needs the character library (env CHARFIX = charfix folder of branch claude/project-thread-8lsacm) and the set kit (env SETKIT = mockrun-sets of claude/project-thread-occupu).
- One python file per scene group in `scenes/`; run with bpy 4.2 (`python scenes/j1.py still 40 90` or `render 0 300`).
