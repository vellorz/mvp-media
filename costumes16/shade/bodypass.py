"""DEFAULTS (Dec 14 21:50Z, after the rig check): the bodycards16b torso cards ALREADY carry Rick's left-key shading (shade16:
teacher card thirds L 82/~/61, choirman 67/67/48) and Rick-bright colours; the v7 render lost them to the scene lamp + grade.
So the default is "render the card as drawn": emission 1.1, diffuse x .12, no lift (POW 1), no extra baked key (G 0, GL 0).
Rig check (sun, AgX): teacher thirds 78/74/56 without, 75/72/54 with E 1.0 -> E 1.1. Real-scene calibration: Reykjavik A/B.

bodypass (faces thread, Dec 14 2026; bodies audit gaps #2 + #3, gap AU.20). Rick torsos: lit from screen-left in 81 % of shots,
left-minus-right L +14.7 (ours ~+6, 2/7 reversed by the scene lamp), a gloss strip on the lit edge (+5.5 L over the body colour, ours
-0.6), shadow third about -10 L; mid-tone costume colours brighter than ours (ochre 69 vs 54, light-blue shirt 80 vs 57-65, royal navy
33 vs 19). Our body cards = lib.card_mat defaults: full lamp-lit diffuse + .3 emission, so the scene lamp decides the shading.
Pass (built blends, before render), for every material whose image is a torso card (<kind>_body*, <kind>_btop*):
  colour lift   c -> c ** BP_POW (default .75; mid-tones +~8-12 L, whites and the ink path unchanged)
  emission      BP_E (default .65) of the lifted, shaded colour; lamp-lit diffuse multiplied by BP_B (default .45)
  baked key     torso-space x t (0 lit edge .. 1 shadow edge, from the card's own alpha extent): x (1 - BP_G * smoothstep(.40, 1, t)),
                BP_G default .32 (~ -10 L on the shadow third); gloss strip x (1 + BP_GL) over t .06-.16 (BP_GL default .22)
  side          default shadow on screen-RIGHT (+1, Rick's left key); per shot SIDES='S12:-1,...' (same sign as skinpass, pass -inkside)
    blender -b X.blend -P bodypass.py -- X.blend      measure: bodymeasure in the audit kit (left/right L, centre L)"""
import bpy, os, re, sys

PAT = re.compile(r'_(body|btop)')

def _side_map(s):
    out = {}
    for it in [x for x in (s or '').split(',') if x.strip()]:
        k, v = it.split(':'); out[k.strip()] = float(v)
    return out

def _extent(img, lit=False):
    """alpha x extent of the torso card (u0, u1), from the middle 40 % of rows; lit=True also returns +1 if the texture's
    left third is brighter (baked left key) else -1"""
    import numpy as np
    w, h = img.size
    if not w or not h: return (0.0, 1.0, 1) if lit else (0.0, 1.0)
    px = np.asarray(img.pixels[:], dtype=np.float32).reshape(h, w, 4)[int(h * .3):int(h * .7)]
    cols = np.where(px[..., 3].max(0) > .5)[0]
    u0, u1 = (cols.min(), cols.max() + 1) if len(cols) else (0, w)
    if not lit: return u0 / w, u1 / w
    W = u1 - u0; lum = px[..., :3].mean(2); ok = px[..., 3] > .5
    def third(a, b): sl = slice(u0 + int(W * a), u0 + int(W * b)); v = lum[:, sl][ok[:, sl]]; return float(v.mean()) if v.size else 0.0
    return u0 / w, u1 / w, (1 if third(.08, .30) >= third(.70, .92) else -1)

def apply(sides=None):
    E = float(os.environ.get('BP_E', 1.1)); B = float(os.environ.get('BP_B', .12)); P = float(os.environ.get('BP_POW', 1.0))
    G = float(os.environ.get('BP_G', 0.0)); GL = float(os.environ.get('BP_GL', 0.0))
    sides = sides or _side_map(os.environ.get('SIDES', ''))
    done = {}; nobj = 0; bpy.context.view_layer.update()   # fresh world matrices for the mirror test
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        sgn = sides.get(o.name[:3], 1.0)
        for sl in o.material_slots:
            m = sl.material
            if m is None or not m.use_nodes: continue
            it = next((n for n in m.node_tree.nodes if n.bl_idname == 'ShaderNodeTexImage' and n.image), None)
            if it is None or not PAT.search(os.path.basename(it.image.filepath or it.image.name)): continue
            neg = o.matrix_world.determinant() < 0
            lit = _extent(it.image, lit=True)[2]
            mir = os.environ.get('BP_MIRFIX', '1') == '1' and ((lit > 0) == neg)   # baked key lands on screen-right -> flip it
            key = (m.name, sgn, mir)
            if m.name in done and done[m.name] != key: m = m.copy(); sl.link = 'OBJECT'; sl.material = m
            if m.get('bodypass'): continue
            _patch(m, it, E, B, P, G, GL, sgn, mir); m['bodypass'] = 1; done[m.name] = key; nobj += 1
    print('BODYPASS_OK materials', len(done), 'E', E, 'B', B, 'POW', P, 'G', G, 'GL', GL)
    return len(done)

def _mirfix_curve(N, L, uin):
    """mirrored card (negative world scale, Reykjavik S06 bookseller): the baked shade16 left key lands on screen-RIGHT.
    Multiply by min(1.8, (P(1-u)/P(u))**2) in texture torso-space u (P = shade16 L profile; ^2 ~ L -> linear, softened)
    so the lit side is screen-left again (Rick 81 %)."""
    import math
    def _ss(e0, e1, x): t = min(1.0, max(0.0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)
    def profile(u): return 1.0 - .25 * _ss(.55, .98, u) + .12 * (1 - _ss(0.0, .24, u))   # shade16.P (core .25, c0 .55, c1 .98, rim .12, rimw .24)
    fc = N.new('ShaderNodeFloatCurve'); L.new(uin, fc.inputs['Value']); cu = fc.mapping.curves[0]
    pts = [i / 16 for i in range(17)]
    vals = [min(1.8, (profile(1 - u) / max(1e-3, profile(u))) ** 2.0) / 2.0 for u in pts]   # curve range 0..1: store half
    while len(cu.points) < len(pts): cu.points.new(0, 0)
    for pt, u, v in zip(cu.points, pts, vals): pt.location = (u, v)
    fc.mapping.clip_max_y = 1.0; fc.mapping.update()
    x2 = N.new('ShaderNodeMath'); x2.operation = 'MULTIPLY'; x2.inputs[1].default_value = 2.0; L.new(fc.outputs[0], x2.inputs[0])
    return x2.outputs[0]

def _patch(m, it, E, B, P, G, GL, sgn, mir=False):
    N = m.node_tree.nodes; L = m.node_tree.links
    p = next((n for n in N if n.bl_idname == 'ShaderNodeBsdfPrincipled'), None)
    if p is None: return
    u0, u1 = _extent(it.image)
    # lifted colour
    pw = N.new('ShaderNodeGamma'); L.new(it.outputs['Color'], pw.inputs['Color']); pw.inputs['Gamma'].default_value = P
    # torso-space t from UV x
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'], sx.inputs[0])
    mt = N.new('ShaderNodeMapRange'); mt.inputs['From Min'].default_value = u0 if sgn > 0 else u1; mt.inputs['From Max'].default_value = u1 if sgn > 0 else u0
    L.new(sx.outputs['X'], mt.inputs['Value'])
    t = mt.outputs['Result']
    sh = N.new('ShaderNodeMapRange'); sh.interpolation_type = 'SMOOTHSTEP'; sh.inputs['From Min'].default_value = .40; sh.inputs['From Max'].default_value = 1.0
    sh.inputs['To Min'].default_value = 1.0; sh.inputs['To Max'].default_value = 1.0 - G; L.new(t, sh.inputs['Value'])
    # gloss strip: bump over t .06-.16 (smooth up then down)
    g1 = N.new('ShaderNodeMapRange'); g1.interpolation_type = 'SMOOTHSTEP'; g1.inputs['From Min'].default_value = .04; g1.inputs['From Max'].default_value = .09; L.new(t, g1.inputs['Value'])
    g2 = N.new('ShaderNodeMapRange'); g2.interpolation_type = 'SMOOTHSTEP'; g2.inputs['From Min'].default_value = .18; g2.inputs['From Max'].default_value = .13; L.new(t, g2.inputs['Value'])
    gm = N.new('ShaderNodeMath'); gm.operation = 'MULTIPLY'; L.new(g1.outputs[0], gm.inputs[0]); L.new(g2.outputs[0], gm.inputs[1])
    ga = N.new('ShaderNodeMath'); ga.operation = 'MULTIPLY_ADD'; L.new(gm.outputs[0], ga.inputs[0]); ga.inputs[1].default_value = GL; ga.inputs[2].default_value = 1.0
    f = N.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; L.new(sh.outputs['Result'], f.inputs[0]); L.new(ga.outputs[0], f.inputs[1])
    if mir:
        mu = N.new('ShaderNodeMapRange'); mu.inputs['From Min'].default_value = u0; mu.inputs['From Max'].default_value = u1; L.new(sx.outputs['X'], mu.inputs['Value'])
        f2 = N.new('ShaderNodeMath'); f2.operation = 'MULTIPLY'; L.new(f.outputs[0], f2.inputs[0]); L.new(_mirfix_curve(N, L, mu.outputs['Result']), f2.inputs[1]); f = f2
    cv = N.new('ShaderNodeCombineXYZ'); [L.new(f.outputs[0], cv.inputs[i]) for i in range(3)]
    col = N.new('ShaderNodeVectorMath'); col.operation = 'MULTIPLY'; L.new(pw.outputs[0], col.inputs[0]); L.new(cv.outputs[0], col.inputs[1])
    L.new(col.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = E
    mb = N.new('ShaderNodeVectorMath'); mb.operation = 'SCALE'; L.new(col.outputs[0], mb.inputs[0]); mb.inputs['Scale'].default_value = B
    L.new(mb.outputs[0], p.inputs['Base Color'])

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    apply()
    if a: bpy.ops.wm.save_as_mainfile(filepath=a[0])
