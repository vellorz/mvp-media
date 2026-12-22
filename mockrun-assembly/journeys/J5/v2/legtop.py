"""legtop.py BLEND: no part of a leg may stand in front of the coat it comes out of (owner Dec 22: leg openings that flash up and vanish). Every frame, every person with _wleg legs. Also: the coat drawing must be one of body.py's (one even bottom)."""
import bpy, sys, os
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); s = bpy.context.scene; O = bpy.data.objects; bad = {}; n = 0
P = [o.name[:-7] for o in O if o.name.endswith('_wleg+1')]
for f in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
    s.frame_set(f)
    for c in P:
        coat = next((o for o in O if o.name.startswith(c + '_btop') and not o.name.endswith('_SHW') and not o.hide_render), None)
        if not coat: continue
        I = coat.matrix_world.inverted()
        for k in ('+1', '-1'):
            w = O[c + '_wleg' + k]
            if w.hide_render: continue
            n += 1; m = I @ w.matrix_world; pts = [m @ p.co.to_3d() for p in w.data.splines[0].points]; q = [pts[0].lerp(pts[1], i / 20.) for i in range(21)]; low = -.5642 * 0 + min(v.co.z for v in coat.data.vertices) + 1.1287 * (1 - .515) * (coat.dimensions.z / coat.dimensions.z)      # bottom of the bean in the drawing
            d = max([w.data.bevel_depth - p.y for p in q if p.z > low] or [-1])
            if d > 0: bad.setdefault((c, k), []).append((f, round(d, 4)))
print('LEGTOP', 'FAIL' if bad else 'OK' if n else 'NOT RUN', n, 'legs seen', {k: (v[0], v[-1], len(v)) for k, v in bad.items()})
