"""bl_act.py: the acting sheet of a shot, put into a FINISHED blend: which face on which word, which way the body stands, what the head
looks at (owner Dec 22: faces match what is acted; nobody stares at the wall). Every part stays a flat card; turns are one-frame swaps (Rick 7 of 8).
  KITS=kit_lisbon:kit_cast2:kit_draft python bpyrun.py -- X.blend bl_act.py OUT.blend PLAN.json [--check]
PLAN = {"S03_monk": {"face": [[275, "wistful"], [297, "homesick"], [306, null]],      key of the kit, null = what the scene had
                     "body": [[275, 30]],                                             degrees, + = to the viewer's right, 180 = back
                     "look": [[275, "BUBBLE_home"], [300, "cam"], [320, "left"]]}}     an object, or cam / left / right / away / null
Frames before the first entry of a track stay as they were. Blinks, brow lifts and eye darts of the scene are kept and moved onto the new face; frames
with a talking mouth keep their face and only take the new view. Order: bl_act, bl_queue, bl_stance, armpose.
--check: nothing is written; facefit (the planned face is the one on screen) and gazecheck (the head points to the side its target is on)."""
import bpy, sys, os, re, json
from bpy_extras.object_utils import world_to_camera_view as w2c
argv = sys.argv[sys.argv.index('--') + 1:]; CHECK = '--check' in argv; OUT, PLAN = argv[0], json.load(open(argv[1]))
KITS = [d for d in os.environ.get('KITS', '').split(':') if d]; O, sc = bpy.data.objects, bpy.context.scene; a, b = sc.frame_start, sc.frame_end
HEAD = re.compile(r'_d_([a-zA-Z_]+?)((?:\+[A-Za-z]+)*)(?:~(QR|QL|PR|PL|B)|@(\w+))?(\.\d+)?$'); BODY = re.compile(r'_btop(?:_y([+-]\d+))?$')
LEG = {'@L1': 'F', '@R1': 'F'}; bad = []


def at(track, f, none=None):
    hit = [v for g, v in track or [] if g <= f]; return hit[-1] if hit else none


def fcu(o): return next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None) if o.animation_data and o.animation_data.action else None
def shown(o, f): c = fcu(o); return not (c.evaluate(f) > .5 if c else o.hide_render)
def view_of(yaw): y = (yaw + 180) % 360 - 180; m = abs(y); return 'F' if m < 22 else 'B' if m > 112 else ('Q' if m < 68 else 'P') + ('R' if y > 0 else 'L')


def join(c, o, t):
    c.objects.link(t); L = c.collection_objects if hasattr(c, 'collection_objects') else (); names = [x.name for x in c.objects]
    if len(L) == len(names): L[names.index(t.name)].light_linking.link_state = L[names.index(o.name)].light_linking.link_state


def path(sub, *names):
    for n in names:
        for k in KITS:
            p = os.path.join(k, sub, n)
            if os.path.exists(p): return p


def twin(src, name, p):
    t = O.get(name)
    if t: return t
    t = src.copy(); t.data = src.data.copy(); t.name = name
    if src.animation_data and src.animation_data.action: t.animation_data.action = src.animation_data.action.copy()
    n = os.path.basename(p); im = bpy.data.images.get(n)
    if not im: im = bpy.data.images.load(p); im.name = n; im.pack()
    for s in t.material_slots:
        if s.material and s.material.use_nodes:
            s.material = s.material.copy()
            for nd in s.material.node_tree.nodes:
                if nd.type == 'TEX_IMAGE' and nd.image: nd.image = im
    if len(t.data.vertices) == 4 and "_d_" in name:                                                    # tall heads grow upwards, never squashed
        z = [v.co.z for v in t.data.vertices]; x = [v.co.x for v in t.data.vertices]; top = min(z) + (max(x) - min(x)) * im.size[1] / im.size[0]
        for v in t.data.vertices:
            if v.co.z > min(z) + 1e-4: v.co.z = top
    for c in src.users_collection: join(c, src, t)
    for f in (a,): t.hide_render = True
    c = fcu(t)
    if c: t.animation_data.action.fcurves.remove(c)
    return t


def write(o, vis):
    """vis = {frame: bool} over the whole shot range"""
    c = fcu(o)
    if c: o.animation_data.action.fcurves.remove(c)
    last = None
    for f in range(a, b + 1):
        if vis[f] != last: o.hide_render = not vis[f]; o.keyframe_insert('hide_render', frame=f); last = vis[f]
    for p in fcu(o).keyframe_points: p.interpolation = 'CONSTANT'


def side(ch, tgt, f):
    """head view for a look target, from where both are on the screen"""
    if tgt in ('cam', 'left', 'right', 'away'): return {'cam': 'F', 'left': 'QL', 'right': 'QR', 'away': 'B'}[tgt]
    sc.frame_set(f); h = O.get(ch + '_head') or O[ch]; p, q = (w2c(sc, sc.camera, O[x].matrix_world.translation) for x in (h.name, tgt))
    dx = (q.x - p.x) * sc.render.resolution_x / sc.render.resolution_y; return 'F' if abs(dx) < .03 else 'QR' if dx > 0 else 'QL'


for ch, pl in PLAN.items():
    r = O.get(ch)
    if not r: bad.append(f'{ch}: not in this blend'); continue
    kind = r['kind']; look = [[f, side(ch, t, f) if t else None] for f, t in pl.get('look', [])]; n = 0
    # which objects may show a head or a torso
    fam = {s: {o.name[:len(o.name) - len(s)]: o for o in O if o.name.startswith(ch + '_') and o.name.endswith('_SHW') == bool(s) and o.type == 'MESH'} for s in ('', '_SHW')}
    heads = {k: m for k in fam[''] for m in [HEAD.search(k)] if m and k.startswith(ch + '_d_')}; torsos = {k: m for k in fam[''] for m in [BODY.search(k)] if m and k.startswith(ch + '_btop')}
    want, body, sync = {}, {}, json.loads(r.get('turnsync', '{}') or '{}')
    for f in range(a, b + 1):
        h = next((k for k in heads if shown(fam[''][k], f)), None); t = next((k for k in torsos if shown(fam[''][k], f)), None)
        if h:
            m = heads[h]; key, var = m[1], m[2] or ''; v = m[3] or {'L': 'QL', 'R': 'QR'}.get((m[4] or 'F')[0] if (m[4] or 'F1')[1:] not in ('1',) else 'F', 'F')
            if key in ('blink', 'blink_half'): key, var = 'neutral', '+blink' if key == 'blink' else '+blinkhalf'
            if key.startswith('back'): v, key = 'B', 'back'
            by = at(pl.get("body"), f); nv = at(look, f) or (view_of(by) if by is not None else v); nk = at(pl.get('face'), f)
            nk = nk if nk and not re.search(r'\+t[A-Z]', var) else key
            nv = 'Q' + nv[1] if nv[0] == 'P' else nv; changed = nk != key or (nv != v and at(pl.get('look'), f, at(pl.get('body'), f)) is not None)
            if CHECK:
                if at(pl.get('face'), f) and nk != key and v != 'B': bad.append((ch, f, 'face', key, 'planned', nk))
                g = at(look, f)
                if g and v.replace('P', 'Q') != g: bad.append((ch, f, 'looks', v, 'target is', g))
            elif changed: want[f] = (h, nk if nk != 'back' else 'neutral', var, nv)
        if t and at(pl.get('body'), f) is not None:
            y = int(round(at(pl['body'], f) / 15)) * 15; body[f] = (t, y); sync[str(f)] = view_of(y)
    if CHECK: continue
    for sfx in ('', '_SHW'):
        D = fam[sfx]; vis = {}
        for f in range(a, b + 1):
            if f in want:
                h, key, var, v = want[f]; name = f"{ch}_d_{'back' if v == 'B' else key + var}~{v}"; src = D.get(h) or next((o for k, o in D.items() if HEAD.search(k) and k.startswith(ch + '_d_')), None)
                p = path('face2cards', f'{kind}_h_back@B.png', f'{kind}_h_back.png') if v == 'B' else path('face2cards', f'{kind}_h_{key}{var}@{v}.png', f'{kind}_h_{key}@{v}.png', f'{kind}_h_{key}.png' if v == 'F' else '-',
                                                                                       *([f'crowd6_h_{key}{var}@{v}.png', f'crowd6_h_{key}@{v}.png'] if 'crowd' in ch else []))      # bl_queue.py puts the right head on after this
                if not p: bad.append(f'{kind}_h_{key}{var}@{v}.png is not in the kits'); continue
                if src: vis.setdefault(twin(src, name + sfx, p), set()).add(f); n += not sfx
            if f in body:
                t, y = body[f]; src = D.get(t); p = path('bodycards', f'{kind}_btop_y{y:+04d}.png')
                if not p: bad.append(f'{kind}_btop_y{y:+04d}.png is not in the kits'); continue
                if src and f'{ch}_btop_y{y:+04d}' != t: vis.setdefault(twin(src, f'{ch}_btop_y{y:+04d}{sfx}', p), set()).add(f)
        hs, ts = set(want), set(body); new = set(vis); keep = {}
        for k, o in list(D.items()) + [(None, o) for o in new]:
            if o in keep: continue
            isH, isT = (k or '').startswith(ch + '_d_') or '_d_' in o.name, '_btop' in o.name
            if not (isH and hs or isT and ts): continue
            old = {f: o not in new or o in D.values() for f in ()} ; before = {f: (o in D.values()) and shown(o, f) for f in range(a, b + 1)}
            mine = vis.get(o, set()); busy = hs if isH else ts
            stay = {f for f in busy if isT and before[f] and body[f][0] + sfx == o.name and f'{ch}_btop_y{body[f][1]:+04d}{sfx}' == o.name}
            keep[o] = {f: (f in mine or f in stay) if f in busy else before[f] for f in before}
        for o, v in keep.items(): write(o, v)
    if pl.get('arms') and not CHECK:                                                 # [[frame, his left arm, his right arm]] -> armpose.py (track M)
        A = [q for q in json.loads(sc.get('arm_rest', '[]')) if q[0] != ch]; E = [x[0] for x in pl['arms'][1:]] + [b + 1]
        for (f0, l, r_), e in zip(pl['arms'], E): A += [[ch, -1, f0, e - 1, l], [ch, 1, f0, e - 1, r_]]
        sc['arm_rest'] = json.dumps(A)
    r['turnsync'] = json.dumps(sync); r['act'] = json.dumps(pl); print('ACT', ch, kind, 'head frames changed', n, 'body frames', len(body))
if CHECK:
    print('ACTCHECK', 'FAIL' if bad else 'PASS', len(bad), bad[:6]); sys.stdout.flush(); os._exit(1 if bad else 0)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT)); print('ACT_FAIL' if bad else 'ACT_OK', sorted(set(map(str, bad)))[:10]); sys.stdout.flush()
if bad: os._exit(1)
