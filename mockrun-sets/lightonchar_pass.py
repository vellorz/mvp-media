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
import bpy, os, mathutils

SHADE = float(os.environ.get('LOC_SHADE', '0.66'))   # shade/lit ratio (rule 723 band 0.55-0.80)
K = float(os.environ.get('LOC_K', '0.9'))             # dome flatness: weight of the true card normal
E0 = float(os.environ.get('LOC_E0', '-0.06'))         # terminator: dot(bent normal, light dir) from E0 (shade) ..
E1 = float(os.environ.get('LOC_E1', '0.10'))          # .. to E1 (lit); E1-E0 sets the soft band width
MAXD = float(os.environ.get('LOC_MAXD', '9.0'))       # point/spot lights further than this (m) do not count as the key
ONLY = os.environ.get('LOC_ONLY', '')
import json
try: SHOTS = json.loads(bpy.context.scene.get('shots', '{}'))
except Exception: SHOTS = {}

def card_axes(o):
    """Return (centre, half extents) in object space and whether the mesh is a flat card (one axis ~0)."""
    vs = [v.co for v in o.data.vertices]
    if not vs: return None
    mn = mathutils.Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    mx = mathutils.Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    c = (mn + mx) / 2; h = (mx - mn) / 2
    flat = min(h) < 1e-4 * max(max(h), 1e-6)
    return c, h, flat

def patch_material(m):
    nt = m.node_tree
    if 'LOC_f' in nt.nodes: return False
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
    f.inputs['To Min'].default_value = SHADE; f.inputs['To Max'].default_value = 1.0
    on = attr('lc_on')                                                    # 0 = character not reached by a motivated light: factor 1
    mixf = N('ShaderNodeMix'); mixf.data_type = 'FLOAT'; mixf.inputs['A'].default_value = 1.0
    L(tc.outputs['Object'], sub.inputs[0]); L(ac.outputs['Vector'], sub.inputs[1])
    L(sub.outputs['Vector'], div.inputs[0]); L(ar.outputs['Vector'], div.inputs[1])
    L(div.outputs['Vector'], msk.inputs[0]); L(am.outputs['Vector'], msk.inputs[1])
    L(msk.outputs['Vector'], vt.inputs['Vector'])
    L(geo.outputs['Normal'], sk.inputs[0]); L(sk.outputs['Vector'], add.inputs[0]); L(vt.outputs['Vector'], add.inputs[1])
    L(add.outputs['Vector'], nrm.inputs[0])
    L(lp.outputs['Vector'], ld.inputs[0]); L(geo.outputs['Position'], ld.inputs[1]); L(ld.outputs['Vector'], ldn.inputs[0])
    L(nrm.outputs['Vector'], dot.inputs[0]); L(ldn.outputs['Vector'], dot.inputs[1])
    L(dot.outputs['Value'], f.inputs['Value'])
    L(on.outputs['Fac'], mixf.inputs['Factor']); L(f.outputs['Result'], mixf.inputs['B'])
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
        L(mixf.outputs['Result'], sc_.inputs['Scale']); L(sc_.outputs['Vector'], i)
    for k_, n in enumerate((tc, ac, ar, am, lp, on, sub, div, msk, vt, geo, sk, add, nrm, ld, ldn, dot, f, mixf, *made)):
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

def run():
    nobj = nmat = 0; mats = set()
    for col in bpy.data.collections:
        if not col.name.startswith('CHR_'): continue
        if ONLY and col.name != 'CHR_' + ONLY: continue
        for o in col.all_objects:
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
                    if patch_material(s.material): nmat += 1
    # per character root: pick its motivated key light, store the light position on every card of that character
    lights = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name.endswith('_CHR')]
    keys = {}
    for col in bpy.data.collections:
        if not col.name.startswith('CHR_') or (ONLY and col.name != 'CHR_' + ONLY): continue
        sh = col.name[4:]
        fr = SHOTS.get(sh, [bpy.context.scene.frame_current])[0]
        bpy.context.scene.frame_set(fr + 2)
        roots = [o for o in col.all_objects if o.type == 'EMPTY' and o.parent is None]
        for r in roots:
            cards = [o for o in r.children_recursive if 'lc_c' in o]
            if not cards: continue
            heads = [o for o in cards if '_d_' in o.name] or cards
            k = key_light_for(heads, lights)
            for o in cards:
                o['lc_on'] = 1.0 if k else 0.0
                o['lc_lp'] = list(k[1]) if k else [0.0, 0.0, 1000.0]
            keys[r.name] = k[0] if k else None
    bpy.context.scene['lightonchar_keys'] = str(keys)
    bpy.context.scene['lightonchar'] = f'SHADE={SHADE} K={K} E0={E0} E1={E1} objs={nobj} mats={nmat}'
    print('KEYS', keys, flush=True)
    print('LIGHTONCHAR', bpy.context.scene['lightonchar'], flush=True)

run()
