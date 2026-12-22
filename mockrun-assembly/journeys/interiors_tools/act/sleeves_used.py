"""sleeves.py: real sleeves on the monk (owner Dec 22 19:13Z, 0:25: "He mimes rolling up sleeves but has none"; plans_v3/FINAL_PLAN.md A1).
Drawn like the robe: flat cloth with an ink outline that follows the arm curve <ch>_n3-1 / <ch>_n31 on every frame, over the arm, under or over the body as the arm is.
  roll 0 = long and wide (S01-S09): bell cuff that hangs with gravity, swings after the arm and slides down a raised arm
  roll 1 = a thick rolled band above the elbow (from f768 on)          in between = shorter in three folds
  python bpyrun.py -- X.blend sleeves.py OUT.blend [--roll SPEC] [--who REGEX] [--patch -1|1|0]
     SPEC  one number, or "749:0,767:1" for both arms, or "-1=750:0,757:1;1=758:0,766:1" per arm (side 1 = viewer's right from the front). A fold is a step of 1/3.
           Default: 0 before f749, 1 from f768, and S10 rolls -1 over f751-759, then 1 over f761-768.
     --grab    while one sleeve rolls, the other hand holds its cuff (moves that arm's hooks h3, b3b, b3; use it in S10)
  python bpyrun.py -- X.blend sleeves.py x --check [--roll SPEC]
WHEN: after every arm step (limbfix, bl_armrest), before worn / light / shadowfix. Arms moved later: run it again, it replaces its own sleeves.
Check (every frame): BARE = arm on screen, sleeve not; OFF = cloth away from the arm; STATE = long/rolled does not fit the story; SNAP = the cuff jumps although the arm does not; FLICKER = cloth and its ink at the same depth; THROUGH = the arm line is in front of the cloth."""
import bpy, sys, os, re, json, math
import numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUT, CHECK = a[0], '--check' in a; sc = bpy.context.scene; O = bpy.data.objects
arg = lambda k, d=None: a[a.index(k) + 1] if k in a else d
WHO = re.compile(arg('--who', 'monk')); PATCH = int(arg('--patch', -1)); F0, F1 = sc.frame_start, sc.frame_end; FR = list(range(F0, F1 + 1))
ARM, INKW = .031, .026                        # half arm and outline, in head widths (Rick: arm .060, body outline .031)
N, NB = 22, 24                                # samples along the sleeve; points round the band
STORY = {-1: [(749, 0.), (751, 0.), (759, 1.)], 1: [(749, 0.), (761, 0.), (768, 1.)]}


def spec(t):
    if not t: return STORY
    pts = lambda s: [(int(x.split(':')[0]), float(x.split(':')[1])) for x in s.split(',')] if ':' in s else [(F0, float(s))]
    return {int(p.split('=')[0]): pts(p.split('=')[1]) for p in t.split(';')} if '=' in t else {-1: pts(t), 1: pts(t)}
ROLL = spec(arg('--roll'))
def rolled(sd, f):                           # three folds: quick turn, short hold
    K = ROLL.get(sd, [(F0, 0.)]); r = K[0][1]
    for (x0, y0), (x1, y1) in zip(K, K[1:]):
        if x0 <= f <= x1: r = y0 + (y1 - y0) * (f - x0) / max(1, x1 - x0); break
        if f > x1: r = y1
    n = math.floor(r * 3 + 1e-6); q = r * 3 - n; return min(1., (n + (3 * (q / .7) ** 2 - 2 * (q / .7) ** 3 if q < .7 else 1.)) / 3) if r < 1 else 1.
ease = lambda x: max(0., min(1., x)) ** 2 * (3 - 2 * max(0., min(1., x)))


def face_width(ch):
    o = next((o for o in O if o.name.startswith(ch + '_d_') and o.type == 'MESH' and '_SHW' not in o.name), None)
    if not o: return .45
    x = [v.co.x for v in o.data.vertices]; return (max(x) - min(x)) * 804 / 1024 * o.matrix_world.to_3x3().col[0].length
def shown(o, dg=None): return not o.hide_render
PEOPLE = [o.name for o in O if o.get('kind') and WHO.search(str(o['kind'])) and O.get(o.name + '_n31')]
GUIDE = {}                                    # the arm's own middle line, with all its hooks and modifiers
for ch in PEOPLE:
    for sd in (-1, 1):
        o = O[f'{ch}_n3{sd}']; g = o.copy(); g.data = o.data.copy(); g.data.bevel_depth = 0; g.data.extrude = 0; g.data.bevel_mode = 'ROUND'; g.name = f'SLV_guide_{ch}{sd}'; g.hide_render = False; g.hide_viewport = False
        if g.animation_data and g.animation_data.action:
            g.animation_data.action = g.animation_data.action.copy()
            for p in ('hide_render', 'hide_viewport'):
                c = g.animation_data.action.fcurves.find(p)
                if c: g.animation_data.action.fcurves.remove(c)
        sc.collection.objects.link(g); GUIDE[ch, sd] = g


def line(g, dg):                             # (n,3) world points from shoulder to hand, even steps, and the length
    e = g.evaluated_get(dg); m = e.to_mesh(); p = np.array([v.co[:] for v in m.vertices], float); e.to_mesh_clear()
    if len(p) < 2: return None, 0
    M = np.array(e.matrix_world); p = p @ M[:3, :3].T + M[:3, 3]; d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    if d[-1] < 1e-6: return None, 0
    s = np.linspace(0, d[-1], 65); return np.stack([np.interp(s, d, p[:, i]) for i in range(3)], 1), d[-1]
def sample():                                # every frame: arms, camera, body plane
    R = {}
    for f in FR:
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera.matrix_world
        for ch in PEOPLE:
            t = next((o for o in O_TORSO[ch] if shown(o)), None); T = None
            if t:
                M = np.array(t.matrix_world); T = (M[:3, 3].copy(), M[:3, 0] / np.linalg.norm(M[:3, 0]), M[:3, 2] / np.linalg.norm(M[:3, 2]), HALF[t.name][0] * np.linalg.norm(M[:3, 0]), HALF[t.name][1] * np.linalg.norm(M[:3, 2]))
            for sd in (-1, 1):
                p, L = line(GUIDE[ch, sd], dg)
                if p is not None: R[ch, sd, f] = dict(p=p, L=L, cam=np.array(cam.translation), up=np.array(cam.to_3x3().col[1]), T=T, on=shown(O[f'{ch}_n3{sd}']) and not (O[ch].hide_render))
    return R
O_TORSO = {ch: [o for o in O if re.match(re.escape(ch) + r'_btop(_y[+-]\d+)?$', o.name)] for ch in PEOPLE}; HALF = {}
for v in O_TORSO.values():
    for o in v: x = [q.co.x for q in o.data.vertices]; z = [q.co.z for q in o.data.vertices]; HALF[o.name] = ((max(x) - min(x)) * .30, (max(z) - min(z)) * .24)
HW = {ch: face_width(ch) for ch in PEOPLE}


def clean():
    for o in [o for o in O if o.name.startswith('SLV_guide_')]: bpy.data.objects.remove(o)
if CHECK:
    R = sample(); bad = {}
    for ch in PEOPLE:
        for sd in (-1, 1):
            s = O.get(f'{ch}_sleeve{sd}'); prev = None
            for f in FR:
                r = R.get((ch, sd, f))
                if not r or not r['on']: prev = None; continue
                if not s: bad.setdefault((ch, sd, 'BARE'), []).append(f); continue
            if not s: continue
            for f in FR:
                r = R.get((ch, sd, f))
                if not r or not r['on']: prev = None; continue
                sc.frame_set(f)
                if s.hide_render: bad.setdefault((ch, sd, 'BARE'), []).append(f); continue
                w = np.array(json.loads(s['cuffs'])[str(f)]); m = s.evaluated_get(bpy.context.evaluated_depsgraph_get()); mid = np.array(m.data.vertices[0].co) + np.array(m.data.vertices[1].co); ray = r['p'][0] - r['cam']; x = mid / 2 - r['cam']; ray /= np.linalg.norm(ray)
                if np.linalg.norm(x - ray * (x @ ray)) > .06 * HW[ch]: bad.setdefault((ch, sd, 'OFF'), []).append(f)
                i = int(round(w[3] * 64)); x = w[:3] - r['cam']; ray = r['p'][i] - r['cam']; ray /= np.linalg.norm(ray)
                if np.linalg.norm(x - ray * (x @ ray)) > .06 * HW[ch]: bad.setdefault((ch, sd, 'OFF'), []).append(f)
                co = np.array([v.co[:] for v in m.data.vertices]); dist = np.linalg.norm(co - r['cam'], axis=1); big = [dist[list(P_.vertices)].min() for P_ in m.data.polygons if len(P_.vertices) > 6][:4]
                if min(big[1] - big[0], big[3] - big[2]) < 6e-4 * HW[ch]: bad.setdefault((ch, sd, 'FLICKER'), []).append(f)
                c_ = (co[:2 * N:2] + co[1:2 * N:2]) / 2; q = np.stack([np.interp(np.linspace(0, w[3], N), np.linspace(0, 1, 65), r['p'][:, i_]) for i_ in range(3)], 1)    # the arm at the same places along the sleeve
                if (np.linalg.norm(q - r['cam'], axis=1) - np.linalg.norm(c_ - r['cam'], axis=1)).min() < ARM * HW[ch] * .98: bad.setdefault((ch, sd, 'THROUGH'), []).append(f)
                if (f < 749 and w[4] > .01 or f >= 768 and w[4] < .99) and not arg('--roll'): bad.setdefault((ch, sd, 'STATE'), []).append(f)
                if prev is not None and prev[0] == f - 1 and abs(w[3] - prev[1][3]) > .12:
                    pr = R[ch, sd, f - 1]['p']; jump = np.linalg.norm((r['p'] - r['p'][0]) - (pr - pr[0]), axis=1).max() / HW[ch]
                    if jump > .25: print(f'  note {ch} arm {sd} f{f}: the ARM itself jumps {jump:.2f} head widths in one frame (cut or pose pop), cloth goes with it')
                    else: bad.setdefault((ch, sd, 'SNAP'), []).append(f)
                prev = (f, w)
    clean(); print('SLEEVES', 'FAIL' if bad or not PEOPLE else 'PASS', len(PEOPLE), 'monks', '; '.join(f'{c} arm {s} {k} {len(v)} frames f{v[0]}-{v[-1]}' for (c, s, k), v in sorted(bad.items()))); sys.stdout.flush(); os._exit(1 if bad or not PEOPLE else 0)
if not PEOPLE: print('SLEEVES_OK nobody here wears them'); sys.exit(0)
for o in [o for o in O if re.search(r'_sleeve-?1$', o.name)]: bpy.data.objects.remove(o)


# ---- the drawing: everything in head widths along (t) and across (n) the arm; layers = steps towards the camera
def build(r, roll, hw, sag, swing, patch):
    P, L = r['p'], r['L']; V = r['cam'] - P; V /= np.linalg.norm(V, axis=1)[:, None]; tan = np.gradient(P, axis=0); tan -= V * (tan * V).sum(1)[:, None]
    k = np.ones(9) / 9; tan = np.stack([np.convolve(np.pad(tan[:, i], 4, 'edge'), k, 'valid') for i in range(3)], 1); tl = np.linalg.norm(tan, axis=1)[:, None]; tan = np.where(tl > 1e-7, tan / np.maximum(tl, 1e-9), [0, 0, -1.])
    nor = np.cross(V, tan); up = r['up']; down = -(nor @ up)                                   # +1: the +n side hangs down
    end = .74 - .16 * ease(sag) if roll == 0 else None; end = (.74 - .16 * ease(sag)) * (1 - roll) + .40 * roll
    at = lambda s: tuple(np.array([np.interp(s, np.linspace(0, 1, 65), q[:, i]) for i in range(3)]) for q in (P, tan, nor, V)) + (float(np.interp(s, np.linspace(0, 1, 65), down)),)
    T = r['T']
    def lift(p, v, off):                     # over the arm; but behind the body stays behind the body
        if off > 0 and T is not None:
            d = p - T[0]; n = np.cross(T[1], T[2]); n = n if n @ v > 0 else -n; dep = d @ n
            if dep < 0 and abs(d @ T[1]) < T[3] * 1.5 and abs(d @ T[2]) < T[4] * 1.4: rad, st = ARM * hw * .53, .0022 * hw / .45; cap = max(-dep * .95, rad * 1.3); off = min(off, rad + (cap - rad) * (off - unit + st) / (11 * st))    # squeezed between the arm line and the body; the layers stay in order
        return off
    def soft(s, across, x):                 # 1 = full ink; 0 = none: start of the sleeve, seen inside the coat
        if T is None: return 1.
        p, _, n, _, _ = at(s); d = p + n * across * hw - T[0]; q = (d @ T[1] / (T[3])) ** 2
        return 1 - (1 - ease((q - .25) / .3)) * (1 - ease((x - .25) / .4))
    unit = ARM * hw * 1.15; VX = []
    def put(s, along, across, layer):
        p, t, n, v, _ = at(s); off = lift(p, v, unit + layer * .0022 * hw / .45) if layer > -5 else -unit - .002; return p + t * along * hw + n * across * hw + v * off
    wide = 1 - roll; S = np.linspace(.0, end, N); flare = lambda x: .056 + (.062 * x ** 1.6) * wide + .010 * math.sin(x * math.pi) + .012 * roll * x
    edge = []
    for x, s in zip(np.linspace(0, 1, N), S):
        w = flare(x); g = at(s)[4]; hang = .42 * wide * x ** 2 * abs(g); lag = swing * wide * x ** 2
        edge.append((s, w * (1 + (hang if g > 0 else -hang * .5)) + lag, w * (1 + (hang if g < 0 else -hang * .5)) - lag))
    for grow, layer in ((0, 3), (INKW, 1)):   # cloth, then its ink
        for i, (s, wp, wn) in enumerate(edge):  # over the chest the cloth runs into the robe: no line round the shoulder, it grows in along the arm (a closed line read as a mitten, R 22 Dec)
            b = -grow if i == 0 else 0; gs = [grow * soft(s, q, i / (N - 1)) if grow else 0. for q in (wp, -wn)]; VX += [put(s, b * min(gs) / grow if grow else 0, wp + gs[0], layer), put(s, b * min(gs) / grow if grow else 0, -wn - gs[1], layer)]
    # shoulder cap: half a disc
    for grow, layer in ((0, 3), (INKW, 1)):
        for q in np.linspace(0, math.pi, 9): g_ = grow * (soft(0, -.05 * math.sin(q), 0) if grow else 1); VX.append(put(0, -(.05 + g_) * math.sin(q), (flare(0) + g_) * math.cos(q), layer))
    s, wp, wn = edge[-1]; half, mid = (wp + wn) / 2, (wp - wn) / 2; thick = .020 + .030 * roll; out = .006 + .034 * roll; steps = 1 - abs(((roll * 3) % 1) * 2 - 1) if 0 < roll < 1 else 0; thick += .02 * steps
    Q = np.linspace(0, 2 * math.pi, NB, False); A, C = [np.sign(math.sin(q)) * abs(math.sin(q)) ** .4 for q in Q], [math.cos(q) for q in Q]
    for grow, layer in ((0, 7), (INKW * .85, 5)):     # hem / rolled band
        for x, c in zip(A, C): VX.append(put(s, x * (thick + grow), mid + np.sign(c) * abs(c) ** .45 * (half + out + grow), layer))
    for grow in (0, INKW * .8):              # the open end, behind the arm
        for q in np.linspace(0, 2 * math.pi, NB, False): VX.append(put(s, thick * .6 + (.030 * wide + .012 + grow) * math.sin(q), mid + (half * .97 + grow) * math.cos(q), -9 if grow else -8))
    for j, pos in enumerate((-.10, 9.)):    # folds of the band: two ink lines, grow with the roll
        w = .008 * ease(roll * 3) * (j == 0); pos = pos if j == 0 else -.1
        for c in np.linspace(-1., 1., 7): x = thick * (pos + .22 * (1 - c * c)); y = mid + c * (half + out); VX += [put(s, x - w, y, 9), put(s, x + w, y, 9)]
    for j, (x0, sg, ln) in enumerate(((.42, 1, .5), (.60, 1, .42), (.52, -1, .35))):          # creases from the inner side of the bend
        i = int(x0 * (N - 1)); s1, p1, n1 = edge[i]; w1 = p1 if sg > 0 else n1; bend = np.dot(np.cross(at(max(0, s1 - .2))[1], at(min(1, s1 + .2))[1]), at(s1)[3]) * sg; w = .008 * (.35 + .65 * ease(abs(bend) * 1.6))
        for c in np.linspace(0, 1, 6): y = sg * w1 * (1 - ln * c); ww = w * (1 - c) ** .6; x = .035 * c * (1 if j != 1 else -1); VX += [put(s1, x - ww, y, 5), put(s1, x + ww, y, 5)]
    pw = .030 * patch * (1 - ease(roll * 4)); s1, p1, n1 = edge[int(.62 * (N - 1))]          # the button-sized patch on the elbow
    for g, layer in ((0, 11), (.010 * (pw > 0), 10)):
        for q in np.linspace(0, 2 * math.pi, 8, False): VX.append(put(s1, (pw + g) * math.cos(q + .39) * 1.25, -.1 * n1 + (pw + g) * 1.1 * math.sin(q + .39), layer))
    p, _, _, _, _ = at(end); return np.array(VX), np.r_[p, end, roll]


def faces():                                  # (corners, slot): 0 cloth, 1 ink, 2 dark inside, 3 patch
    F, i = [], 0
    for slot in (0, 1): F += [((i + 2 * k, i + 2 * k + 1, i + 2 * k + 3, i + 2 * k + 2), slot) for k in range(N - 1)]; i += 2 * N
    for slot in (0, 1): F.append((tuple(range(i, i + 9)), slot)); i += 9
    for slot in (3, 1): F.append((tuple(range(i, i + NB)), slot)); i += NB
    for slot in (2, 1): F.append((tuple(range(i, i + NB)), slot)); i += NB
    for n in (7, 7, 6, 6, 6): F += [((i + 2 * k, i + 2 * k + 1, i + 2 * k + 3, i + 2 * k + 2), 1) for k in range(n - 1)]; i += 2 * n
    for slot in (3, 1): F.append((tuple(range(i, i + 8)), slot)); i += 8
    return F, i


def cloth(ch):                                # the robe's own material, one plain patch of its own weave
    t = next(o for o in O_TORSO[ch] if o.name.endswith('_y+000')) if any(o.name.endswith('_y+000') for o in O_TORSO[ch]) else O_TORSO[ch][0]
    m = t.material_slots[0].material; tx = next(n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image); w, h = tx.image.size; px = np.empty(w * h * 4, np.float32); tx.image.pixels.foreach_get(px); px = px.reshape(h, w, 4); best = None
    for y in range(int(.45 * h), int(.85 * h), 12):
        for x in range(int(.25 * w), int(.70 * w), 12):
            q = px[y:y + 70, x:x + 50]
            if q[..., 3].min() < .99 or np.ptp(q[0, 0, :3]) < .1: continue
            c = np.median(q[..., :3], (0, 1)); e = np.abs(q[..., :3] - c).max(2); sc_ = (e > .30).mean() * 20 + e.mean()
            if best is None or sc_ < best[0]: best = (sc_, x, y)
    _, x, y = best; ms = []
    for j, gam in enumerate((1., 2.3, .62)):
        k = m.copy(); k.name = f'{ch}_sleevecloth{j}'; nt = k.node_tree; geo = nt.nodes.new('ShaderNodeNewGeometry')
        for n in nt.nodes:
            if n.type == 'VECT_TRANSFORM':    # the card's made-up roundness uses the card's own space: here the cloth just faces the camera
                for l in [l for l in nt.links if l.from_node == n]: to = l.to_socket; nt.links.remove(l); nt.links.new(geo.outputs['Normal'], to)
            if n.type == 'TEX_IMAGE' and n.image and gam != 1:
                g = nt.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value = gam
                for l in [l for l in nt.links if l.from_node == n and l.from_socket.name == 'Color' and l.to_node.type != 'RGBTOBW']: to = l.to_socket; nt.links.remove(l); nt.links.new(g.outputs[0], to)
                nt.links.new(n.outputs['Color'], g.inputs[0])
            if n.type == 'MIX_SHADER':        # the robe is dark enough for its ink rule to bite: cloth is never ink here
                l = n.inputs[0].links[0] if n.inputs[0].links else None
                if l and l.from_node.type == 'MAP_RANGE' and l.from_node.inputs[0].links and l.from_node.inputs[0].links[0].from_node.type == 'RGBTOBW': pr = [s.links[0].from_node.type if s.links else '' for s in n.inputs[1:]]; nt.links.remove(l); n.inputs[0].default_value = float(pr[1] != 'EMISSION')
        for n in [n for n in nt.nodes if n.type == 'TEX_IMAGE' and n.image]:    # stay inside the plain patch: it repeats mirrored, so the weave can be as fine as the robe's
            sp, cb = nt.nodes.new('ShaderNodeSeparateXYZ'), nt.nodes.new('ShaderNodeCombineXYZ'); l = n.inputs['Vector'].links; uvn = nt.nodes.new('ShaderNodeUVMap'); src = l[0].from_socket if l else uvn.outputs[0]; nt.links.new(src, sp.inputs[0])
            for q, (o0, d) in enumerate(((x / w, 50 / w), (y / h, 70 / h))):
                s_, p_, a_ = (nt.nodes.new('ShaderNodeMath') for _ in range(3)); s_.operation, p_.operation, a_.operation = 'SUBTRACT', 'PINGPONG', 'ADD'
                s_.inputs[1].default_value = a_.inputs[1].default_value = o0; p_.inputs[1].default_value = d
                nt.links.new(sp.outputs[q], s_.inputs[0]); nt.links.new(s_.outputs[0], p_.inputs[0]); nt.links.new(p_.outputs[0], a_.inputs[0]); nt.links.new(a_.outputs[0], cb.inputs[q])
            nt.links.new(cb.outputs[0], n.inputs['Vector'])
        ms.append(k)
    return t, ms, (x / w, y / h, 50 / w, 70 / h)
def join(c, o, t):
    c.objects.link(t); names = [x.name for x in c.objects]; L_ = c.collection_objects if hasattr(c, 'collection_objects') else ()
    if len(L_) == len(names): L_[names.index(t.name)].light_linking.link_state = L_[names.index(o.name)].light_linking.link_state


def grab(R):                                  # the working hand goes to the cuff and travels up with it; the elbow follows a third and two thirds
    for ch in PEOPLE:
        for sd in (-1, 1):
            K = ROLL.get(sd, []); w = [(x0, x1) for (x0, y0), (x1, y1) in zip(K, K[1:]) if y1 > y0]
            if not w: continue
            a0, a1 = w[0][0], w[-1][1]; H = [O.get(f'{ch}_{n}{-sd}') for n in ('h3', 'b3b', 'b3')]; new = {}
            for f in range(max(F0, a0 - 4), min(F1, a1 + 3) + 1):
                r, q = R.get((ch, sd, f)), R.get((ch, -sd, f))
                if not r or not q: continue
                roll = rolled(sd, f); e = .72 * (1 - roll) + .41 * roll; p = np.array([np.interp(e, np.linspace(0, 1, 65), r['p'][:, i]) for i in range(3)]); V = r['cam'] - p; V /= np.linalg.norm(V)
                k = ease((f - (a0 - 4)) / 4) * ease((a1 + 4 - f) / 4); d = (p - np.array(r['up']) * .045 * HW[ch] + V * .115 * HW[ch] - q['p'][-1]) * k; sc.frame_set(f)
                for o, part in zip(H, (1, .67, .34)):
                    if o: M = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None; dl = Vector(d * part); new.setdefault(o.name, {})[f] = o.location + (M.to_3x3().inverted() @ dl if M else dl)
            for n, v in new.items():
                for f, x in v.items(): O[n].location = x; O[n].keyframe_insert('location', frame=f)
R = sample()
if '--grab' in a: grab(R); R = sample()
clean(); FC, NV = faces(); made = 0
for ch in PEOPLE:
    torso, mats, (u0, v0, du, dv) = cloth(ch)
    for sd in (-1, 1):
        arm = O[f'{ch}_n3{sd}']; fr = [f for f in FR if (ch, sd, f) in R]; keys, cuffs, y, vy, lastp, lastu = [], {}, 0., 0., None, None
        for f in fr:
            r = R[ch, sd, f]; p = r['p']; hw = HW[ch]; fore = p[-1] - p[40]; rise = float(fore @ r['up'] / (np.linalg.norm(fore) + 1e-9)); sag = (rise + .1) / 1.0
            V = r['cam'] - p[48]; V /= np.linalg.norm(V); t = p[52] - p[44]; t /= np.linalg.norm(t) + 1e-9; n = np.cross(V, t)
            vel = 0. if lastp is None or np.linalg.norm(p[48] - lastp) > .8 * hw or np.linalg.norm(r['cam'] - lastu) > .6 * hw else float((p[48] - lastp) @ n) / hw
            for _ in range(2): vy += (-vel * .55 - y) * .16 - vy * .22; y += vy                # cloth comes half a beat behind
            y = max(-.07, min(.07, y)); lastp, lastu = p[48], r['cam']
            vx, cu = build(r, rolled(sd, f), hw, sag, y, PATCH == sd); keys.append(vx); cuffs[f] = [round(float(q), 5) for q in cu]
        me = bpy.data.meshes.new(f'{ch}_sleeve{sd}'); me.from_pydata(keys[0].tolist(), [], [c for c, _ in FC]); o = bpy.data.objects.new(f'{ch}_sleeve{sd}', me)
        ink = arm.material_slots[0].material if arm.material_slots else None
        for m in (mats[0], ink, mats[1], mats[2]): me.materials.append(m)
        uv = me.uv_layers.new(name='UVMap'); g = np.array(keys[0])[:2 * N].reshape(N, 2, 3); W_ = np.linalg.norm(g[:, 1] - g[:, 0], axis=1).mean(); L_ = np.linalg.norm(np.diff(g.mean(1), axis=0), axis=1).sum()
        tv = np.array([v.co[:] for v in torso.data.vertices]) * np.array(torso.matrix_world.to_scale()); ext = np.sort(np.ptp(tv, 0)); kx, ky = W_ / ext[1] / (du * .8), L_ / ext[2] / (dv * .9)    # same threads per centimetre as the robe
        for poly, (_, slot) in zip(me.polygons, FC):
            poly.material_index = slot
            for li in poly.loop_indices:
                i = me.loops[li].vertex_index; k, side = (divmod(i, 2) if i < 2 * N else (i % 7, i % 2)); uv.data[li].uv = (u0 + du * kx * (side * .8 + .1), v0 + dv * ky * (.05 + .9 * k / N))
        for c in torso.users_collection: join(c, torso, o)
        for k, v in torso.items():
            if isinstance(v, (int, float)) or hasattr(v, 'to_list'):
                try: o[k] = v
                except TypeError: pass
        for p in ('visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter'): setattr(o, p, getattr(torso, p))
        for vx in keys:
            b = o.shape_key_add(name='f', from_mix=False); b.data.foreach_set('co', vx.astype(np.float32).ravel()); b.interpolation = 'KEY_LINEAR'
        K = me.shape_keys; K.use_relative = False; pos = [b.frame for b in K.key_blocks]; ad = K.animation_data_create(); ad.action = bpy.data.actions.new(f'{ch}_sleeve{sd}K'); c = ad.action.fcurves.new('eval_time')
        for f, q in zip(fr, pos): k = c.keyframe_points.insert(f, q, options={'FAST'}); k.interpolation = 'LINEAR'
        o['cuffs'] = json.dumps(cuffs); oa = o.animation_data_create(); oa.action = bpy.data.actions.new(f'{ch}_sleeve{sd}H'); c = oa.action.fcurves.new('hide_render'); last = None
        for f in FR:
            h = 0. if (ch, sd, f) in R and R[ch, sd, f]['on'] else 1.
            if h != last: k = c.keyframe_points.insert(f, h); k.interpolation = 'CONSTANT'; last = h
        made += 1
sc.frame_set(F0); print('SLEEVES_OK', made, 'sleeves', PEOPLE); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True); sys.stdout.flush(); os._exit(0)
