"""skirt.py - long skirt like Rick's on a videokit person in a finished scene file. (Q, Dec 23)

usage: python3.11 -I skirt.py IN.blend OUT.blend WHO=R,G,B[:long|knee|lap] [WHO=...]        WHO = the name in front of _lean (vc)
       python3.11 -I skirt.py IN.blend --list

Rick's (widow, neighbour, old lady): a plain cone tucked BEHIND the bottom of the bean, about as tall as the bean, hem a quarter wider than the body,
two or three straight folds, one side darker, a hand's breadth of nothing else. Long: the hem is at the ground and legs and feet are taken away (the widow's never show), the walk is told by
the hem that lags behind and swings back past the middle once. Knee: legs show below it.
lap: for somebody who SITS seen from the side or three-quarter (the widow in her rocking chair): flat over the thighs, a fold at the knee, straight down
to the feet, which stay. It follows hips, knees and feet on every frame. Sitting seen from the front has no
skirt yet (long would hang behind the stool): turn the person or put a table in front. Long refuses people whose hips drop, but can't see a high stool."""
import os, re, sys, math, tempfile


def draw(path, col, knee):
    import numpy as np, cv2
    W, H = 1800, 2000; ink = (44, 30, 38); im = np.zeros((H, W, 4), np.uint8); im[..., :3] = ink[::-1]; top = (W * .19, W * .81); edge = (28, W - 28)
    X = lambda u, v: top[0] + (top[1] - top[0]) * u + ((edge[0] + (edge[1] - edge[0]) * u) - (top[0] + (top[1] - top[0]) * u)) * v
    Y = lambda u, v: H * .955 * v + (52 * (1 - (2 * u - 1) ** 2) if v > .9 else 0) + 14
    def fill(Q, c): cv2.fillPoly(im, [np.int32([np.round(Q)])], (*map(int, c[::-1]), 255), cv2.LINE_8)
    def line(Q, w): cv2.polylines(im, [np.int32([np.round(Q)])], False, (*ink[::-1], 255), w, cv2.LINE_8)
    n = 24; hemline = [(X(u / n, 1), Y(u / n, 1)) for u in range(n + 1)]; P = [(X(0, 0), Y(0, 0))] + hemline + [(X(1, 0), Y(1, 0))]; k = lambda q: tuple(c * q for c in col)
    fill(P, col); fill([(X(.74, 0), Y(0, 0)), (X(1, 0), Y(0, 0)), (X(1, 1), Y(1, 1)), (X(.74, 1), Y(.74, 1))], k(.74)); fill([(X(.10, 0), 14), (X(.17, 0), 14), (X(.19, 1), Y(.19, 1)), (X(.08, 1), Y(.08, 1))], tuple(c + (255 - c) * .14 for c in col)); fill(hemline + [(x, y - 108) for x, y in hemline[::-1]], k(.60))
    for u, w in ((.74, 22), (.36, 16), (.55, 16)): line([(X(u, 0 if u > .7 else .22), Y(u, 0 if u > .7 else .22)), (X(u, 1), Y(u, 1))], w)
    line(P + [P[0]], 52); cv2.imwrite(path, cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA))


def lap(n, col, s, bpy, Vector):
    from mathutils import Matrix; import numpy as np, cv2
    root, sh = bpy.data.objects[n + '_root'], bpy.data.objects[n + '_SHb']; cards = [o for o in bpy.data.objects if o.name.startswith(n + '_btop')]; legs = [bpy.data.objects[n + '_leg' + k] for k in ('+1', '-1')]; feet = [o for o in bpy.data.objects if re.fullmatch(re.escape(n) + r'_foot[+-]1', o.name)]; R = []; up = Vector((0, 0, 1))
    for f in range(s.frame_start - 1, s.frame_end + 2):
        s.frame_set(f); on = [o for o in cards if not o.hide_render]; M = sh.matrix_world; X = (on[0].matrix_world if on else M).col[0].to_3d(); X.z = 0; X.normalize(); P = M.translation - M.col[2].to_3d().normalized() * (sh.dimensions.z / 2)
        Q = [[l.matrix_world @ p.co.to_3d() for p in l.data.splines[0].points] for l in legs]; mean = lambda i: (Q[0][i] + Q[1][i]) / 2; q = lambda v: ((v - P).dot(X), v.z - P.z); sp = lambda i: abs((Q[0][i] - Q[1][i]).dot(X)) / 2; R.append((f, bool(on), P, X, q(mean(2)), q(mean(4)), sp(2), sp(4)))
    V = [r for r in R if r[1]]
    if not V: return 'is never seen'
    k = sorted(r[4][0] for r in V)[len(V) // 2]
    if abs(k) < .05: return 'sits facing us: no skirt for that yet, turn the person'
    d = 1 if k > 0 else -1; w = max(r[1] for r in [(0, sh.dimensions.x)]) * 1.5; a = lambda p, x, z: (p, d * x * w, z * w)
    O = [a('P', -.42, .16), a('P', .30, .20), a('K', -.10, .36), a('K', .20, .24), a('K', .30, -.02), a('F', .42, -.18), a('F', .08, -.26), a('F', -.42, -.20), a('K', -.42, -.40), a('P', -.10, -.24), a('P', -.44, -.10)]; N = len(O); n_ = 6
    C = []                                                    # every outline point = share of hips, knees, feet + a fixed step: stays linear, so shape keys can move it
    vec = [np.array([p == 'P', p == 'K', p == 'F', x, z], float) for p, x, z in O]
    for i in range(N):
        p0, p1, p2, p3 = (vec[(i + j) % N] for j in (-1, 0, 1, 2)); m1, m2 = (p2 - p0) * .28, (p3 - p1) * .28
        for j in range(n_): t = j / n_; C.append((2 * t ** 3 - 3 * t * t + 1) * p1 + (t ** 3 - 2 * t * t + t) * m1 + (3 * t * t - 2 * t ** 3) * p2 + (t ** 3 - t * t) * m2)
    med = lambda i, j: sorted(r[i][j] for r in V)[len(V) // 2]; K0, F0 = (med(4, 0), med(4, 1)), (med(5, 0), med(5, 1)); pos = lambda c: (c[1] * K0[0] + c[2] * F0[0] + c[3], c[1] * K0[1] + c[2] * F0[1] + c[4]); L = len(C); G = [np.array(pos(c)) for c in C]; ar = sum(G[i][0] * G[(i + 1) % L][1] - G[(i + 1) % L][0] * G[i][1] for i in range(L)); out = []
    for i in range(L): t = G[(i + 1) % L] - G[i - 1]; t = t / (np.hypot(*t) + 1e-9); nn = np.array([t[1], -t[0]]) * (1 if ar > 0 else -1); c = C[i].copy(); c[3:] += nn * .0075; out.append(c); c = C[i].copy(); c[3:] -= nn * .0075; out.append(c)
    mix = lambda u, *q: sum(x * y for x, y in zip(u, q)); E = lambda i: C[(i * n_) % L]; verts, faces, tile = list(C), [tuple(range(L))], [0]; b = len(verts); verts += out
    for i in range(L): j = (i + 1) % L; faces.append((b + 2 * i, b + 2 * j, b + 2 * j + 1, b + 2 * i + 1)); tile.append(3)
    shin = [C[i] for i in range(4 * n_, 7 * n_ + 1)]; fold = E(3) * .55 + E(8) * .45; low = E(6) * .45 + E(7) * .55; b = len(verts); verts += [E(3) * .98 + fold * .02, fold, low, E(6) * .5 + E(5) * .5, E(4)]; faces.append(tuple(range(b, b + 5))); tile.append(1)           # darker front of the shins
    def stroke(p, q, h=.0035): i = len(verts); e = np.array(pos(q)) - np.array(pos(p)); e = np.array([e[1], -e[0]]) / (np.hypot(*e) + 1e-9) * h; o_ = np.array([0, 0, 0, *e]); verts.extend([p + o_, q + o_ * .6, q - o_ * .6, p - o_]); faces.append((i, i + 1, i + 2, i + 3)); tile.append(3)
    stroke(E(3) * .9 + fold * .1, fold); stroke(fold, low); stroke(E(2) * .7 + E(8) * .3, E(1) * .55 + E(9) * .45); stroke(fold * .5 + E(8) * .5, low * .45 + E(7) * .55)
    lay = {0: 0, 1: -.0004, 3: -.0008}; me = bpy.data.meshes.new(n + '_skirt'); depth = [0.0] * len(verts)
    for fc, t in zip(faces, tile):
        for i in fc: depth[i] = lay[t]
    me.from_pydata([(pos(c)[0], y, pos(c)[1]) for c, y in zip(verts, depth)], [], faces); uv = me.uv_layers.new()
    for p, t in zip(me.polygons, tile):
        for li in p.loop_indices: uv.data[li].uv = (t / 4 + .125, .5)
    png = os.path.join(tempfile.mkdtemp(), n + '_lap.png'); A = np.full((32, 128, 4), 255, np.uint8)
    for i, c in enumerate((col, [x * .74 for x in col], col, (44, 30, 38))): A[:, i * 32:i * 32 + 32, :3] = [int(x) for x in c][::-1]
    cv2.imwrite(png, A); o = bpy.data.objects.new(n + '_skirt', me); cards[0].users_collection[0].objects.link(o); o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; m = cards[0].data.materials[0].copy(); m.name = n + '_skirt'; im = bpy.data.images.load(png); im.pack(); tx = [x for x in m.node_tree.nodes if x.type == 'TEX_IMAGE'][0]; im.colorspace_settings.name = tx.image.colorspace_settings.name; im.alpha_mode = tx.image.alpha_mode; tx.image = im; me.materials.append(m)
    o.shape_key_add(name='Basis'); S = {}
    for key, part, ax in (('kx', 1, 0), ('kz', 1, 2), ('fx', 2, 0), ('fz', 2, 2)):
        S[key] = o.shape_key_add(name=key); S[key].slider_min, S[key].slider_max = -2, 2
        for i, c in enumerate(verts): S[key].data[i].co[ax] += c[part]
    o.rotation_mode = 'QUATERNION'; pq = None
    for f, seen, P, X, K, F, *_ in R:
        q = Matrix((X, up.cross(X), up)).transposed().to_quaternion(); q = -q if pq and pq.dot(q) < 0 else q; pq = q; away = P - s.camera.matrix_world.translation; away.z = 0; o.location = P + away.normalized() * .004; o.rotation_quaternion = q; o.hide_render = not seen
        for key, v in (('kx', K[0] - K0[0]), ('kz', K[1] - K0[1]), ('fx', F[0] - F0[0]), ('fz', F[1] - F0[1])): S[key].value = v; S[key].keyframe_insert('value', frame=f)
        for p in ('location', 'rotation_quaternion', 'hide_render'): o.keyframe_insert(p, frame=f)
    for l in legs:
        for c in [c for c in (l.animation_data.action.fcurves if l.animation_data and l.animation_data.action else []) if c.data_path == 'hide_render']: l.animation_data.action.fcurves.remove(c)
        l.hide_render = True
    print(f'{n}: lap skirt, knees {abs(k):.2f} in front of the hips'); return ''


def main(a):
    import bpy; from mathutils import Vector
    bpy.ops.wm.open_mainfile(filepath=a[0]); s = bpy.context.scene; who = sorted({o.name[:-5] for o in bpy.data.objects if o.name.endswith('_lean')})
    if a[1] == '--list': print('people:', ', '.join(who)); return 0
    A, Z = s.frame_start, s.frame_end; bad = 0
    for spec in a[2:]:
        n, r = spec.split('='); c, _, kind = r.partition(':'); col = tuple(int(x) for x in c.split(',')); knee = kind == 'knee'
        if n not in who: print('SKIRT FAIL nobody called', n); bad += 1; continue
        if kind == 'lap':
            e = lap(n, col, s, bpy, Vector)
            if e: print('SKIRT FAIL', n, e); bad += 1
            continue
        root, sh = bpy.data.objects[n + '_root'], bpy.data.objects[n + '_SHb']; cards = [o for o in bpy.data.objects if o.name.startswith(n + '_btop')]; R = []
        for f in range(A - 1, Z + 2):
            s.frame_set(f); on = [o for o in cards if not o.hide_render]; M = sh.matrix_world; h = sh.dimensions.z / 2 or .11; k = on[0].matrix_world if on else M; R.append((f, bool(on), M.translation.copy() - (M.col[2].to_3d().normalized() * h), root.matrix_world.translation.z, k.col[0].to_3d().normalized(), sh.dimensions.copy(), k.col[1].to_3d().normalized(), on[0].name if on else ''))
        H = sorted(p.z - g for _, v, p, g, *_ in R if v)
        if not H: print('SKIRT FAIL', n, 'is never seen'); bad += 1; continue
        full = H[int(len(H) * .8)]; low = [f for f, v, p, g, *_ in R if v and p.z - g < .62 * full]
        if len(low) > 8 or full < sh.dimensions.z * .8: print(f'SKIRT FAIL {n} sits or lies (frames {min(low or [A])}-{max(low or [Z])}): use lap'); bad += 1; continue
        w = max(x[5].x for x in R) * 1.62; tuck = sh.dimensions.z * .20; hem = .42 if knee else .015; T = (full + tuck) - hem * full; png = os.path.join(tempfile.mkdtemp(), f'{n}_skirt.png'); draw(png, col, knee)
        rows = 12; V = [(x * w / 2, 0, -T * j / rows) for j in range(rows + 1) for x in (-1, 1)]; me = bpy.data.meshes.new(n + '_skirt'); me.from_pydata(V, [], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(rows)]); uv = me.uv_layers.new()
        for p in me.polygons:
            for li, vi in zip(p.loop_indices, p.vertices): uv.data[li].uv = (vi % 2, 1 - (vi // 2) / rows)
        o = bpy.data.objects.new(n + '_skirt', me); (cards[0].users_collection[0]).objects.link(o); o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
        m = cards[0].data.materials[0].copy(); m.name = n + '_skirt'; im = bpy.data.images.load(png); im.pack(); tx = [q for q in m.node_tree.nodes if q.type == 'TEX_IMAGE'][0]; im.colorspace_settings.name = tx.image.colorspace_settings.name; im.alpha_mode = tx.image.alpha_mode; tx.image = im; me.materials.append(m)
        o.shape_key_add(name='Basis'); K = o.shape_key_add(name='hem'); K.slider_min, K.slider_max = -1, 1
        for j in range(rows + 1):
            for q in (0, 1): K.data[2 * j + q].co.x += w * (j / rows) ** 1.6; K.data[2 * j + q].co.z += abs(w) * .10 * (j / rows) ** 2 * (1 if q else -1) * .5
        if not knee:
            for l in [q for q in bpy.data.objects if re.fullmatch(re.escape(n) + r'_(leg|foot)[+-]1', q.name)]:
                for c in [c for c in (l.animation_data.action.fcurves if l.animation_data and l.animation_data.action else []) if c.data_path == 'hide_render']: l.animation_data.action.fcurves.remove(c)
                l.hide_render = True
        N = 20; C = [(math.cos(6.28319 * i / N) * r, math.sin(6.28319 * i / N) * r * .8, z) for r, z in ((w * .30, 0), (w * .44, -T * .97)) for i in range(N)]; cm = bpy.data.meshes.new(n + '_SHs'); cm.from_pydata(C, [], [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)]); co = bpy.data.objects.new(n + '_SHs', cm); o.users_collection[0].objects.link(co); co.parent = o; co.visible_camera = co.visible_diffuse = co.visible_glossy = co.visible_transmission = False       # casts the shadow, never seen
        u = v = 0.0; last = None; o.rotation_mode = 'QUATERNION'; pq = None
        for f, seen, p, g, X, dim, Y, card in R:
            along = p.dot(X); dx = 0 if last is None or abs(along - last) > .12 else along - last; last = along; v = (v - u * .17 - dx * 1.5) * .80; u = max(-.26, min(.26, u + v)); X = Vector((X.x, X.y, 0)).normalized(); up = Vector((0, 0, 1)); back = up.cross(X)       # card x, world up, depth
            from mathutils import Matrix
            q = Matrix((X, back, up)).transposed().to_quaternion(); cam = s.camera.matrix_world.translation if s.camera else p + Vector((0, -5, 0)); away = (p - cam); away.z = 0; away.normalize()
            if pq and pq.dot(q) < 0: q = -q
            pq = q; o.location = Vector((p.x, p.y, p.z + tuck)) + away * .006; o.rotation_quaternion = q; side = .84 if re.search(r'075', card) else 1.0; o.scale = (side, 1, max(.4, (p.z - g + tuck - hem * full) / T)); K.value = u; o.hide_render = co.hide_render = not seen
            o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f); o.keyframe_insert('scale', frame=f); K.keyframe_insert('value', frame=f); o.keyframe_insert('hide_render', frame=f); co.keyframe_insert('hide_render', frame=f)
        print(f'{n}: skirt {w:.2f} wide at the hem, {T:.2f} tall')
    if bad: print(f'SKIRT FAIL {bad}'); return 1
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[1]), compress=True); print('SKIRT OK'); return 0


if __name__ == '__main__':
    r = main(sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__) or 2; sys.stdout.flush(); os._exit(r)
