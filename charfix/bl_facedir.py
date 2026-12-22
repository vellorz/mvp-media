"""bl_facedir.py: on a turned person the face, the front of the coat and the toes point the same way (owner check row 53, Dec 22).
Cause: rig_bookseller.blend holds its torso and leg cards with scale x = -1, so the drawing <kind>_btop_y+045 (front to the viewer's right) shows up
mirrored while the face ~QR does not. Scale alone does not tell (parents and UVs can mirror too), so this measures which way each picture runs on screen.
  python bpyrun.py -- X.blend bl_facedir.py OUT.blend [--check]        FIRST step, before anything that places arms or shoulders
Torso cards: always the same hand as the person's face cards. Leg cards: only turned over when their toes point against the face in most frames.
The _SHW twin follows its card. Cards that are already right are left alone, so a second run changes nothing.
--check: every frame, every person: FACEDIR FAIL lists person, part, frames; exit 1"""
import bpy, sys, os, re, collections
import numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; OUT, CHECK = a[0], '--check' in a; sc = bpy.context.scene; O = bpy.data.objects
CARD = re.compile(r'^(.+?)_(btop|body_blegs|blegs|d)(_.*|[A-Za-z0-9].*)?$'); MINYAW = 20


def image(o):
    for m in o.data.materials:
        for n in (m.node_tree.nodes if m and m.use_nodes else ()):
            if n.type == 'TEX_IMAGE' and n.image: return n.image
def along(o):                                # local direction in which the picture runs from left to right
    me = o.data; uv = me.uv_layers.active
    if not uv: return None
    P = np.array([[*uv.data[i].uv, *me.vertices[l.vertex_index].co, 1] for i, l in enumerate(me.loops)]); return np.linalg.lstsq(P[:, [0, 1, 5]], P[:, 2:5], rcond=None)[0][0]
TOES = {}
def toes(o):                                 # +1 both feet point right in the picture, -1 left, 0 front or back view
    im = image(o)
    if not im: return 0
    if im.name not in TOES:
        w, h = im.size
        if not w or not im.has_data and not len(im.pixels): TOES[im.name] = 0; return 0
        px = np.empty(w * h * im.channels, np.float32); im.pixels.foreach_get(px); al = px.reshape(h, w, -1)[..., -1] > .5; ys = np.where(al.any(1))[0]; t = 0
        if len(ys):
            y0, H = ys[0], ys[-1] - ys[0]; foot = al[y0:y0 + max(2, int(.045 * H))].any(0); shin = al[y0 + int(.10 * H):y0 + int(.13 * H)].any(0); votes = []
            e = np.flatnonzero(np.diff(np.r_[0, foot.astype(int), 0]))
            for l, r in zip(e[::2], e[1::2]):
                s = np.where(shin[max(0, l - 6):r + 6])[0]
                if len(s) and r - l > 1.6 * (np.ptp(s) + 1): votes.append(np.sign((l + r) / 2 - (max(0, l - 6) + s.mean())))
            t = int(votes[0]) if votes and len(set(votes)) == 1 and (len(votes) > 1 or al[y0 + int(.3 * H)].sum() < .2 * w) else 0
        TOES[im.name] = t
    return TOES[im.name]


P = collections.defaultdict(lambda: dict(btop=[], legs=[], d=[]))
for o in O:
    m = CARD.match(o.name) if o.type == 'MESH' and '_SHW' not in o.name else None
    if m and len(o.data.loops): P[m[1]][{'btop': 'btop', 'd': 'd'}.get(m[2], 'legs')].append(o)
P = {c: v for c, v in P.items() if v['btop'] and v['d']}; ALONG = {o.name: along(o) for v in P.values() for l in v.values() for o in l}
def yaw(o): m = re.search(r'_btop_y([+-]\d+)', o.name); y = int(m[1]) if m else 0; return np.sign(y) if MINYAW <= abs(y) <= 180 - MINYAW else 0
def side(o): m = re.search(r'[~@][QP]([RL])', o.name) or re.search(r'@[QP]([RL])', getattr(image(o), 'name', '')); return {'R': 1, 'L': -1}[m[1]] if m else 0
YAW, SIDE = {o.name: yaw(o) for v in P.values() for o in v['btop']}, {o.name: side(o) for v in P.values() for o in v['d']}


def scan(step):
    out = collections.defaultdict(list)
    for f in range(sc.frame_start, sc.frame_end + 1, step):
        sc.frame_set(f); cam = np.array(sc.camera.matrix_world.to_3x3().col[0])
        def hand(o): M = np.array(o.matrix_world.to_3x3()); v = M @ ALONG[o.name]; n = np.linalg.norm(v); return 0 if ALONG[o.name] is None or n < 1e-5 else int(np.sign(v @ cam))
        for c, v in P.items():
            face = [o for o in v['d'] if not o.hide_render and hand(o)]
            if not face: continue
            fh = hand(face[0]); look = SIDE[face[0].name] * fh
            for o in v['btop']:
                if not o.hide_render and hand(o): out[c, 'coat', o.name].append((f, hand(o) * fh, look, YAW[o.name] * hand(o)))
            top = next((YAW[o.name] * fh for o in v['btop'] if not o.hide_render and YAW[o.name]), 0)      # where the body points once its card is right
            for o in v['legs']:
                if not o.hide_render and hand(o): out[c, 'toes', o.name].append((f, hand(o) * fh, look or top, toes(o) * hand(o)))
    return out


if CHECK:
    bad = collections.defaultdict(list)
    for (c, part, n), r in scan(1).items(): bad[c, part] += [f for f, h, want, got in r if want and got and want != got]
    bad = {k: sorted(set(v)) for k, v in bad.items() if len(set(v)) > 1}
    print('FACEDIR', 'FAIL' if bad else 'PASS', len(P), 'people;', '; '.join(f'{c} {p} {len(v)} frames f{v[0]}-{v[-1]}' for (c, p), v in sorted(bad.items()))); sys.exit(1 if bad else 0)
turn = {}
S = scan(1)
for (c, part, n), r in S.items():
    if part == 'coat': turn[n] = sum(h for _, h, _, _ in r) < 0
    else: v = [want * got for _, _, want, got in r if want and got]; turn[n] = sum(v) < 0
for c, v in P.items():                       # drawings that are never shown follow the rest of the person
    seen = [turn[o.name] for o in v['btop'] if o.name in turn]
    for o in v['btop']: turn.setdefault(o.name, bool(seen) and sum(seen) * 2 > len(seen))
n = 0
for name, t in turn.items():
    if not t: continue
    for o in (O[name], O.get(name + '_SHW')):
        if not o or o is not O[name] and o.parent == O[name]: continue       # a child twin turns with its card
        fc = o.animation_data.action.fcurves.find('scale', index=0) if o.animation_data and o.animation_data.action else None
        for k in fc.keyframe_points if fc else (): k.co.y *= -1; k.handle_left.y *= -1; k.handle_right.y *= -1
        o.scale.x *= -1; n += 1
print('FACEDIR_OK turned', n, 'cards;', len(turn) - sum(turn.values()), 'left;', 'legs turned', sorted(k for k, t in turn.items() if t and '_btop' not in k)[:12]); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True)
