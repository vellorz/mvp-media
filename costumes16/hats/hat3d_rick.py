"""C16 / faces-costumes thread (Dec 9 2026): the last FLAT hats on Rick-character head cards -> 3D meshes.
guestM (Rick 'tophat' #23 t48.8): cream top hat, black band  -> hats_brims.tophatw recoloured cream (brim cream like Rick's card)
boyF   (Rick 'capboy' #24 t1.0):  red/white trucker, tipped   -> hats_caps.trucker (built from Rick #24), yawed + tilted per Rick

1) CARD SIDE (python, before cards are drawn):  import hat3d_rick; hat3d_rick.strip(cast)
   drops the hat polygons (matched by fill colour) from the kind's rick_outfit 'top' list and from rick_char 'top', keeps hair and
   sideburns. Only kinds in HAT3D (env HAT3D_RICK=0 turns it off).
2) BLEND SIDE (post-pass, same slot as hat3d_rvk.py, BEFORE hatdrag71):
   blender -b in.blend --python hat3d_rick.py -- out.blend
   finds every instance of a HAT3D kind by its head pivot (<inst>_hp, child plane <inst>_head), builds the hat, parents it to hp
   (seat convention of hat3d_rvk: origin = band bottom centre, SEAT D under the head top), copies the neck plane's hide_render
   keys (own action copy per part), pass_index of the head, no shadow, LL_chr_cards EXCLUDE, hats-only Freestyle ink layer.
   3/4 yaw: per-frame face angle from hp['f2ang'] (headbob.py, face2 route) or from the visible face card names
   (<inst>_d_<key>@<ang>); L1/L2/L3 = -20/-35/-55 deg about z, R mirrored (rule 605 head-locked items are NOT in this list).
"""
import os, sys, math, json

HAT3D = {
    'tophat': dict(fn='tophat23', drop=[(250, 231, 210), (28, 20, 25)], seat=0.17, tilt=0.0, yaw0=0.0),
    'capboy': dict(fn='trucker24', drop=[(230, 230, 235), (200, 50, 45), (40, 35, 40)], seat=0.30, tilt=-8.0, yaw0=-28.0),
}
# by cast KIND (role-correct swaps, costumes16/roles/role16.py): postman = Rick conductor/railman cap shape, navy, no badge [INFERRED]
HAT3D_KIND = {'postman': dict(fn='postcap', drop=[], seat=0.16, tilt=0.0, yaw0=0.0)}
YAW = {'F': 0, 'L1': -20, 'L2': -35, 'L3': -55, 'R1': 20, 'R2': 35, 'R3': 55}


def _near(a, b, tol=40):
    return isinstance(a, (list, tuple)) and len(a) >= 3 and sum(abs(int(x) - int(y)) for x, y in zip(a[:3], b)) <= tol


def strip(cast):
    if os.environ.get('HAT3D_RICK', '1') == '0' or getattr(cast, '_HAT3D_RICK', False): return
    X = cast.X; ro, rc = X.rick_outfit, X.rick_char

    def keep(polys, drop):
        return [p for p in polys if not any(_near(p.get('fill'), d) for d in drop)]

    def rick_outfit(c):
        of = ro(c)
        if of is None or c.get('rick') not in HAT3D: return of
        return dict(of, top=keep(of.get('top', []), HAT3D[c['rick']]['drop']))

    def rick_char(c):
        r = rc(c)
        if r is None or c.get('rick') not in HAT3D: return r
        return dict(r, top=keep(r.get('top', []), HAT3D[c['rick']]['drop']))
    X.rick_outfit = rick_outfit; X.rick_char = rick_char; cast._HAT3D_RICK = True


# ------------------------------------------------------------------------------------------------ Blender side
def tophat23(name='tophat23', D=0.40):
    """Rick #23 t48.8 (rick_outfits 'tophat' top, 1024 head space): crown 642 wide x 391 tall above a 1.17 D cream brim ellipse,
    black band 72 px (18 % of the crown) sitting on the brim; brim nearly flat (sides lift ~0.04 D), everything cream except the band.
    tophatw (v1 white/black) read wrong here: its 0.14 D curl showed the dark brim underside as a thick black crescent at eye level."""
    import hats_brims as HB
    cw, ct, ch, bw, bh = 0.45 * D, 0.45 * D, 0.55 * D, 0.66 * D, 0.10 * D   # rendered head disc ~= 1.14 D on the rvk rig (calibrated on tophatw)
    prof = [(0.0, ch), (ct * 0.98, ch), (ct, ch - 0.01 * D), (ct * 0.995, bh + 0.01 * D), (cw, bh), (cw, 0.0),
            (cw + 0.02 * D, -0.02 * D), (bw * 0.95, -0.018 * D), (bw, 0.008 * D), (bw * 0.98, 0.026 * D), (bw * 0.9, 0.016 * D),
            (cw, 0.016 * D), (cw * 0.97, 0.016 * D), (0.0, 0.04 * D)]
    F = HB.M(name + '_felt', (250, 231, 210), rough=0.45, spec=0.35, coat=0.1); K = HB.M(name + '_band', (28, 20, 25), rough=0.4, spec=0.5)
    R = HB.M(name + '_brim', (246, 226, 204), rough=0.45, spec=0.35); I = HB.M(name + '_inner', (196, 176, 156), rough=0.9)
    n = len(prof)
    def mi(i):
        if i in (3, 4): return 1
        if 5 <= i <= 10: return 2
        if i >= n - 3: return 3
        return 0
    ob = HB.lathe(name, prof, [F, K, R, I], mi)
    HB.brim_curl(ob, cw, bw, 0.05 * D, 0.07 * D, p=1.6)   # front dips so the cream TOP of the brim faces an eye-level camera (Rick draws the brim as a cream ellipse)
    return HB.finish(ob, D)


def bpy_remove(o):
    import bpy; bpy.data.objects.remove(o, do_unlink=True)


def build(fn, name, D):
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path: sys.path.insert(0, here)
    if fn == 'tophat23':
        return tophat23(name, D)
    if fn == 'postcap':
        import hats_caps as HC
        ob = HC.conductor(name, D)
        for o in [ob] + list(ob.children_recursive):   # no badge: drop small front parts (badge/star) the conductor carries
            if any(t in o.name for t in ('_wing', '_disc', 'badge', 'star')): bpy_remove(o)
        return ob
    if fn == 'trucker24':
        import hats_caps as HC
        return HC.trucker(name, D)
    raise KeyError(fn)


def _angle_runs(bpy, inst, hp):
    if hp.get('f2ang'): return [(int(f), a) for f, a in json.loads(hp['f2ang'])]
    sc = bpy.context.scene; runs = []
    cards = [o for o in hp.children if o.name.startswith(inst + '_d_')]
    for f in range(sc.frame_start, sc.frame_end + 1):
        a = 'F'
        for o in cards:
            fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
            if fc and fc.evaluate(f) < 0.5:
                k = o.name[len(inst) + 3:]; a = k.split('@')[1].split('.')[0] if '@' in k else 'F'; break
        if not runs or runs[-1][1] != a: runs.append((f, a))
    return runs


def post(out):
    import bpy
    sc = bpy.context.scene
    CJ = json.load(open(os.environ.get('CASTJSON', '/root/cc/src/cast.json'))); CJ = CJ.get('chars', CJ)
    HEADW = 0.43; HS = 0.43 / 0.586; D = 0.82 * HEADW; ZC = 0.2535 * HS
    hcoll = bpy.data.collections.get('HATS70') or bpy.data.collections.new('HATS70')
    if hcoll.name not in sc.collection.children: sc.collection.children.link(hcoll)
    n = 0
    for neck in [o for o in bpy.data.objects if o.name.endswith('_head') and o.parent and o.parent.name.endswith('_hp')]:
        hp = neck.parent; inst = hp.name[:-3]
        kind = next((m.name.split('_h_')[0] for o in hp.children if o.name.startswith(inst + '_d_') and o.type == 'MESH'
                     for m in o.data.materials if m and '_h_' in m.name), None)
        rk = (CJ.get(kind) or {}).get('rick')
        if kind in HAT3D_KIND: H = HAT3D_KIND[kind]
        elif rk in HAT3D: H = HAT3D[rk]
        else: continue
        h = build(H['fn'], inst + '_hat3r', D); parts = [h] + list(h.children_recursive)
        colls = list(neck.users_collection); ad = neck.animation_data.action if neck.animation_data else None
        for o in parts:
            for c in list(o.users_collection): c.objects.unlink(o)
            for c in colls: c.objects.link(o)
            hcoll.objects.link(o); o.pass_index = 7; o.visible_shadow = False
            for md in o.modifiers:
                if md.type == 'SOLIDIFY' and md.name == 'ink': md.show_render = md.show_viewport = False
            if ad: o.animation_data_create(); o.animation_data.action = ad.copy()
        for c in colls:
            if c.name == 'LL_chr_cards':
                for co in c.collection_objects: co.light_linking.link_state = 'EXCLUDE'
        h.parent = hp; h.location = (0.0, 0.0, ZC + D / 2 - H['seat'] * D)
        for f, a in _angle_runs(bpy, inst, hp):   # yaw follows the drawn face angle, held (Rick swaps angle drawings, no tween)
            h.rotation_euler = (math.radians(H['tilt']), 0.0, math.radians(H['yaw0'] + YAW.get(a, 0)))
            h.keyframe_insert('rotation_euler', frame=f)
            fc = h.animation_data.action.fcurves
            for c_ in fc:
                if c_.data_path == 'rotation_euler':
                    for kp in c_.keyframe_points: kp.interpolation = 'CONSTANT'
        n += 1; print('HAT3D_RICK', inst, kind, rk, 'parts', len(parts))
    if os.environ.get('HATFS', '1') == '1' and n:
        import hatink_layer
        r = sc.render; px = float(os.environ.get('HATPX', '5')) * r.resolution_x * r.resolution_percentage / 100 / 1440
        hatink_layer.setup(sc, hcoll, pass_index=7, px=px, silhouette=False)
    if out: bpy.ops.wm.save_as_mainfile(filepath=out)
    print('HAT3D_RICK_OK', n)
    return n


if __name__ == '__main__' and '--' in sys.argv:
    post(sys.argv[sys.argv.index('--') + 1])
