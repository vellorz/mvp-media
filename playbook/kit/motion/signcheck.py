"""signcheck.py -- OUT.json : lettering, picture frames, dark glasses (owner Dec 23 04:32Z: book upside down, sign letters too small, "fill the sign", barely visible shelf labels, empty picture frames, eyes seen through the sun glasses).
  SMALL   lettering whose capitals are never SIZE (2 %) of the picture's height tall while it is shown; of the words in a picture only the biggest counts (INFERRED limit: about a third of a caption letter)
  FILL    lettering that could be GROW (20 %) bigger and still fit on its board with a margin of 6 % all round, which is emptier than Rick's middle sign (19 %, 235 signs) (owner Dec 23 21:05Z: "fill as much of the sign as possible"; the old limit, 72 % of the width OR 45 % of the height, let "2e CLASSE" through)
  LOW     lettering that sits off the middle of its board by more than 12 % of the board's height or width
  SEAM    letters that run over a gap or joint between boards (the thing behind them steps back more than 3 mm, or is another thing). A joint that is only painted is not seen
  UPSIDE  letters (3D text, or the words found in a picture by tesseract) that stand on their head, MIRROR  or read backwards
  FRAME   a frame on a wall with one plain colour in it: no picture
  EYES    a face drawing whose eyes stick out from behind the dark glasses it wears
A joke or a far sign that is meant: scene property sign_ok = [{"a","why"}] (a: the text, or the thing's name). The travel poster itself is left out. The words themselves are not judged (repeating the narration, spelling). Result line: SIGNCHECK OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, subprocess, tempfile, shutil, numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R, beancard
kitrig.adopt(); sc = bpy.context.scene; O = bpy.data.objects; F, tested = [], 0; SIZE, STEP, GROW = .020, 3, 1.2
OKS = [w for w in json.loads(sc.get('sign_ok', '[]')) if w.get('a') and w.get('why')]
def add(k, a, f, v):
    if not any(a.startswith(w['a']) for w in OKS): F.append(dict(kind=k, a=a, f=f, v=v))
def pj(P, cam):
    I = np.array(cam.matrix_world.normalized().inverted()); q = P @ I[:3, :3].T + I[:3, 3]; k = cam.data.lens / 36.; z = np.maximum(-q[:, 2], .02); return np.c_[q[:, 0] / z * k, q[:, 1] / z * k], -q[:, 2]      # x and y in shares of the picture's height, 0 in the middle (sensor 36 on the long side)
def box(o): return np.array([c[:] for c in o.bound_box])
def w_(o, P): M = np.array(o.matrix_world); return P @ M[:3, :3].T + M[:3, 3]
TESS = shutil.which('tesseract'); WORDS = {}
def words(im):
    """lines of lettering in a picture: (text, box in uv, stands on its head)"""
    if im.name in WORDS: return WORDS[im.name]
    out = []; WORDS[im.name] = out
    if not TESS: return out
    a = beancard.raw(im); h, w = a.shape[:2]; a = a[:, :, :3] * a[:, :, 3:] + 1 - a[:, :, 3:]; s = max(1, int(np.ceil(max(h, w) / 1000))); a = (np.clip(a[::-1][::s, ::s], 0, 1) * 255).astype(np.uint8); best = (0, None)
    for turn in (0, 1):      # the way up in which more is read wins
        b = a[::-1, ::-1] if turn else a; g = b.mean(2).astype(np.uint8); d = tempfile.mkdtemp(); p = d + '/a.pgm'; open(p, 'wb').write(b'P5 %d %d 255\n' % (g.shape[1], g.shape[0]) + g.tobytes())
        L, q = [], 0
        for m in ('6', '11'):
            T = [t.split('\t') for t in subprocess.run(['timeout', '15', TESS, p, '-', '--psm', m, 'tsv'], capture_output=True, text=True, env=dict(os.environ, OMP_THREAD_LIMIT='1')).stdout.split('\n')[1:]]; L2 = [(t[11].strip(), float(t[10]), *map(int, t[6:10])) for t in T if len(t) == 12 and len(re.sub(r'[^A-Za-z0-9]', '', t[11])) >= 2 and float(t[10]) > 60]; q2 = sum(t[1] * len(t[0]) for t in L2)
            if q2 > q: L, q = L2, q2
        shutil.rmtree(d)
        if q > best[0] * 1.15: best = (q, (turn, L))
    if best[1]:
        turn, L = best[1]; H, W_ = a.shape[:2]
        for t, c, x, y, w2, h2 in L:
            if turn: x, y = W_ - x - w2, H - y - h2
            out.append((t, (x / W_, 1 - (y + h2) / H, (x + w2) / W_, 1 - y / H), bool(turn)))
    return out
TXT = [o for o in O if o.type == 'FONT' and o.data.body.strip()]; PIC = []
for o in O:
    if o.type == 'MESH' and '_d_' not in o.name and 'poster' not in o.name and not re.search(r'_(btop|hand|hat|SH)', o.name) and len(o.data.polygons) <= 60 and o.data.uv_layers.active:
        im = beancard.image_of(o)
        if im and min(im.size) > 60: PIC.append((o, im))
best = {}; NMP = tuple(c.name + '_' for S in R.shots() for c in R.chars(S))
def boardof(o, cam, dg):
    """what the text is written on: the flat piece right behind it"""
    M = o.matrix_world; c = M @ (sum((Vector(x) for x in o.bound_box), Vector()) / 8); n = (M.to_3x3() @ Vector((0, 0, 1))).normalized(); n = n if n.dot(cam.matrix_world.translation - c) > 0 else -n
    r = None
    for q in sc.objects:
        if q.type == 'MESH' and R.shown(q) and not q.name.startswith(NMP) and R.solid(q):
            I = q.matrix_world.inverted_safe(); a, b = I @ (c + n * .02), I @ (c - n * .10); h = R.solid(q).ray_cast(a, (b - a).normalized(), (b - a).length)
            if h[0] is not None:
                d = (q.matrix_world @ h[0] - c).length
                if r is None or d < r[0]: r = (d, q)
    return r and r[1]
for S, (f0, f1) in (R.shots() or {'S': (sc.frame_start, sc.frame_end + 1)}).items():
    for f in range(max(f0, sc.frame_start), min(f1, sc.frame_end + 1), STEP):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera; asp = sc.render.resolution_x / sc.render.resolution_y
        def seen2(p, z): return (z > .05).all() and (np.abs(p[:, 0]) < asp / 2 * 1.02).all() and (np.abs(p[:, 1]) < .5).all()
        for o in TXT:
            if not R.shown(o): continue
            B = box(o); n = max(1, len(o.data.body.strip().split('\n'))); lo, hi = B.min(0), B.max(0); C = np.array([(lo[0], lo[1], hi[2]), (hi[0], lo[1], hi[2]), (lo[0], hi[1], hi[2])]); p2, z = pj(w_(o, C), cam)
            if not seen2(np.c_[p2[:, 0], p2[:, 1]], z): continue
            tested += 1; ex, ey = p2[1] - p2[0], p2[2] - p2[0]; h = np.linalg.norm(ey) / n; k = ('T', o.name); front = (o.matrix_world.to_3x3() @ Vector((0, 0, 1))).dot(cam.matrix_world.translation - o.matrix_world.translation) > 0
            if not front: continue
            if k not in best or h > best[k][0]: best[k] = (h, f, o.data.body.strip().replace('\n', ' '), ex, ey, o, (hi - lo) * np.array(o.matrix_world.to_scale()))
        for o, im in PIC:
            if not R.shown(o) or o.name.startswith(NMP): continue
            L = words(im)
            if not L: continue
            k = R.Card(o)
            for t, (u0, v0, u1, v1), up in L:
                C = np.array([(u0, v0, 1), (u1, v0, 1), (u0, v1, 1)]) @ k.V @ k.M[:3, :3].T + k.M[:3, 3]; p2, z = pj(C, cam)
                if not seen2(p2, z): continue
                tested += 1; ex, ey = p2[1] - p2[0], p2[2] - p2[0]; h = np.linalg.norm(ey); q = ('P', o.name, t)
                if up: ex, ey = -ex, -ey
                if q not in best or h > best[q][0]: best[q] = (h, f, t, ex, ey, None, None, o.name)
        # glasses
        for c in R.chars(S):
            H = [o for o in c.children_recursive if o.type == 'MESH' and R.shown(o)]; G = [o for o in H if re.search(r'(shades|eclipse|sunglass|goggle|darkglass)', o.name, re.I) and '_d_' not in o.name]; D = next((o for o in H if '_d_' in o.name and '_SHW' not in o.name and '_d_back' not in o.name), None)
            if not G or not D or (c.name, D.name) in best: continue
            best[c.name, D.name] = None; im = beancard.image_of(D); a = beancard.raw(im)
            from scipy import ndimage as nd
            lum = a[:, :, :3].mean(2); ink = (lum < .35) & (a[:, :, 3] > .5); lab, n = nd.label(ink); hh, ww = ink.shape; dk = R.Card(D); gk = R.Card(G[0]); Cc = np.array(cam.matrix_world.translation); tested += 1; ys, xs = np.nonzero(a[:, :, 3] > .5); head = np.ptp(ys); peek = []
            for i, sl in enumerate(nd.find_objects(lab), 1):
                yy, xx = np.nonzero(lab[sl] == i)
                if len(yy) < 40 or np.ptp(yy) > .35 * head or np.ptp(xx) > .35 * head: continue      # outline and hair
                yy, xx = yy + sl[0].start, xx + sl[1].start; s = max(1, len(yy) // 300); uv = np.c_[(xx[::s] + .5) / ww, (yy[::s] + .5) / hh, np.ones(len(xx[::s]))]; P = uv @ dk.V @ dk.M[:3, :3].T + dk.M[:3, 3]; cov, _ = gk.hit(Cc, P)
                if cov.mean() > .12 and (~cov).mean() * np.ptp(yy) / head > .012: peek.append((round(float((~cov).mean()), 2), len(yy)))
            if peek: add('EYES', c.name, f, '%d drawn parts stick out from behind the glasses, the most %.0f %%' % (len(peek), 100 * max(x[0] for x in peek)))
big = {}
for k, b in best.items():
    if b and k[0] == 'P': big[k[1]] = max(big.get(k[1], 0), b[0])
for k, b in best.items():
    if not b or k[0] not in 'TP': continue
    h, f, t, ex, ey = b[:5]
    if h < SIZE and (k[0] == 'T' or len(re.sub(r'[^A-Za-z0-9]', '', t)) > 3) and (k[0] == 'T' or h == big[k[1]]): add('SMALL', t, f, 'capitals %.1f %% of the picture height at their largest (needs %.1f)' % (100 * h, 100 * SIZE))
    if ey[1] < -.35 * np.linalg.norm(ey): add('UPSIDE', t, f, b[7] if len(b) > 7 else '')
    elif ex[0] * ey[1] - ex[1] * ey[0] < 0: add('MIRROR', t, f, b[7] if len(b) > 7 else '')
    if b[5]:
        sc.frame_set(f); q = boardof(b[5], sc.camera, bpy.context.evaluated_depsgraph_get())
        if q:
            M = b[5].matrix_world; X, Y, Z = [(M.to_3x3() @ Vector(v)).normalized() for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]; T3 = np.array([np.array(v) for v in (X, Y, Z)])
            V = np.array([(q.matrix_world @ Vector(c))[:] for c in q.bound_box]) @ T3.T; same = [x for x in TXT if x is b[5] or x.parent == b[5].parent and R.shown(x) and (x.matrix_world.translation - M.translation).length < np.ptp(V[:, 1])]; W = np.concatenate([w_(x, box(x)) for x in same]) @ T3.T      # all the lines on this board together
            bw, bh = np.ptp(V[:, 0]), np.ptp(V[:, 1]); tw, th = np.ptp(W[:, 0]), np.ptp(W[:, 1]); k = min(.88 * bw / tw, .88 * bh / th); off = np.abs((W.min(0) + W.max(0)) / 2 - (V.min(0) + V.max(0)) / 2)[:2] / (bw, bh)
            sign = bw < 4 and np.ptp(V[:, 2]) < .12 and k < 5      # a crate or milestone is no sign, and a number on a door doesn't fill the door
            if sign and k > GROW and b[5] is same[0]: add('FILL', t, f, 'could be %.0f %% bigger: it covers %.0f %% of the width and %.0f %% of the height of its board (%s)' % (100 * (k - 1), 100 * tw / bw, 100 * th / bh, q.name))
            if sign and off.max() > .12 and b[5] is same[0]: add('LOW', t, f, 'its middle is %.0f %% off the middle of the board' % (100 * off.max()))
            # seams: rays straight through the letters onto what is behind them
            B = box(b[5]); lo, hi = B.min(0), B.max(0); dg = bpy.context.evaluated_depsgraph_get(); nx, ny = 40, 44; D = np.full((ny, nx), np.nan); back = -Z if Z.dot(sc.camera.matrix_world.translation - M.translation) > 0 else Z; WHO = {}; near = [x for x in sc.objects if x.type == 'MESH' and R.shown(x) and x is not b[5] and not x.name.startswith(NMP) and R.solid(x) and (np.array(x.dimensions).max() < 6) and (x.matrix_world @ (sum((Vector(c) for c in x.bound_box), Vector()) / 8) - M.translation).length < 3]
            e = b[5].evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); G = [[tuple(me.vertices[i].co[:2]) for i in t_.vertices] for t_ in me.loop_triangles]; e.to_mesh_clear(); G = np.array(G) if len(G) else np.zeros((0, 3, 2))
            for iy in range(ny):
                for ix in range(nx):
                    s0 = M @ Vector((lo[0] + (hi[0] - lo[0]) * (ix + .5) / nx, lo[1] + (hi[1] - lo[1]) * (iy + .5) / ny, (lo[2] + hi[2]) / 2)) - back * .03; best_ = None
                    for x in near:
                        I = x.matrix_world.inverted_safe(); a_, b_ = I @ s0, I @ (s0 + back * .3); h_ = R.solid(x).ray_cast(a_, (b_ - a_).normalized(), (b_ - a_).length)
                        if h_[0] is not None:
                            d_ = (x.matrix_world @ h_[0] - s0).length
                            if best_ is None or d_ < best_[0]: best_ = (d_, x.name)
                    if best_: D[iy, ix] = best_[0]; WHO[iy, ix] = best_[1]
            if np.isfinite(D).any():
                md = np.nanmedian(D); bad = ~(np.abs(D - md) < .003); rows_, cols_ = bad.mean(1), bad.mean(0)
                # a joint is a line: a whole row or column that steps back while both its sides don't
                R1 = [i for i in range(1, ny - 1) if rows_[i] > .7 and (rows_[:i] < .3).any() and (rows_[i + 1:] < .3).any()]; C1 = [i for i in range(1, nx - 1) if cols_[i] > .7 and (cols_[:i] < .3).any() and (cols_[i + 1:] < .3).any()]
                if R1 or C1: add('SEAM', t, f, 'a gap between boards runs %s through the letters (%s)' % ('across' if R1 else 'down', q.name))
# frames
sc.frame_set((sc.frame_start + sc.frame_end) // 2); dg = bpy.context.evaluated_depsgraph_get(); BX = []
for o in sc.objects:
    if o.type == 'MESH' and R.ever(o) and not o.name.startswith(NMP) and len(o.data.polygons) < 80 and len(o.data.vertices):
        V = w_(o, np.array([v.co[:] for v in o.data.vertices])); lo, hi = V.min(0), V.max(0); s = hi - lo; BX.append((o, lo, hi, s, (lo + hi) / 2))
def wheel(o):
    """the iron ring round a hub is no picture frame"""
    while o:
        if re.search(r'(wheel|hub|tyre|axle)', o.name, re.I): return True
        o = o.parent
    return False
def plain(o): return beancard.image_of(o) is None
for o, lo, hi, s, c in BX:
    t = int(s[:2].argmin()); u = 1 - t
    if not (s[t] < .07 and .10 < s[u] < 1.0 and .10 < s[2] < 1.0) or wheel(o): continue
    IN = [q for q in BX if q[0] is not o and q[3][t] < .07 and all(abs(q[4][i] - c[i]) < .02 for i in (u, 2)) and all(.5 < q[3][i] / s[i] < .95 for i in (u, 2)) and abs(q[4][t] - c[t]) < .06]
    if len(IN) != 1: continue
    more = [q for q in BX if q[0] not in (o, IN[0][0]) and (q[1] < hi).all() and (q[2] > lo).all() and (q[3] <= s + .02).all()]; tested += 1
    if plain(IN[0][0]) and not more and R.inframe(np.array([c]), sc.camera).any(): add('FRAME', o.name, sc.frame_current, 'a frame with nothing but one colour in it (%s)' % IN[0][0].name)
R.finish('SIGNCHECK', F, tested, '%d looks, %d pieces of lettering, %d faults%s' % (tested, sum(1 for k in best if k[0] in 'TP'), len(F), '' if TESS else ' (tesseract missing: words inside pictures NOT read)'))
for x in F: print('  ', x['kind'], repr(x['a']), 'f%d' % x['f'], x['v'])
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
