"""rick_paving.py: stone paving matched to Rick #22's terrace (frames 019-030).

Rick, measured on 540x960 frames: stone-face contrast (L std in 24 px tiles) 1.8-2.2, sunlit L 58-76,
chroma 20-29, joints thin, dark and crisp; big slabs in offset rows with a faint cloudy mottle, no speckle.

  slabs(mat)                       rebuild an existing material's node tree in place
  slabs(bpy.data.materials.new(..))  or fill a new one
World-size units (metres), object coordinates; rows run along X.
"""
import bpy


def _mix(N, L, a, b, fac, blend='MIX'):
    m = N.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = blend; m.clamp_factor = True
    if hasattr(fac, 'links'): L.new(fac, m.inputs[0])
    else: m.inputs[0].default_value = fac
    for sock, v in ((m.inputs[6], a), (m.inputs[7], b)):
        if hasattr(v, 'links'): L.new(v, sock)
        else: sock.default_value = (*v, 1)
    return m.outputs[2]


def _noise(N, L, vec, scale, detail=2.0, rough=0.5, lo=0.0, hi=1.0):
    """noise remapped from its useful .3-.7 range to lo..hi, returned as a grey value"""
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale
    n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough
    L.new(vec, n.inputs['Vector'])
    r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = 0.3; r.inputs['From Max'].default_value = 0.7
    r.inputs['To Min'].default_value = lo; r.inputs['To Max'].default_value = hi
    L.new(n.outputs[0], r.inputs['Value']); return r.outputs[0]


def slabs(m, w=0.95, h=0.62, joint_w=0.008, c1=(0.56, 0.40, 0.22), c2=(0.46, 0.33, 0.185),
          joint=(0.11, 0.075, 0.045), mottle=0.20, mottle_scale=16.0, drift=0.10, bump=0.25, sat=1.0):
    # sat: turn down under warm sun or beside a strongly coloured facade; keep sunlit ground chroma 20-29
    m['rick_matched'] = 1   # rickify leaves tagged materials alone (its SAT 1.3 pushed ground chroma 24 -> 38)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes, nt.links
    out = N.new('ShaderNodeOutputMaterial'); p = N.new('ShaderNodeBsdfPrincipled'); L.new(p.outputs[0], out.inputs[0])
    vec = N.new('ShaderNodeTexCoord').outputs['Object']
    br = N.new('ShaderNodeTexBrick'); L.new(vec, br.inputs['Vector'])
    br.offset = 0.37; br.offset_frequency = 2; br.squash = 0.72; br.squash_frequency = 3   # uneven slab lengths
    for k, v in (('Scale', 1.0), ('Brick Width', w), ('Row Height', h), ('Mortar Size', joint_w), ('Mortar Smooth', 0.15), ('Bias', 0.0)):
        br.inputs[k].default_value = v
    br.inputs['Color1'].default_value = (*c1, 1); br.inputs['Color2'].default_value = (*c2, 1)
    br.inputs['Mortar'].default_value = (*c2, 1)      # joints are laid on last so they stay crisp and dark
    cloud = _noise(N, L, vec, mottle_scale, 4.0, 0.6, 1 - mottle, 1 + mottle)
    big = _noise(N, L, vec, 0.7, 1.0, 0.5, 1 - drift, 1 + drift)
    mul = N.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; L.new(cloud, mul.inputs[0]); L.new(big, mul.inputs[1])
    hs = N.new('ShaderNodeHueSaturation'); L.new(br.outputs['Color'], hs.inputs['Color']); L.new(mul.outputs[0], hs.inputs['Value'])
    hs.inputs['Saturation'].default_value = sat
    L.new(_mix(N, L, hs.outputs[0], joint, br.outputs['Fac']), p.inputs['Base Color'])
    inv = N.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; L.new(br.outputs['Fac'], inv.inputs[1])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.01
    L.new(inv.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = 0.8
    return m
