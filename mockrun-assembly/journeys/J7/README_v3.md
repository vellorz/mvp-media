# S22, S23, S24 version 3 (final): build order
- S22: s22_v3.py -> hipcenter.py (twice, with a fresh hipover.json) -> flat10.py -> finish.py -> feetup.py -> s22_rest.py -> flatz.py -> feetup.py -> embed_inputs.py -> linkfix.py
- S23 (S23_v5): s23_all.sh -> hipsocket.py -> hem_clean.py (both in render/final/tools)
- S24 (S24_v7): s24cam.py -> s24_all.sh runs every other step
- S22 (S22_v5): final_q/S22_final_q.blend (mvp-bridge c3bfddfe) -> s22_v5.py. S23 (S23_v6): s23_all.sh -> hipsocket.py -> hem_clean.py -> s23_v6.py
- S22_v6 = S22_v5 -> s22_v6b.py; S24_v8 = S24_v7 -> s24_faces.py (both redraw a mouth with facepaint.py; the cards keep their old names sigh, dot_sweat, surprise)
