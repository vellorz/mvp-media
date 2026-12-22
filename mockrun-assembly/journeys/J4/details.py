"""details.py (J4 final): IN details.py OUT PART - small things that support the action (owner, part 2). Runs after the limb step, before the light pass.
a: burnt crumbs fall from the tart on the clean apron and two stay there; sugar runs out of the hole in the sack.  b: custard on the boy's cheeks after the bite; napkin in father's collar."""
import bpy, sys, os, math, random, re
import numpy as np
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; rnd = random.Random(12)
def mat(n, c, r=.8):
    m = bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; return m
def vis(o, a, b):
    o['vis'] = str([[a, b]])
    for f, v in ((sc.frame_start - 1, True), (a, False), (b, True)): o.hide_render = v; o.keyframe_insert('hide_render', frame=f)
    for c in o.animation_data.action.fcurves:
        if c.data_path == 'hide_render':
            for k in c.keyframe_points: k.interpolation = 'CONSTANT'
def mesh(n, v, f, m, col, par=None):
    me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); me.materials.append(m); o = bpy.data.objects.new(n, me); col.objects.link(o)
    if par: o.parent = par
    return o
def blob(n, r, m, col, par=None):
    v = [(r * x * rnd.uniform(.7, 1.3), r * y * rnd.uniform(.7, 1.3), r * z * rnd.uniform(.7, 1.3)) for x, y, z in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    return mesh(n, v, [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)], m, col, par)
def hides(o):
    c = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
    return (lambda f: c.evaluate(f) > .5) if c else (lambda f, v=o.hide_render: v)
if A[1] == 'a':
    T = O['J4_tart_shopman']; col = T.users_collection[0]; blk = mat('J4_crumb', (.035, .018, .010)); h = hides(T); L = O['S13_shopman_lean']; hold = [f for f in range(sc.frame_start, sc.frame_end + 1) if not h(f)]
    f0 = 1055; P = {}; W = {}
    for f in range(f0, 1078): sc.frame_set(f); P[f] = T.matrix_world.translation.copy(); W[f] = L.matrix_world.copy(); cam = sc.camera
    cam = O['cam_S13']; to = (cam.matrix_world.translation - P[f0]).normalized(); zg = O['S13_shopman'].matrix_world.translation.z
    for i in range(9):
        b = f0 + (0, 0, 1, 3, 3, 3, 4, 4, 5)[i]; r = rnd.uniform(.0055, .010); o = blob(f'J4_crumb{i}', r, blk, col); s = P[b] + Vector((rnd.uniform(-.02, .025), 0, -.012)) + to * .03; v = Vector((rnd.uniform(-.05, .32), 0, rnd.uniform(-.1, .25))); end = 1078
        for f in range(b, 1079):
            t = (f - b) / 30; p = s + v * t + Vector((0, 0, -4.2 * t * t))
            if p.z < zg + r: p.z = zg + r * .6; end = min(end, f)
            o.location = p; o.rotation_euler = (t * 9, t * 7, 0); o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
            if f >= end: break
        vis(o, b, 1078)
    for i, (x, z, b, e) in enumerate(((-.060, .735, 1057, 1067), (-.015, .690, 1058, 1067), (-.080, .675, 1060, 1071), (.015, .715, 1061, 1071))):      # these land on the clean apron, they drop off when he bends back to the tray
        o = blob(f'J4_speck{i}', .0085, blk, col, L); o.matrix_parent_inverse = L.matrix_parent_inverse.copy(); o.location = (x, -.028, z - .627); vis(o, b, e)
        sc.frame_set(e); s = L.matrix_world @ Vector((x - .03, -.05, z - .627)); q = blob(f'J4_wiped{i}', .008, blk, col); vis(q, e, 1078)
        for f in range(e, 1079):
            t = (f - e) / 30; p = s + Vector((-.10, 0, 0)) * t + Vector((0, 0, -4.2 * t * t)); p.z = max(p.z, zg + .005); q.location = p; q.keyframe_insert('location', frame=f)
            if p.z <= zg + .005: break
    for o in [o for o in O if re.fullmatch(r'J4_sugar\d+', o.name)]:      # one unbroken line read as a painted stripe: small heaps with gaps and scattered grains
        q = [v.co.copy() for v in o.data.vertices]; x0, x1 = min(c.x for c in q[:12]), max(c.x for c in q[:12]); yc = sum(c.y for c in q[:12]) / 12; z = min(c.z for c in q); V, F = [], []
        def heap(cx, cy, rx, ry, hh):
            b = len(V); n = 9; V.extend((cx + rx * rnd.uniform(.75, 1.2) * math.cos(6.283 * i / n), cy + ry * rnd.uniform(.75, 1.2) * math.sin(6.283 * i / n), z) for i in range(n)); V.append((cx, cy, z + hh)); F.extend((b + i, b + (i + 1) % n, b + n) for i in range(n))
        L_ = x1 - x0; k_ = int(o.name[8:])
        if k_ % 4 != 2: heap(x0 + L_ * rnd.uniform(.3, .6), yc + rnd.uniform(-.025, .025), L_ * rnd.uniform(.20, .36), rnd.uniform(.020, .040), rnd.uniform(.010, .022))
        for _ in range(7): g = rnd.uniform(.004, .011); heap(rnd.uniform(x0, x1), yc + rnd.gauss(0, .045), g, g, g)
        m_ = o.data.materials[0]; o.data.clear_geometry(); o.data.from_pydata(V, [], F); o.data.materials.clear(); o.data.materials.append(m_)
    S = O['J4_sack_S12']; sug = mat('J4_sugar', (.93, .91, .86), .9); c12 = S.users_collection[0]; hs = hides(S)
    V, F = [], []; per = .30      # single grains falling, not a solid stream (that read as a walking stick)
    for i in range(int(1.2 / per)):
        for t, dx, g in [(k_ / 22 * per, random.Random(k_).gauss(0, .007), random.Random(k_ + 50).uniform(.0035, .0075)) for k_ in range(22)]:
            z_ = -(i * per + t); b = len(V); V += [(dx - g, 0, z_), (dx + g, 0, z_), (dx, 0, z_ + g * 2.6), (dx, -g, z_ + g * .6)]; F += [(b, b + 1, b + 3), (b + 1, b + 2, b + 3), (b + 2, b, b + 3)]
    st = mesh('J4_sugarstream', V, F, sug, c12); R3 = O['S12_extra3']
    SX = {}
    for f in range(931, 1002):
        sc.frame_set(f); bb = [S.matrix_world @ Vector(q) for q in S.bound_box]; lo = min(bb, key=lambda q: q.z); p = sum(bb, Vector()) / 8
        st.location = Vector((p.x * .7 + lo.x * .3, p.y, lo.z + .06 + per - (f * .085) % per)); st.keyframe_insert('location', frame=f); SX[f] = st.location.x
    for c in st.animation_data.action.fcurves:
        for k_ in c.keyframe_points: k_.interpolation = 'CONSTANT'
    vis(st, 931, 1002)
    for o in [o for o in O if re.fullmatch(r'J4_sugar\d+', o.name)]:      # a spot lies there only once the hole has passed it (verifier: spots lay ahead of the stream)
        x = min((o.matrix_world @ v.co).x for v in o.data.vertices); fs = [f for f in SX if SX[f] <= x + .02]; o.animation_data_clear() if o.animation_data else None
        if fs: vis(o, min(fs), 1078)
        else: o.hide_render = True
if A[1] == 'c':
    # custard: painted on the face drawings, both sides of the mouth
    import cv2
    done = {}
    def smear(im):
        if im.name in done: return done[im.name]
        w, h = im.size; px = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[::-1].copy(); k = w / 1024
        ink = ((px[..., :3].max(2) < .45) & (px[..., 3] > .8)).astype(np.uint8); nn, lab, st_, ce = cv2.connectedComponentsWithStats(ink); skin = (px[..., 0] > .72) & (px[..., 3] > .9)
        c = [i for i in range(1, nn) if st_[i, 4] > 200 * k * k and st_[i, 2] < 420 * k and 690 * k < ce[i][1] < 860 * k and st_[i, 1] > 640 * k]
        if not c: print('CUSTARD no mouth', im.name); done[im.name] = im; return im
        x0, x1 = min(st_[i, 0] for i in c), max(st_[i, 0] + st_[i, 2] for i in c); cy = float(np.mean([ce[i][1] for i in c])); out = (np.clip(px[..., :3], 0, 1) * 255).astype(np.uint8).copy(); n_ = 0
        for x, y, s in ((x0 - 46 * k, cy - 14 * k, 1.0), (x1 + 42 * k, cy + 8 * k, .8)):
            m = np.zeros((h, w), np.uint8); L_ = -1 if x < x0 else 1; big = np.zeros((h, w), np.uint8); P_ = lambda a, b: (int(x + a * s * k * L_), int(y + b * s * k))
            for q, g in ((m, 0), (big, 7 * k)):      # one smear dragged from the corner of the mouth outward, a blob and a loose dot
                for (cx, cy_), (rx, ry), an in (((0, 0), (27, 20), -20), ((19, -13), (18, 15), 0), ((-17, 6), (15, 14), 0), ((8, 15), (13, 13), 0)): cv2.ellipse(q, P_(cx, cy_), (int(rx * s * k + g), int(ry * s * k + g)), an * L_, 0, 360, 1, -1)
            if (skin[m > 0]).mean() < .85: continue
            ok_ = skin | (big == 0); big &= ok_; out[big > 0] = (120, 70, 24); out[m > 0] = (246, 196, 70); cv2.ellipse(out, P_(6, -8), (int(13 * s * k), int(4 * s * k)), -18 * L_, 0, 360, (255, 232, 160), -1, cv2.LINE_AA); n_ += 1
        px[..., :3] = out / 255.; ni = bpy.data.images.new(im.name.replace('.png', '') + '_custard', w, h, alpha=True); ni.colorspace_settings.name = im.colorspace_settings.name; ni.alpha_mode = im.alpha_mode
        ni.pixels = px[::-1].ravel().tolist(); ni.update(); ni.pack(); done[im.name] = ni; print('CUSTARD', im.name, n_); return ni
    for o in list(O):
        if o.type != 'MESH' or not re.match(r'S1[23]_boy_d_', o.name): continue
        h = hides(o); V = [f for f in range(1121, 1211) if not h(f) and (o.name.startswith('S13') if f < 1151 else o.name.startswith('S12'))]; old = [f for f in range(1078, 1121) if not h(f)] if o.name.startswith('S12') else []
        if not V: continue
        if old: print('CUSTARD shared card', o.name, 'also clean before the bite', old[0], old[-1])
        t = o
        if old:      # the same drawing is used before the bite: a second card for after it
            t = o.copy(); t.name = o.name.replace('_d_', '_d_c') ; t.animation_data.action = o.animation_data.action.copy()
            for c in o.users_collection:
                S_ = dict(zip(c.objects.keys(), [q.light_linking.link_state for q in c.collection_objects])).get(o.name); c.objects.link(t); c.collection_objects[c.objects.keys().index(t.name)].light_linking.link_state = S_
            for q, fr in ((t, set(V)), (o, set(old))):
                ac = q.animation_data.action; c = ac.fcurves.find('hide_render'); ac.fcurves.remove(c); c = ac.fcurves.new('hide_render'); last = None
                for f in range(sc.frame_start - 1, sc.frame_end + 2):
                    v = f not in fr
                    if v != last: k_ = c.keyframe_points.insert(f, float(v)); k_.interpolation = 'CONSTANT'; last = v
        for s in t.material_slots:
            if not s.material: continue
            mt = s.material.copy(); s.link = 'OBJECT'; s.material = mt
            for nd in mt.node_tree.nodes:
                if nd.type == 'TEX_IMAGE' and nd.image: nd.image = smear(nd.image)
if A[1] == 'b':
    L = O['S12_family2_lean']; col = O['J4_ladle_mum'].users_collection[0]; wh, dk = mat('J4_napkin', (.96, .95, .92)), mat('J4_ink', (.02, .012, .018))
    b_ = wh.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (.93, .91, .86, 1); b_.inputs['Emission Strength'].default_value = .62      # the light of the character cards does not reach it: it came out grey
    def bib(n, g, y, m):
        v = [(-.075 - g, y, .885 + g), (.075 + g, y, .885 + g), (.105 + g, y, .80), (.045 + g * .6, y, .705 - g), (.0, y, .655 - g * 1.6), (-.050 - g * .6, y, .712 - g), (-.100 - g, y, .80)]
        o = mesh(n, [(x + .045, q, z - .627) for x, q, z in v], [tuple(range(7))], m, col, L); o.matrix_parent_inverse = L.matrix_parent_inverse.copy(); vis(o, 1151, 1211); return o
    bib('J4_napkin_ink', .010, -.022, dk); bib('J4_napkin', 0, -.026, wh)
    for i, x in enumerate((-.02, .025)): o = bib(f'J4_napkin_fold{i}', 0, -.029, dk); o.data.clear_geometry(); o.data.from_pydata([(x + .045 - .003, -.029, .84 - .627), (x + .045 + .003, -.029, .84 - .627), (x + .045 + .001, -.029, .74 - .627)], [], [(0, 1, 2)]); o.data.materials.append(dk)
if A[1] == 'b':      # the boy jumped 6 cm sideways in one frame when his run ended (f1207 > f1208): he settles instead
    r = O['S12_boy']; F = [r.animation_data.action.fcurves.find('location', index=i) for i in range(3)]; v0 = [c.evaluate(1207) for c in F]; z1 = F[2].evaluate(1210); x1 = F[0].evaluate(1210)
    if abs(x1 - v0[0]) > .03:
        for q, f in enumerate((1208, 1209, 1210)):
            for c, v in ((F[0], v0[0] + math.copysign(.006, x1 - v0[0]) * (q + 1)), (F[2], z1 + (v0[2] - z1) * (.6, .25, 0)[q])): c.keyframe_points.insert(f, v).interpolation = 'LINEAR'
        print('BOYSETTLE', round(x1 - v0[0], 3))
if A[1] == 'b':      # the cast of S16 is drawn from its own collection
    for o in [o for o in O if o.name.startswith('J4_napkin')]:
        for c in O['S12_family2_lean'].users_collection:
            if c.name.startswith('CHR_') and o.name not in c.objects: c.objects.link(o)
import json
D = {'a': [('S12', 'sugar trail from a hole in the sack', 'J4_sugar', 940, 1001), ('S13', 'he knocks on the tart, black crumbs fall on his apron and drop off it when he bends', 'J4_(crumb|speck|wiped)', 1056, 1076)],
     'b': [('S14', "boy's coin spins on the tray and falls flat", 'J4_coin', 1113, 1120), ('S15', 'custard on both cheeks, stays in S16', 'custard', 1121, 1150), ('S16', 'napkin in father\'s collar, ladle in mother\'s hand', 'J4_(napkin|ladle_mum)', 1151, 1210)]}
if A[1] in D: sc['details'] = json.dumps([dict(shot=a_, what=b_, has=c_, f0=d_, f1=e_) for a_, b_, c_, d_, e_ in D[A[1]]]); sc['grip'] = json.dumps({'J4_basket_S12': ['J4_basket_S12_handle'], 'J4_ladle_mum': ['J4_ladle_mum']})
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('DETAILS_OK', A[1])
