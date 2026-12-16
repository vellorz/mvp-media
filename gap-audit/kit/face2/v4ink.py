"""v4ink.py - v4 drop-in (faces thread, Dec 16): Rick arm roots + kid-scaled outlines.
Run LAST before render:  blender -b X.blend -P v4ink.py [-- SAVE]
  env V4K=.72      kid outline scale (Rick kids = adult bean x .72, AU.11)
      V4FILL=10    px closing radius that fills arm-over-body holes in the ink-band mask (1440 px wide)
      V4KIDS=      comma list of extra kid instance names (default: kinds boy/girl/girlF/kid/kidS or _whole scale < .85)
      V4SAVE=1     save in place (or pass SAVE after --)
Idempotent (scene['v4ink']).
FAULT 1 "rectangular arm slots" (owner 2 s / 53 s): the inkshadow v4.1 inner band is computed on the
  union of body ids 7|10; arm tubes (id 9) in front of the torso punch a hole in that union, so the band
  ringed every arm root, and the 3 px dilated id-9 cut-out left a light gap -> dark rectangle around a
  light slot. FIX: arm curves -> id 14; band mask = U | (arms & close(U, FILL)) so arms over the body
  no longer cut the torso; band cut-out = dilate(legs 9, 3) | arms 14 (exact, no gap); arms stay in
  the silhouette so the outer ring never paints over them.
FAULT 2 "kid outlines too thick" (owner 37/53 s): all ink widths are fixed pixels sized on the lead
  adult head, so kids (x.72) got adult lines. FIX: kid bodies 7->11, 10->12; parallel kid ring
  (ink_tr x K) and kid band chain (inksh_tr, Dilate/Erode.003/.004/.005 x K, keyed curves copied x K),
  blended by a kid field = dilate(kid,24) - adult interior.
"""
import bpy, os, re, sys
S = bpy.context.scene
nt = S.node_tree
K = float(os.environ.get('V4K', '.24'))      # kid ink vs ORIGINAL widths (gap thread: Rick .6*sqrt(head px), kids x.37)
A = float(os.environ.get('V4A', '.30'))      # adult ink vs original (x.45)
LEGS = os.environ.get('V4LEGS', '1') == '1'   # legs (id 9) get the same fill + exact cut (46 s bottom-outline notches)
ARMW = float(os.environ.get('V4ARMW', '.85'))
MATTE = os.environ.get('V4MATTE', '1') == '1'  # AG T252: Rick torsos have NO specular strip (0/9) -> char card Principled specular 0 # arm line bevel factor (Rick arm = 1.0-1.3x torso ink)
FILL = int(os.environ.get('V4FILL', '10'))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SAVE = os.environ.get('V4SAVE') == '1' or 'SAVE' in argv
KIDRE = re.compile(r'^(boy|girl|girlF|kid|kidS)\d*$')
extra = [x for x in os.environ.get('V4KIDS', '').split(',') if x]

# ---------- 1. object ids ----------
insts = [o.name[:-6] for o in bpy.data.objects if o.name.endswith('_whole')]
def _sc(i):
    return bpy.data.objects[i + '_whole'].matrix_world.to_scale()[2]
kids = [i for i in insts if KIDRE.match(i.split('_', 1)[1] if '_' in i else '') or i in extra or abs(_sc(i)) < .85]
nk = na = 0
for o in bpy.data.objects:
    if o.type == 'CURVE' and re.search(r'_(n3-?1|noodle-?1)(_SHW)?$', o.name) and o.pass_index in (9, 13):
        o.pass_index = 14; na += 1
for i in kids:
    for o in bpy.data.objects:
        if o.name.startswith(i + '_'):
            if o.pass_index == 7: o.pass_index = 11; nk += 1
            elif o.pass_index == 10: o.pass_index = 12; nk += 1
for d in {o.data for o in bpy.data.objects if o.type == 'CURVE' and o.pass_index == 14 and o.data.bevel_depth > 0}:
    if not d.get('v4_bev'): d['v4_bev'] = d.bevel_depth
    d.bevel_depth = d['v4_bev'] * ARMW
nm = 0
if MATTE:
    for m in {sl.material for i in insts for o in bpy.data.objects if o.name.startswith(i + '_') for sl in getattr(o, 'material_slots', []) if sl.material and sl.material.node_tree}:
        for nd in m.node_tree.nodes:
            if nd.type == 'BSDF_PRINCIPLED' and nd.inputs['Specular IOR Level'].default_value > 0:
                nd.inputs['Specular IOR Level'].default_value = 0.0; nm += 1
print('V4INK matte materials', nm)
print('V4INK ids: arms->14', na, '| kids', kids, 'objs', nk)

if S.get('v4ink'):
    print('V4INK nodes already patched')
    N = nt.nodes; L = nt.links
    act = nt.animation_data.action if nt.animation_data else None
    def resc(names, f, dil):
        if abs(f - 1) < 1e-6: return
        for n in names:
            if n not in N: continue
            nd = N[n]
            if dil:
                o = nd.get('v4_orig', nd.distance / (S.get('v4A_used', .45) if not n.startswith('v4_') else S.get('v4K_used', .37)))
                nd['v4_orig'] = o
                nd.distance = int(round(o * (A if not n.startswith('v4_') else K))) or (1 if o > 0 else -1)
            else:
                nd.inputs[1].default_value *= f; nd.inputs[2].default_value *= f
            if act:
                for fc in act.fcurves:
                    if fc.data_path.startswith('nodes["%s"].' % n):
                        for k in fc.keyframe_points:
                            for at in ('co', 'handle_left', 'handle_right'):
                                v = getattr(k, at); v[1] = round(v[1] * f) if dil else v[1] * f
    fa = A / S.get('v4A_used', .45); fk = K / S.get('v4K_used', .37)
    if abs(fa - 1) > 1e-6 or abs(fk - 1) > 1e-6:
        resc(['ink_tr', 'ink_tr10', 'inksh_tr'], fa, False)
        resc(['Dilate/Erode.003', 'Dilate/Erode.004', 'Dilate/Erode.005', 'Dilate/Erode.002'], fa, True)
        resc(['v4_ink_trK', 'v4_ink_tr10K', 'v4_inksh_trK'], fk, False)
        resc(['v4_d3K', 'v4_d4K', 'v4_d5K'], fk, True)
        print('V4INK rescaled widths A x%.3f K x%.3f' % (fa, fk))
    S['v4A_used'] = A; S['v4K_used'] = K
    if LEGS and not S.get('v4legs') and 'v4_armfill' in N and 'v4_cut' in N:   # upgrade 15658738 trees: leg fill + exact leg cut
        lm = N.new('CompositorNodeMath'); lm.name = lm.label = 'v4_limbs'; lm.operation = 'MAXIMUM'
        L.new(N['v4_arm'].outputs[0], lm.inputs[0]); L.new(N['ID Mask.008'].outputs[0], lm.inputs[1])
        L.new(lm.outputs[0], N['v4_armfill'].inputs[0])
        L.new(N['ID Mask.008'].outputs[0], N['v4_cut'].inputs[0])
        S['v4legs'] = 1; print('V4INK upgraded: leg fill + exact leg cut')
else:
    N = nt.nodes; L = nt.links
    def need(n):
        if n not in N: raise SystemExit('V4INK missing node ' + n)
        return N[n]
    def node(t, name, x=0, y=-3000, **kw):
        n = N.new(t); n.name = n.label = name; n.location = (x, y)
        for k, v in kw.items(): setattr(n, k, v)
        return n
    def idm(i, aa, name):
        n = node('CompositorNodeIDMask', name, index=i, use_antialiasing=aa)
        L.new(N['Render Layers'].outputs['IndexOB'], n.inputs[0]); return n
    def math(op, a, b, name, clamp=False):
        n = node('CompositorNodeMath', name, operation=op, use_clamp=clamp)
        for j, v in enumerate((a, b)):
            if isinstance(v, (int, float)): n.inputs[j].default_value = v
            else: L.new(v if hasattr(v, 'is_linked') else v.outputs[0], n.inputs[j])
        return n
    def dil(src, d, mode, name):
        n = node('CompositorNodeDilateErode', name, mode=mode, distance=int(d))
        L.new(src.outputs[0], n.inputs[0]); return n
    def soft(src, name):  # same as Blur(3) -> Map Range .35-.65 used by the body masks
        b = node('CompositorNodeBlur', name + '_bl', size_x=3, size_y=3); L.new(src.outputs[0], b.inputs[0])
        m = node('CompositorNodeMapRange', name, use_clamp=True); L.new(b.outputs[0], m.inputs[0])
        m.inputs[1].default_value, m.inputs[2].default_value, m.inputs[3].default_value, m.inputs[4].default_value = .35, .65, 0, 1
        return m
    act = nt.animation_data.action if nt.animation_data else None
    def copytr(src, name, inp):
        t = node('CompositorNodeTranslate', name); t.use_relative = src.use_relative; t.wrap_axis = src.wrap_axis
        t.inputs[1].default_value = src.inputs[1].default_value * K; t.inputs[2].default_value = src.inputs[2].default_value * K
        L.new(inp.outputs[0], t.inputs[0]); copyfc(src.name, name, 'inputs[1].default_value', 'inputs[1].default_value', False)
        copyfc(src.name, name, 'inputs[2].default_value', 'inputs[2].default_value', False)
        return t
    def copyfc(a, b, pa, pb, rnd):
        if not act: return
        fc = act.fcurves.find('nodes["%s"].%s' % (a, pa))
        if not fc: return
        g = act.fcurves.new('nodes["%s"].%s' % (b, pb))
        for k in fc.keyframe_points:
            v = k.co[1] * K; v = round(v) if rnd else v
            p = g.keyframe_points.insert(k.co[0], v); p.interpolation = k.interpolation
    # ---- arm ids ----
    Am = idm(14, False, 'v4_arm')          # exact arm pixels
    Aa = idm(14, True, 'v4_armAA')
    # silhouette + rim include arms (they did as id 9)
    sil9 = need('ID Mask.002')
    s9 = math('MAXIMUM', sil9, Aa, 'v4_sil9')
    for tgt in ('Math.006', 'Math.009'):
        n = need(tgt); L.new(s9.outputs[0], n.inputs[1])
    # ---- kids ----
    k11 = idm(11, True, 'v4_k11'); k12 = idm(12, True, 'v4_k12')
    KM11 = soft(k11, 'v4_KM11'); KM12 = soft(k12, 'v4_KM12')
    KS = math('MAXIMUM', KM11, KM12, 'v4_KS')
    m8 = need('Math.008'); m8k = math('MAXIMUM', m8, KS, 'v4_m8k')
    L.new(m8k.outputs[0], need('Map Range.002').inputs[0])
    # kid outer ring (ink_tr x K)
    T11 = copytr(need('ink_tr'), 'v4_ink_trK', KM11); T12 = copytr(need('ink_tr10'), 'v4_ink_tr10K', KM12)
    R = math('MAXIMUM', math('MAXIMUM', KM11, T11, 'v4_R11'), math('MAXIMUM', KM12, T12, 'v4_R12'), 'v4_R')
    m7k = math('MAXIMUM', need('Math.007'), R, 'v4_m7k')
    L.new(m7k.outputs[0], need('Math.001').inputs[0])
    # hat ink for kid hats
    h5 = need('ID Mask.005'); h5k = math('MAXIMUM', h5, idm(11, True, 'v4_k11h'), 'v4_hat11')
    L.new(h5k.outputs[0], need('Dilate/Erode.002').inputs[0])
    # ---- band mask U' = adults|kids | (arms & close(U)) ----
    m17 = need('Math.017')
    Ua = math('MAXIMUM', m17, math('MAXIMUM', k11, k12, 'v4_kU'), 'v4_U')
    C = dil(dil(Ua, FILL, 'STEP', 'v4_closeD'), -FILL, 'STEP', 'v4_closeE')
    FM = math('MAXIMUM', Am, need('ID Mask.008'), 'v4_limbs') if LEGS else Am
    U2 = math('MAXIMUM', Ua, math('MULTIPLY', FM, C, 'v4_armfill'), 'v4_U2')
    L.new(U2.outputs[0], need('Blur.006').inputs[0])
    MR4 = need('Map Range.004')
    # ---- kid band chain (x K) ----
    trK = copytr(need('inksh_tr'), 'v4_inksh_trK', MR4)
    d3 = need('Dilate/Erode.003'); d3k = dil(MR4, round(d3.distance * K), d3.mode, 'v4_d3K')
    m18 = math('SUBTRACT', trK, d3k, 'v4_m18K')
    m19 = math('SUBTRACT', trK, MR4, 'v4_m19K')
    m20 = math('GREATER_THAN', m19, need('Math.020').inputs[1].default_value, 'v4_m20K')
    d4 = need('Dilate/Erode.004'); d4k = dil(m20, max(1, round(d4.distance * K)), d4.mode, 'v4_d4K')
    m21 = math('MULTIPLY', m18, d4k, 'v4_m21K')
    d5 = need('Dilate/Erode.005'); d5k = dil(MR4, round(d5.distance * K), d5.mode, 'v4_d5K')
    copyfc('Dilate/Erode.005', 'v4_d5K', 'distance', 'distance', True)
    m22 = math('SUBTRACT', MR4, d5k, 'v4_m22K')
    m23k = math('MAXIMUM', m21, m22, 'v4_m23K')
    # kid field: near a kid and not inside an adult
    KF = math('SUBTRACT', dil(KS, 24, 'DISTANCE', 'v4_KSd'), m17, 'v4_KF', clamp=True)
    m23 = need('Math.023')
    diff = math('SUBTRACT', m23k, m23, 'v4_bdiff')
    band = math('ADD', m23, math('MULTIPLY', diff, KF, 'v4_bk'), 'v4_band', clamp=True)
    m25 = need('Math.025'); L.new(band.outputs[0], m25.inputs[0])
    # ---- cut-out: legs dilated 3 (as before) | arms exact ----
    cut = math('MAXIMUM', need('ID Mask.008') if LEGS else need('Dilate/Erode.006'), Am, 'v4_cut')
    L.new(cut.outputs[0], need('Math.024').inputs[1])
    # ---- adult widths x A (after the kid copies were taken from the originals) ----
    def scalefc(n, path, rnd):
        if not act: return
        fc = act.fcurves.find('nodes["%s"].%s' % (n, path))
        if not fc: return
        for k in fc.keyframe_points:
            for attr in ('co', 'handle_left', 'handle_right'):
                v = getattr(k, attr); v[1] = round(v[1] * A) if rnd else v[1] * A
    for n in ('ink_tr', 'ink_tr10', 'inksh_tr'):
        t = need(n); t.inputs[1].default_value *= A; t.inputs[2].default_value *= A
        scalefc(n, 'inputs[1].default_value', False); scalefc(n, 'inputs[2].default_value', False)
    for n in ('Dilate/Erode.003', 'Dilate/Erode.004', 'Dilate/Erode.005', 'Dilate/Erode.002'):
        d = need(n); d.distance = int(round(d.distance * A)) or (1 if d.distance > 0 else -1)
    scalefc('Dilate/Erode.005', 'distance', True)
    S['v4ink'] = 1; S['v4A_used'] = A; S['v4K_used'] = K
    if LEGS: S['v4legs'] = 1
    print('V4INK nodes patched K', K, 'A', A, 'ARMW', ARMW, 'FILL', FILL)
if SAVE:
    bpy.ops.wm.save_mainfile(); print('V4INK saved', bpy.data.filepath)
