# lightonchar_pass.py  (track S, mock run 2026-12-19; rule 723 = owner override of 714)
# Blender 4.2 pass: scene light shades character face AND body cards with a soft, cartoon-flat directional shade.
#
# How (v2): every card material in CHR_* collections gets a cartoon shade FACTOR that multiplies both its Base Color
# and its Emission Color (the cards are largely self-lit, so only scaling both reads on screen):
#     n = normalize( K * N_geo + ObjToWorld( (P_obj - c) / r  flattened to the card plane ) )      "dome" bent normal
#     f = smootherstep(E0..E1, dot(n, normalize(lightpos - P)))  mapped to SHADE..1
# c, r = the card's own mesh bbox centre / half extents (static custom props lc_c, lc_r, lc_m read by Attribute nodes),
# so every face-view card of one head (all full-head cards on the same _hp pivot) shades the same way and the shade
# side swaps on the same frame as the face-view swap (716). lightpos (lc_lp) = the character's motivated key: the
# _CHR light with the largest irradiance at its head (suns count at infinity). P is per shading point, so the shade
# turns as a character walks past a lamp. shade/lit = SHADE (rule 723 band 0.55-0.80), terminator width set by E1-E0,
# no distance falloff in the factor, no specular. The real lights still light the Principled branch as before
# (tint, cast shadows from the set). Cast shadows on the floor stay on the _SHW twins (717).
# Env overrides: LOC_SHADE, LOC_K, LOC_E0, LOC_E1, LOC_MAXD, LOC_ONLY (one shot, e.g. S06).
# Idempotent: materials already carrying node 'LOC_f' are skipped.
import bpy, os, math, mathutils

SHADE = float(os.environ.get('LOC_SHADE', '0.41'))   # emission factor on the shade side (rule 723 band 0.55-0.80 measured)
SHADE_B = float(os.environ.get('LOC_SHADE_B', '0.17'))  # base-colour factor on the shade side: the key twin must not light it,
                                                     # else a bright lit side clips and the shade side clips with it
# white face cards clip on the lit side, so the same factors read weaker on a face than on a body: faces get their own
# Owner Dec 21 03:25Z (card "Yes, cap face shading"): faces stay near-white like Rick in daylight (face card white
# Lab L >= 85; Rick median 94, p10 76.5). Day = an enabled SUN with strength >= 2 above 8.6 deg (or LOC_DAY=1):
# faces get .70/.50 (.50/.28 until Dec 21 22:55Z: measured ratio .71 = shade side L 72 on the J1 and J2 journeys, where the lit
# side does not clip; .70/.50 measures .84 on both). Night/interior: face shade factors are held at
# least one stop (x2) above the body's, capped at 1. Bodies keep the rule-723 shade in both modes.
def _is_day():
    v = os.environ.get('LOC_DAY', 'auto')
    if v in ('0', '1'): return v == '1'
    try:
        for o in bpy.context.scene.objects:
            if o.type == 'LIGHT' and o.data.type == 'SUN' and not o.hide_render and o.data.energy >= 2.0:
                d = o.matrix_world.to_3x3() @ mathutils.Vector((0, 0, 1))   # sun shines along -Z: d points to the sun
                if d.normalized().z > 0.15: return True
    except Exception as e:
        print('LOC day detect fail', e)
    return False
DAY = _is_day()
if DAY:
    SHADE_F = float(os.environ.get('LOC_SHADE_F', '0.70'))
    SHADE_BF = float(os.environ.get('LOC_SHADE_BF', '0.50'))
else:
    SHADE_F = float(os.environ.get('LOC_SHADE_F', str(min(1.0, 2 * SHADE))))
    SHADE_BF = float(os.environ.get('LOC_SHADE_BF', str(min(1.0, 2 * SHADE_B))))
K = float(os.environ.get('LOC_K', '0.15'))             # dome flatness: weight of the true card normal
E0 = float(os.environ.get('LOC_E0', '-0.60'))         # terminator: dot(bent normal, light dir) from E0 (shade) ..
E1 = float(os.environ.get('LOC_E1', '0.40'))          # .. to E1 (lit); E1-E0 sets the soft band width
VZ = float(os.environ.get('LOC_VZ', '0.4'))
MAXD = float(os.environ.get('LOC_MAXD', '9.0'))       # point/spot lights further than this (m) do not count as the key
ONLY = os.environ.get('LOC_ONLY', '')
import json
try: SHOTS = json.loads(bpy.context.scene.get('shots', '{}'))
except Exception: SHOTS = {}

_ABOX = {}
def alpha_bbox(img):
    """Opaque-pixel bbox of a card image in UV (u0, v0, u1, v1), cached; None if unreadable or fully opaque/empty."""
    if img is None: return None
    k = img.name
    if k in _ABOX: return _ABOX[k]
    r = None
    try:
        import numpy as np
        w, h = img.size
        if w and h and img.source in ('FILE', 'GENERATED'):
            a = np.empty(w * h * 4, dtype=np.float32); img.pixels.foreach_get(a)
            a = a.reshape(h, w, 4)[::2, ::2, 3] > 0.5
            ys, xs = np.nonzero(a)
            if len(xs) and not a.all():
                hh, ww = a.shape
                r = (xs.min() / ww, ys.min() / hh, (xs.max() + 1) / ww, (ys.max() + 1) / hh)
    except Exception as e:
        print('LOC alpha_bbox fail', k, e)
    _ABOX[k] = r; return r

def card_image(o):
    m = o.material_slots[0].material if o.material_slots else None
    if not m or not m.use_nodes: return None
    for n in m.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image is not None and n.outputs['Alpha'].is_linked: return n.image
    for n in m.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image is not None: return n.image
    return None

def card_axes(o):
    """Return (centre, half extents) in object space and whether the mesh is a flat card (one axis ~0).
    For a UV-mapped flat card the extents are those of the opaque part of its image (a body card on a big canvas
    would otherwise put the terminator at the canvas middle, e.g. on the legs)."""
    vs = [v.co for v in o.data.vertices]
    if not vs: return None
    mn = mathutils.Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    mx = mathutils.Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    c = (mn + mx) / 2; h = (mx - mn) / 2
    flat = min(h) < 1e-4 * max(max(h), 1e-6)
    if flat and o.data.uv_layers and os.environ.get('LOC_ALPHA_BOX', '1') == '1':
        try:
            import numpy as np
            uvl = o.data.uv_layers.active.data
            U = np.array([[uvl[li].uv[0], uvl[li].uv[1], 1.0] for li in range(len(o.data.loops))])
            P = np.array([tuple(o.data.vertices[l.vertex_index].co) for l in o.data.loops])
            M, res, rk, _ = np.linalg.lstsq(U, P, rcond=None)
            bb = alpha_bbox(card_image(o))
            if rk == 3 and bb and float(np.abs(U @ M - P).max()) < 1e-3:
                cs = [mathutils.Vector(tuple(np.array([u, v, 1.0]) @ M)) for u in (bb[0], bb[2]) for v in (bb[1], bb[3])]
                mn2 = mathutils.Vector([min(q[i] for q in cs) for i in range(3)]); mx2 = mathutils.Vector([max(q[i] for q in cs) for i in range(3)])
                c = (mn2 + mx2) / 2; h = (mx2 - mn2) / 2
        except Exception as e:
            print('LOC card_axes uv fit fail', o.name, e)
    return c, h, flat

def patch_material(m, head=False):
    nt = m.node_tree
    if 'LOC_f' in nt.nodes:   # already patched: only bring the shade factors up to the current values
        nt.nodes['LOC_f'].inputs['To Min'].default_value = SHADE_F if head else SHADE
        nt.nodes['LOC_fb'].inputs['To Min'].default_value = SHADE_BF if head else SHADE_B
        return False
    p = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if p is None: return False
    N = nt.nodes.new; L = nt.links.new
    def attr(name):
        a = N('ShaderNodeAttribute'); a.attribute_type = 'OBJECT'; a.attribute_name = name; return a
    tc = N('ShaderNodeTexCoord'); ac = attr('lc_c'); ar = attr('lc_r'); am = attr('lc_m'); lp = attr('lc_lp')
    sub = N('ShaderNodeVectorMath'); sub.operation = 'SUBTRACT'
    div = N('ShaderNodeVectorMath'); div.operation = 'DIVIDE'
    msk = N('ShaderNodeVectorMath'); msk.operation = 'MULTIPLY'
    vt = N('ShaderNodeVectorTransform'); vt.vector_type = 'VECTOR'; vt.convert_from = 'OBJECT'; vt.convert_to = 'WORLD'
    geo = N('ShaderNodeNewGeometry')
    sk = N('ShaderNodeVectorMath'); sk.operation = 'SCALE'; sk.inputs['Scale'].default_value = K
    add = N('ShaderNodeVectorMath'); add.operation = 'ADD'
    nrm = N('ShaderNodeVectorMath'); nrm.operation = 'NORMALIZE'
    ld = N('ShaderNodeVectorMath'); ld.operation = 'SUBTRACT'          # light position - P
    ldn = N('ShaderNodeVectorMath'); ldn.operation = 'NORMALIZE'
    dot = N('ShaderNodeVectorMath'); dot.operation = 'DOT_PRODUCT'
    f = N('ShaderNodeMapRange'); f.name = 'LOC_f'; f.interpolation_type = 'SMOOTHERSTEP'
    f.inputs['From Min'].default_value = E0; f.inputs['From Max'].default_value = E1
    f.inputs['To Min'].default_value = SHADE_F if head else SHADE; f.inputs['To Max'].default_value = 1.0
    on = attr('lc_on')                                                    # 0 = character not reached by a motivated light: factor 1
    mixf = N('ShaderNodeMix'); mixf.data_type = 'FLOAT'; mixf.inputs['A'].default_value = 1.0
    L(tc.outputs['Object'], sub.inputs[0]); L(ac.outputs['Vector'], sub.inputs[1])
    L(sub.outputs['Vector'], div.inputs[0]); L(ar.outputs['Vector'], div.inputs[1])
    L(div.outputs['Vector'], msk.inputs[0]); L(am.outputs['Vector'], msk.inputs[1])
    L(msk.outputs['Vector'], vt.inputs['Vector'])
    L(geo.outputs['Normal'], sk.inputs[0]); L(sk.outputs['Vector'], add.inputs[0]); L(vt.outputs['Vector'], add.inputs[1])
    L(add.outputs['Vector'], nrm.inputs[0])
    L(lp.outputs['Vector'], ld.inputs[0]); L(geo.outputs['Position'], ld.inputs[1])
    # flatten the key's height for the shade only (Rick's card shade reads as side light; a high sun otherwise puts
    # the terminator across the legs). LOC_VZ = weight of the vertical component (1 = true direction)
    vz = N('ShaderNodeVectorMath'); vz.operation = 'MULTIPLY'; vz.inputs[1].default_value = (1.0, 1.0, VZ)
    L(ld.outputs['Vector'], vz.inputs[0]); L(vz.outputs['Vector'], ldn.inputs[0])
    L(nrm.outputs['Vector'], dot.inputs[0]); L(ldn.outputs['Vector'], dot.inputs[1])
    L(dot.outputs['Value'], f.inputs['Value'])
    L(on.outputs['Fac'], mixf.inputs['Factor']); L(f.outputs['Result'], mixf.inputs['B'])
    fb = N('ShaderNodeMapRange'); fb.name = 'LOC_fb'; fb.interpolation_type = 'SMOOTHERSTEP'
    fb.inputs['From Min'].default_value = E0; fb.inputs['From Max'].default_value = E1
    fb.inputs['To Min'].default_value = SHADE_BF if head else SHADE_B; fb.inputs['To Max'].default_value = 1.0
    mixb = N('ShaderNodeMix'); mixb.data_type = 'FLOAT'; mixb.inputs['A'].default_value = 1.0
    L(dot.outputs['Value'], fb.inputs['Value']); L(on.outputs['Fac'], mixb.inputs['Factor']); L(fb.outputs['Result'], mixb.inputs['B'])
    # skinside's painted UV-X side tone (static, one side per shot) is superseded by this dynamic shade: neutralise it
    for n in nt.nodes:
        if n.type == 'MAP_RANGE' and n.inputs['Value'].is_linked and n.inputs['Value'].links[0].from_node.type == 'SEPXYZ' \
                and n.inputs['Value'].links[0].from_socket.name == 'X' and any(l.to_node.type == 'COMBXYZ' for l in n.outputs[0].links):
            n.inputs['To Max'].default_value = n.inputs['To Min'].default_value; n['loc_neutral'] = 1
        if n.type == 'MIX' and n.data_type == 'RGBA' and n.inputs['Factor'].is_linked \
                and n.inputs['Factor'].links[0].from_node.type == 'SEPXYZ':
            n.inputs['B'].default_value = n.inputs['A'].default_value[:]; n['loc_neutral'] = 1
    made = []
    for sock in ('Base Color', 'Emission Color'):
        i = p.inputs[sock]
        sc_ = N('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; made.append(sc_)
        if i.is_linked:
            src = i.links[0].from_socket; nt.links.remove(i.links[0]); L(src, sc_.inputs[0])
        else:
            sc_.inputs[0].default_value = i.default_value[:3]
        L((mixb if sock == 'Base Color' else mixf).outputs['Result'], sc_.inputs['Scale']); L(sc_.outputs['Vector'], i)
    for k_, n in enumerate((tc, ac, ar, am, lp, on, sub, div, msk, vt, geo, sk, add, nrm, ld, ldn, dot, f, mixf, fb, mixb, *made)):
        n.location = (p.location.x - 1600 + 180 * (k_ % 10), p.location.y - 500 - 200 * (k_ // 10)); n.label = 'LOC'
    return True

def key_light_for(objs, lights):
    """Motivated key for a character = the _CHR light with the largest irradiance at its centre (W/(4 pi d^2) for point/spot/area; strength for suns)."""
    import statistics
    if not objs: return None
    c = sum((o.matrix_world.translation for o in objs), mathutils.Vector()) / len(objs)
    best = None; bv = 0
    for l in lights:
        e = l.data.energy
        if e <= 0 or l.hide_render: continue
        if l.data.type == 'SUN':
            v = e; pos = c + (l.matrix_world.to_quaternion() @ mathutils.Vector((0, 0, 1))) * 1000.0
        else:
            d2 = max((l.matrix_world.translation - c).length_squared, 0.25)
            if d2 > MAXD ** 2: continue
            v = e / (4 * 3.14159 * d2); pos = l.matrix_world.translation.copy()
        if v > bv: bv, best = v, (l.name, pos)
    return best

SIDE_MIN = float(os.environ.get('LOC_SIDE', '0.5'))

def side_cheat(pos, c, cam):
    """Rule 723 readability: a key that sits almost on the camera axis shades nothing visible. Swing the virtual
    shading point around the camera's up axis until its screen-side component is at least SIDE_MIN, keeping the
    real light's side (or screen-left when dead-on) and its height. Cartoon cheat, like Rick's fixed side keys."""
    if cam is None: return pos, False
    q = cam.matrix_world.to_quaternion(); xa = q @ mathutils.Vector((1, 0, 0)); ya = q @ mathutils.Vector((0, 1, 0)); za = q @ mathutils.Vector((0, 0, 1))
    d = pos - c; L = d.length
    if L < 1e-6: return pos, False
    x, y, z = d.dot(xa), d.dot(ya), d.dot(za)
    hor = math.hypot(x, z)
    if hor < 1e-6 or abs(x) / L >= SIDE_MIN: return pos, False
    sx = 1.0 if x >= 0 else -1.0
    if abs(x) < 1e-3 * L: sx = -1.0
    nx = SIDE_MIN * L
    if nx > hor: nx = hor * 0.95
    nz = math.copysign(math.sqrt(max(hor * hor - nx * nx, 0.0)), z if abs(z) > 1e-6 else 1.0)
    return c + xa * (sx * nx) + ya * y + za * nz, True

def run():
    nobj = nmat = 0; mats = set()
    for col in bpy.data.collections:
        if not col.name.startswith('CHR_'): continue
        if ONLY and col.name != 'CHR_' + ONLY: continue
        # only cards of character roots (a root with a head card '_d_'); props/doors parked in CHR_ (e.g. shop_doorR_hinge) stay set geometry
        croots = [r for r in col.all_objects if r.type == 'EMPTY' and r.parent is None and any('_d_' in k.name for k in r.children_recursive)]
        members = set(k for r in croots for k in r.children_recursive)
        for o in col.all_objects:
            if o not in members: continue
            if o.type != 'MESH' or not o.material_slots or o.name.endswith('_SHW') or o.name.endswith('_shadow'): continue
            m = o.material_slots[0].material
            if not m or not m.use_nodes or not any(n.type == 'BSDF_PRINCIPLED' for n in m.node_tree.nodes): continue
            ax = card_axes(o)
            if ax is None: continue
            c, h, flat = ax
            r = mathutils.Vector([max(x, 1e-4) for x in h])
            o['lc_c'] = list(c); o['lc_r'] = list(r)
            o['lc_m'] = [0.0 if hh < 1e-4 * max(h) else 1.0 for hh in h] if flat else [0.0, 0.0, 0.0]
            nobj += 1
            for s in o.material_slots:
                if s.material and s.material.name not in mats:
                    mats.add(s.material.name)
                    if patch_material(s.material, head='_d_' in o.name or '_h_' in s.material.name): nmat += 1
    # per character root: pick its motivated key light, store the light position on every card of that character
    lights = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name.endswith('_CHR')]
    # a shade factor cannot darken a lit side that is already blown out (lit face luma >= 245 measures ratio ~1.0):
    # LOC_TWIN_SCALE scales every *_CHR twin light (character-only lights) so the lit side stays under clip
    ts = float(os.environ.get('LOC_TWIN_SCALE', '1.0'))
    if ts != 1.0 and not bpy.context.scene.get('lightonchar_twin_scaled'):
        for l in lights:
            l.data.energy *= ts
            act = l.data.animation_data and l.data.animation_data.action   # flickering lamps are keyed: scale the keys too, or nothing changes
            for fc in (act.fcurves if act else ()):
                if fc.data_path != 'energy': continue
                for kp in fc.keyframe_points: kp.co.y *= ts; kp.handle_left.y *= ts; kp.handle_right.y *= ts
                for md in fc.modifiers:
                    if md.type == 'NOISE': md.strength *= ts
        bpy.context.scene['lightonchar_twin_scaled'] = ts
    keys = {}
    sc = bpy.context.scene
    STEP = int(os.environ.get('LOC_STEP', '10'))   # re-pick key + side cheat every STEP frames (camera moves, lamps pass)
    off = os.environ.get('LOC_OFF', '') == '1'     # reference render for the checker: patched, shade disabled
    def cam_at(f, sh):
        ms = [m for m in sc.timeline_markers if m.camera and m.frame <= f]
        if ms: return max(ms, key=lambda m: m.frame).camera
        return bpy.data.objects.get('cam_' + sh) or bpy.data.objects.get('CAM_' + sh) or sc.camera
    for col in bpy.data.collections:
        if not col.name.startswith('CHR_') or (ONLY and col.name != 'CHR_' + ONLY): continue
        sh = col.name[4:]
        f0, f1 = SHOTS.get(sh, [sc.frame_current, sc.frame_current])[:2]
        samples = sorted(set(list(range(f0, f1 + 1, STEP)) + [f1] + [m.frame for m in sc.timeline_markers if f0 < m.frame <= f1]))
        roots = [o for o in col.all_objects if o.type == 'EMPTY' and o.parent is None]
        per = {r.name: [] for r in roots}
        for f in samples:
            sc.frame_set(f)
            for r in roots:
                cards = [o for o in r.children_recursive if 'lc_c' in o]
                if not cards: continue
                heads = [o for o in cards if '_d_' in o.name and not o.hide_render] or [o for o in cards if '_d_' in o.name] or cards
                k = key_light_for(heads, lights)
                if not k: per[r.name].append((f, None, None, None, False)); continue
                c = sum((o.matrix_world.translation for o in heads), mathutils.Vector()) / len(heads)
                lp, cheat = side_cheat(k[1], c, cam_at(f, sh))
                per[r.name].append((f, k[0], list(lp), list(k[1]), cheat))
        for r in roots:
            cards = [o for o in r.children_recursive if 'lc_c' in o]
            smp = per.get(r.name) or []
            if not cards or not smp: continue
            on = any(x[1] for x in smp)
            for o in cards:
                o['lc_on'] = 1.0 if (on and not off) else 0.0
                for key in ('["lc_lp"]', '["lc_lp_real"]'):
                    try: o.keyframe_delete(key)
                    except Exception: pass
                for (f, name, lp, real, cheat) in smp:
                    o['lc_lp'] = lp or [0.0, 0.0, 1000.0]; o['lc_lp_real'] = real or [0.0, 0.0, 1000.0]
                    if len(smp) > 1:
                        o.keyframe_insert('["lc_lp"]', frame=f); o.keyframe_insert('["lc_lp_real"]', frame=f)
            names = sorted(set((x[1] or '-') + ('+side' if x[4] else '') for x in smp))
            keys[r.name] = '/'.join(names)
    bpy.context.scene['lightonchar_keys'] = str(keys)
    bpy.context.scene['lightonchar'] = f'DAY={int(DAY)} SHADE={SHADE} SHADE_B={SHADE_B} SHADE_F={SHADE_F} SHADE_BF={SHADE_BF} K={K} VZ={VZ} E0={E0} E1={E1} objs={nobj} mats={nmat}'
    print('KEYS', keys, flush=True)
    print('LIGHTONCHAR', bpy.context.scene['lightonchar'], flush=True)

run()
