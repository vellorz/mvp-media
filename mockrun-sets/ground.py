"""ground.py BLEND X Y [X Y ...] [frame=N] -- height of the floor under a point, in any set (owner note 34: feet on curb and street).

As a module: `import ground; z, name = ground.at(scene, x, y)`. Looks straight down from TOP and ignores people, shadow twins and
effects, so it returns the surface a foot at (x, y) has to stand on.

Street sets (RIVER, QUEUE_DAY, QUEUE_DUSK, NOW), the same all along x:
    street      y < 1.52          z 0.00
    curb        y 1.52 .. 1.69    z 0.12   (rounded 1 cm at both edges)
    pavement    y 1.69 .. 2.10    z 0.08
    shop step   y 2.10 .. 2.58    z 0.12   (only in front of the green door)
A person with one foot up: put that foot at y >= 1.55, the other at y <= 1.48, and give the feet z 0.12 and 0.00.
"""
import bpy, sys
from mathutils import Vector

TOP = 1.0

def at(sc, x, y, top=TOP):
    dg = bpy.context.evaluated_depsgraph_get(); p = Vector((x, y, top))
    for _ in range(80):
        ok, hit, _n, _i, ob, _m = sc.ray_cast(dg, p, Vector((0, 0, -1)), distance=top + 2.0)
        if not ok: return None, None
        o = ob.original
        if not (any(c.name.startswith(('CHR_', 'SHC_')) for c in o.users_collection) or o.name.startswith(('fx', 'SF_')) or o.hide_render or not o.visible_camera):
            return hit.z, o.name
        p = hit - Vector((0, 0, 0.002))
    return None, None

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--']; fr = [x for x in a if x.startswith('frame=')]; v = [float(x) for x in a[1:] if '=' not in x]
    bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene
    if fr: sc.frame_set(int(fr[0][6:]))
    for x, y in zip(v[::2], v[1::2]): z, n = at(sc, x, y); print('GROUND x %.2f y %.2f' % (x, y), 'z', None if z is None else round(z, 3), n)
    sys.stdout.flush()
