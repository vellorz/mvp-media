"""armset.py: put one FK arm of a finished blend on world targets for a span, whole arm (hand, two elbow hooks), without a rebuild."""
import bpy
from mathutils import Vector
O = bpy.data.objects; sc = bpy.context.scene
def e(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def pose(char, sd, path, w, sag=.045):
    """path(f) -> world hand target; w(f) -> 0..1 weight over the old motion, for the frames in w.span"""
    H, E1, E2, S = (O['%s_%s%s' % (char, k, sd)] for k in ('h3', 'b3', 'b3b', 'ap')); f0, f1 = w.span; rec = []
    for o in (H, E1, E2): o.delta_location = (0, 0, 0)
    for f in range(f0, f1 + 1):
        sc.frame_set(f); k = w(f); t = Vector(path(f)); s = S.matrix_world.translation.copy()
        for o, u, z in ((H, 1, 0), (E1, .36, -sag), (E2, .70, -sag * .9)):
            q = s.lerp(t, u) + Vector((0, 0, z)); d = (o.parent.matrix_world.inverted() @ q - o.parent.matrix_world.inverted() @ o.matrix_world.translation) * k; rec.append((o, f, d))
    for o, f, d in rec: o.delta_location = d; o.keyframe_insert('delta_location', frame=f)
class W:
    def __init__(s, f0, u, f1, d): s.span = (f0, f1); s.f0, s.u, s.f1, s.d = f0, u, f1, d
    def __call__(s, f): return (e((f - s.f0) / s.u) if s.u else 1.) * (1 - e((f - s.f1 + s.d) / s.d) if s.d else 1.)
def twin(new, like):
    """same collections and the same light-link state as a neighbour object"""
    for c in like.users_collection:
        if new.name not in c.objects: c.objects.link(new)
        L = {x.name: c.collection_objects[i].light_linking for i, x in enumerate(c.objects)}; L[new.name].link_state = L[like.name].link_state
    for k in list(like.keys()):
        if k.startswith(('lc_', 'loc_')): new[k] = like[k]
