# bl_facealive.py (track C, fix 2): FACES ALIVE. No visible face holds one drawing longer than GAPMAX frames unless the frame is inside a
# marked HOLD beat. Long runs get Rick-style micro swaps that keep the expression: blink (half 1 f, closed 2 f, half 1 f), brow flick
# (4-6 f), eye dart (5-8 f) from facevariants.py cards (<kind>_h_<key>+blink@F.png ...). Mouths are NOT touched (rule 635: they move
# only on spoken lines; the lip-sync pass owns them). Characters in one shot are staggered 4-8 f (BUILD_ORDER v9: blinks staggered 4-8 f).
# Deterministic (rule 718): the event pattern is a hash of character name and frame, never random.
# HOLD beats: scene['holds'] = json {"<ch>": [[f0, f1], ...]} (deadpan holds the script marks, Rick #04 chef f929-1099).
#   blender -b X.blend -P bl_facealive.py -- OUT.blend    env FACEVARDIR, GAPMIN 9, GAPMAX 16 (Rick listener holds 9-16 f), SHOTS
# Run AFTER the face/lip-sync passes and BEFORE bl_turnsync (turned twins then follow the variant on the same frame).
# Then checks/facealive.py must PASS.
import bpy, sys, os, re, json, hashlib
E = os.environ.get
O = bpy.data.objects; sc = bpy.context.scene
FV = E('FACEVARDIR', '')
GAPMIN, GAPMAX = int(E('GAPMIN', 9)), int(E('GAPMAX', 16))
EVENTS = [('blink', [('blinkhalf', 1), ('blink', 2), ('blinkhalf', 1)]),
          ('brow', [('browup', 5)]),
          ('blink', [('blinkhalf', 1), ('blink', 1), ('blinkhalf', 1)]),
          ('dart', [('lookL', 6)]),
          ('blink', [('blinkhalf', 1), ('blink', 2), ('blinkhalf', 1)]),
          ('dart', [('lookR', 7)])]


# eyes already shut or squeezed (laugh arcs, wince): no blink and no dart over them, the brows may still flick (draft check Q78)
CLOSED = set(re.findall(r"'(\w+)'", re.search(r'CLOSED = \{(.*?)\}', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'facevariants.py')).read(), re.S)[1]))


def h(*a):
    return int(hashlib.sha1('|'.join(map(str, a)).encode()).hexdigest()[:8], 16)


def _kins(fc, f, v):
    kp = fc.keyframe_points.insert(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v)
    kp.interpolation = 'CONSTANT'


def hfc(o, make=False):
    ad = o.animation_data
    if make:
        if not ad: ad = o.animation_data_create()
        if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
        return ad.action.fcurves.find('hide_render') or ad.action.fcurves.new('hide_render')
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None


def hid(o, f):
    fc = hfc(o); return fc.evaluate(f) > .5 if fc else o.hide_render


def setvis(o, f, show):
    for tw in ('', '_SHW'):
        oo = O.get(o.name + tw)
        if oo: _kins(hfc(oo, True), f, 0.0 if show else 1.0)


def img_path(o):
    for s in o.material_slots:
        m = s.material
        if m and m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image: return bpy.path.abspath(n.image.filepath) or n.image.name
    return ''


def twin(src, name, path):
    if name in O: return O[name]
    if not os.path.exists(path): return None
    im = bpy.data.images.load(path, check_existing=True)
    made = None
    for tw in ('', '_SHW'):
        so = O.get(src.name + tw)
        if not so: continue
        no = so.copy(); no.name = name + tw; no.animation_data_clear(); no.hide_render = True
        for c in so.users_collection: c.objects.link(no)
        for sl in no.material_slots:
            if not sl.material: continue
            mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
            for n in mt.node_tree.nodes:
                if n.type == 'TEX_IMAGE': n.image = im
        if tw == '': made = no
    return made


def run():
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc.get('shots', {'ALL': [sc.frame_start, sc.frame_end]}))
    holds = json.loads(sc.get('holds', '{}')) if isinstance(sc.get('holds', '{}'), str) else dict(sc['holds'])
    only = set(filter(None, E('SHOTS', '').split(',')))
    total = 0
    for S, (a, b) in sorted(shots.items()):
        if only and S not in only: continue
        roots = sorted(o.name for o in O if o.type == 'EMPTY' and any(x.name.startswith(o.name + '_d_') for x in O) and (S == 'ALL' or o.name.startswith(S + '_')))
        for ci, ch in enumerate(roots):
            faces = [o for o in O if re.match(re.escape(ch) + r'_d_[^~+]+$', o.name) and o.type == 'MESH' and not o.name.endswith('_SHW')]
            hl = holds.get(ch, []) + holds.get(ch.split('_', 1)[-1], [])
            vis = {f: next((o for o in faces if not hid(o, f)), None) for f in range(a - 1, b + 2)}
            # runs of the same drawing, cut at HOLD frames
            runs = []; cur = None
            for f in range(a, b + 1):
                o = vis[f]; inhold = any(x <= f <= y for x, y in hl)
                if o is None or inhold or '@' in o.name and not o.name.endswith('@F'):
                    cur = None; continue          # legacy angled drawings have no variants: leave them to turnsync
                if cur and cur[2] is o: cur[1] = f
                else: cur = [f, f, o]; runs.append(cur)
            plan = {}
            ei = h(ch) % len(EVENTS)
            for f0, f1, o in runs:
                if f1 - f0 + 1 <= GAPMAX: continue
                kind = os.path.basename(img_path(o)).split('_h_')[0]
                key = o.name[len(ch) + 3:].split('@')[0]
                t = f0 + 4 + (ci * 5) % 9 + h(ch, f0) % 4          # stagger between characters
                while t < f1 - 2:
                    name, seq = EVENTS[ei % len(EVENTS)]; ei += 1
                    if key in CLOSED: name, seq = EVENTS[1]
                    ft = t
                    for var, n in seq:
                        tw = twin(o, '%s_d_%s+%s' % (ch, key, var), os.path.join(FV, '%s_h_%s+%s@F.png' % (kind, key, var)))
                        for k in range(n):
                            if ft <= f1 - 1 and tw: plan[ft] = (o, tw)
                            ft += 1
                    t = ft + GAPMIN + h(ch, t) % (GAPMAX - GAPMIN + 1)
            if not plan: continue
            tws = {tw for _, tw in plan.values()}
            for f in range(a, b + 1):
                if f in plan:
                    o, tw = plan[f]; setvis(o, f, False)
                    for t in tws: setvis(t, f, t is tw)
                else:
                    for t in tws: setvis(t, f, False)
                    if vis[f] is not None and (f - 1) in plan: setvis(vis[f], f, True)
            for t in tws: setvis(t, b + 1, False); setvis(t, a - 1, False)
            total += len(plan)
            print('FACEALIVE %s %s micro-swap frames %d' % (S, ch, len(plan)))
    print('FACEALIVE done, frames changed', total)


run()
if '--' in sys.argv:
    OUT = sys.argv[sys.argv.index('--') + 1]
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('FACEALIVE_OK', OUT)
