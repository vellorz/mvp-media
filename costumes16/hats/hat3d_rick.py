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
    'capboy': dict(fn='cap24', drop=[(230, 230, 235), (200, 50, 45), (40, 35, 40)], seat=0.20, tilt=0.0, yaw0=0.0),   # owner NO 20:32Z Dec 9 on the trucker: Rick #24 t20/t21/t34 wears it brim FORWARD
    # Dec 9 21:30Z whole-cast re-measure (coordinator check of the owner's "costumes lack direct copying of Rick"): the pilot drew these
    # as FLAT hat cards (lib 'hatcard') or no hat; Rick's sources wear 3D hats (rule 672). The build must drop their 'hatcard'.
    'bandana': dict(fn='bandana', kw=dict(base=(40, 110, 205)), drop=[(40, 110, 205), (250, 250, 252)], seat=0.30, tilt=0.0, yaw0=0.0),   # sailor, Rick #15 t9.5 blue dots
    'railman': dict(fn='newsboy', drop=[(70, 95, 160), (238, 240, 245), (45, 55, 95)], seat=0.20, tilt=0.0, yaw0=0.0),                    # organbuilder, Rick #03 t55.5 striped cap
    'customs70': dict(fn='bicorne', drop=[(196, 160, 112), (32, 20, 35)], seat=0.16, tilt=0.0, yaw0=0.0),                               # gent, Rick #04 t8.3 captain
    'oldrail': dict(fn='bowler', drop=[], seat=0.18, tilt=0.0, yaw0=0.0),                                                                # choirman, Rick #03 t16.6 bowler
}
# by cast KIND (role-correct swaps, costumes16/roles/role16.py): postman = Rick conductor/railman cap shape, navy, no badge [INFERRED]
HAT3D_KIND = {'postman': dict(fn='postcap', drop=[], seat=0.16, tilt=0.0, yaw0=0.0)}
HAT3D_KW = {'bandana': dict(base=(40, 110, 205))}
YAW = {'F': 0, 'L1': -20, 'L2': -35, 'L3': -55, 'R1': 20, 'R2': 35, 'R3': 55}


def _near(a, b, tol=40):
    return isinstance(a, (list, tuple)) and len(a) >= 3 and sum(abs(int(x) - int(y)) for x, y in zip(a[:3], b)) <= tol


def strip(cast):
    if os.environ.get('HAT3D_RICK', '1') == '0' or getattr(cast, '_HAT3D_RICK', False): return
    X = cast.X; ro, rc = X.rick_outfit, X.rick_char

    def keep(polys, drop):
        return [p for p in polys if not any(_near(p.get('fill'), d) for d in drop)]

    here = os.path.dirname(os.path.abspath(__file__))
    HH = json.load(open(os.path.join(here, 'hair_hat16.json')))     # hand-built side hair (build_hat_hair.py)
    OD = json.load(open(os.path.join(here, 'outfit_hat16.json')))    # re-measured Rick outfit details (build_outfit16.py)

    def rick_outfit(c):
        of = ro(c); r = c.get('rick')
        if of is None or r not in HAT3D: return of
        top = HH[r]['top'] if r in HH else keep(of.get('top', []), HAT3D[r]['drop'])
        o2 = dict(of, top=top)
        if r in OD: o2.update({k: v for k, v in OD[r].items() if k not in ('src', 'cast', 'fhfill')})
        if c.get('fh16'): o2['fh'] = []   # round 3: Rick's own traced moustache from the fh16 library replaces the outfit trace
        elif r in OD and OD[r].get('fhfill') and of.get('fh'):   # Rick's moustache brown (the trace fill renders near-black)
            o2['fh'] = [dict(p, fill=OD[r]['fhfill']) for p in of['fh']]
        return o2

    def rick_char(c):
        r = rc(c)
        if r is None or c.get('rick') not in HAT3D: return r
        return dict(r, top=[] if c['rick'] in HH else keep(r.get('top', []), HAT3D[c['rick']]['drop']))
    X.rick_outfit = rick_outfit; X.rick_char = rick_char; cast._HAT3D_RICK = True
    for c in cast.C.values():   # Rick's measured coat / leg / hair colours for these kinds (legs: Rick's thin BLACK legs)
        if isinstance(c, dict) and c.get('rick') in OD: c.update(OD[c['rick']].get('cast', {}))
        if isinstance(c, dict) and c.get('rick') in HAT3D: c.pop('hatcard', None)   # the 3D hat replaces the flat hat card


# ------------------------------------------------------------------------------------------------ Blender side
def tophat23(name='tophat23', D=0.40):
    """Rick #23 t48.8 (rick_outfits 'tophat' top, 1024 head space): crown 642 wide x 391 tall above a 1.17 D cream brim ellipse,
    black band 72 px (18 % of the crown) sitting on the brim; brim nearly flat (sides lift ~0.04 D), everything cream except the band.
    tophatw (v1 white/black) read wrong here: its 0.14 D curl showed the dark brim underside as a thick black crescent at eye level."""
    import hats_brims as HB
    cw, ct, ch, bw, bh = 0.45 * D, 0.45 * D, 0.58 * D, 0.66 * D, 0.16 * D   # round 3: band 0.16 D (#23 close-up band ~ a quarter of the crown)   # rendered head disc ~= 1.14 D on the rvk rig (calibrated on tophatw)
    prof = [(0.0, ch), (ct * 0.98, ch), (ct, ch - 0.01 * D), (ct * 0.995, bh + 0.01 * D), (cw, bh), (cw, 0.0),
            (cw + 0.02 * D, -0.02 * D), (bw * 0.95, -0.018 * D), (bw, 0.008 * D), (bw * 0.98, 0.026 * D), (bw * 0.9, 0.016 * D),
            (cw, 0.016 * D), (cw * 0.97, 0.016 * D), (0.0, 0.04 * D)]
    # round 3 (owner NO 21:35Z, #23 t48.8 close-up): MATTE cream crown, black band with two thin grey stripes, brim TOP cream with a
    # black bound edge + black underside, sides curled up (the far shots read black: underside/edge; the close-up shows the cream top)
    F = HB.M(name + '_felt', (248, 236, 216), rough=0.85, spec=0.12); K = HB.M(name + '_band', (30, 22, 28), rough=0.7, spec=0.2)
    R = HB.M(name + '_brim', (30, 24, 28), rough=0.7, spec=0.2); I = HB.M(name + '_inner', (196, 176, 156), rough=0.9)
    T = HB.M(name + '_brimtop', (244, 230, 210), rough=0.85, spec=0.12)
    n = len(prof)
    def mi(i):
        if i in (3, 4): return 1
        if i in (9, 10): return 4
        if 5 <= i <= 8: return 2
        if i >= n - 3: return 3
        return 0
    ob = HB.lathe(name, prof, [F, K, R, I, T], mi)
    HB.brim_curl(ob, cw, bw, 0.10 * D, 0.13 * D, p=1.6)
    G = HB.M(name + '_stripe', (128, 124, 134), rough=0.6, spec=0.2)
    for k, z in enumerate((0.055 * D, 0.115 * D)):
        rg = HB.lathe(name + '_st%d' % k, [(cw * 1.012, z + 0.004 * D), (cw * 1.012, z - 0.004 * D), (cw * 0.99, z - 0.004 * D), (cw * 0.99, z + 0.004 * D)], [G], lambda i: 0)
        rg.parent = ob
    return HB.finish(ob, D)


def cap24(name='cap24', D=0.40):
    """Rick #24 t20/t21 (front, sitting) and t34: all-WHITE crown with a centre seam, a red piping ring round the crown bottom,
    red top button, RED peak worn straight forward, dipping so its top shows as a red band over the brows (dark stripes on it).
    Replaces trucker24 (white front + red mesh back + tipped sideways) after the owner's NO 20:32Z Dec 9."""
    import hats_caps as HC
    rb, h, sy = 0.53 * D, 0.46 * D, 0.92
    prof = [(0, h), (rb * 0.45, h - 0.025 * D), (rb * 0.80, h - 0.09 * D), (rb * 0.97, h - 0.22 * D), (rb * 1.01, 0.05 * D), (rb, 0.0), (rb * 0.96, 0.0)]
    W_ = HC.M(name + '_white', (246, 244, 240), rough=0.7, spec=0.3); R = HC.M(name + '_red', (212, 40, 46), rough=0.5, spec=0.4)
    Rd = HC.M(name + '_reddk', (150, 26, 34), rough=0.6)
    ob = HC.lathe(name, prof, [W_], sy=sy)
    HC.lathe(name + '_pipe', [(rb * 1.035, 0.075 * D), (rb * 1.05, 0.04 * D), (rb * 1.035, 0.0), (rb * 1.0, 0.0), (rb * 1.0, 0.075 * D)], [R], sy=sy, parent=ob, smooth_flat=False)
    seam = HC.M(name + '_seam', (190, 186, 184), rough=0.8)
    HC.flat_shape(name + '_seam', [(-0.004 * D, 0.08 * D), (0.004 * D, 0.08 * D), (0.004 * D, 0.40 * D), (-0.004 * D, 0.40 * D)], (0, HC.front_y(rb * 1.03, sy) - 0.002, 0), seam, 0.004 * D, parent=ob, tilt=math.radians(30))
    HC.lathe(name + '_btn', [(0, h + 0.02 * D), (0.04 * D, h + 0.008 * D), (0.045 * D, h - 0.005 * D), (0, h - 0.01 * D)], [R], parent=ob, segs=24)
    HC.peak(name + '_peak', rb * 0.97, rb * 1.50, 76, 0.03 * D, 0.10 * D, 0.025 * D, R, sy=sy, parent=ob, curl=-0.03 * D)
    return ob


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
    if fn == 'cap24':
        return cap24(name, D)
    for mod in ('hats_soft', 'hats_brims', 'hats_caps'):
        M_ = __import__(mod)
        if hasattr(M_, fn) and fn not in ('lathe', 'peak'):
            return getattr(M_, fn)(name, D, **(HAT3D_KW.get(fn) or {}))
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


def flat(mats, E=None):
    """Rick hats (gap AU.19, #03 t16.6 bowler luma p10/50/90 40/58/104 vs ours 20/41/102): soft broad sheen, no hard
    plastic highlight, darks lifted to charcoal. Rough .6, spec .3, dark base floor .045 linear, emission of base E."""
    E = float(os.environ.get('HATFLAT_E', '.35')) if E is None else E
    R = float(os.environ.get('HATFLAT_R', '.6')); S = float(os.environ.get('HATFLAT_S', '.3')); FL = float(os.environ.get('HATFLAT_FLOOR', '.045'))
    n = 0
    for m in mats:
        if not m or not m.use_nodes: continue
        nt = m.node_tree
        for nd in nt.nodes:
            if nd.type != 'BSDF_PRINCIPLED': continue
            I = nd.inputs
            CW = float(os.environ.get('HATFLAT_COAT', '0')); CR = float(os.environ.get('HATFLAT_COATR', '.08'))
            for k, v in (('Roughness', R), ('Metallic', 0.0), ('Specular IOR Level', S), ('Coat Weight', CW), ('Coat Roughness', CR), ('Sheen Weight', 0.0)):
                if k in I and not I[k].is_linked: I[k].default_value = v
            bc = I['Base Color']
            if bc.is_linked: nt.links.new(bc.links[0].from_socket, I['Emission Color'])
            else:
                c = list(bc.default_value); c[:3] = [max(x, FL) for x in c[:3]]; bc.default_value = c
                I['Emission Color'].default_value = c
            I['Emission Strength'].default_value = E; n += 1
    return n


def streak(mats, side=None, k=None):
    """Rick hat highlight (T115 sec.5, #03 t16.6 bowler, #34 f_017/f_033 helmets): a NARROW curved light streak along the upper
    lit edge of the crown, not a round gloss dot (a sharp coat on a point lamp gives exactly that dot). Built in the shader: the
    camera-space normal's dot with an up-and-to-the-lit-side direction, kept in a thin band (crescent), mixed toward white into
    the emission. side -1 = lit from screen-left (HATSTREAK_SIDE), strength k (HATSTREAK .7), band HATSTREAK_LO/HI .90/.985 (rig A/B Dec 15: thin crescent like Rick #03)."""
    side = float(os.environ.get('HATSTREAK_SIDE', '-1')) if side is None else side
    k = float(os.environ.get('HATSTREAK', '.55')) if k is None else k
    lo, hi = float(os.environ.get('HATSTREAK_LO', '.92')), float(os.environ.get('HATSTREAK_HI', '.985'))
    n = 0
    for m in mats:
        if not m or not m.use_nodes or m.node_tree.nodes.get('hs_mix'): continue
        nt = m.node_tree; N = nt.nodes; L = nt.links
        bs = next((x for x in N if x.type == 'BSDF_PRINCIPLED'), None)
        if bs is None: continue
        geo = N.new('ShaderNodeNewGeometry'); vt = N.new('ShaderNodeVectorTransform'); vt.vector_type = 'NORMAL'
        vt.convert_from = 'WORLD'; vt.convert_to = 'CAMERA'; L.new(geo.outputs['Normal'], vt.inputs[0])
        dt = N.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; dt.inputs[1].default_value = (side * .30, .66, -.69)
        L.new(vt.outputs[0], dt.inputs[0])
        def mr(a, b, inv=False):
            r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = a
            r.inputs['From Max'].default_value = b; r.inputs['To Min'].default_value = 1.0 if inv else 0.0
            r.inputs['To Max'].default_value = 0.0 if inv else 1.0; L.new(dt.outputs['Value'], r.inputs['Value']); return r
        up = mr(lo, lo + (hi - lo) * .45); dn = mr(hi - (hi - lo) * .2, hi, inv=True)
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(up.outputs[0], mu.inputs[0]); L.new(dn.outputs[0], mu.inputs[1])
        sx = N.new('ShaderNodeSeparateXYZ'); L.new(vt.outputs[0], sx.inputs[0])   # keep only the OUTER half of the ring = arc along the crown edge
        oz = N.new('ShaderNodeMapRange'); oz.interpolation_type = 'SMOOTHSTEP'; L.new(sx.outputs['Z'], oz.inputs['Value'])
        oz.inputs['From Min'].default_value = -.74; oz.inputs['From Max'].default_value = -.62   # cam z of a front-facing normal is -1
        mo = N.new('ShaderNodeMath'); mo.operation = 'MULTIPLY'; L.new(mu.outputs[0], mo.inputs[0]); L.new(oz.outputs[0], mo.inputs[1])
        mk = N.new('ShaderNodeMath'); mk.operation = 'MULTIPLY'; mk.inputs[1].default_value = k; L.new(mo.outputs[0], mk.inputs[0])
        ec = bs.inputs['Emission Color']; src = ec.links[0].from_socket if ec.is_linked else None
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.name = 'hs_mix'; L.new(mk.outputs[0], mx.inputs['Factor'])
        if src is not None: L.new(src, mx.inputs['A'])
        else: mx.inputs['A'].default_value = ec.default_value
        mx.inputs['B'].default_value = (1.0, 1.0, 1.0, 1.0); L.new(mx.outputs['Result'], ec)
        st = N.new('ShaderNodeMath'); st.operation = 'MULTIPLY_ADD'; L.new(mk.outputs[0], st.inputs[0]); st.inputs[1].default_value = 2.0
        st.inputs[2].default_value = bs.inputs['Emission Strength'].default_value; L.new(st.outputs[0], bs.inputs['Emission Strength'])
        n += 1
    return n


def streak_shots(objs):
    """streak on every hat, lit side per shot from lightside (sign +1 = shadow right = lit LEFT -> streak side -1); hats named
    <shot>_... take their shot's side, others HATSTREAK_SIDE. Materials shared across sides are copied per side."""
    import bpy, sys as _s
    sides = {}
    try:
        _s.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'gap-audit', 'kit', 'face2'))
        import lightside
        if bpy.context.scene.get('shots') is not None: sides = lightside.sides()
    except Exception as e: print('HATSTREAK lightside skipped', e)
    dflt = float(os.environ.get('HATSTREAK_SIDE', '-1')); bymat = {}; n = 0
    FNS = set(os.environ.get('HATSTREAK_FNS', 'bowler,postcap').split(','))   # hard/glossy hats only: owner-approved top hat is matte, felt bicorne, cloth caps
    for o in [o for o in objs if o.get('hatfn', 'bowler') in FNS]:
        sd = -float(sides[o.name[:3]]) if o.name[:3] in sides else dflt
        for i, m in enumerate(o.data.materials):
            if m is None: continue
            if m.name in bymat and bymat[m.name] != sd:
                m2 = m.copy(); o.data.materials[i] = m2; m = m2
            bymat[m.name] = sd
            if not m.node_tree.nodes.get('hs_mix'): n += streak([m], side=sd)
    return n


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
            hcoll.objects.link(o); o.pass_index = 7; o.visible_shadow = False; o['hatfn'] = H['fn']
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
    if os.environ.get('HATFLAT', '1') == '1' and n:
        print('HATFLAT', flat({m for o in hcoll.all_objects if o.type in ('MESH', 'CURVE') for m in o.data.materials}))
        if os.environ.get('HATSTREAK', '.55') not in ('0', ''): print('HATSTREAK', streak_shots([o for o in hcoll.all_objects if o.type in ('MESH', 'CURVE')]))
    if os.environ.get('HATFS', '1') == '1' and n:
        import hatink_layer
        r = sc.render; px = float(os.environ.get('HATPX', '5')) * r.resolution_x * r.resolution_percentage / 100 / 1440
        hatink_layer.setup(sc, hcoll, pass_index=7, px=px, silhouette=False)
    if out: bpy.ops.wm.save_as_mainfile(filepath=out)
    print('HAT3D_RICK_OK', n)
    return n


PILOT_RICK = {'choirman': 'oldrail', 'organbuilder': 'railman', 'gent': 'customs70', 'guestM': 'tophat', 'sailor': 'bandana', 'boyF': 'capboy'}   # kind -> cast.json 'rick' id (pilot cast, read from /root/cc/src/cast.json Dec 15)


def streak_built(out=None):
    """BUILT blends (hats already made by post): tag each <inst>_hat3r tree with its fn (same kind lookup as post), then streak.
       blender -b X.blend -P hat3d_rick.py -- X.blend STREAK"""
    import bpy
    _cj = os.environ.get('CASTJSON', '/root/cc/src/cast.json')
    CJ = json.load(open(_cj)) if os.path.exists(_cj) else {k: {'rick': v} for k, v in PILOT_RICK.items()}   # no cast.json on the PC: pilot map
    CJ = CJ.get('chars', CJ); objs = []
    for h in [o for o in bpy.data.objects if o.name.endswith('_hat3r')]:
        inst = h.name[:-6]; hp = bpy.data.objects.get(inst + '_hp')
        kind = next((m.name.split('_h_')[0] for o in (hp.children if hp else []) if o.name.startswith(inst + '_d_') and o.type == 'MESH'
                     for m in o.data.materials if m and '_h_' in m.name), None)
        rk = (CJ.get(kind) or {}).get('rick')
        H = HAT3D_KIND.get(kind) or HAT3D.get(rk)
        if not H: continue
        for o in [h] + list(h.children_recursive):
            o['hatfn'] = H['fn']
            if o.type in ('MESH', 'CURVE'): objs.append(o)
    n = streak_shots(objs); print('HATSTREAK_BUILT', n, 'objects', len(objs))
    if out: bpy.ops.wm.save_as_mainfile(filepath=out)
    return n


if __name__ == '__main__' and '--' in sys.argv:
    _a = sys.argv[sys.argv.index('--') + 1:]
    if len(_a) > 1 and _a[1] == 'STREAK': streak_built(_a[0])
    else: post(_a[0])
