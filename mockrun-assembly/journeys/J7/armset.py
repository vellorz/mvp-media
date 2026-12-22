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
def shift(char, sd, dfun, f0, f1):
    """add a world offset dfun(f) to a posed arm (hand 1, elbows .70/.36); keeps the bends. The first and last frame should be 0."""
    P = [(O['%s_%s%s' % (char, k, sd)], u) for k, u in (('h3', 1), ('b3b', .70), ('b3', .36))]; rec = []
    for f in range(f0, f1 + 1):
        sc.frame_set(f); d = Vector(dfun(f)); rec += [(o, f, o.delta_location.copy() + o.parent.matrix_world.to_3x3().inverted() @ (d * u)) for o, u in P]
    for o, f, v in rec: o.delta_location = v; o.keyframe_insert('delta_location', frame=f)
def flat(name, polys, rgb, card, at, size, front=-.02, em=.35, rot=0.):
    """flat patch (flour, dough) on a character card: polys in units of size, at = local (x, z) on the card"""
    import math; me = bpy.data.meshes.new(name); V = []; F = []
    for q in polys: F.append(range(len(V), len(V) + len(q))); V += [(size * (x * math.cos(rot) - z * math.sin(rot)), -.0002 * len(F), size * (x * math.sin(rot) + z * math.cos(rot))) for x, z in q]
    me.from_pydata(V, [], [list(x) for x in F]); m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = 1; b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = em; me.materials.append(m)
    o = bpy.data.objects.new(name, me); twin(o, card); o.parent = card.parent; o.matrix_parent_inverse = card.matrix_parent_inverse.copy(); o.matrix_basis = card.matrix_basis @ __import__('mathutils').Matrix.Translation((at[0], front, at[1])); o.visible_shadow = False; return o
def disc2(x, z, rx, rz=None, rot=0., n=20):
    import math; rz = rz or rx; return [(x + rx * math.cos(t) * math.cos(rot) - rz * math.sin(t) * math.sin(rot), z + rx * math.cos(t) * math.sin(rot) + rz * math.sin(t) * math.cos(rot)) for t in (2 * math.pi * i / n for i in range(n))]
HANDPRINT = [disc2(0, 0, .42, .40)] + [disc2(-.36 + .24 * i, .66 + (.10 if i in (1, 2) else 0), .105, .30, (.18, .06, -.06, -.18)[i]) for i in range(4)] + [disc2(.52, .12, .10, .27, -.9)]
def bend(char, sd, path, w):
    """pose with a chosen elbow: path(f) -> (hand, elbow control point); the arm is one smooth curve shoulder > elbow > hand"""
    H, E1, E2, S = (O['%s_%s%s' % (char, k, sd)] for k in ('h3', 'b3', 'b3b', 'ap')); f0, f1 = w.span; rec = []
    for f in range(f0, f1 + 1):
        sc.frame_set(f); k = w(f); t, c = map(Vector, path(f)); s = S.matrix_world.translation.copy()
        for o, u in ((H, 1.), (E1, .36), (E2, .70)):
            q = s * (1 - u) ** 2 + c * 2 * u * (1 - u) + t * u * u; I = o.parent.matrix_world.to_3x3().inverted(); rec.append((o, f, o.delta_location + I @ (q - o.matrix_world.translation) * k))
    for o, f, d in rec: o.delta_location = d; o.keyframe_insert('delta_location', frame=f)
