# rick-pop: framing/look metrics, demo pass, and two render gates (Dec 20 2026)
Report + stills: project files research/rick-pop/ (REPORT.md, before_after_vs_rick_street.jpg). No Rick frames in this public repo.
## Gates (run on EVERY blend before ANY render, demos and stills included; exit 1 = do not render)
- `limbcheck.py`  `blender -b X.blend -P limbcheck.py -- --step 1 [--fix --out Y.blend]`
  Every on-screen 2D character must render exactly 1 torso card, 1 leg source (body card legs | body_blegs | wleg curves) and 1 arm per side.
  Found on mt_S05-S07_chain.blend (9j1jvm@6fb8ea19): 227 character-frames FAIL (full body card + btop + blegs + an extra arm card on every frame = 4 legs, 3 arms). --fix keys hide_render per frame from the original animation (body card hidden while a btop shows; arm card hidden while the n3 noodle of that side shows; blegs hidden while wleg shows). After fix: 0 FAIL.
- `coplanar.py`   `blender -b X.blend -P coplanar.py -- [--collection SET_STREET] [--fix --out Y.blend] [--min-area 0.02] [--ignore REGEX] [--all]`
  Faces of different objects with different materials in the same plane (0.1 mm) overlapping >= 0.02 m2. In Cycles the shadow rays get trapped and the face renders BLACK: the Lisbon shop sign band (shop_sign front = shop_lintel front, y 2.45, 0.47 m2). --fix pushes the smaller object 4 mm out along the face normal. Default ignore `^win_hole` (glass flush with walls is dark on purpose).
## Demo pass
- `after.py` (steps legs,cam,fg,light,sky,grade; env SETYAW CAMDIST TILT): Rick framing WITHOUT breaking the 2D rig. The cards, noodle arms, hand cards and walk-leg curves only read correctly from a camera with the shot camera's yaw (looking +Y); a camera turned 3/4 to the rig shows detached hands/legs. So the camera keeps that yaw (low 0.4 m, 18 mm, tilt up) and the SET root is turned around the characters (-62 deg) so the street recedes.
## Metrics
- `lines.py` perspective share (long diagonal lines), `pm.py` sky share, light pattern, highlights, sat p90. Rick #34/#35 bands in REPORT.md.
