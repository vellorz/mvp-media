# lyn2: Lyon camera fixes, partial PC re-render (Dec 3 2026)

The finished lyn1 video failed flashcheck. A camera scan of every frame found three camera paths passing through set geometry:
- S01 f39-41: the crane dive went through the hilltop parapet (F_wall), giving 3 dark frames at 1.3 s.
- S05 f257-277: the camera started inside the study's left wall (R_left), giving 14 black frames at 8.6-9.1 s.
- S18 f1145-1155: the crane pull-back flew through house W_S1's front wall and roof.

`fix_lyn2.py` re-keys only those three cameras on the lyn1 blend (sha 145a4a6e...): S01 crosses the parapet at z >= 1.2, S05 sits 0.35 m closer (inside the room), and S18 cranes up in front of the house before pulling back over the roof. A camera scan on the fixed blend is clean for all three shots.

The PC runs `chain_lyn2.bat` (one detached chain, waits on GPU_FREE_ams3.txt). It builds lyn2.blend from D:\AI\MVP-render\lyn1\lyn.blend, renders S01, S05 and S18 with the lyn1 pcrender.py (same settings, plus dissolve handles), encodes, and pushes the clips to render-test/lyn2/clips/ with PortableGit. It writes GPU_FREE_lyn2.txt at the end. Masks for these shots are rendered in the cloud.
