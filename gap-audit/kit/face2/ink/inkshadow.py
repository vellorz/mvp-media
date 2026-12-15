"""inkshadow (faces thread, Dec 11, gap AU.14-16): Rick's outline is ONE line, thin on the lit side (~.021 HW) and heavy on the
shadow side (~.058 HW, #06 t62.5). The bean/face cards carry a uniform ~.027 HW ring, so add ink ONLY on the shadow side:
    ring = clamp( Translate(hard matte, X = sign*PX) - Erode(hard matte, ER px) ) * (1 - Dilate(legs/tubes mask 9, 2 px))
The ring is cut by an ERODED matte, so it overlaps ER px into the card's own dark outline: no background pixel can sit between
them (no seam). Inserted just before the Composite node; existing tree untouched.
    import inkshadow; inkshadow.apply(sc, px=10, sign=+1)       # sign +1 = ink pushed to screen-right (shadow on the right)
    per-shot sign: inkshadow.apply(sc, px=10, keys={frame: sign, ...})  (CONSTANT keys on the Translate X)
PX = .029 x on-screen head width in px (rig test: head 240 px, PX 7 -> shadow edge .054-.063 HW = Rick .058, lit unchanged, no seam). Env INKSH_PX overrides px."""
import bpy, os

def apply(sc, px=10, sign=1, keys=None, er=3, soft=2.0, base=None, index=(7, 10), protect=9, ink=(0.019, 0.0074, 0.012, 1.0)):
    pc = sc.render.resolution_percentage / 100.0; px = float(os.environ.get('INKSH_PX', px)) * pc
    BASE = float(os.environ['INKSH_BASE']) * pc if 'INKSH_BASE' in os.environ else (base * pc if base is not None else px * 0.7)   # default .7 x PX ~ .02 HW (Dec 14: px already carries pc; was scaled twice)
    er = max(1, int(round(er * pc))); PROT = max(1, int(round(float(os.environ.get('INKSH_PROTECT', 3)) * pc)))   # Codex T093: erode/protect scale with resolution too
    SOFT = soft * pc; FL = -1 if os.environ.get('INKSH_FLIP') == '1' else 1   # FLIP: if the thick edge lands on the KEY side, set INKSH_FLIP=1
    if (keys is None or os.environ.get('INKSH_AUTO') == '1') and os.environ.get('INKSH_AUTO', '1') == '1' and sc.get('shots') is not None:   # explicit INKSH_AUTO=1 overrides caller keys (nofs -inkside)   # Dec 15 AU.27: side per shot from the key lamp
        import sys as _s; _s.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lightside, json as _j
        _sd = lightside.sides(sc); _sh = lightside._shots(sc); keys = {_sh[k][0]: float(v) for k, v in _sd.items()} or None
        if keys: print('INKSHADOW_AUTO', ','.join('%s:%+d' % kv for kv in sorted(_sd.items())))
    sign *= FL; keys = {f: v * FL for f, v in keys.items()} if keys else None
    sc.use_nodes = True; nt = sc.node_tree; N = nt.nodes; L = nt.links
    rl = next((n for n in N if n.bl_idname == 'CompositorNodeRLayers'), None) or N.new('CompositorNodeRLayers')
    vl = sc.view_layers.get(rl.layer) or sc.view_layers[0]; vl.use_pass_object_index = True   # Codex T093: enable on the layer this node reads, before reading the socket
    comp = next((n for n in N if n.bl_idname == 'CompositorNodeComposite'), None)
    if comp is None: comp = N.new('CompositorNodeComposite'); L.new(rl.outputs['Image'], comp.inputs['Image'])
    fin = comp.inputs['Image'].links[0].from_socket if comp.inputs['Image'].links else rl.outputs['Image']
    ix = next(o for o in rl.outputs if o.name in ('IndexOB', 'Object Index'))
    m = None
    for i in index:
        idm = N.new('CompositorNodeIDMask'); idm.index = i; idm.use_antialiasing = True; L.new(ix, idm.inputs[0])
        if m is None: m = idm.outputs[0]
        else:
            mx = N.new('CompositorNodeMath'); mx.operation = 'MAXIMUM'; L.new(m, mx.inputs[0]); L.new(idm.outputs[0], mx.inputs[1]); m = mx.outputs[0]
    # v2 (Reykjavik S12 test: stair-steps/dropouts under DOF): soften the per-sample index matte 2 px and threshold softly, so the
    # ring follows the DOF-softened card edge instead of the aliased index edge
    sb = N.new('CompositorNodeBlur'); sb.filter_type = 'GAUSS'; sb.size_x = sb.size_y = max(1, int(round(SOFT))); L.new(m, sb.inputs['Image'])
    hd = N.new('CompositorNodeMapRange'); hd.use_clamp = True; hd.inputs['From Min'].default_value = 0.3; hd.inputs['From Max'].default_value = 0.7
    L.new(sb.outputs[0], hd.inputs['Value'])
    tr = N.new('CompositorNodeTranslate'); tr.name = 'inksh_tr'; L.new(hd.outputs[0], tr.inputs['Image'])
    HWK = {}
    if keys and os.environ.get('INKSH_HW', '1') == '1' and sc.get('shots') is not None:   # Dec 15 (Codex T131): widths in HEAD WIDTHS per shot
        import sys as _s; _s.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lightside
        _hp = lightside.head_px(sc); _sh = lightside._shots(sc)
        HWK = {_sh[k][0]: v * pc for k, v in _hp.items()}
        if HWK: print('INKSHADOW_HEADPX', {k: round(v / pc) for k, v in sorted(_hp.items())})
    TK, TB = float(os.environ.get('INKSH_THICK', .070)), float(os.environ.get('INKSH_THIN', .031))   # gives rendered .024/.064 HW = Rick #34/#35 medians .025/.0625 (T131); matte threshold + 2 px soften eat ~20 %
    if keys:
        for f, s in sorted(keys.items()):
            pxf = (TK - TB) * HWK[f] if f in HWK else px
            tr.inputs['X'].default_value = s * pxf; tr.inputs['X'].keyframe_insert('default_value', frame=f)
        fc = nt.animation_data.action.fcurves.find(tr.inputs['X'].path_from_id('default_value'))   # Codex T093: only this curve (was every compositor fcurve)
        for k in (fc.keyframe_points if fc else []): k.interpolation = 'CONSTANT'
    else: tr.inputs['X'].default_value = sign * px
    ero = N.new('CompositorNodeDilateErode'); ero.mode = 'DISTANCE'; ero.distance = -int(er); L.new(hd.outputs[0], ero.inputs[0])
    sub = N.new('CompositorNodeMath'); sub.operation = 'SUBTRACT'; sub.use_clamp = True; L.new(tr.outputs[0], sub.inputs[0]); L.new(ero.outputs[0], sub.inputs[1])
    # v3 (Reykjavik v2 test: dashed ink on the LIT/top edges under DOF): the eroded-matte cut leaves a 3 px inner band on EVERY edge,
    # invisible over a sharp card outline but dashed where DOF softens it. Keep ink only near where the shifted matte actually
    # leaves the original (the shadow side): side = Dilate(T(m) - m > .05, er+2 px)
    df = N.new('CompositorNodeMath'); df.operation = 'SUBTRACT'; df.use_clamp = True; L.new(tr.outputs[0], df.inputs[0]); L.new(hd.outputs[0], df.inputs[1])
    dg = N.new('CompositorNodeMath'); dg.operation = 'GREATER_THAN'; dg.inputs[1].default_value = 0.05; L.new(df.outputs[0], dg.inputs[0])
    dd = N.new('CompositorNodeDilateErode'); dd.mode = 'DISTANCE'; dd.distance = int(er) + 2; L.new(dg.outputs[0], dd.inputs[0])
    sm = N.new('CompositorNodeMath'); sm.operation = 'MULTIPLY'; sm.use_clamp = True; L.new(sub.outputs[0], sm.inputs[0]); L.new(dd.outputs[0], sm.inputs[1])
    ring = sm.outputs[0]
    # v4 (Reykjavik v3 test: under DOF the card's own line goes faint, so the lit side read as NO outline; Rick always keeps a thin
    # continuous line): base ring everywhere = m - Erode(m, BASE px), BASE ~ .02 x head px (Rick lit edge .021 HW); env INKSH_BASE
    if BASE > 0:
        be = N.new('CompositorNodeDilateErode'); be.mode = 'DISTANCE'; be.distance = -max(1, int(round(BASE))); L.new(hd.outputs[0], be.inputs[0])
        if HWK:   # thin (lit-side) ring = TB x head px per shot
            for f, hpx in sorted(HWK.items()):
                be.distance = -max(1, int(round(TB * hpx))); be.keyframe_insert('distance', frame=f)
            fcb = nt.animation_data.action.fcurves.find(be.path_from_id('distance'))
            for k in (fcb.keyframe_points if fcb else []): k.interpolation = 'CONSTANT'
        bs = N.new('CompositorNodeMath'); bs.operation = 'SUBTRACT'; bs.use_clamp = True; L.new(hd.outputs[0], bs.inputs[0]); L.new(be.outputs[0], bs.inputs[1])
        bm = N.new('CompositorNodeMath'); bm.operation = 'MAXIMUM'; L.new(ring, bm.inputs[0]); L.new(bs.outputs[0], bm.inputs[1]); ring = bm.outputs[0]
    if protect is not None:
        p = N.new('CompositorNodeIDMask'); p.index = protect; p.use_antialiasing = False; L.new(ix, p.inputs[0])
        pd = N.new('CompositorNodeDilateErode'); pd.mode = 'STEP'; pd.distance = PROT; L.new(p.outputs[0], pd.inputs[0])
        inv = N.new('CompositorNodeMath'); inv.operation = 'SUBTRACT'; inv.use_clamp = True; inv.inputs[0].default_value = 1.0; L.new(pd.outputs[0], inv.inputs[1])
        mu = N.new('CompositorNodeMath'); mu.operation = 'MULTIPLY'; mu.use_clamp = True; L.new(ring, mu.inputs[0]); L.new(inv.outputs[0], mu.inputs[1]); ring = mu.outputs[0]
    bl = N.new('CompositorNodeBlur'); bl.filter_type = 'GAUSS'; bl.size_x = bl.size_y = max(1, int(round(SOFT))); L.new(ring, bl.inputs['Image'])
    mix = N.new('CompositorNodeMixRGB'); mix.name = 'inksh_mix'; mix.blend_type = 'MIX'; mix.inputs[2].default_value = ink
    L.new(bl.outputs[0], mix.inputs[0]); L.new(fin, mix.inputs[1]); L.new(mix.outputs[0], comp.inputs['Image'])
    print('INKSHADOW_OK px', round(px, 1), 'sign', sign if not keys else 'keyed', 'erode', er)
    return mix
