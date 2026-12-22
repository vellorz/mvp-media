"""socketcheck.py BLEND.. : hipsocket.py's check for videokit people (same maths, every kind of leg: walking, standing, acting, sitting are ONE tube here).
SOCKET = the top of a visible leg is nearer to the camera than the body card on some frames (a black stub on the coat)."""
import bpy, sys, re, os
from mathutils import Vector
def hid(o):
    c = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
    return (lambda f: c.evaluate(f) > .5) if c else (lambda f, v=o.hide_render: v)
for path in sys.argv[1:]:
    bpy.ops.wm.open_mainfile(filepath=path); O = bpy.data.objects; sc = bpy.context.scene; bad = {}; P = {}; low = 9
    for r in [o.name[:-5] for o in O if o.name.endswith('_root')]:
        T = [(o, hid(o)) for o in O if o.name.startswith(r + '_btop')]; W = [(o, hid(o)) for o in O if re.fullmatch(re.escape(r) + r'_leg[+-]1', o.name)]
        if T and W: P[r] = (T, W)
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); cam = sc.camera.matrix_world.translation
        for n, (T, W) in P.items():
            t = next((o for o, h in T if not h(f)), None)
            if not t: continue
            M = t.matrix_world; MI = M.inverted(); s = M.to_scale().y or 1; sg = -1 if (MI @ cam).y < 0 else 1
            for o, h in W:
                if h(f): continue
                pts = [o.matrix_world @ Vector(p.co[:3]) for p in o.data.splines[0].points]; q = MI @ max((pts[0], pts[-1]), key=lambda v: v.z); y = -sg * q.y * s - o.data.bevel_depth; low = min(low, y)
                if y < .002: bad.setdefault(n, []).append(f)
    print('SOCKET', os.path.basename(path), 'FAIL' if bad else 'OK', len(P), 'people, least %.3f m behind' % low, {n: (len(set(F)), min(F), max(F)) for n, F in bad.items()}, flush=True)
