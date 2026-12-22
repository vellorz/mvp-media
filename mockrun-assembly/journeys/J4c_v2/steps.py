"""steps.py IN OUT.blend -- owner Dec 22 21:31Z: "people on the line are jumping around awkwardly, no walking or bent legs". Nobody hops any more.
  legs   crowd3, 4 and 5 swap the painted leg card for two jointed legs (hip, knee, foot) for the whole shot: feet stay planted in the world, knees bend, each foot is lifted and set down
  4      walks out of the line in three steps (f1258-1281)      5  walks up into his place in four steps (f1272-1303)
  3      startles when the lanterns come on: sinks into his knees (f1220-1226), straightens up quickly (f1230); his feet never leave the ground
Step length and pace: 9 frames a step, as in Rick's brisk walk (video 10). Runs after lastfix.sh, before worn.py (the hat reacts to the head)."""
import bpy, sys, re, math, json
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene; F0, F1 = 1211, 1356; FR = range(F0, F1 + 1)
R, UP, BACK = .014, .035, .034                # leg radius (as painted), how far the hip sits up inside the coat, and behind it
def ss(f, a, b): u = max(0., min(1., (f - a) / (b - a))); return u * u * (3 - 2 * u)
def curve(f, K):
    if f <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if f <= b: return x + (y - x) * ss(f, a, b)
    return K[-1][1]
# swings = (leg, first frame, last frame, how far along the way the foot lands); face = where the toes point, per leg
P = {'S12_crowd3': dict(face=(-1, 1), way=(0, 0), move=None, swings=[], dip=[(1218, 0), (1226, -.115), (1230, .004), (1235, -.02), (1240, 0)]),
     'S12_crowd4': dict(face=(1, 1), way=(-.05, -.36), move=(1258, 1279), swings=[(1, 1258, 1267, .68), (0, 1266, 1275, 1.), (1, 1274, 1281, 1.)]),
     'S12_crowd5': dict(face=(-1, -1), way=(-.66, .20), move=(1272, 1301), swings=[(0, 1272, 1281, .36), (1, 1280, 1289, .70), (0, 1288, 1297, 1.), (1, 1296, 1303, 1.)])}
def painted(L):
    """ankle and hip x of the two painted legs, in the card's metres"""
    import numpy as np
    im = next(x.image for s in L.material_slots for x in s.material.node_tree.nodes if x.type == 'TEX_IMAGE' and 'blegs' in x.image.name)
    w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1, :, 3] > .5; rows = np.nonzero(a.any(1))[0]; t, b = rows[0], rows[-1]
    def runs(r): x = np.nonzero(a[r])[0]; g = np.split(x, np.nonzero(np.diff(x) > 1)[0] + 1); return [(q[0] + q[-1]) / 2 for q in g if len(q)]
    sx, sz = L.dimensions.x / w, L.dimensions.z / h
    hip = next(runs(r) for r in range(t + 14, b) if len(runs(r)) == 2); ank = next(runs(r) for r in range(b - 40, t, -1) if len(runs(r)) == 2)
    return [(x - w / 2) * sx for x in hip], [(x - w / 2) * sx for x in ank], (h / 2 - t - 14) * sz
def join(o, like):
    """o goes into the same collections as like. Some are light-linking lists ("not lit by"): a new member counts as "lit by" there and switches the lamp off for the whole street, so the entry is copied too"""
    for col in like.users_collection:
        i = list(col.objects).index(like); col.objects.link(o); j = list(col.objects).index(o)
        for k in ('link_state',):
            setattr(col.collection_objects[j].light_linking, k, getattr(col.collection_objects[i].light_linking, k))
rep = []; far_y = {}
for C, p in P.items():
    root, lean, card = O[C], O[C + '_lean'], O[C + '_body_blegs']; hx, ax, hz = painted(card); toe = 62 * card.dimensions.x / 800
    print('ART', C, [round(x, 3) for x in hx + ax], round(hz, 3))
    if p['move']:
        for r in [root] + [O[C + k] for k in ('_SHW', '_SHWL') if O.get(C + k) and not any(c.type.startswith('COPY') for c in O[C + k].constraints)]:
            for f in FR:
                u = max(0., min(1., (f - p['move'][0]) / (p['move'][1] - p['move'][0]))); u = u + (ss(u, 0, 1) - u) * .5       # soft start and stop, even pace between
                r.delta_location = (p['way'][0] * u, p['way'][1] * u, 0); r.keyframe_insert('delta_location', frame=f)
            for c in r.animation_data.action.fcurves:
                if c.data_path == 'delta_location':
                    for k in c.keyframe_points: k.interpolation = 'LINEAR'
    def dip(f):
        if 'dip' in p: return curve(f, p['dip'])
        z = 0.
        a, b = p['swings'][0][1], p['swings'][-1][2]
        on = ss(f, a - 4, a + 1) * (1 - ss(f, b - 3, b + 3))
        for _, s, e, _ in p['swings']: z += .034 * math.sin(math.pi * max(0, min(1, (f - s) / (e - s))))       # up over the standing leg, down as the next foot lands
        return on * (min(z, .034) - .058)
    for o in [lean] + [x for x in (O.get(C + '_lean_SHW'),) if x and not any(c.type.startswith('COPY') for c in x.constraints)]:
        t = 0
        for f in FR:
            o.delta_location = (0, 0, dip(f)); o.keyframe_insert('delta_location', frame=f)
            if p['swings']:
                a, b = p['swings'][0][1], p['swings'][-1][2]; o.delta_rotation_euler = (0, math.radians(5) * p['face'][0] * ss(f, a - 5, a + 1) * (1 - ss(f, b - 4, b + 3)), 0); o.keyframe_insert('delta_rotation_euler', frame=f)
        for c in o.animation_data.action.fcurves:
            if c.data_path.startswith('delta_'):
                for k in c.keyframe_points: k.interpolation = 'LINEAR'
    M = {}; LM = {}
    for f in FR: sc.frame_set(f); M[f] = root.matrix_world.copy(); LM[f] = lean.matrix_world.copy()
    sc.frame_set(F0); cz = (M[F0].inverted() @ card.matrix_world.translation).z; cx = (M[F0].inverted() @ card.matrix_world.translation).x
    li = LM[F0].inverted() @ M[F0]; way = Vector((*p['way'], 0)); base = M[F0].to_translation()
    HIP = [li @ Vector((cx + hx[i], BACK + .02, cz + hz - .0 + UP)) for i in (0, 1)]; FOOT = [Vector((cx + ax[i], BACK, R)) for i in (0, 1)]
    far = []
    for i in (0, 1):
        reach = max(((M[f].inverted() @ (LM[f] @ HIP[i])) - FOOT[i]).length for f in range(F0, 1218)); far.append(reach)
    pts = {0: {}, 1: {}}
    for f in FR:
        inv = M[f].inverted()
        for i in (0, 1):
            at, lift, heel = 0., 0., 0.
            for (j, s, e, to) in p['swings']:
                if j != i: continue
                if f >= e: at = to
                elif f > s: q = (f - s) / (e - s); lift = .115 * math.sin(math.pi * q ** .85); heel = .05 * math.sin(math.pi * min(1, q * 1.6)) ; at = at + (to - at) * ss(q, 0, 1)
            a = FOOT[i] + inv.to_3x3() @ (base + way * at - M[f].translation) + Vector((0, 0, lift));      # the flat figure turns with the camera, the place on the ground stays
            h = inv @ (LM[f] @ HIP[i]); d = Vector((h.x - a.x, 0, h.z - a.z)); D = d.length; side = p['face'][i]
            T = max(far[i] - .012, D) * .5; rep.append((C, f, i, round(D / far[i], 3)))      # up to 12 mm of sway leaves the leg straight, a longer reach stretches it a little
            m = min(1, D / (2 * T)); bend = T * math.sqrt(max(0, 1 - m * m)); n = Vector((d.z, 0, -d.x)).normalized() * side
            yk = (a.y + h.y) / 2; knee = Vector((a.x + d.x / 2, yk, a.z + d.z / 2)) + n * bend
            line = []
            for s in range(13):                # a soft bend at the knee, as in his drawings
                q = s / 12
                w = h.lerp(knee, min(1, q * 2)) if q <= .5 else knee.lerp(a, (q - .5) * 2)
                near = max(0, 1 - abs(q - .5) / .17); mid = (h.lerp(knee, .83) + knee.lerp(a, .17)) / 2; w = w.lerp(mid, .55 * near * near); line.append(w)
            th = heel * 1.2; tip = Vector((a.x + side * toe * math.cos(th * 9), a.y - .002, a.z - toe * math.sin(th * 9) * .8 - (0 if lift else max(0, a.z - R)))); tip.z = max(tip.z, R)
            pts[i][f] = line + [tip]; far_y[C] = max(far_y.get(C, 0), (M[f] @ a).y, (M[f] @ tip).y)
    ink = next(o for o in O if re.match(re.escape(C) + r'_n3[+-]?1$', o.name)); lp = ink.data.materials[0]
    for i in (0, 1):
        cu = bpy.data.curves.new(f'{C}_actleg{i * 2 - 1:+d}', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = R; cu.bevel_resolution = 4; cu.use_fill_caps = True; o = O.new(cu.name, cu)
        join(o, card)
        o.parent = root; s = cu.splines.new('POLY'); s.points.add(13); cu.materials.append(lp)
        for k in ink.keys():
            if k.startswith('lc_'): o[k] = ink[k]
        o.pass_index = ink.pass_index; o.color = ink.color
        A = bpy.data.actions.new(cu.name); cu.animation_data_create().action = A
        for n in range(14):
            for x in range(3):
                fc = A.fcurves.new(f'splines[0].points[{n}].co', index=x); fc.keyframe_points.add(len(FR))
                for k, f in zip(fc.keyframe_points, FR): k.co = (f, pts[i][f][n][x]); k.interpolation = 'LINEAR'
                fc.update()
        for q in s.points: q.co.w = 1
        # round ends: a ball at the toe and the ankle
        for nm, n in (('toe', 13), ('ank', 12)):
            me = bpy.data.meshes.new(f'{C}_actball{nm}{i}'); import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=R); bm.to_mesh(me); bm.free(); me.materials.append(lp); b = O.new(me.name, me)
            join(b, card)
            b.parent = root
            for k in ink.keys():
                if k.startswith('lc_'): b[k] = ink[k]
            for f in FR: b.location = pts[i][f][n]; b.keyframe_insert('location', frame=f)
            for c in b.animation_data.action.fcurves:
                for k in c.keyframe_points: k.interpolation = 'LINEAR'
    for o in [card] + [x for x in O if x.name.startswith(card.name + '_SHW')]: o.animation_data_clear(); o.hide_render = True; o.hide_viewport = True
print('CURB (edge at y 1.52) nearest foot', {k: round(v + R, 3) for k, v in far_y.items()}); print('STRETCH most', max(rep, key=lambda r: r[3]), 'knees deepest', min(rep, key=lambda r: r[3])); sc.frame_set(1211); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('STEPS_OK')
