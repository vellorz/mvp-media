"""mats: semi-real painted surfaces for the mock-run sets (track S). Rick's newest tier: clean painted surfaces,
large soft colour drift, readable joints, no grime, no ink on sets (BUILD_ORDER v9 A6).
All procedural (object/world space, no UVs needed). If a Poly Haven texture cache is present (env PH_CACHE with
<id>/<id>_diff_*.jpg etc.), `scan()` uses it; otherwise the procedural fallback with the same mean colour.
Colours are LINEAR albedo."""
import bpy, os, glob, math

def _new(name):
    m = bpy.data.materials.get(name)
    if m: return m, None
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree

def _drift(N, L, base_rgb, scale=0.25, amount=0.10, coord='Object'):
    """large soft value + slight hue drift so a wall never reads as one flat colour (Rick local variance)."""
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale
    nz.inputs['Detail'].default_value = 2.0; L.new(tc.outputs[coord], nz.inputs['Vector'])
    hs = N.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value = (*base_rgb, 1)
    mr = N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 1 - amount; mr.inputs['To Max'].default_value = 1 + amount
    L.new(nz.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs['Result'], hs.inputs['Value'])
    mh = N.new('ShaderNodeMapRange'); mh.inputs['To Min'].default_value = 0.49; mh.inputs['To Max'].default_value = 0.51
    L.new(nz.outputs['Color'], mh.inputs['Value']); L.new(mh.outputs['Result'], hs.inputs['Hue'])
    return hs.outputs['Color'], tc

def plaster(name, rgb, rough=0.9, bump=0.08):
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    col, tc = _drift(N, L, rgb, 0.18, 0.09)
    fine = N.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 14; fine.inputs['Detail'].default_value = 6
    L.new(tc.outputs['Object'], fine.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs['Factor'].default_value = 0.10
    L.new(col, mx.inputs[6]); L.new(fine.outputs['Color'], mx.inputs[7]); L.new(mx.outputs[2], p.inputs['Base Color'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; L.new(fine.outputs['Fac'], bp.inputs['Height'])
    L.new(bp.outputs['Normal'], p.inputs['Normal']); p.inputs['Roughness'].default_value = rough
    return m

def stone(name, rgb=(0.62, 0.58, 0.50), rough=0.8):
    """limestone (door/window surrounds, quay copings): pale, soft speckle."""
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    col, tc = _drift(N, L, rgb, 0.6, 0.06)
    sp = N.new('ShaderNodeTexNoise'); sp.inputs['Scale'].default_value = 40; L.new(tc.outputs['Object'], sp.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs['Factor'].default_value = 0.12
    L.new(col, mx.inputs[6]); L.new(sp.outputs['Color'], mx.inputs[7]); L.new(mx.outputs[2], p.inputs['Base Color'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.12; L.new(sp.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = rough; return m

def _grain(N, L, col, amt=0.04, scale=500.0):
    """fine value grain AFTER the calm per-stone tone (setmatch Dec 21: procedural setts were too clean at 1-2 px, grain
    .475 vs band): +-amt value from a fine noise, no mid-scale blotches."""
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 1.0
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.3; mr.inputs['From Max'].default_value = 0.7
    mr.inputs['To Min'].default_value = 1 - amt; mr.inputs['To Max'].default_value = 1 + amt; L.new(nz.outputs['Fac'], mr.inputs['Value'])
    mu = N.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs['Factor'].default_value = 1.0
    L.new(col, mu.inputs[6]); L.new(mr.outputs['Result'], mu.inputs[7]); return mu.outputs[2]

def cobbles(name, c1=(0.42, 0.40, 0.36), c2=(0.30, 0.29, 0.27), joint=(0.10, 0.09, 0.08), size=0.16, joint_w=0.09, bump=0.6, grain=0.0):
    """Lisbon-style street setts: rounded voronoi stones, per-stone value jitter, dark joints, bump."""
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'
    vo.inputs['Scale'].default_value = 1 / size; vo.inputs['Randomness'].default_value = 0.85; L.new(tc.outputs['Object'], vo.inputs['Vector'])
    vc = N.new('ShaderNodeTexVoronoi'); vc.inputs['Scale'].default_value = 1 / size; vc.inputs['Randomness'].default_value = 0.85
    L.new(tc.outputs['Object'], vc.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*c2, 1); cr.color_ramp.elements[1].color = (*c1, 1)
    L.new(vc.outputs['Color'], cr.inputs['Fac'])
    j = N.new('ShaderNodeMapRange'); j.inputs['From Min'].default_value = 0.0; j.inputs['From Max'].default_value = joint_w
    L.new(vo.outputs['Distance'], j.inputs['Value'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (*joint, 1)
    L.new(j.outputs['Result'], mx.inputs['Factor']); L.new(mx.outputs[2], p.inputs['Base Color'])
    # joints at factor 0 -> A; stones at 1 -> B... use: A = joint, B = stone colour
    mx.inputs['A'].default_value = (*joint, 1); L.new(cr.outputs['Color'], mx.inputs['B'])
    dr, _ = _drift(N, L, (1, 1, 1), 0.08, 0.12)
    mm = N.new('ShaderNodeMix'); mm.data_type = 'RGBA'; mm.blend_type = 'MULTIPLY'; mm.inputs['Factor'].default_value = 1.0
    L.new(mx.outputs[2], mm.inputs[6]); L.new(dr, mm.inputs[7]); L.new(_grain(N, L, mm.outputs[2], grain) if grain else mm.outputs[2], p.inputs['Base Color'])
    pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 0.5; L.new(j.outputs['Result'], pw.inputs[0])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.02
    L.new(pw.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = 0.75; return m

def setts(name, c1=(0.38, 0.35, 0.29), c2=(0.26, 0.24, 0.19), joint=(0.10, 0.09, 0.07), w=0.30, h=0.17, mortar=0.012, bump=0.4):
    """calm rectangular road setts (setmatch Dec 21: scan setts kept in-stone speckle, weak_edge ~.29 vs Rick .18):
    one tone per sett (brick colour jitter), thin dark joints, low drift, soft bevel bump. Rows run along X."""
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); br = N.new('ShaderNodeTexBrick'); L.new(tc.outputs['Object'], br.inputs['Vector'])
    br.offset = 0.5; br.squash = 1.0; br.inputs['Scale'].default_value = 1.0
    br.inputs['Brick Width'].default_value = w; br.inputs['Row Height'].default_value = h
    br.inputs['Mortar Size'].default_value = mortar; br.inputs['Mortar Smooth'].default_value = 0.6; br.inputs['Bias'].default_value = 0.0
    br.inputs['Color1'].default_value = (*c1, 1); br.inputs['Color2'].default_value = (*c2, 1); br.inputs['Mortar'].default_value = (*joint, 1)
    dr, _ = _drift(N, L, (1, 1, 1), 0.10, 0.08)
    mm = N.new('ShaderNodeMix'); mm.data_type = 'RGBA'; mm.blend_type = 'MULTIPLY'; mm.inputs['Factor'].default_value = 1.0
    L.new(br.outputs['Color'], mm.inputs[6]); L.new(dr, mm.inputs[7]); L.new(_grain(N, L, mm.outputs[2], 0.045), p.inputs['Base Color'])
    iv = N.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1.0; L.new(br.outputs['Fac'], iv.inputs[1])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.02
    L.new(iv.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = 0.8; return m

def planks(name, rgb=(0.30, 0.17, 0.08), board=0.14, axis='Z', rough=0.7):
    """painted / oiled boards (doors, shutters, cart): board seams + grain streaks, clean (Rick wood L56 C34)."""
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    col, tc = _drift(N, L, rgb, 0.8, 0.08)
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
    ax = {'X': 'X', 'Y': 'Y', 'Z': 'Z'}[axis]; across = 'X' if axis != 'X' else 'Y'
    wv = N.new('ShaderNodeMath'); wv.operation = 'DIVIDE'; L.new(sep.outputs[across], wv.inputs[0]); wv.inputs[1].default_value = board
    fr = N.new('ShaderNodeMath'); fr.operation = 'FRACT'; L.new(wv.outputs[0], fr.inputs[0])
    seam = N.new('ShaderNodeMapRange'); seam.inputs['From Min'].default_value = 0.0; seam.inputs['From Max'].default_value = 0.06
    L.new(fr.outputs[0], seam.inputs['Value'])
    gr = N.new('ShaderNodeTexWave'); gr.wave_type = 'BANDS'; gr.inputs['Scale'].default_value = 6; gr.inputs['Distortion'].default_value = 6
    gr.inputs['Detail'].default_value = 2; L.new(tc.outputs['Object'], gr.inputs['Vector'])
    g2 = N.new('ShaderNodeMix'); g2.data_type = 'RGBA'; g2.blend_type = 'MULTIPLY'; g2.inputs['Factor'].default_value = 0.18
    L.new(col, g2.inputs[6]); L.new(gr.outputs['Color'], g2.inputs[7])
    s2 = N.new('ShaderNodeMix'); s2.data_type = 'RGBA'; s2.inputs['A'].default_value = (rgb[0] * 0.35, rgb[1] * 0.35, rgb[2] * 0.35, 1)
    L.new(seam.outputs['Result'], s2.inputs['Factor']); L.new(g2.outputs[2], s2.inputs['B']); L.new(s2.outputs[2], p.inputs['Base Color'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.4; L.new(seam.outputs['Result'], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = rough; return m

def tiles_roof(name, rgb=(0.42, 0.13, 0.05)):
    """terracotta canal tiles: rows of half-round ridges along the slope (bump) + per-tile value jitter."""
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    col, tc = _drift(N, L, rgb, 0.5, 0.12)
    br = N.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0; br.inputs['Brick Width'].default_value = 0.22
    br.inputs['Row Height'].default_value = 0.35; br.inputs['Mortar Size'].default_value = 0.01
    br.inputs['Color1'].default_value = (1, 1, 1, 1); br.inputs['Color2'].default_value = (0.8, 0.8, 0.8, 1)
    L.new(tc.outputs['Object'], br.inputs['Vector'])
    mm = N.new('ShaderNodeMix'); mm.data_type = 'RGBA'; mm.blend_type = 'MULTIPLY'; mm.inputs['Factor'].default_value = 1.0
    L.new(col, mm.inputs[6]); L.new(br.outputs['Color'], mm.inputs[7]); L.new(mm.outputs[2], p.inputs['Base Color'])
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
    sn = N.new('ShaderNodeMath'); sn.operation = 'MULTIPLY'; L.new(sep.outputs['X'], sn.inputs[0]); sn.inputs[1].default_value = 2 * math.pi / 0.22
    s2 = N.new('ShaderNodeMath'); s2.operation = 'SINE'; L.new(sn.outputs[0], s2.inputs[0])
    ab = N.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L.new(s2.outputs[0], ab.inputs[0])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.7; L.new(ab.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = 0.8; return m

def azulejo(name, blue=(0.03, 0.10, 0.45), white=(0.82, 0.82, 0.78), tile=0.15):
    """blue-and-white glazed wall tiles (generic quatrefoil pattern, own pattern): glossy, grout lines."""
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / tile,) * 3
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(mp.outputs[0], sep.inputs[0])
    def fr(s):
        f = N.new('ShaderNodeMath'); f.operation = 'FRACT'; L.new(s, f.inputs[0])
        c = N.new('ShaderNodeMath'); c.operation = 'SUBTRACT'; L.new(f.outputs[0], c.inputs[0]); c.inputs[1].default_value = 0.5
        a = N.new('ShaderNodeMath'); a.operation = 'ABSOLUTE'; L.new(c.outputs[0], a.inputs[0]); return a.outputs[0]
    u = fr(sep.outputs['X']); v = fr(sep.outputs['Z'])
    # quatrefoil-ish: min(|u|,|v|) small = cross; |u|+|v| ~ .35 = diamond ring
    mn = N.new('ShaderNodeMath'); mn.operation = 'MINIMUM'; L.new(u, mn.inputs[0]); L.new(v, mn.inputs[1])
    ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; L.new(u, ad.inputs[0]); L.new(v, ad.inputs[1])
    ring = N.new('ShaderNodeMath'); ring.operation = 'SUBTRACT'; L.new(ad.outputs[0], ring.inputs[0]); ring.inputs[1].default_value = 0.36
    ra = N.new('ShaderNodeMath'); ra.operation = 'ABSOLUTE'; L.new(ring.outputs[0], ra.inputs[0])
    r1 = N.new('ShaderNodeMath'); r1.operation = 'LESS_THAN'; L.new(ra.outputs[0], r1.inputs[0]); r1.inputs[1].default_value = 0.05
    c1 = N.new('ShaderNodeMath'); c1.operation = 'LESS_THAN'; L.new(mn.outputs[0], c1.inputs[0]); c1.inputs[1].default_value = 0.04
    pat = N.new('ShaderNodeMath'); pat.operation = 'MAXIMUM'; L.new(r1.outputs[0], pat.inputs[0]); L.new(c1.outputs[0], pat.inputs[1])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = (*white, 1); mx.inputs['B'].default_value = (*blue, 1)
    L.new(pat.outputs[0], mx.inputs['Factor'])
    gmax = N.new('ShaderNodeMath'); gmax.operation = 'MAXIMUM'; L.new(u, gmax.inputs[0]); L.new(v, gmax.inputs[1])
    gr = N.new('ShaderNodeMath'); gr.operation = 'GREATER_THAN'; L.new(gmax.outputs[0], gr.inputs[0]); gr.inputs[1].default_value = 0.485
    mg = N.new('ShaderNodeMix'); mg.data_type = 'RGBA'; mg.inputs['B'].default_value = (0.35, 0.34, 0.31, 1)
    L.new(gr.outputs[0], mg.inputs['Factor']); L.new(mx.outputs[2], mg.inputs['A']); L.new(mg.outputs[2], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.18; p.inputs['Coat Weight'].default_value = 0.3
    return m

def flat(name, rgb, rough=0.6, metal=0.0):
    m, nt = _new(name)
    if nt is None: return m
    p = nt.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*rgb, 1)
    p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal; return m

def cloth(name, rgb, rough=0.95):
    """sacking / canvas: fine weave bump + soft drift."""
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    col, tc = _drift(N, L, rgb, 2.0, 0.08)
    L.new(col, p.inputs['Base Color'])
    ch = N.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value = 260; L.new(tc.outputs['Object'], ch.inputs['Vector'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.15; L.new(ch.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = rough; return m

def glass_dark(name='st_glass'):
    """window panes seen from the street: dark, slightly blue, sky reflection (Rick windows read dark with a sheen)."""
    m, nt = _new(name)
    if nt is None: return m
    p = nt.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (0.10, 0.12, 0.18, 1)
    p.inputs['Roughness'].default_value = 0.06; p.inputs['Specular IOR Level'].default_value = 1.0
    p.inputs['Coat Weight'].default_value = 1.0; p.inputs['Coat Roughness'].default_value = 0.03   # glossy panes reflect the sky (flat grey read unfinished, API review)
    return m

def water(name='st_water', deep=(0.03, 0.10, 0.12), shallow=(0.10, 0.22, 0.22)):
    m, nt = _new(name)
    if nt is None: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    col, tc = _drift(N, L, deep, 0.05, 0.15)
    L.new(col, p.inputs['Base Color'])
    wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 0.8; wv.inputs['Distortion'].default_value = 8
    wv.inputs['Detail'].default_value = 3; L.new(tc.outputs['Object'], wv.inputs['Vector'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.25; L.new(wv.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = 0.06; p.inputs['Specular IOR Level'].default_value = 0.6
    return m

def emit(name, rgb, strength):
    m, nt = _new(name)
    if nt is None: return m
    N = nt.nodes; p = N['Principled BSDF']; p.inputs['Base Color'].default_value = (*rgb, 1)
    p.inputs['Emission Color'].default_value = (*rgb, 1); p.inputs['Emission Strength'].default_value = strength; return m

# ---------------------------------------------------------------- scanned textures (Poly Haven / ambientCG CC0 cache)
PH = os.environ.get('PH_ROOT', '/tmp/rel/ph/polyhaven/ue5_phcache')
def _maps(tex):
    """find diff/nor/rough for a Poly Haven (tex/<id>/diff_2k.jpg) or ambientCG (acg/<id>/<id>_Color.jpg) folder."""
    for d in (os.path.join(PH, 'tex', tex), os.path.join(PH, 'acg', tex)):
        if not os.path.isdir(d): continue
        g = lambda *pats: next((p for pat in pats for p in glob.glob(os.path.join(d, pat))), None)
        return dict(diff=g('diff_*.jpg', '*_Color.jpg'), nor=g('nor_gl*.jpg', 'nor_*.jpg', '*_NormalGL.jpg'), rough=g('rough_*.jpg', '*_Roughness.jpg'), disp=g('disp_*.jpg', '*_Displacement.jpg'))
    return None

def scan(name, tex, rgb, tile=1.0, keep_hue=0.35, normal=1.0, fallback=None, flatten=0.0, joint=(0.55, 0.85), jointmap=None):
    """scanned surface tinted so its AVERAGE linear colour ~ rgb (Rick: clean, value-matched; asset-lib lesson: raw scans
    render ~20 L too dark). Object-space box projection. Falls back to `fallback()` when the cache is missing."""
    m = bpy.data.materials.get(name)
    if m: return m
    mp_ = _maps(tex)
    if not mp_ or not mp_['diff']:
        return fallback() if fallback else flat(name, rgb)
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / tile,) * 3
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    def img(path, nc):
        it = N.new('ShaderNodeTexImage'); it.image = bpy.data.images.load(path, check_existing=True)
        if nc: it.image.colorspace_settings.name = 'Non-Color'
        it.projection = 'BOX'; it.projection_blend = 0.25; L.new(mp.outputs[0], it.inputs['Vector']); return it
    d = img(mp_['diff'], False)
    # mean linear luma of the scan -> gain so the average lands on rgb
    import numpy as np
    im = d.image; a = np.empty(len(im.pixels), dtype=np.float32); im.pixels.foreach_get(a); a = a.reshape(-1, 4)[::131, :3]
    mean = float((a @ np.array([.2126, .7152, .0722], dtype=np.float32)).mean()); mean = max(mean, 0.03)
    hs = N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = keep_hue; L.new(d.outputs['Color'], hs.inputs['Color'])
    ti = N.new('ShaderNodeMix'); ti.data_type = 'RGBA'; ti.blend_type = 'MULTIPLY'; ti.inputs['Factor'].default_value = 1.0
    ti.inputs[7].default_value = (*(min(c / mean, 6.0) for c in rgb), 1); L.new(hs.outputs['Color'], ti.inputs[6])
    dr, _ = _drift(N, L, (1, 1, 1), 0.12, 0.08)
    t2 = N.new('ShaderNodeMix'); t2.data_type = 'RGBA'; t2.blend_type = 'MULTIPLY'; t2.inputs['Factor'].default_value = 1.0
    src = ti.outputs[2]
    if flatten > 0:   # calm faces, crisp joints (setmatch Dec 21: the speckle INSIDE each sett read as weak edges, Rick is calm)
        bw = N.new('ShaderNodeRGBToBW'); L.new(d.outputs['Color'], bw.inputs['Color'])
        mk = N.new('ShaderNodeMapRange'); mk.inputs['From Min'].default_value = mean * joint[0]; mk.inputs['From Max'].default_value = mean * joint[1]   # below joint[0]*mean = joint (kept dark)
        mk.inputs['To Min'].default_value = 0.0; mk.inputs['To Max'].default_value = flatten; L.new(bw.outputs['Val'], mk.inputs['Value'])
        fl = N.new('ShaderNodeMix'); fl.data_type = 'RGBA'; fl.name = 'SCAN_flatten'; L.new(mk.outputs['Result'], fl.inputs[0])
        L.new(ti.outputs[2], fl.inputs[6]); fl.inputs[7].default_value = (*rgb, 1); src = fl.outputs[2]
        if jointmap and mp_.get('disp'):   # (lo, hi, joint_rgb): joints from the height map, not from colour (lichen/blotches inside a
            # flag read as joints with the colour mask -> meandering dark bands, setmatch weak_edge). Faces get a fixed flatten.
            lo, hi, jrgb = jointmap; fl.inputs[0].default_value = flatten; L.remove(fl.inputs[0].links[0])
            dz = img(mp_['disp'], True); jm = N.new('ShaderNodeMapRange'); jm.inputs['From Min'].default_value = lo; jm.inputs['From Max'].default_value = hi
            L.new(dz.outputs['Color'], jm.inputs['Value'])
            jx = N.new('ShaderNodeMix'); jx.data_type = 'RGBA'; jx.name = 'SCAN_joint'; L.new(jm.outputs['Result'], jx.inputs[0])
            jx.inputs[6].default_value = (*jrgb, 1); L.new(fl.outputs[2], jx.inputs[7]); src = jx.outputs[2]
    L.new(src, t2.inputs[6]); L.new(dr, t2.inputs[7]); L.new(t2.outputs[2], p.inputs['Base Color'])
    if mp_['rough']:
        r = img(mp_['rough'], True); L.new(r.outputs['Color'], p.inputs['Roughness'])
    if mp_['nor']:
        n = img(mp_['nor'], True); nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = normal
        L.new(n.outputs['Color'], nm.inputs['Color']); L.new(nm.outputs['Normal'], p.inputs['Normal'])
    p.inputs['Specular IOR Level'].default_value = 0.35
    m['scan'] = tex
    return m

def gltf(path, name, coll):
    """import a glTF model once into a hidden source collection; returns the root object list (to be instanced/copied)."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        for u in list(o.users_collection): u.objects.unlink(o)
        coll.objects.link(o)
    return new

def glass_clear(name='st_glass_clear'):
    """shop display glass: mostly transparent, sky/street reflection at grazing angles (fresnel)."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; out = N['Material Output']
    N.remove(N['Principled BSDF']); tr = N.new('ShaderNodeBsdfTransparent'); gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = 0.04
    fr = N.new('ShaderNodeLayerWeight'); fr.inputs['Blend'].default_value = 0.25
    cap = N.new('ShaderNodeMath'); cap.name = 'cap'; cap.operation = 'MINIMUM'; cap.inputs[1].default_value = 0.16; L.new(fr.outputs['Fresnel'], cap.inputs[0])   # uncapped it mirrored a dark street and went black at a slant (S22)
    mx = N.new('ShaderNodeMixShader'); L.new(cap.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs[0]); return m


def rick_sky(sun_dir, strength=0.40, hdr_name='kloofendal_48d_partly_cloudy_puresky_2k.hdr', rot_deg=200):
    """Rick-pop sky (Dec 20): Nishita blue (no sun disc) + HDRI clouds keyed by luminance to white. Replaces the world."""
    import bpy, math
    w = bpy.context.scene.world or bpy.data.worlds.new('World'); bpy.context.scene.world = w; w.use_nodes = True
    N_, L_ = w.node_tree.nodes, w.node_tree.links; N_.clear()
    out = N_.new('ShaderNodeOutputWorld'); bg = N_.new('ShaderNodeBackground'); L_.new(bg.outputs[0], out.inputs['Surface'])
    sk = N_.new('ShaderNodeTexSky'); sk.sky_type = 'NISHITA'; sk.sun_disc = False
    sk.sun_elevation = max(math.asin(max(min(sun_dir.z, 1.0), -1.0)), math.radians(12))
    sk.sun_rotation = math.atan2(sun_dir.y, sun_dir.x) - math.pi / 2; sk.air_density = 1.0; sk.dust_density = 0.3
    sc_ = N_.new('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; sc_.inputs['Scale'].default_value = strength; L_.new(sk.outputs['Color'], sc_.inputs[0])
    col = sc_.outputs['Vector']
    hdr = os.path.join(PH, 'hdri', hdr_name)
    if os.path.exists(hdr):
        tc = N_.new('ShaderNodeTexCoord'); mp = N_.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2] = math.radians(rot_deg)
        env = N_.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(hdr, check_existing=True)
        L_.new(tc.outputs['Generated'], mp.inputs['Vector']); L_.new(mp.outputs['Vector'], env.inputs['Vector'])
        bw = N_.new('ShaderNodeRGBToBW'); L_.new(env.outputs['Color'], bw.inputs['Color'])
        ck = N_.new('ShaderNodeMapRange'); ck.inputs['From Min'].default_value = 0.55; ck.inputs['From Max'].default_value = 1.0
        L_.new(bw.outputs['Val'], ck.inputs['Value'])
        mx = N_.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L_.new(ck.outputs['Result'], mx.inputs['Factor'])
        L_.new(col, mx.inputs[6]); mx.inputs[7].default_value = (0.95, 0.95, 0.95, 1.0); col = mx.outputs[2]
    L_.new(col, bg.inputs['Color']); bg.inputs['Strength'].default_value = 1.0
    return w


def ambient_cut(k=0.6, world=None):
    """deeper shade without a duller sky (setmatch Dec 21: L10 .31-.37 vs Rick .175): the world lights the set at k x
    its strength but camera rays still see it at full strength. Idempotent (node 'AMB_cut')."""
    import bpy
    w = world or bpy.context.scene.world
    if not w or not w.use_nodes: return
    N_, L_ = w.node_tree.nodes, w.node_tree.links
    if 'AMB_cut' in N_: N_['AMB_cut'].inputs[2].default_value = k; return
    for bg in [n for n in N_ if n.type == 'BACKGROUND']:
        s0 = bg.inputs['Strength'].default_value
        lp = N_.new('ShaderNodeLightPath')
        ma = N_.new('ShaderNodeMath'); ma.name = 'AMB_cut'; ma.operation = 'MULTIPLY_ADD'   # cam * (1-k) + k
        ma.inputs[1].default_value = 1.0 - k; ma.inputs[2].default_value = k
        L_.new(lp.outputs['Is Camera Ray'], ma.inputs[0])
        mu = N_.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = s0
        L_.new(ma.outputs[0], mu.inputs[0]); L_.new(mu.outputs[0], bg.inputs['Strength'])
        break


def window_grid(m, w=2.4, h=3.0, mortar=0.75, win=(0.10, 0.11, 0.14), frame=None):
    """far houses: rows of dark windows (object X/Z), so distant boxes read as buildings, not placeholders."""
    nt = m.node_tree
    if nt is None or 'WIN_grid' in nt.nodes: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    lk = next((l for l in L if l.to_socket == p.inputs['Base Color']), None)
    tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); cb = N.new('ShaderNodeCombineXYZ')
    L.new(tc.outputs['Object'], sp.inputs[0]); L.new(sp.outputs['X'], cb.inputs['X']); L.new(sp.outputs['Z'], cb.inputs['Y'])
    br = N.new('ShaderNodeTexBrick'); br.name = 'WIN_grid'; br.offset = 0.0; br.squash = 1.0
    br.inputs['Scale'].default_value = 1.0; br.inputs['Mortar Size'].default_value = mortar
    br.inputs['Brick Width'].default_value = w; br.inputs['Row Height'].default_value = h; br.inputs['Mortar Smooth'].default_value = 0.0
    L.new(cb.outputs['Vector'], br.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(br.outputs['Fac'], mx.inputs[0])
    mx.inputs[6].default_value = (*win, 1)
    if lk: L.new(lk.from_socket, mx.inputs[7])
    else: mx.inputs[7].default_value = p.inputs['Base Color'].default_value
    L.new(mx.outputs[2], p.inputs['Base Color'])
    if frame:   # pale surround with a middle bar and a cross bar (plain dark squares read as holes)
        def bk(mort, w_, h_, dx=0.0, dz=0.0):
            b2 = N.new('ShaderNodeTexBrick'); b2.offset = 0.0; b2.squash = 1.0
            b2.inputs['Scale'].default_value = 1.0; b2.inputs['Mortar Size'].default_value = mort; b2.inputs['Mortar Smooth'].default_value = 0.0
            b2.inputs['Brick Width'].default_value = w_; b2.inputs['Row Height'].default_value = h_; L.new(cb.outputs['Vector'], b2.inputs['Vector'])
            return b2.outputs['Fac']
        outer = bk(mortar - 0.13, w, h)
        def ma(op, a_, b_):
            n = N.new('ShaderNodeMath'); n.operation = op
            for q, v in enumerate((a_, b_)):
                if hasattr(v, 'links'): L.new(v, n.inputs[q])
                else: n.inputs[q].default_value = v
            return n.outputs[0]
        # distance from the window's middle line, in metres: |x mod w - w/2|
        midx = ma('ABSOLUTE', ma('SUBTRACT', ma('FLOORED_MODULO', sp.outputs['X'], w), w / 2), 0.0)
        midz = ma('ABSOLUTE', ma('SUBTRACT', ma('FLOORED_MODULO', sp.outputs['Z'], h), h * 0.58), 0.0)
        bars = ma('MAXIMUM', ma('LESS_THAN', midx, 0.045), ma('LESS_THAN', midz, 0.045))
        fac = ma('MULTIPLY', ma('SUBTRACT', 1.0, outer), ma('MAXIMUM', br.outputs['Fac'], bars))   # inside the surround, not glass
        m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; L.new(fac, m2.inputs[0]); L.new(mx.outputs[2], m2.inputs[6]); m2.inputs[7].default_value = (*frame, 1)
        L.new(m2.outputs[2], p.inputs['Base Color'])
    return m


def hull_band(m, z0, z1, rgb):
    """painted band along a boat's sheer (Tagus boats carry bright bands; a plain hull read as crude)."""
    nt = m.node_tree
    if nt is None or 'HULL_band' in nt.nodes: return m
    N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    lk = next((l for l in L if l.to_socket == p.inputs['Base Color']), None)
    tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sp.inputs[0])
    a = N.new('ShaderNodeMath'); a.operation = 'GREATER_THAN'; a.inputs[1].default_value = z0; L.new(sp.outputs['Z'], a.inputs[0])
    b = N.new('ShaderNodeMath'); b.operation = 'LESS_THAN'; b.inputs[1].default_value = z1; L.new(sp.outputs['Z'], b.inputs[0])
    c = N.new('ShaderNodeMath'); c.operation = 'MULTIPLY'; c.name = 'HULL_band'; L.new(a.outputs[0], c.inputs[0]); L.new(b.outputs[0], c.inputs[1])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(c.outputs[0], mx.inputs[0])
    if lk: L.new(lk.from_socket, mx.inputs[6])
    else: mx.inputs[6].default_value = p.inputs['Base Color'].default_value
    mx.inputs[7].default_value = (*rgb, 1); L.new(mx.outputs[2], p.inputs['Base Color'])
    return m
