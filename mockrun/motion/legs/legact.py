"""legact.py: ONE pair of legs per person for a whole standing part, with Rick's leg moves (owner Dec 22 20:47Z: leg openings must stay consistent,
"more research on leg movement ... ready to implement for future renders").
Our standing legs are a flat painted card that cannot bend, so our people never use their legs while they act. This replaces that card, frame for
frame, by two tubes (_actleg+1, _actleg-1 and their feet ...F; rigread.py already reads that name). By construction:
  the hip end belongs to the body (it follows every lean and sway) and lies BACK behind the coat along the view line, so an opening never shows or switches
  the feet stand exactly where the painted feet stood; the painted feet's own steps (shape keys) are kept
Moves (Rick, LEG_AND_LIMB_RULES.md; frames in / hold / out; drop and knee as a share of the leg length):
  knee_pop  2 / 10 / 3   one knee gives, body sinks 5 %     hard word in an argument (#35 f839-856)
  land      3 / 4 / 5    both knees give, drop 10 %          comes down from a hop, a box, a step
  stance    3 / 21 / 3   both knees bowed out, drop 8 %      plants himself, furious (#24 f873-903; Rick 12 %, on our longer legs that is a squat)
  duck      6 / 10 / 5   knees forward, drop 25 %, feet stay  bang, something flies past (#34 f357-372; there the legs go short and straight by 40 %, which
                         on our people reads as a man who shrinks: second reader, Dec 22. So ours bend)
  bend      5 / 8 / 10   both knees forward, drop 16 %       plants or picks up something low (#24 f6-25)
  hop       crouch 5 (Rick 3; on our people that looked like one jump down), air 3, landing 3-4 frames; 'at' = the take-off frame: knees 25 % before, feet 20 % of the leg up, knees 13 % after (#10 f1342-1353)
            going somewhere = key the travel on the root (delta_location) from at to at+3 only; one-off gag, Rick never moves a queue by hopping
  shift     5 / 14 / 5   one foot steps out .22 leg lengths, body goes half way  cheers, gets comfortable (#04 f699-712)
The plan is a list, "at" = the frame on which the pose must be reached (the word, the bang, the landing):
  [{"char": "S13_shopman", "move": "knee_pop", "at": 1050, "side": 1}]           options: side (+1 / -1), size (1 = Rick's), hold, facing (+1 / -1: bend; left out = where the toes point)
Rick's legs act rarely (5 of 63 gesture strips, rule 358): at most one leg move per person per shot, on the shot's biggest word. More = LEGBUSY.
HANDS: when the body sinks, a hand at work on a thing that does not sink with it (door, tray of someone else, table) must stay where it was. Give
  --contacts C.json and those hands are pinned in the world during the move (grab, push, pull, or "world": true; a carried prop goes along with the body),
  or name them yourself: "pin": [1, -1] in the plan. PIN prints how much the arm had to reach; over 8 % = choose a smaller move.
  python bpyrun.py -- X.blend legact.py PLAN.json OUT.blend [--chars A,B] [--contacts C.json]     a person in --chars without a move still gets the one steady pair of legs
Order: after the acting, before hipsocket / hem_clean / hipover checks and before shadowfix (shadowfix_legs.py here = that tool, which also knows these legs).
On a blend that already went through shadowfix the new legs get their shadow here. Hands on a fixed prop: run gripfix afterwards, the body sinks."""
import bpy, sys, os, re, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard
from linklike import link_like
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; PLAN = json.load(open(a[0])); OUT = a[1]
CH = set(filter(None, (a[a.index('--chars') + 1] if '--chars' in a else '').split(','))) | {p['char'] for p in PLAN}
O = bpy.data.objects; sc = bpy.context.scene; BACK, INSET = .036, .035; TORSO = re.compile(r'_btop(_q\w+|_y[+-]?\d+)?$')
MOVES = dict(knee_pop=dict(t=(2, 10, 3), drop=.05, knee=.55), land=dict(t=(3, 4, 5), drop=.10, knee=.85), stance=dict(t=(3, 21, 3), drop=.08, knee=.85), duck=dict(t=(6, 10, 5), drop=.25, knee=1.), bend=dict(t=(5, 8, 10), drop=.16), shift=dict(t=(5, 14, 5), drop=0., step=.22), hop=dict(t=(4, 3, 4), drop=.25))
HOP = {-7: 0., -6: -.05, -5: -.13, -4: -.21, -3: -.25, -2: -.24, -1: -.09, 0: .10, 1: .20, 2: .17, 3: 0., 4: -.13, 5: -.07, 6: -.025, 7: -.005, 8: 0.}      # body height per frame from take-off, share of the leg length (#10 f1342-1353)
TUCK = {0: .02, 1: .07, 2: .07}      # knees give a little in the air (second reader, Dec 22)
EV = json.load(open(a[a.index('--contacts') + 1])) if '--contacts' in a else []; EV = EV.get('events', EV) if isinstance(EV, dict) else EV
CAMS = sorted([k for k in sc.timeline_markers if k.camera], key=lambda k: -k.frame)
def camof(f): return next((k.camera for k in CAMS if k.frame <= f), sc.camera)
def sm(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def env(p, f):
    if p['move'] == 'hop': return float(-7 < f - p['at'] < 8)
    t0, h, t1 = MOVES[p['move']]['t']; h = p.get('hold', h); return sm((f - p['at'] + t0) / t0) if f <= p['at'] else 1 - sm((f - p['at'] - h) / t1)
def fcv(ob, path, n):
    ad = ob.animation_data or ob.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(ob.name + '_legact')
    elif ad.action.users > 1: ad.action = ad.action.copy()
    return [ad.action.fcurves.find(path, index=i) or ad.action.fcurves.new(path, index=i) for i in range(n)]
def put(c, V, how='LINEAR'):
    for f, v in V.items(): c.keyframe_points.insert(f, v, options={'FAST'}).interpolation = how
    c.update()
def art(o):
    """hip, ankle, toe of both painted legs as points of the card (own x, z), stroke width in card units"""
    A = beancard.raw(beancard.image_of(o))[:, :, 3] > .5; h, w = A.shape; V = [v.co for v in (o.data.shape_keys.reference_key.data if o.data.shape_keys else o.data.vertices)]
    x0, x1, z0, z1 = min(v.x for v in V), max(v.x for v in V), min(v.z for v in V), max(v.z for v in V); X = lambda c: x0 + (x1 - x0) * (c + .5) / w; Z = lambda r: z0 + (z1 - z0) * (r + .5) / h
    ys = np.nonzero(A.any(1))[0]; lo, hi = ys.min(), ys.max(); R = {r: beancard._runs(A[r]) for r in ys}
    two = [r for r in ys if len(R[r]) == 2 and lo + .15 * (hi - lo) < r < hi - .1 * (hi - lo)]; assert two, o.name + ': no two separate legs in the picture'
    wd = float(np.median([q - p for r in two for p, q in R[r]])); top = max(two); ankle = min(two); res = []
    split = sum(R[ankle][0][1:] + R[ankle][1][:1]) / 2; feet = A[lo:int(lo + .12 * (hi - lo))].any(0)
    for k in (0, 1):
        p, q = R[top][k]; u, v = R[ankle][k]; c = (u + v) / 2; cols = np.nonzero(feet)[0]; cols = cols[cols < split] if k == 0 else cols[cols >= split]
        toe = cols.min() + wd / 2 if c - cols.min() > cols.max() - c else cols.max() - wd / 2
        lowrow = lo + wd / 2; mid = int((top + ankle) / 2); m = R[mid][k] if len(R[mid]) == 2 else (c - wd / 2, c + wd / 2)
        res.append(dict(hip=(X((p + q) / 2), Z(top)), ankle=(X(c), Z(lowrow)), toe=(X(toe), Z(lowrow)), bow=X(sum(m) / 2) - (X((p + q) / 2) + X(c)) / 2))
    return res, wd * (x1 - x0) / w
def onquad(o, dg, p):
    """card point p (x, z of the rest shape) on the card as posed on this frame, shape keys included"""
    B = [v.co for v in (o.data.shape_keys.reference_key.data if o.data.shape_keys else o.data.vertices)]; m = o.evaluated_get(dg).data; best = None
    for pl in o.data.polygons:
        vs = pl.vertices; xs = [B[i].x for i in vs]; zs = [B[i].z for i in vs]
        if min(xs) - 1e-5 <= p[0] <= max(xs) + 1e-5: best = (vs, min(xs), max(xs), min(zs), max(zs)); break
    if best is None: vs = o.data.polygons[0].vertices; xs = [B[i].x for i in vs]; zs = [B[i].z for i in vs]; best = (vs, min(xs), max(xs), min(zs), max(zs))
    vs, x0, x1, z0, z1 = best; u, t = (p[0] - x0) / (x1 - x0), (p[1] - z0) / (z1 - z0); W = Vector((0, 0, 0))
    for i in vs: b = B[i]; W += m.vertices[i].co * ((u if b.x > (x0 + x1) / 2 else 1 - u) * (t if b.z > (z0 + z1) / 2 else 1 - t))
    return o.matrix_world @ W
def tube(n, src, r, pts):
    if n in O: bpy.data.objects.remove(O[n])
    cu = bpy.data.curves.new(n, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True; cu.resolution_u = 12
    s = cu.splines.new('NURBS' if pts > 2 else 'POLY'); s.points.add(pts - 1)
    if pts > 2: s.order_u = 3; s.use_endpoint_u = True
    o = bpy.data.objects.new(n, cu); link_like(o, src); cu.materials.append(src.material_slots[0].material); o['legact'] = 1; return o
for ch in sorted(CH):
    lean = O[ch + '_lean']; root = O[ch]; kids = [o for o in O if o.name.startswith(ch + '_') and '_SHW' not in o.name]; T = [o for o in kids if TORSO.search(o.name)]
    cards = [o for o in kids if o.type == 'MESH' and re.search(r'_body_blegs\w*$', o.name)]; ink = O[ch + '_n31']; J = [p for p in PLAN if p['char'] == ch]
    if len(J) > 1: print('   LEGBUSY', ch, len(J), 'leg moves in one blend: Rick has about 1 in 12 gestures')
    hip, ank, toe, L0, FR, card_at = {}, {}, {}, {}, [], {}; ART = {o.name: art(o) for o in cards}; W = {}
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); c = next((o for o in cards if not o.hide_render), None)
        if root.hide_render or c is None or not any(not o.hide_render for o in T): continue
        dg = bpy.context.evaluated_depsgraph_get(); FR.append(f); card_at[f] = c; L0[f] = lean.matrix_world.copy(); W[f] = [[onquad(c, dg, q[k]) for k in ('hip', 'ankle', 'toe')] for q in ART[c.name][0]]
    if not FR: print('   LEGACT', ch, 'never stands on a painted leg card, skipped'); continue
    ref = {}      # hip points in the body's own space: taken once per leg picture, where the body leans least, so they never slide on the coat
    for c in {card_at[f] for f in FR}:
        fs = [f for f in FR if card_at[f] == c]; r = min(fs, key=lambda f: abs(L0[f].to_euler().y)); ref[c.name] = [L0[r].inverted() @ (W[r][k][0]) + Vector((0, 0, INSET)) for k in (0, 1)]
    segs = [];
    for f in FR: segs[-1].append(f) if segs and segs[-1][-1] == f - 1 else segs.append([f])
    dz, dx, PT, FT, stretch = {}, {}, {0: {}, 1: {}}, {0: {}, 1: {}}, []
    for f in FR:
        c = card_at[f]; up = Vector((0, 0, 1)); X = root.matrix_world.to_3x3().col[0].normalized(); LG = [(L0[f] @ ref[c.name][k] - W[f][k][1]).length for k in (0, 1)]; LEN = sum(LG) / 2
        E = [(p, env(p, f) * p.get('size', 1)) for p in J if f >= p['at'] - 12 and env(p, f) > 0]; drop = sum(MOVES[p['move']]['drop'] * (0. if p['move'] == 'hop' else e * e) for p, e in E) * LEN      # squared: a leg of fixed length bulges with the ROOT of the drop, so the knee itself eases and never snaps straight
        sh = Vector((0, 0, 0)); foot = [Vector((0, 0, 0)), Vector((0, 0, 0))]
        for p, e in E:
            if p['move'] == 'shift':
                k = 0 if p.get('side', 1) < 0 else 1; d = X * ((-1 if k == 0 else 1) * MOVES['shift']['step'] * LEN); d.z = 0; foot[k] = d * e + up * (.05 * math.sin(math.pi * e)); sh = d * e * .5
        for p, e in E:
            if p['move'] == 'hop': h = HOP[f - p['at']] * LEN * p.get('size', 1); drop -= h; foot = [v + up * (max(0., h) + TUCK.get(f - p['at'], 0.) * LEN) for v in foot]      # feet leave the ground with the body, knees bend only below standing height
        dz[f], dx[f] = -drop, sh; cp = camof(f).matrix_world.translation
        for k in (0, 1):
            H = L0[f] @ ref[c.name][k] + sh - up * drop; A, Q = W[f][k][1] + foot[k], W[f][k][2] + foot[k]; H = cp + (H - cp) * (1 + BACK / (H - cp).length); D = A - H; d = D.length; s = -1 if k == 0 else 1
            R0 = L0[f] @ ref[c.name][k]; R0 = cp + (R0 - cp) * (1 + BACK / (R0 - cp).length); full = (R0 - W[f][k][1]).length * (1 + .003 * min(1., sum(e for p, e in E)) ** 2); side = X * (ART[c.name][0][k]['bow'] or 0)
            for p, e in E:      # rounded knee: the leg is an arc like Rick's, not two sticks
                m = p['move']; fw = p.get('facing') or (1 if (Q - A).dot(X) > 0 else -1)      # knees bend to where the toes point
                dirv = {'knee_pop': X * (s if k == (0 if p.get('side', 1) < 0 else 1) else 0), 'land': X * s, 'stance': X * s, 'bend': X * fw, 'duck': X * fw, 'hop': X * fw, 'shift': X * s if k == (0 if p.get('side', 1) < 0 else 1) else X * 0}.get(m)
                if dirv is not None and dirv.length > .01: bend = MOVES[m].get('knee', 1.25) * .5 * math.sqrt(max(0., full * full - d * d)) if m != 'shift' else .16 * LEN * math.sin(math.pi * min(1., e)); side = side * (1 - min(1., e)) + dirv.normalized() * bend
            if d > full * 1.06: stretch.append(f)
            K = H.lerp(A, .5) + side; far = lambda v: cp + (v - cp) * (1 + .6 * BACK / (v - cp).length); PT[k][f] = [H, far(H.lerp(K, .62) + side * .10), far(K), A.lerp(K, .62) + side * .10, A]; FT[k][f] = [A, Q]      # far: a bent leg also stays clearly behind the coat
    if any(abs(v) > 1e-6 or dx[f].length > 1e-6 for f, v in dz.items()):
        span = lambda p: (p['at'] - 7, p['at'] + 8) if p['move'] == 'hop' else (p['at'] - MOVES[p['move']]['t'][0], p['at'] + p.get('hold', MOVES[p['move']]['t'][1]) + MOVES[p['move']]['t'][2])
        pin = {}; EASE = 5      # side -> {frame: weight}: how far that hand stays where it is in the world; full while it is at work, eased off over 5 frames
        for p in J:
            u, v = span(p)
            for s in p.get('pin', []): pin.setdefault(int(s), {}).update({f: 1. for f in range(u, v + 1)})
            for e in EV:
                if e.get('char') == ch and 'grab' in e and (e.get('kind') in ('grab', 'push', 'pull', 'knock') or e.get('world')) and e['grab'] <= v and e['release'] >= u: 
                    q = pin.setdefault(int(str(e['hand']).replace('h3', '')), {}); q.update({f: max(q.get(f, 0.), sm((f - e['grab'] + 2 + EASE) / EASE) if f < e['grab'] - 2 else 1 - sm((f - e['release'] - 2) / EASE) if f > e['release'] + 2 else 1.) for f in range(u, v + 1)})
        HN = {(s, k): O['%s_%s%d' % (ch, k, s)] for s in pin for k in ('ap', 'b3', 'b3b', 'h3')}; was = {}
        for f in sorted(set().union(*pin.values())) if pin else []: sc.frame_set(f); was[f] = {k: o.matrix_world.translation.copy() for k, o in HN.items()}
        C = fcv(lean, 'delta_location', 3); old = {f: [c.evaluate(f) for c in C] for f in range(sc.frame_start, sc.frame_end + 1)}
        for i, c in enumerate(C):
            V = dict((f, old[f][i]) for f in old)
            for f in FR:
                sc.frame_set(f); v = lean.parent.matrix_world.to_3x3().inverted() @ (dx[f] + Vector((0, 0, dz[f]))) if lean.parent else dx[f] + Vector((0, 0, dz[f])); V[f] += v[i]
            put(c, V)
        for s, wt in pin.items():
            fs = sorted(f for f in wt if f in was); K = {k: {} for k in ('b3', 'b3b', 'h3')}; worst = 0.
            for f in fs:
                sc.frame_set(f); d = (was[f][(s, 'h3')] - HN[(s, 'h3')].matrix_world.translation) * wt[f]; now = {k: HN[(s, k)].matrix_world.translation.copy() for k in ('ap', 'b3', 'b3b', 'h3')}; ln = lambda P: sum((P[x] - P[y]).length for x, y in (('b3', 'ap'), ('b3b', 'b3'), ('h3', 'b3b')))
                new = dict(now, b3=now['b3'] + d * .33, b3b=now['b3b'] + d * .70, h3=now['h3'] + d); worst = max(worst, abs(ln(new) / ln(now) - 1))
                for k in K: o = HN[(s, k)]; K[k][f] = o.location + (o.parent.matrix_world @ o.matrix_parent_inverse).to_3x3().inverted() @ (new[k] - now[k])
            for k, D in K.items():
                for i, c in enumerate(fcv(HN[(s, k)], 'location', 3)):
                    edge = {f: c.evaluate(f) for f in (fs[0] - 1, fs[-1] + 1)} if len(c.keyframe_points) else {}; put(c, {**edge, **{f: v[i] for f, v in D.items()}})
            print('   PIN', ch, 'hand', s, 'f%d-%d' % (fs[0], fs[-1]), 'arm length changes by at most %.0f %%' % (worst * 100))
    r = ART[cards[0].name][1] / 2 * cards[0].matrix_world.to_scale().x; vis = set(FR)
    for k in (0, 1):
        for n, D, m in ((f'{ch}_actleg{2 * k - 1:+d}', PT[k], 5), (f'{ch}_actleg{2 * k - 1:+d}F', FT[k], 2)):
            o = tube(n, ink, r * (1.05 if m == 2 else 1), m)
            for j in range(m):
                cs = fcv(o.data, f'splines[0].points[{j}].co', 4)
                for i in range(4): put(cs[i], {f: (*D[f][j], 1.)[i] for f in FR})
            hc = fcv(o, 'hide_render', 1)[0]; hv = fcv(o, 'hide_viewport', 1)[0]
            for c in (hc, hv): put(c, {f: float(f not in vis) for s in segs for f in (s[0] - 1, s[0], s[-1], s[-1] + 1)} | {sc.frame_start: float(sc.frame_start not in vis)}, 'CONSTANT')
    lr = O.get(ch + '_SHWL'); model = next((O[c.name + '_SHW'] for c in cards if c.name + '_SHW' in O), None); tw = 0
    if lr and model:      # the blend went through shadowfix already: give the new legs their shadow twins here, built the way shadowfix builds them
        for n in [f'{ch}_actleg{x}{y}' for x in ('+1', '-1') for y in ('', 'F')]:
            o = O[n]; q = O.get(n + '_SHW')
            if q: bpy.data.objects.remove(q)
            q = o.copy(); q.name = n + '_SHW'; [c.objects.unlink(q) for c in list(q.users_collection)]; link_like(q, model); q.data = o.data.copy(); q.data.bevel_depth = o.data.bevel_depth * 2.6; tw += 1
            if o.data.animation_data and o.data.animation_data.action:
                q.data.animation_data_create(); q.data.animation_data.action = o.data.animation_data.action
            q.visible_camera = q.visible_diffuse = q.visible_glossy = q.visible_transmission = q.visible_volume_scatter = False; q.visible_shadow = True; o.visible_shadow = False
            q.constraints.clear(); c = q.constraints.new('COPY_TRANSFORMS'); c.name = 'SF_same'; c.target = o; c.target_space = 'CUSTOM'; c.space_object = root; q.parent = lr; q.matrix_parent_inverse.identity(); c.owner_space = 'LOCAL'
    for c in cards:
        for o in [c] + [x for x in O if x.name == c.name + '_SHW']:
            h = fcv(o, 'hide_render', 1)[0]; h.keyframe_points.clear(); put(h, {sc.frame_start: 1.}, 'CONSTANT')
    print('LEGACT', ch, 'f%d-%d' % (FR[0], FR[-1]), 'moves', [(p['move'], p['at']) for p in J] or 'none', 'thickness %.3f m' % (2 * r), 'STRETCH f%s' % stretch[:6] if stretch else 'no stretch', '| %d shadow twins' % tw if tw else '| no shadow twins yet: run shadowfix_legs.py last')
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('LEGACT_OK', OUT); sys.stdout.flush()
