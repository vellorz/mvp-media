"""bl_armrest.py: resting arms that differ from person to person (owner Dec 22: "characters share the same leg stances and arm positions").
Plays scene['arm_rest'] = [[char, side, f0, f1, rest], ...] (written by bl_stance.py / bl_act.py) on standing people. LAST arm step, after
limbfix.sh / armpose.py, which hang every idle arm the same way; then track M's farhide.py check.
rests: down hip front behind crossed hold chin wave. Layers follow the owner's rule: on an angled body the near arm lies wholly in front and
the far arm is wholly hidden behind; from the front both show, one each side. A change of rest is eased over 6 frames, and the arm breathes a little.
  python bpyrun.py -- X.blend bl_armrest.py OUT.blend [--contacts C.json] [--chars REGEX] [--check]
Left alone: a hand with a contact (+-6 f), walking frames, people without an arm_rest line.
--check (armvary): two people side by side in a shot with both hands within .15 HW of each other's = FAIL."""
import bpy, sys, os, re, json, math
import numpy as np
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:]; OUT = argv[0]; CHECK = '--check' in argv; O, sc = bpy.data.objects, bpy.context.scene
arg = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
WHO = re.compile(arg('--chars', '.')); a, b = sc.frame_start, sc.frame_end; BODY = re.compile(r'_btop(?:_y([+-]\d+))?$'); DZ = .012
con = json.load(open(arg('--contacts'))) if arg('--contacts') and os.path.exists(arg('--contacts')) else []
con = con if isinstance(con, list) else next((v for v in con.values() if isinstance(v, list)), [])
# hand and elbow from the torso centre, head widths, +x = outwards on the arm's own side (front view)
FRONT = {'down': ((.43, -.42), (.47, -.02)), 'hip': ((.33, -.27), (.70, .04)), 'front': ((.06, -.24), (.47, -.10)), 'behind': ((.10, -.20), (.50, -.02)),
         'crossed': ((-.13, .05), (.44, -.12)), 'hold': ((.14, .04), (.45, -.24)), 'chin': ((.03, .40), (.46, -.12)), 'wave': ((.72, .42), (.60, .02))}
# near arm of an angled body: hand x from the centre towards where he faces, elbow x from his own shoulder
SIDE = {'down': ((-.02, -.44), (-.10, -.06)), 'hip': ((-.06, -.24), (-.40, .00)), 'front': ((.30, -.22), (-.08, -.24)), 'behind': ((-.36, -.26), (-.26, .02)),
        'crossed': ((.22, .06), (-.10, -.18)), 'hold': ((.40, .00), (-.04, -.26)), 'chin': ((.24, .40), (.00, -.16)), 'wave': ((.62, .40), (.30, -.02))}


def fcu(o): return next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None) if o.animation_data and o.animation_data.action else None
def shown(o, f): c = fcu(o); return not (c.evaluate(f) > .5 if c else o.hide_render)
def ease(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def busy(ch, sd, f):
    """a hand at work (contacts of track B: grab..release, or f0..f1) is not a resting hand"""
    for e in con:
        if not isinstance(e, dict) or e.get('char') != ch or not e.get('hand') or e['hand'].endswith('-1') != (sd == -1): continue
        f0 = next((e[k] for k in ('grab', 'f0', 'start', 'frame') if e.get(k) is not None), None); f1 = next((e[k] for k in ('release', 'f1', 'end') if e.get(k) is not None), b)
        if f0 is not None and f0 - 6 <= f <= f1 + 6: return True
    return False


BB = {}
def middle(t):
    """centre of the body as painted, not of its card, in the card's own coordinates"""
    im = next(n.image for n in t.material_slots[0].material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image)
    if im.name not in BB:
        w, h = im.size; q = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(q); m = q.reshape(h, w, 4)[..., 3] > .5; y, x = np.nonzero(m.any(1))[0], np.nonzero(m.any(0))[0]
        BB[im.name] = ((x[0] + x[-1]) / 2 / w, (y[0] + y[-1]) / 2 / h)
    u, v = BB[im.name]; vs = [q.co for q in t.data.vertices]; lo, hi = ([f(q[i] for q in vs) for i in range(3)] for f in (min, max)); return Vector((lo[0] + u * (hi[0] - lo[0]), (lo[1] + hi[1]) / 2, lo[2] + v * (hi[2] - lo[2])))


R = {}
for ch, sd, f0, f1, rest in json.loads(sc.get('arm_rest', '[]')):
    if WHO.search(ch) and rest in FRONT: R.setdefault(ch, {}).setdefault(int(sd), []).append((f0, f1, rest))
P = {}                                                     # character -> its parts
for ch in R:
    kids = [o for o in O if o.name.startswith(ch + '_') and not o.name.endswith('_SHW')]; hd = next((o for o in kids if '_d_' in o.name and o.type == 'MESH'), None)
    legs = [o for o in kids if re.search(r'_body_blegs(_st\d+)?$', o.name)]; ts = [o for o in kids if o.type == 'MESH' and BODY.search(o.name)]
    if not hd or not ts or not legs: print('ARMREST skip', ch); continue
    xs = [v.co.x for v in hd.data.vertices]; P[ch] = dict(hd=hd, w=(max(xs) - min(xs)) * 804 / 1024, legs=legs, ts=ts, ph=sum(map(ord, ch)) % 40)
D, rows = {}, {}
for f in range(a, b + 1) if not CHECK else sorted({(m.frame + 24) for m in sc.timeline_markers if a <= m.frame + 24 <= b} | {(a + b) // 2}):
    sc.frame_set(f); cam = sc.camera.matrix_world.translation.copy()
    for ch, p in P.items():
        t = next((o for o in p['ts'] if shown(o, f)), None)
        if not t or not any(shown(o, f) for o in p['legs']): continue
        hw = p['w'] * sum(p['hd'].matrix_world.to_scale()) / 3; M = t.matrix_world
        C = M @ middle(t); X = (M.to_3x3() @ Vector((1, 0, 0))).normalized(); Z = (M.to_3x3() @ Vector((0, 0, 1))).normalized()
        if X.dot(sc.camera.matrix_world.to_3x3() @ Vector((1, 0, 0))) < 0: X = -X
        y = int(BODY.search(t.name)[1] or 0); F = (1 if y > 0 else -1) if 22 <= abs(y) <= 112 else 0; back = abs(y) > 112
        for sd, segs in R[ch].items():
            e = [O.get(f'{ch}_{k}{sd}') for k in ('ap', 'b3', 'b3b', 'h3')]
            if not all(e) or busy(ch, sd, f): continue
            i = next((k for k, s in enumerate(segs) if s[0] <= f <= s[1]), None)
            if i is None: continue
            if CHECK:
                q = e[3].matrix_world.translation - C; rows.setdefault(f, {}).setdefault(ch, {})[sd] = (q.dot(X) / hw, q.dot(Z) / hw, bool(F and sd == F)); continue
            A = e[0].matrix_world.translation - C; ax, az = A.dot(X) / hw, A.dot(Z) / hw; far = F and sd == F; br = .010 * math.sin((f + p['ph']) / 7.5)

            def pose(rest):
                if F and not far: (hx, hz), (ex, ez) = SIDE[rest]; return Vector((F * hx, hz)), Vector((ax + F * ex, ez))
                if far: return Vector((F * .10, -.20)), Vector((F * .14, .06))                     # inside the outline, behind the body
                (hx, hz), (ex, ez) = FRONT[rest]; s = -sd if back else sd; return Vector((s * hx, hz)), Vector((s * ex, ez))
            h, el = pose(segs[i][2])
            if i and f - segs[i][0] < 6: h0, e0 = pose(segs[i - 1][2]); k = ease((f - segs[i][0] + 1) / 6); h, el = h0.lerp(h, k), e0.lerp(el, k)
            h, el = h + Vector((br * .5, br)), el + Vector((0, br * .6)); A2 = Vector((F * .12 if far else ax, min(az, .36)))
            mid = (8 * el - A2 - h) / 6; deep = 1 if far or (back and segs[i][2] in ('front', 'crossed', 'hold', 'chin')) or (not F and not back and segs[i][2] == 'behind') else -1
            for o, q in zip(e, (A2, mid, mid, h)):
                w = C + X * q.x * hw + Z * q.y * hw; ray = w - cam; w = cam + ray * (1 + deep * DZ * hw / .43 / max(ray.length, .1) * 2)
                pm = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None; D.setdefault(o.name, {})[f] = (pm.inverted() @ w) if pm else w
if CHECK:
    bad = set()
    for f, r in rows.items():
        ks = [k for k in r if len(r[k]) == 2]
        for i, k in enumerate(ks):
            for j in ks[i + 1:]:
                A, B = ([q[:2] for q in r[x].values() if not q[2]] for x in (k, j))
                if len(A) == len(B) and all(math.dist(u, v) < .15 for u, v in zip(A, B)): bad.add((k, j))
    n = sum(len(v) for v in list(rows.values())[:1]); print('ARMVARY', 'FAIL' if len(bad) > n / 4 else 'PASS', len(bad), 'pairs alike of', n, 'people', sorted(bad)[:8]); sys.stdout.flush(); os._exit(int(len(bad) > n / 4))
for n, d in D.items():
    o = O[n]; o.animation_data or o.animation_data_create(); A_ = o.animation_data.action
    if not A_: A_ = o.animation_data.action = bpy.data.actions.new(n + 'Action')
    fr = sorted(d); hold = [f for x in ([fr[0] - 1] if fr[0] > a else []) + ([fr[-1] + 1] if fr[-1] < b else []) for f in [x]]
    for i in range(3):
        fc = A_.fcurves.find('location', index=i); keep = {f: fc.evaluate(f) if fc else o.location[i] for f in hold}; fc = fc or A_.fcurves.new('location', index=i)
        for f, v in {**keep, **{f: d[f][i] for f in fr}}.items(): fc.keyframe_points.insert(f, v, options={'FAST'}).interpolation = 'LINEAR'
        fc.update()
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT)); print('ARMREST_OK', len(R), 'people', len(D) // 4, 'arms'); sys.stdout.flush()
