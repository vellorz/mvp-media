"""skinpass (faces thread, Dec 14; faces audit gap #1): our heads render pure white (34-81 % of skin pixels >= 253 in v7), Rick's skin
is cream with a side-to-side shade (luma thirds ~238/222 lit/shadow, <=4 % clipped) and picks up the scene colour.
Cause: face cards = Principled with Emission 1.0 of the cream PLUS lamp-lit diffuse (base .12), then AgX + set grade -> clip.
Pass (built blends, run late, before render): for every head card material (objects <inst>_d_* and eyeline look twins):
  emission strength  -> SK_E (default .93; Reykjavik A/B Dec 14: .80 drops the lit third to 207-220, base cloud renders already 238-243)       lamp-lit diffuse base -> SK_B (default .06)
  baked shade: colour x (1 - SK_G * t), t = 0 at the lit edge .. 1 at the shadow edge (screen x of the card), SK_G default .12
  shadow side per shot = sign (+1 = shadow on screen-RIGHT, i.e. key lamp on the left; set it from the key lamp side, NOT from inkshadow's sign (A/B: -inkside put the shade on the lit side))
  scene tint: colour x mix(1, SK_TINT_RGB, SK_TINT) per shot (optional, default off)
    blender -b X.blend -P skinpass.py -- X.blend   env SK_E SK_B SK_G SIDES='S12:+1,S06:-1' TINTS='S12:1.0,.93,.85'
Measure with skinmeasure.py on a still: clip % (>=253) and lit/shadow luma thirds."""
import bpy, os, re, sys

def _side_map(s):
    out = {}
    for it in [x for x in (s or '').split(',') if x.strip()]:
        k, v = it.split(':'); out[k.strip()] = float(v)
    return out

def _tint_map(s):
    out = {}
    for it in [x for x in (s or '').split(';') if x.strip()]:
        k, v = it.split(':'); out[k.strip()] = tuple(float(c) for c in v.split(','))
    return out

def apply(E=None, B=None, G=None, sides=None, tints=None):
    E = float(os.environ.get('SK_E', E if E is not None else .88)); B = float(os.environ.get('SK_B', B if B is not None else .06))
    G = float(os.environ.get('SK_G', G if G is not None else .22))   # Dec 14 PC test: G .12 gave only 1-4 % lit-vs-shadow (Rick 5-12 %)
    sides = sides or _side_map(os.environ.get('SIDES', '')); tints = tints or _tint_map(os.environ.get('TINTS', ''))
    done = {}; nobj = 0
    for o in bpy.data.objects:
        if o.type != 'MESH' or not re.search(r'_d_', o.name): continue
        shot = o.name[:3]; sgn = sides.get(shot, 1.0); tint = tints.get(shot)
        for sl in o.material_slots:
            m = sl.material
            if m is None or not m.use_nodes: continue
            key = (m.name, sgn, tint)
            if m.name in done and done[m.name] != key:   # shared by shots with different sides: give this object its own copy
                m = m.copy(); sl.link = 'OBJECT'; sl.material = m
            if m.get('skinpass'): continue
            _patch(m, E, B, G, sgn, tint); m['skinpass'] = 1; done[m.name] = key
        nobj += 1
    print('SKINPASS_OK objects', nobj, 'materials', len(done), 'E', E, 'B', B, 'G', G)

def _patch(m, E, B, G, sgn, tint):
    N = m.node_tree.nodes; L = m.node_tree.links
    p = next((n for n in N if n.bl_idname == 'ShaderNodeBsdfPrincipled'), None)
    if p is None: return
    p.inputs['Emission Strength'].default_value = E
    # diffuse base: the multiply node feeding Base Color (lib.card_mat base<1) or a new one
    bc = p.inputs['Base Color']
    src = bc.links[0].from_node if bc.links else None
    if src is not None and src.bl_idname == 'ShaderNodeMixRGB' and src.blend_type == 'MULTIPLY' and not src.inputs['Color2'].links:
        src.inputs['Color2'].default_value = (B, B, B, 1)
    elif bc.links:
        mb = N.new('ShaderNodeMixRGB'); mb.blend_type = 'MULTIPLY'; mb.inputs['Fac'].default_value = 1.0; mb.inputs['Color2'].default_value = (B, B, B, 1)
        L.new(bc.links[0].from_socket, mb.inputs['Color1']); L.new(mb.outputs['Color'], bc)
    # shade factor from the card's own U (texture x): t = u (shadow right) or 1-u (shadow left)
    tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'], sx.inputs[0])
    if sgn < 0:
        iv = N.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1.0; L.new(sx.outputs['X'], iv.inputs[1]); t = iv.outputs[0]
    else: t = sx.outputs['X']
    # smooth: no shade on the lit 40 %, ramps to G at the shadow edge (Rick: lit and middle thirds equal, shadow third darker)
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.4; mr.inputs['From Max'].default_value = 0.95
    mr.inputs['To Min'].default_value = 1.0; mr.inputs['To Max'].default_value = 1.0 - G; mr.interpolation_type = 'SMOOTHSTEP'; L.new(t, mr.inputs['Value'])
    fac = mr.outputs['Result']
    def mul_into(sock, extra=None):
        if not sock.links: return
        s0 = sock.links[0].from_socket
        mm = N.new('ShaderNodeVectorMath'); mm.operation = 'MULTIPLY'; L.new(s0, mm.inputs[0])
        cv = N.new('ShaderNodeCombineXYZ'); [L.new(fac, cv.inputs[i]) for i in range(3)]
        L.new(cv.outputs[0], mm.inputs[1]); out = mm.outputs[0]
        if extra is not None:
            mt = N.new('ShaderNodeVectorMath'); mt.operation = 'MULTIPLY'; mt.inputs[1].default_value = extra; L.new(out, mt.inputs[0]); out = mt.outputs[0]
        L.new(out, sock)
    tv = tuple(tint) if tint else None
    mul_into(p.inputs['Emission Color'], tv); mul_into(p.inputs['Base Color'], tv)

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    apply()
    if a: bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('SKINPASS saved', a[0])
