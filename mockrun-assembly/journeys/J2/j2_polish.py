"""j2_polish.py : small things a second checker saw in S07-S09 (21:40Z Dec 22).   bpyrun.py -- X.blend j2_polish.py      after j2_button.py, before sleeves_j2.py. Safe to run twice.
1 S07: the fist swings back further between the knocks.  2 the knock puffs come from the fist.  3 a hand holds the edge of the door leaf while it opens.
4 S08-S09: he wipes across both eyes (f666-676); the right tear goes with the hand, then the left one, before he speaks at f676."""
import bpy, math
from mathutils import Vector
O = bpy.data.objects; sc = bpy.context.scene; M, S = 'S06_monk', 'S06_shopman'; A, B = 467, 748
src = open(__file__.replace('j2_polish', 'j2_act2')).read(); ns = dict(math=math, ARM=.372); exec(src[src.index('def elbows('):src.index('keep = []')], ns)
def curves(ch, sd):
    r = {}
    for n in ('h3', 'b3', 'b3b', 'ap'):
        o = O[f'{ch}_{n}{sd}']; r[n] = [o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('location', index=i) or None for i in range(3)]
        r[n + '0'] = list(o.location)
    return r
def arm(ch, sd, H, y=None):                             # H = {frame: (x, z)}: hand and both elbow points, keyed on every frame
    cv = curves(ch, sd); ev = lambda n, i, f: cv[n][i].evaluate(f) if cv[n][i] else cv[n + '0'][i]; prev = 0; P = {f: (ev('ap', 0, f), ev('ap', 2, f)) for f in H}
    for f in sorted(H):
        e1, e2, prev = ns['elbows'](P[f], H[f], sd, prev)
        for n, (a, b) in (('h3', H[f]), ('b3', e1), ('b3b', e2)):
            for i, q in ((0, a), (2, b)): cv[n][i].keyframe_points.insert(f, q).interpolation = 'LINEAR'
def at(ch, sd, f): c = curves(ch, sd)['h3']; return c[0].evaluate(f), c[2].evaluate(f)
E = lambda u: u * u * (3 - 2 * u)
def path(K, f):
    for (a, x), (z, y) in zip(K, K[1:]):
        if a <= f <= z: u = E((f - a) / (z - a)); return tuple(p + (q - p) * u for p, q in zip(x, y))
if not sc.get('j2_polish'):
    # 1 knocks at f538, f542, f546: the way back is a third longer (more, and the fist hides behind the cuff)
    hit = at(M, -1, 542); H = {}
    for f, k in ((536, 1.15), (537, 1.3), (539, 1.25), (540, 1.35), (541, 1.3), (543, 1.25), (544, 1.35), (545, 1.3)): x, z = at(M, -1, f); H[f] = (max(.10, hit[0] + (x - hit[0]) * k), hit[1] + (z - hit[1]) * k)
    arm(M, -1, H)
    # 4 the wipe
    a, z = at(S, 1, 664), at(S, 1, 684); K = [(664, a), (668, (.115, .490)), (670, (.030, .555)), (672, (-.035, .565)), (674, (-.105, .515)), (677, (.075, .440)), (684, z)]
    arm(S, 1, {f: path(K, f) for f in range(664, 685)})
    lau = O[S + '_d_laugh~QL']
    for f in range(672, 676):
        sc.frame_set(f)
        for o in O:
            if o.name.startswith(S + '_d_') and not o.name.endswith('_SHW'):
                h = o is not lau; o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
    for o in O:                                          # the old card comes back only where it was
        if o.name.startswith(S + '_d_') and not o.name.endswith('_SHW') and o.animation_data and o.animation_data.action:
            c = next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None)
            if c:
                for k in c.keyframe_points: k.interpolation = 'CONSTANT'
# 2 puffs at the fist
for n in (538, 542, 546): O['fx_knock_%d' % n].location = (-.055, 0, -.035)
p = O['fx_knock_546']; p.hide_render = False; p.keyframe_insert('hide_render', frame=546); p.hide_render = True; p.keyframe_insert('hide_render', frame=550)
# 3 the hand on the leaf: a mitten round its free edge, wrist going back behind it
for o in [o for o in O if o.name.startswith('J2_doorhand')]: bpy.data.objects.remove(o)
ink = O[M + '_n3-1'].material_slots[0].material; V, F = [], []
def ball(c, r, n=16, m=10):
    k = len(V)
    for i in range(m + 1):
        for j in range(n): t, q = math.pi * i / m, 2 * math.pi * j / n; V.append((c[0] + r[0] * math.sin(t) * math.cos(q), c[1] + r[1] * math.sin(t) * math.sin(q), c[2] + r[2] * math.cos(t)))
    F.extend((k + i * n + j, k + i * n + (j + 1) % n, k + (i + 1) * n + (j + 1) % n, k + (i + 1) * n + j) for i in range(m) for j in range(n))
ball((-.362, -.036, -.34), (.052, .036, .040)); ball((-.388, .010, -.35), (.026, .055, .026))
me = bpy.data.meshes.new('J2_doorhand'); me.from_pydata(V, [], F); me.materials.append(ink); [setattr(q, 'use_smooth', True) for q in me.polygons]; o = bpy.data.objects.new('J2_doorhand', me); [c.objects.link(o) for c in O[S + '_n31'].users_collection]
o.parent = O['shop_doorR']
for f, on, y in ((A, 0, .09), (546, 0, .09), (547, 1, .02), (548, 1, 0), (551, 1, 0), (552, 1, .05), (553, 0, .09)):
    o.location = (0, y, 0); o.hide_render = not on; o.keyframe_insert('location', frame=f); o.keyframe_insert('hide_render', frame=f)
for c in o.animation_data.action.fcurves:
    for k in c.keyframe_points: k.interpolation = 'CONSTANT' if c.data_path == 'hide_render' else 'LINEAR'
sc['j2_polish'] = 1; print('POLISH_OK'); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
