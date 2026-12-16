"""headseat v2 (faces thread, Dec 16 2026): head-on-body + arm-root gate (and fix) for built rvk blends. Blocking in chain_rvk7r.

  blender -b X.blend -P headseat.py -- [OUT.blend] [FIX]      env HS_SHOTS=S02,S03 (default all shots), HS_STEP=2 (frame step)

CHECK, every HS_STEP-th frame of each shot, per visible character with a head card (<inst>_d_*) and a visible torso card
(<inst>_*btop* / _body / _bodysit), measured along the TORSO CARD'S OWN up axis (leans, bends and crouches count):
  SEAT  gap = head-disc bottom minus the torso's top opaque row (HW = card height x 810/1024). Pilot-approved = about -.08
        (chin tucked into the bean top). FAIL if gap > HS_MAX (+.02).
  SIDE  head centre off the torso's up line by more than HS_LAT (.45 HW) = head beside the body. FAIL.
  ARM   each arm root (<inst>_ap-1 / _ap1) must fall on an opaque torso pixel (Rick: root just under the head, always ON the
        body). FAIL if in empty space.
  FACE  the DRAWN raised arm (evaluated <inst>_n3+-1 curve incl. bevel) has a point above the mouth line (HS_CHIN -.35 HW
        from the head centre) inside the head disc (radius HS_CLEAR .54 HW, measured toward its own side) =
        arm drawn across the face (Rick: raised arms go up BESIDE the head). FAIL when the push needed is >= HS_FACETOL (.12 HW;
        smaller = the arm grazing the chin edge, which FIX still clears). A hand AT the face (hand-card centre within 1.15 HW of the head centre and
        below +.15 HW: mouth/cheek/chin touch, blowing into hands) is a deliberate gesture and is skipped.
  Worst frame per shot -> HEADSEAT WORST lines (for stills). Exit 3 on any FAIL.
FIX (arg), before the check:
  1) kid split cards: <inst>_btop*/_blegs* planes whose texture aspect is > 10 % taller than the plane (old BSY .82 kid planes
     carrying new adult-row bean cards; bean16.kidpost only stretches root-level cards) are stretched in z about their own
     bottom to the texture aspect. Marked o['hs_asp'] (never twice).
  2) seat: at each shot's middle frame, characters with gap > HS_FIXFROM (-.05) or a SIDE fail get <inst>_hp moved (all
     location keys, or the static location) so the disc sits on the torso up line at HS_TARGET (-.078); the arm pivots _ap+-1
     get the same move (they hang just under the head). _SHW twins and shared actions handled once. Seated on the WORST frame.
  3) arm roots off the body -> moved onto the torso just under the head, inside the opaque row.
  4) every frame FACE would flag: the arm's hook empties b3, b3b, h3 get a location key pushed out sideways until the drawn
     curve clears (up to 4 tries per frame)."""
import bpy, sys, os, re, json
import numpy as np
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
FIX = 'FIX' in argv; OUT = next((a for a in argv if a.endswith('.blend')), None)
G = lambda k, d: float(os.environ.get(k, d))
HS_MAX, HS_TARGET, HS_FIXFROM, HS_LAT = G('HS_MAX', .02), G('HS_TARGET', -.078), G('HS_FIXFROM', -.05), G('HS_LAT', .45)
HS_CLEAR, HS_CHIN, HS_FACETOL = G('HS_CLEAR', .54), G('HS_CHIN', -.35), G('HS_FACETOL', .12)   # drawn raised-arm points above HS_CHIN (HW from head centre) must stay outside the head disc (radius HS_CLEAR HW)
STEP = int(G('HS_STEP', 2)); HS_ARMTOL = G('HS_ARMTOL', .12)   # card-width units, sideways only: a raised arm's root may sit on the shoulder outline
sc = bpy.context.scene; O = bpy.data.objects
sh = json.loads(sc['shots']) if isinstance(sc['shots'], str) else {k: list(v) for k, v in sc['shots'].items()}
want = [s for s in os.environ.get('HS_SHOTS', '').split(',') if s] or sorted(sh)
_alpha = {}
def alpha(img):
    if img.name not in _alpha:
        W, H = img.size; _alpha[img.name] = np.array(img.pixels[:], np.float32).reshape(H, W, 4)[..., 3]
    return _alpha[img.name]
def img_of(o):
    for s in o.material_slots:
        for nd in (s.material.node_tree.nodes if s.material and s.material.node_tree else []):
            if nd.type == 'TEX_IMAGE' and nd.image: return nd.image
def visible(o):
    while o:
        if o.hide_render: return False
        o = o.parent
    return True
def vbox(o):
    xs = [v.co.x for v in o.data.vertices]; zs = [v.co.z for v in o.data.vertices]
    return min(xs), max(xs), min(zs), max(zs)
def card_uv(o, pw):
    p = o.matrix_world.inverted() @ pw; x0, x1, z0, z1 = vbox(o)
    u = (p.x - x0) / max(1e-9, x1 - x0); v = (p.z - z0) / max(1e-9, z1 - z0)
    return u, v
def opaque(o, u, v):
    if not (0 <= u <= 1 and 0 <= v <= 1): return False
    im = img_of(o)
    if im is None: return True
    a = alpha(im); H, W = a.shape
    if o.matrix_world.to_scale().x < 0 or o.scale.x < 0: u = 1 - u if False else u   # mirrored planes keep UV orientation
    return a[min(H - 1, int(v * H)), min(W - 1, int(u * W))] > .5
def top_v(o):
    im = img_of(o)
    if im is None: return 1.0
    a = alpha(im); rows = np.where(a.max(1) > .5)[0]
    return (rows.max() + 1) / a.shape[0] if len(rows) else 1.0
def parts(n):
    head = next((c for c in O if c.name.startswith(n + '_d_') and c.type == 'MESH' and visible(c)), None)
    tors = [c for c in O if c.name.startswith(n + '_') and '_SHW' not in c.name and c.type == 'MESH'
            and re.search(r'_(btop\w*|body|bodyw\d|bodysit)$', c.name) and visible(c)]
    return head, (tors[0] if tors else None)
def measure(n):
    head, t = parts(n)
    if head is None or t is None: return None
    H = sum((head.matrix_world @ Vector(v) for v in head.bound_box), Vector()) / 8
    up = (t.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized()
    hb = vbox(head); hw = (head.matrix_world.to_3x3() @ Vector((0, 0, 1))).length * (hb[3] - hb[2]) * 810 / 1024
    x0, x1, z0, z1 = vbox(t); T = t.matrix_world @ Vector(((x0 + x1) / 2, 0, z0 + (z1 - z0) * top_v(t)))
    d = H - T; along = d.dot(up); lat = (d - up * along).length
    arms = []
    for sx in (-1, 1):
        ap = O.get(f'{n}_ap{sx}')
        if ap is None: continue
        u, v = card_uv(t, ap.matrix_world.translation); r = HS_ARMTOL
        arms.append(any(opaque(t, u + du, v + dv) for du in (0, -r / 2, r / 2, -r, r) for dv in (0, -.03)))
    side = (t.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized(); cross = {}
    for sx in (-1, 1):
        ap, n3 = O.get(f'{n}_ap{sx}'), O.get(f'{n}_n3{sx}')
        if ap is None or n3 is None or n3.hide_render: continue
        sg = 1 if (ap.matrix_world.translation - H).dot(side) >= 0 else -1
        hand = next((c for c in O if c.name.startswith(f'{n}_h3{sx}_hand') and '_SHW' not in c.name and not c.hide_render), None)
        if hand is not None:   # hand ON the face (mouth/cheek/chin touch) = a deliberate gesture, not an arm across the face
            hc = sum((hand.matrix_world @ Vector(v) for v in hand.bound_box), Vector()) / 8
            if (hc - H).length / hw < 1.15 and (hc - H).dot(up) / hw < .15: continue   # hand at face height, within a hand of the face
        need = 0.0
        for P in curve_pts(n3):   # the DRAWN arm (evaluated hooks + bevel), not the hook empties
            d = P - H; u = d.dot(up) / hw; x = d.dot(side) * sg / hw
            if u > HS_CHIN and u * u < HS_CLEAR ** 2:
                xc = (HS_CLEAR ** 2 - u * u) ** .5     # head disc (radius HS_CLEAR) edge at this height
                if x < xc: need = max(need, xc + .04 - x)
        if need > 0: cross[sx] = need
    return dict(gap=(along - hw / 2) / hw, lat=lat / hw, arms=arms, hw=hw, H=H, T=T, up=up, side=side, cross=cross, sg={sx: (1 if (O[f'{n}_ap{sx}'].matrix_world.translation - H).dot(side) >= 0 else -1) for sx in (-1, 1) if O.get(f'{n}_ap{sx}')})
def curve_pts(o):
    dg = bpy.context.evaluated_depsgraph_get(); oe = o.evaluated_get(dg)
    try: me = oe.to_mesh()
    except RuntimeError: return []
    pts = [oe.matrix_world @ v.co for v in me.vertices]; oe.to_mesh_clear(); return pts
def armclear(S, n):
    """drawn raised arm (<inst>_n3+-1 curve) crossing the face (above the mouth line, inside HS_CLEAR of the head's vertical
    on its own side): its hook empties b3, b3b, h3 are pushed out sideways (keys at that frame, or a new key) until the drawn
    curve clears. Rick: a raised arm goes up BESIDE the head, never across the face."""
    hooks = {sx: [o for o in (O.get(f'{n}_{pn}{sx}') for pn in ('b3', 'b3b', 'h3')) if o is not None] for sx in (-1, 1)}
    moved = 0
    for f in range(sh[S][0], sh[S][1] + 1):
        for it in range(4):
            sc.frame_set(f)
            if not visible(O[n]): break
            m = measure(n)
            if not m or not m['cross']: break
            for sx, need in m['cross'].items():
                dw = m['side'] * m['sg'][sx] * need * m['hw']
                for o in hooks[sx]:
                    dl = (o.parent.matrix_world.inverted().to_3x3() @ dw) if o.parent else dw
                    o.location = o.location + dl; o.keyframe_insert('location', frame=f); moved += 1
    return moved
def shift(o_name, dw, seen):
    for tw in ('', '_SHW'):
        o = O.get(o_name + tw)
        if o is None: continue
        dl = (o.parent.matrix_world.inverted().to_3x3() @ dw) if o.parent else dw
        ad = o.animation_data; act = ad.action if ad and ad.action else None
        if act and act.name in seen: continue
        if act: seen.add(act.name)
        for i in range(3):
            fc = act.fcurves.find('location', index=i) if act else None
            if fc is not None:
                for k in fc.keyframe_points:
                    k.co.y += dl[i]; k.handle_left.y += dl[i]; k.handle_right.y += dl[i]
                fc.update()
            else:
                o.location[i] += dl[i]
def insts(S):
    return sorted(k for k in O.keys() if re.match(re.escape(S) + r'_[^_]+$', k) and (k + '_hp') in O)
if FIX:
    nasp = 0
    for S in want:
        for n in insts(S):
            for c in [o for o in O if o.name.startswith(n + '_') and o.type == 'MESH' and re.search(r'_(btop\w*|blegs\w*)(_SHW)?$', o.name)
                      and o.parent is not None and o.parent.name not in (n, n + '_SHW') and not o.get('hs_asp')]:
                im = img_of(c)
                if im is None: continue
                x0, x1, z0, z1 = vbox(c); pa = (z1 - z0) * abs(c.scale.z) / max(1e-9, (x1 - x0) * abs(c.scale.x)); ia = im.size[1] / im.size[0]
                if ia / pa > 1.10:
                    bot = c.location.z + z0 * c.scale.z; c.scale.z *= ia / pa; c.location.z = bot - z0 * c.scale.z; c['hs_asp'] = 1; nasp += 1
    print('HEADSEAT aspect-fixed cards', nasp)
    seen = set(); fixed = []
    for S in want:
        if S not in sh: continue
        for n in insts(S):
            worst = None
            for f in range(sh[S][0], sh[S][1] + 1, 3):   # seat on the WORST frame (head bob / beats move hp)
                sc.frame_set(f)
                if not visible(O[n]): continue
                m = measure(n)
                if m and (worst is None or max(m['gap'], m['lat'] - HS_LAT) > max(worst[1]['gap'], worst[1]['lat'] - HS_LAT)): worst = (f, m)
            if worst is None: continue
            f, m = worst
            if not (m['gap'] > HS_FIXFROM or m['lat'] > HS_LAT): continue
            sc.frame_set(f)
            dw = m['T'] + m['up'] * (m['hw'] / 2 + HS_TARGET * m['hw']) - m['H']
            shift(n + '_hp', dw, seen)
            for sx in (-1, 1): shift(f'{n}_ap{sx}', dw, seen)
            fixed.append('%s@%d' % (n, f))
    print('HEADSEAT seated', fixed)
    # arm roots off the body -> onto the torso just under the head (Rick: root under the head, on the body)
    armfix = []
    for S in want:
        if S not in sh: continue
        for n in insts(S):
            for sx in (-1, 1):
                ap = O.get(f'{n}_ap{sx}')
                if ap is None: continue
                bad_f = None
                for f in range(sh[S][0], sh[S][1] + 1, 3):
                    sc.frame_set(f)
                    if not visible(O[n]): continue
                    head, t = parts(n)
                    if t is None: continue
                    u, v = card_uv(t, ap.matrix_world.translation); r = HS_ARMTOL
                    if not any(opaque(t, u + du, v + dv) for du in (0, -r / 2, r / 2, -r, r) for dv in (0, -.03)): bad_f = (f, t, u, v); break
                if bad_f is None: continue
                f, t, u, v = bad_f; sc.frame_set(f)
                vt = min(v, top_v(t) - .07); im = img_of(t); a = alpha(im) if im else None
                if a is not None:
                    row = a[min(a.shape[0] - 1, int(vt * a.shape[0]))]; xs = np.where(row > .5)[0]
                    if len(xs): u = min(max(u, xs.min() / a.shape[1] + .03), xs.max() / a.shape[1] - .03)
                x0, x1, z0, z1 = vbox(t)
                tgt = t.matrix_world @ Vector((x0 + (x1 - x0) * u, 0, z0 + (z1 - z0) * vt))
                shift(f'{n}_ap{sx}', tgt - ap.matrix_world.translation, set()); armfix.append('%s_ap%d@%d' % (n, sx, f))   # fresh set: seating already marked these actions seen
    print('HEADSEAT arm roots moved', armfix)
    clr = {}
    for S in want:
        if S not in sh: continue
        for n in insts(S):
            k = armclear(S, n)
            if k: clr[n] = k
    print('HEADSEAT raised-arm keys moved beside the head', clr)
bad = 0; nchar = set()
for S in want:
    if S not in sh: continue
    worst = (-9, None, None)
    for f in range(sh[S][0], sh[S][1] + 1, STEP):
        sc.frame_set(f)
        for n in insts(S):
            if not visible(O[n]): continue
            m = measure(n)
            if not m: continue
            nchar.add(n); why = []
            if m['gap'] > HS_MAX: why.append('SEAT gap %+.3f' % m['gap'])
            if m['lat'] > HS_LAT: why.append('SIDE %.2f' % m['lat'])
            if m['arms'] and not all(m['arms']): why.append('ARM root off body')
            if m['cross'] and max(m['cross'].values()) >= HS_FACETOL: why.append('FACE arm across head ' + ','.join('%+d:%.2f' % kv for kv in m['cross'].items()))
            sev = max(m['gap'], m['lat'] - HS_LAT + HS_MAX) + (1 if 'ARM root off body' in why else 0) + (.5 if any(w.startswith('FACE') for w in why) else 0)
            if sev > worst[0]: worst = (sev, f, n)
            if why:
                bad += 1
                if bad <= int(G('HS_PRINT', 80)): print('HEADSEAT FAIL %s f%d %s' % (n, f, ', '.join(why)))
    print('HEADSEAT WORST %s f%s %s sev %+.3f' % (S, worst[1], worst[2], worst[0]))
print('HEADSEAT SUMMARY chars %d fail-frames %d' % (len(nchar), bad))
if OUT and not bad: bpy.ops.wm.save_as_mainfile(filepath=OUT)
sys.exit(3 if bad else 0)
