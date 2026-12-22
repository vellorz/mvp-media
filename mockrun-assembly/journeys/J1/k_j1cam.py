"""J1 (S01-S05), last camera step after travel.py: closer on the soldier at the second monastery (f215-260), and the pull-back of f187-215
ends nearer, so the two soldiers walking off stay readable. usage: python -I j1cam.py IN.blend OUT.blend"""
import bpy, math, sys
END = 200          # the f201 pull-back slows into the view it had at f200 instead of going on to f214


def apply():
    sc = bpy.context.scene; cams = [o for o in bpy.data.objects if o.name.startswith("cam_S0")]; P = {}
    for f in range(180, 215): sc.frame_set(f); P[f] = [(c, c.location.copy(), c.rotation_euler.copy(), c.data.lens) for c in cams]
    def put(c, f, loc, rot, lens):
        c.location, c.rotation_euler, c.data.lens = loc, rot, lens
        c.keyframe_insert("location", frame=f); c.keyframe_insert("rotation_euler", frame=f); c.data.keyframe_insert("lens", frame=f)
    for f in range(187, 215):
        u = (f - 187) / 27; t = 187 + (END - 187) * (1 - (1 - u) ** 1.6); a = int(t); k = t - a
        for (c, l0, r0, n0), (_, l1, r1, n1) in zip(P[a], P[min(214, a + 1)]):
            put(c, f, l0.lerp(l1, k), [x + (y - x) * k for x, y in zip(r0, r1)], n0 + (n1 - n0) * k)
    for f in range(215, 261):
        u = (f - 215) / 45
        for c in cams: put(c, f, (0.79, -405.03, 1.36), (math.pi / 2, 0, math.radians(18.3)), 45 * (1 + .03 * u))

    # S04: he grows on "one thing in his head" (three beats before it hold one size), and is back at the old size for the f401 move
    N = {}
    for f in range(352, 402): sc.frame_set(f); N[f] = [c.data.lens for c in cams]
    e = lambda a, b, f: (lambda u: u * u * (3 - 2 * u))(max(0.0, min(1.0, (f - a) / (b - a))))
    for f in N:
        for c, n in zip(cams, N[f]): c.data.lens = n * (1 + .3 * (e(352, 370, f) - e(382, 401, f))); c.data.keyframe_insert("lens", frame=f)


if __name__ == "__main__":
    bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); apply(); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2])
