"""envfx: deterministic environment effects for Rick-style sets (track S, mock run 2026-12-19; fix 8, rules 711/719).

Every effect is a Geometry Nodes field driven by Scene Time, so any frame renders the same on its own (no particle cache,
safe for split frame ranges on the PC and in the cloud). All procedural / own-built: no licence to log.

  motes(name, box_min, box_max, count, ...)       dust / flour motes drifting in a volume (place it inside a light beam:
                                                  the motes are diffuse, so only the lit ones read, rule 719)
  leaves(name, box_min, box_max, count, wind)     leaves blowing through a volume, tumbling, wrapping round (GATE)
  steam(name, origin, ...)                        soft rising steam / breath puffs from a point (trays, ovens, tart boxes)
  burst(name, origin, frame, ...)                 one-shot dust burst (gate slam, a sack dropped), fades out
  birds(name, path_pts, count, ...)               gulls / pigeons crossing on a path with flapping wings
  water_sparkle(mat)                              animated glints on an existing water material
  light_beam(name, light, length, ...)            visible soft volumetric shaft for a window / lantern (local volume box)
  haze(...)                                       light world-wide aerial haze (distance), rule 711

Usage:  import envfx as FX; FX.motes('S_motes', (x0,y0,z0), (x1,y1,z1), 400)
"""
import bpy, math, random
from mathutils import Vector

# ---------------------------------------------------------------- materials
def _mat_dust(name='fx_dust', rgb=(1.0, 0.95, 0.85), emit=0.15):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; p = N['Principled BSDF']
    p.inputs['Base Color'].default_value = (*rgb, 1); p.inputs['Roughness'].default_value = 1.0
    p.inputs['Emission Color'].default_value = (*rgb, 1); p.inputs['Emission Strength'].default_value = emit
    return m

def _mat_puff(name='fx_puff', rgb=(0.95, 0.95, 0.95), alpha=0.45, emit=0.0):
    """soft round puff on a camera-facing card: radial falloff x noise, alpha scaled by the instance attribute 'fade'."""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; m.blend_method = 'HASHED'
    N, L = m.node_tree.nodes, m.node_tree.links; out = N['Material Output']; N.remove(N['Principled BSDF'])
    # card UV 0..1 -> -1..1 (instances share the host's Object space, so UV is the per-puff coordinate)
    tc = N.new('ShaderNodeTexCoord'); g = N.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'
    mp = N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-1, -1, 0); mp.inputs['Scale'].default_value = (2, 2, 1)
    L.new(tc.outputs['UV'], mp.inputs['Vector']); L.new(mp.outputs['Vector'], g.inputs['Vector'])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.5; nz.inputs['Detail'].default_value = 3
    rr = N.new('ShaderNodeAttribute'); rr.attribute_type = 'INSTANCER'; rr.attribute_name = 'rnd'
    nzv = N.new('ShaderNodeVectorMath'); nzv.operation = 'ADD'; L.new(tc.outputs['UV'], nzv.inputs[0]); L.new(rr.outputs['Vector'], nzv.inputs[1])
    L.new(nzv.outputs[0], nz.inputs['Vector'])
    mul = N.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; L.new(g.outputs['Fac'], mul.inputs[0]); L.new(nz.outputs['Fac'], mul.inputs[1])
    sm = N.new('ShaderNodeMapRange'); sm.inputs['From Min'].default_value = 0.08; sm.inputs['From Max'].default_value = 0.45
    sm.inputs['To Max'].default_value = alpha; L.new(mul.outputs[0], sm.inputs['Value'])
    fa = N.new('ShaderNodeAttribute'); fa.attribute_type = 'INSTANCER'; fa.attribute_name = 'fade'
    a2 = N.new('ShaderNodeMath'); a2.operation = 'MULTIPLY'; L.new(sm.outputs['Result'], a2.inputs[0]); L.new(fa.outputs['Fac'], a2.inputs[1])
    d = N.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value = (*rgb, 1)
    if emit:
        e = N.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*rgb, 1); e.inputs['Strength'].default_value = emit
        ad = N.new('ShaderNodeAddShader'); L.new(d.outputs[0], ad.inputs[0]); L.new(e.outputs[0], ad.inputs[1]); surf = ad.outputs[0]
    else:
        surf = d.outputs[0]
    t = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
    L.new(a2.outputs[0], mx.inputs['Fac']); L.new(t.outputs[0], mx.inputs[1]); L.new(surf, mx.inputs[2]); L.new(mx.outputs[0], out.inputs['Surface'])
    return m

def _mat_leaf(name='fx_leaf', c1=(0.32, 0.20, 0.04), c2=(0.55, 0.38, 0.06)):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']
    oi = N.new('ShaderNodeAttribute'); oi.attribute_type = 'INSTANCER'; oi.attribute_name = 'rnd'
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*c1, 1); cr.color_ramp.elements[1].color = (*c2, 1)
    L.new(oi.outputs['Fac'], cr.inputs['Fac']); L.new(cr.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = 0.8; p.inputs['Subsurface Weight'].default_value = 0.0
    return m

# ---------------------------------------------------------------- instance sources (hidden)
def _src_coll():
    c = bpy.data.collections.get('FX_SRC')
    if c is None:
        c = bpy.data.collections.new('FX_SRC'); bpy.context.scene.collection.children.link(c)
        c.hide_render = True; c.hide_viewport = True
    return c

def _src(name, builder):
    o = bpy.data.objects.get(name)
    if o: return o
    me = builder(); o = bpy.data.objects.new(name, me); _src_coll().objects.link(o)
    o.hide_render = True   # instance source only (render gates such as coplanar.py must not see it)
    return o

def _ico(r):
    import bmesh
    me = bpy.data.meshes.new('fx_ico'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r); bm.to_mesh(me); bm.free(); return me

def _card(w, h):
    me = bpy.data.meshes.new('fx_card')
    me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)])   # XY plane: camera euler makes it face the camera
    uv = me.uv_layers.new(name='UVMap')
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    return me

def _leaf_mesh():
    me = bpy.data.meshes.new('fx_leafm')
    vs = [(0, 0, 0), (0.025, 0.03, 0.004), (0, 0.075, 0), (-0.025, 0.03, 0.004)]
    me.from_pydata(vs, [], [(0, 1, 2, 3)]); return me

# ---------------------------------------------------------------- GN helpers
def _gn(name):
    ng = bpy.data.node_groups.new(name, 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N, L = ng.nodes, ng.links
    gi = N.new('NodeGroupInput'); go = N.new('NodeGroupOutput')
    return ng, N, L, gi, go

def _vmath(N, L, op, a, b=None, name=None):
    n = N.new('ShaderNodeVectorMath'); n.operation = op
    for i, v in enumerate((a, b)):
        if v is None: continue
        if hasattr(v, 'is_output') or hasattr(v, 'links'): L.new(v, n.inputs[i])
        else: n.inputs[i].default_value = v
    return n.outputs[0] if op not in ('DOT_PRODUCT', 'LENGTH', 'DISTANCE') else n.outputs['Value']

def _math(N, L, op, a, b=None, c=None):
    n = N.new('ShaderNodeMath'); n.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if hasattr(v, 'is_output'): L.new(v, n.inputs[i])
        else: n.inputs[i].default_value = v
    return n.outputs[0]

def _rand(N, L, dtype, lo, hi, seed, idx=None):
    r = N.new('FunctionNodeRandomValue'); r.data_type = dtype
    if dtype == 'FLOAT_VECTOR':
        r.inputs['Min'].default_value = lo; r.inputs['Max'].default_value = hi
    else:
        r.inputs[2].default_value = lo; r.inputs[3].default_value = hi
    r.inputs['Seed'].default_value = seed
    return r.outputs[0] if dtype == 'FLOAT_VECTOR' else r.outputs[1]

def _host(name, coll=None):
    me = bpy.data.meshes.new(name + '_host'); o = bpy.data.objects.new(name, me)
    (coll or bpy.context.scene.collection).objects.link(o); return o

def _time(N):
    return N.new('GeometryNodeInputSceneTime').outputs['Seconds']

def _field(name, box_min, box_max, count, src, vel, turb, turb_rate, scale, spin, seed, coll, fade_edges=0.15, cam_face=False, mat=None):
    """points in a box, moving with vel (m/s) + noise turbulence, wrapped inside the box; instances of src."""
    bmn, bmx = Vector(box_min), Vector(box_max); size = bmx - bmn
    ng, N, L, gi, go = _gn('FX_' + name)
    pts = N.new('GeometryNodeMeshToPoints'); grid = N.new('GeometryNodeMeshLine'); grid.inputs['Count'].default_value = count
    L.new(grid.outputs[0], pts.inputs['Mesh'])
    t = _time(N)
    p0 = _rand(N, L, 'FLOAT_VECTOR', bmn, bmx, seed)
    drift = _vmath(N, L, 'SCALE', vel, None); dn = drift.node; L.new(t, dn.inputs['Scale']) if 'Scale' in dn.inputs else None
    pos = _vmath(N, L, 'ADD', p0, drift)
    # turbulence: 4D noise at the moving point, w = time * rate
    nz = N.new('ShaderNodeTexNoise'); nz.noise_dimensions = '4D'; nz.inputs['Scale'].default_value = 0.6
    L.new(pos, nz.inputs['Vector']); L.new(_math(N, L, 'MULTIPLY', t, turb_rate), nz.inputs['W'])
    off = _vmath(N, L, 'SUBTRACT', nz.outputs['Color'], (0.5, 0.5, 0.5))
    off = _vmath(N, L, 'SCALE', off, None); off.node.inputs['Scale'].default_value = turb * 2
    pos = _vmath(N, L, 'ADD', pos, off)
    wr = N.new('ShaderNodeVectorMath'); wr.operation = 'WRAP'; L.new(pos, wr.inputs[0]); wr.inputs[1].default_value = bmx; wr.inputs[2].default_value = bmn
    sp = N.new('GeometryNodeSetPosition'); L.new(pts.outputs[0], sp.inputs['Geometry']); L.new(wr.outputs[0], sp.inputs['Position'])
    # fade near the box faces (scale -> 0) so wrapping never pops
    rel = _vmath(N, L, 'DIVIDE', _vmath(N, L, 'SUBTRACT', wr.outputs[0], tuple(bmn)), tuple(size))
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(rel, sep.inputs[0]); fe = None
    for ax in ('X', 'Y', 'Z'):
        d = _math(N, L, 'MINIMUM', sep.outputs[ax], _math(N, L, 'SUBTRACT', 1.0, sep.outputs[ax]))
        f = _math(N, L, 'MINIMUM', _math(N, L, 'DIVIDE', d, fade_edges), 1.0)
        fe = f if fe is None else _math(N, L, 'MULTIPLY', fe, f)
    inst = N.new('GeometryNodeInstanceOnPoints'); L.new(sp.outputs[0], inst.inputs['Points'])
    oi = N.new('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value = src; oi.transform_space = 'RELATIVE'
    oi.inputs['As Instance'].default_value = True; L.new(oi.outputs['Geometry'], inst.inputs['Instance'])
    s = _rand(N, L, 'FLOAT', scale[0], scale[1], seed + 3)
    L.new(_math(N, L, 'MULTIPLY', s, fe), inst.inputs['Scale'])
    if cam_face:
        pass   # cards are oriented by the caller (aligned to the camera axis) through src rotation
    else:
        r0 = _rand(N, L, 'FLOAT_VECTOR', (0, 0, 0), (6.283, 6.283, 6.283), seed + 5)
        rot = _vmath(N, L, 'ADD', r0, _vmath(N, L, 'SCALE', (spin, spin * 0.7, spin * 1.3), None))
        L.new(t, rot.node.inputs['Scale']) if False else None
        sc_ = _vmath(N, L, 'MULTIPLY', (spin, spin * 0.7, spin * 1.3), (1, 1, 1)); tv = N.new('ShaderNodeCombineXYZ')
        L.new(t, tv.inputs[0]); L.new(t, tv.inputs[1]); L.new(t, tv.inputs[2])
        rot = _vmath(N, L, 'ADD', r0, _vmath(N, L, 'MULTIPLY', sc_, tv.outputs[0]))
        e2r = N.new('FunctionNodeEulerToRotation'); L.new(rot, e2r.inputs[0]); L.new(e2r.outputs[0], inst.inputs['Rotation'])
    rv = N.new('GeometryNodeStoreNamedAttribute'); rv.data_type = 'FLOAT'; rv.domain = 'INSTANCE'; rv.inputs['Name'].default_value = 'rnd'
    L.new(inst.outputs[0], rv.inputs['Geometry']); L.new(_rand(N, L, 'FLOAT', 0.0, 1.0, seed + 9), rv.inputs['Value'])
    out = rv.outputs[0]
    if mat is not None:
        sm = N.new('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = mat
        rz = N.new('GeometryNodeRealizeInstances'); L.new(out, rz.inputs[0]); L.new(rz.outputs[0], sm.inputs['Geometry']); out = sm.outputs[0]
    L.new(out, go.inputs[0])
    host = _host(name, coll); md = host.modifiers.new('fx', 'NODES'); md.node_group = ng
    host['envfx'] = name
    return host

# ---------------------------------------------------------------- public effects
def motes(name, box_min, box_max, count=400, size=0.006, vel=(0.02, 0.0, 0.01), turb=0.10, seed=1, coll=None, rgb=(1.0, 0.95, 0.85), emit=0.15):
    m = _mat_dust(name + '_mat', rgb, emit)
    def b():
        me = _ico(size); me.materials.append(m); return me
    src = _src(name + '_src', b)
    return _field(name, box_min, box_max, count, src, vel, turb, 0.15, (0.6, 1.4), 0.0, seed, coll)

def leaves(name, box_min, box_max, count=40, wind=(1.6, 0.2, -0.35), turb=0.5, seed=2, coll=None):
    m = _mat_leaf(name + '_mat')
    def b():
        me = _leaf_mesh(); me.materials.append(m); return me
    src = _src(name + '_src', b)
    return _field(name, box_min, box_max, count, src, wind, turb, 0.6, (0.8, 1.3), 3.5, seed, coll)

def steam(name, origin, height=0.8, rate=0.7, count=14, spread=0.08, drift=(0.06, 0.0), r0=0.05, r1=0.28, seed=3, coll=None,
          rgb=(0.97, 0.97, 0.97), alpha=0.42, cam=None):
    """puffs rise from origin; age = fract(phase + t*rate): z = age*height, radius r0..r1, fade = sin(pi*age)."""
    m = _mat_puff(name + '_mat', rgb, alpha)
    src = _src(name + '_src', lambda: _card(2.0, 2.0))
    if not src.data.materials: src.data.materials.append(m)
    ng, N, L, gi, go = _gn('FX_' + name); t = _time(N)
    line = N.new('GeometryNodeMeshLine'); line.inputs['Count'].default_value = count
    pts = N.new('GeometryNodeMeshToPoints'); L.new(line.outputs[0], pts.inputs['Mesh'])
    ph = _rand(N, L, 'FLOAT', 0.0, 1.0, seed)
    age = _math(N, L, 'FRACT', _math(N, L, 'ADD', ph, _math(N, L, 'MULTIPLY', t, rate)))
    jit = _rand(N, L, 'FLOAT_VECTOR', (-spread, -spread, 0), (spread, spread, 0), seed + 1)
    up = N.new('ShaderNodeCombineXYZ')
    L.new(_math(N, L, 'MULTIPLY', age, drift[0] * 3), up.inputs[0]); L.new(_math(N, L, 'MULTIPLY', age, drift[1] * 3), up.inputs[1])
    L.new(_math(N, L, 'MULTIPLY', _math(N, L, 'POWER', age, 0.8), height), up.inputs[2])
    pos = _vmath(N, L, 'ADD', _vmath(N, L, 'ADD', jit, up.outputs[0]), tuple(origin))
    sp = N.new('GeometryNodeSetPosition'); L.new(pts.outputs[0], sp.inputs['Geometry']); L.new(pos, sp.inputs['Position'])
    inst = N.new('GeometryNodeInstanceOnPoints'); L.new(sp.outputs[0], inst.inputs['Points'])
    oi = N.new('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value = src; oi.inputs['As Instance'].default_value = True
    L.new(oi.outputs['Geometry'], inst.inputs['Instance'])
    rad = _math(N, L, 'ADD', r0, _math(N, L, 'MULTIPLY', age, r1 - r0)); L.new(rad, inst.inputs['Scale'])
    if cam is not None:   # face the camera: card normal (-Y) towards the camera direction
        # follow the (moving) camera's rotation every frame: cards always face the lens
        oc = N.new('GeometryNodeObjectInfo'); oc.inputs['Object'].default_value = cam; oc.transform_space = 'ORIGINAL'
        L.new(oc.outputs['Rotation'], inst.inputs['Rotation'])
    rn = N.new('GeometryNodeStoreNamedAttribute'); rn.data_type = 'FLOAT_VECTOR'; rn.domain = 'INSTANCE'; rn.inputs['Name'].default_value = 'rnd'
    L.new(inst.outputs[0], rn.inputs['Geometry']); L.new(_rand(N, L, 'FLOAT_VECTOR', (0, 0, 0), (9, 9, 9), seed + 7), rn.inputs['Value'])
    fa = N.new('GeometryNodeStoreNamedAttribute'); fa.data_type = 'FLOAT'; fa.domain = 'INSTANCE'; fa.inputs['Name'].default_value = 'fade'
    L.new(rn.outputs[0], fa.inputs['Geometry']); L.new(_math(N, L, 'SINE', _math(N, L, 'MULTIPLY', age, math.pi)), fa.inputs['Value'])
    L.new(fa.outputs[0], go.inputs[0])
    host = _host(name, coll); host.modifiers.new('fx', 'NODES').node_group = ng; host['envfx'] = name; host.visible_shadow = False
    bpy.context.scene.cycles.transparent_max_bounces = max(bpy.context.scene.cycles.transparent_max_bounces, 48)
    if cam is not None: host['cam_facing'] = cam.name
    return host

def burst(name, origin, frame, fps=30, dur=1.4, count=26, speed=1.6, r0=0.10, r1=0.55, up=0.35, seed=4, coll=None,
          rgb=(0.80, 0.74, 0.62), alpha=0.6, cam=None, flat=True):
    """one-shot dust burst at `frame`: puffs shoot out along the ground (flat=True) and settle; invisible before/after."""
    m = _mat_puff(name + '_mat', rgb, alpha)
    src = _src(name + '_src', lambda: _card(2.0, 2.0))
    if not src.data.materials: src.data.materials.append(m)
    ng, N, L, gi, go = _gn('FX_' + name); t = _time(N)
    line = N.new('GeometryNodeMeshLine'); line.inputs['Count'].default_value = count
    pts = N.new('GeometryNodeMeshToPoints'); L.new(line.outputs[0], pts.inputs['Mesh'])
    age = _math(N, L, 'DIVIDE', _math(N, L, 'SUBTRACT', t, frame / fps), dur)
    agec = _math(N, L, 'MINIMUM', _math(N, L, 'MAXIMUM', age, 0.0), 1.0)
    d = _rand(N, L, 'FLOAT_VECTOR', (-1, -1, 0.0 if flat else -1), (1, 1, up), seed)
    dn = _vmath(N, L, 'NORMALIZE', d)
    ease = _math(N, L, 'SUBTRACT', 1.0, _math(N, L, 'EXPONENT', _math(N, L, 'MULTIPLY', agec, -4.0)))
    sv = _rand(N, L, 'FLOAT', 0.5, 1.0, seed + 1)
    dist = _math(N, L, 'MULTIPLY', _math(N, L, 'MULTIPLY', ease, speed), sv)
    off = N.new('ShaderNodeVectorMath'); off.operation = 'SCALE'; L.new(dn, off.inputs[0]); L.new(dist, off.inputs['Scale'])
    pos = _vmath(N, L, 'ADD', off.outputs[0], tuple(origin))
    sp = N.new('GeometryNodeSetPosition'); L.new(pts.outputs[0], sp.inputs['Geometry']); L.new(pos, sp.inputs['Position'])
    inst = N.new('GeometryNodeInstanceOnPoints'); L.new(sp.outputs[0], inst.inputs['Points'])
    oi = N.new('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value = src; oi.inputs['As Instance'].default_value = True
    L.new(oi.outputs['Geometry'], inst.inputs['Instance'])
    alive = _math(N, L, 'MULTIPLY', _math(N, L, 'GREATER_THAN', age, 0.0), _math(N, L, 'LESS_THAN', age, 1.0))
    rad = _math(N, L, 'MULTIPLY', _math(N, L, 'ADD', r0, _math(N, L, 'MULTIPLY', ease, r1 - r0)), alive)
    L.new(rad, inst.inputs['Scale'])
    if cam is not None:
        # follow the (moving) camera's rotation every frame: cards always face the lens
        oc = N.new('GeometryNodeObjectInfo'); oc.inputs['Object'].default_value = cam; oc.transform_space = 'ORIGINAL'
        L.new(oc.outputs['Rotation'], inst.inputs['Rotation'])
    rn = N.new('GeometryNodeStoreNamedAttribute'); rn.data_type = 'FLOAT_VECTOR'; rn.domain = 'INSTANCE'; rn.inputs['Name'].default_value = 'rnd'
    L.new(inst.outputs[0], rn.inputs['Geometry']); L.new(_rand(N, L, 'FLOAT_VECTOR', (0, 0, 0), (9, 9, 9), seed + 7), rn.inputs['Value'])
    fa = N.new('GeometryNodeStoreNamedAttribute'); fa.data_type = 'FLOAT'; fa.domain = 'INSTANCE'; fa.inputs['Name'].default_value = 'fade'
    L.new(rn.outputs[0], fa.inputs['Geometry']); L.new(_math(N, L, 'SUBTRACT', 1.0, _math(N, L, 'POWER', agec, 1.6)), fa.inputs['Value'])
    L.new(fa.outputs[0], go.inputs[0])
    host = _host(name, coll); host.modifiers.new('fx', 'NODES').node_group = ng; host['envfx'] = name; host['burst_frame'] = frame
    host.visible_shadow = False
    bpy.context.scene.cycles.transparent_max_bounces = max(bpy.context.scene.cycles.transparent_max_bounces, 48)
    return host

def _bird_mesh(span=0.9):
    """gull: body + two wing quads hinged at the body; wings flap through the shape key 'up' (driver on frame)."""
    me = bpy.data.meshes.new('fx_bird')
    s = span / 2
    vs = [(0, -0.18, 0), (0, 0.22, 0.01), (0.04, 0.0, 0), (-0.04, 0.0, 0),        # body diamond
          (0.04, -0.06, 0), (s, -0.02, 0), (s * 0.6, 0.10, 0), (0.04, 0.08, 0),   # right wing
          (-0.04, -0.06, 0), (-s, -0.02, 0), (-s * 0.6, 0.10, 0), (-0.04, 0.08, 0)]
    me.from_pydata(vs, [], [(0, 2, 1, 3), (4, 5, 6, 7), (8, 11, 10, 9)]); return me

def birds(name, p0, p1, count=3, period=2.4, fps=30, span=0.9, flap_hz=3.0, rgb=(0.93, 0.93, 0.92), seed=5, coll=None, bob=0.25):
    """birds fly from p0 to p1 and loop (period seconds per crossing), staggered; wings flap via shape-key drivers."""
    rnd = random.Random(seed); out = []
    m = bpy.data.materials.get(name + '_mat') or bpy.data.materials.new(name + '_mat'); m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*rgb, 1)
    m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.9
    a, b = Vector(p0), Vector(p1); d = (b - a)
    yaw = math.atan2(d.y, d.x) - math.pi / 2
    for i in range(count):
        me = _bird_mesh(span * rnd.uniform(0.8, 1.1)); me.materials.append(m)
        o = bpy.data.objects.new(f'{name}_{i}', me); (coll or bpy.context.scene.collection).objects.link(o)
        o.shape_key_add(name='Basis'); k = o.shape_key_add(name='up')
        for vi in (5, 6, 9, 10): k.data[vi].co.z += span * 0.33
        for vi in (4, 7, 8, 11): k.data[vi].co.z += span * 0.06
        ph = rnd.random(); off = Vector((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), rnd.uniform(-0.4, 0.4)))
        fc = k.driver_add('value'); fc.driver.type = 'SCRIPTED'
        fc.driver.expression = f'0.5+0.5*sin((frame/{fps})*{flap_hz * 2 * math.pi:.4f}+{ph * 6.283:.3f})'
        for ax in range(3):
            fl = o.driver_add('location', ax); fl.driver.type = 'SCRIPTED'
            u = f'((frame/{fps}/{period}+{ph:.3f})%1.0)'
            extra = f'+{bob}*sin((frame/{fps})*1.7+{ph * 6.283:.3f})' if ax == 2 else ''
            fl.driver.expression = f'{a[ax] + off[ax]:.4f}+({d[ax]:.4f})*{u}{extra}'
        o.rotation_euler = (0, 0, yaw); o['envfx'] = name; out.append(o)
    return out

def water_sparkle(mat, scale=14.0, speed=0.35, threshold=0.78, strength=6.0):
    """adds animated sun glints (emission where a moving noise peaks) to an existing Principled water material."""
    N, L = mat.node_tree.nodes, mat.node_tree.links; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.noise_dimensions = '4D'
    nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 1.0
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    vt = N.new('ShaderNodeValue'); vt.name = 'fx_time'
    fc = vt.outputs[0].driver_add('default_value'); fc.driver.type = 'SCRIPTED'; fc.driver.expression = f'frame/30*{speed}'
    L.new(vt.outputs[0], nz.inputs['W'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = threshold; mr.inputs['From Max'].default_value = threshold + 0.06
    L.new(nz.outputs['Fac'], mr.inputs['Value'])
    p.inputs['Emission Color'].default_value = (1.0, 0.97, 0.88, 1); L.new(mr.outputs['Result'], p.inputs['Emission Strength'])
    mr.inputs['To Max'].default_value = strength
    return mat

def light_beam(name, light, length=6.0, radius=0.6, density=0.05, coll=None):
    """a soft visible shaft for a window/lantern: a cone-ish box of volume scatter along the light's -Z, only lit by its light."""
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=radius * 0.4, radius2=radius, depth=length)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, -length / 2)); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); (coll or bpy.context.scene.collection).objects.link(o)
    o.matrix_world = light.matrix_world.copy()
    m = bpy.data.materials.new(name + '_vol'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    N.remove(N['Principled BSDF']); v = N.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = density
    v.inputs['Anisotropy'].default_value = 0.35; L.new(v.outputs[0], N['Material Output'].inputs['Volume'])
    me.materials.append(m); o.visible_shadow = False; o['envfx'] = name
    return o

def haze(amount=0.012, color=(0.75, 0.82, 0.93)):
    """thin world volume for aerial perspective (far things go lighter/bluer). Keep amount low: Rick's haze is subtle."""
    w = bpy.context.scene.world; N, L = w.node_tree.nodes, w.node_tree.links
    out = next(n for n in N if n.type == 'OUTPUT_WORLD')
    v = N.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value = amount; v.inputs['Color'].default_value = (*color, 1)
    L.new(v.outputs[0], out.inputs['Volume']); return v

# S-A2. World coordinates in metres, time in seconds after the trigger.
def _finish_fx(name, coll, ng, go, geo, shadows=False):
    ng.links.new(geo, go.inputs[0])
    host = _host(name, coll)
    host.modifiers.new('fx', 'NODES').node_group = ng
    host['envfx'] = name
    host.visible_shadow = shadows
    return host


def light_rays(name, window_obj_or_point, dir, length=5., width=1., count=3,
               seed=11, coll=None, rgb=(1., .87, .65), strength=.18):
    """Fan of crossed cards. Width is aperture span. Object origin sampled at build."""
    axis = Vector(dir)
    if not axis.length or min(length, width, count) <= 0:
        raise ValueError('Nonzero direction and positive dimensions/count required')
    start = (window_obj_or_point.matrix_world.translation.copy()
             if hasattr(window_obj_or_point, 'matrix_world') else Vector(window_obj_or_point))
    rng = random.Random(seed)
    mat = bpy.data.materials.new(name + '_add')
    mat.use_nodes = True
    mat.surface_render_method = 'BLENDED'
    N, L = mat.node_tree.nodes, mat.node_tree.links
    N.remove(N['Principled BSDF'])
    uv = N.new('ShaderNodeSeparateXYZ')
    L.new(N.new('ShaderNodeTexCoord').outputs['UV'], uv.inputs[0])
    def mul(a, b):
        return _math(N, L, 'MULTIPLY', a, b)
    u, v = uv.outputs[0], uv.outputs[1]
    profile = _math(N, L, 'SINE', mul(u, math.pi))
    ramp = _math(N, L, 'MINIMUM', mul(v, 14.), 1.)
    falloff = mul(ramp, _math(N, L, 'SUBTRACT', 1., v))
    emission = N.new('ShaderNodeEmission')
    emission.inputs['Color'].default_value = (*rgb, 1.)
    L.new(mul(mul(profile, profile), mul(falloff, strength)), emission.inputs['Strength'])
    add = N.new('ShaderNodeAddShader')
    L.new(N.new('ShaderNodeBsdfTransparent').outputs[0], add.inputs[0])
    L.new(emission.outputs[0], add.inputs[1])
    L.new(add.outputs[0], N['Material Output'].inputs['Surface'])

    verts, faces = [], []
    for i in range(count):
        x = width * ((i + rng.uniform(.32, .68)) / count - .5)
        radius = width * rng.uniform(.38, .72) / count
        for dx, dy in ((radius, 0.), (0., radius)):
            j = len(verts)
            verts.extend([(x-dx, -dy, 0.), (x+dx, dy, 0.),
                          (1.55*x+2*dx, 2*dy, length), (1.55*x-2*dx, -2*dy, length)])
            faces.append((j, j+1, j+2, j+3))
    ng, N, L, gi, go = _gn('FX_' + name)
    phase = _math(N, L, 'ADD', _math(N, L, 'MULTIPLY', _time(N), .7), rng.random()*math.tau)
    breathe = _math(N, L, 'MULTIPLY_ADD', _math(N, L, 'SINE', phase), .018, 1.)
    scale = N.new('ShaderNodeCombineXYZ')
    for i in (0, 1):
        L.new(breathe, scale.inputs[i])
    scale.inputs[2].default_value = 1.
    xf = N.new('GeometryNodeTransform')
    L.new(gi.outputs[0], xf.inputs['Geometry'])
    L.new(scale.outputs[0], xf.inputs['Scale'])
    host = _finish_fx(name, coll, ng, go, xf.outputs[0])
    host.data.from_pydata(verts, [], faces)
    layer = host.data.uv_layers.new(name='UVMap')
    for i, loop in enumerate(layer.data):
        loop.uv = ((0,0), (1,0), (1,1), (0,1))[i % 4]
    host.data.materials.append(mat)
    host.location = start
    host.rotation_mode = 'QUATERNION'
    host.rotation_quaternion = axis.to_track_quat('Z', 'Y')
    return host


def _flight(name, kind, origin, frame, count, speed, size, dur, seed, coll,
            rgb, fps, gravity, bounce=0., ring_radius=0., emit=0.):
    scene = bpy.context.scene
    if fps is None:
        fps = scene.render.fps / scene.render.fps_base
    x, y, z = origin
    solid = kind == 'debris'
    wet = kind == 'splash'
    if min(count, speed, size, dur, gravity, fps) <= 0 or (solid and z < 0):
        raise ValueError('Positive parameters required, debris starts at or above floor')
    ng, N, L, gi, go = _gn('FX_' + name)
    def op(code, a, b=None):
        return _math(N, L, code, a, b)
    def mul(a, b): return op('MULTIPLY', a, b)
    def plus(a, b): return op('ADD', a, b)
    def sub(a, b): return op('SUBTRACT', a, b)
    def rand(lo, hi, offset): return _rand(N, L, 'FLOAT', lo, hi, seed+offset)
    def xyz(*values):
        n = N.new('ShaderNodeCombineXYZ')
        for socket, value in zip(n.inputs, values):
            if hasattr(value, 'is_output'):
                L.new(value, socket)
            else:
                socket.default_value = value
        return n.outputs[0]
    def arc(t, vz):
        return mul(t, sub(vz, mul(.5*gravity, t)))

    now = N.new('GeometryNodeInputSceneTime').outputs['Frame']
    age = mul(sub(now, frame), 1./fps)
    t = op('MAXIMUM', age, 0.)
    active = mul(sub(1., op('LESS_THAN', age, 0.)), op('LESS_THAN', t, dur))
    fade = op('MINIMUM', 1., mul(5./dur, sub(dur, t)))
    radius = rand(size*.55, size, 1)
    angle = rand(0., math.tau, 2)
    radial = rand(.25*speed, .85*speed, 3)
    vz = rand(.45*speed, speed, 4)
    travel = t
    height = plus(z, arc(t, vz))
    if solid:
        # Solve the descending root analytically. Stop at the second contact.
        impact = op('SQRT', plus(mul(vz, vz), 2.*gravity*z))
        hit = mul(plus(vz, impact), 1./gravity)
        rebound = mul(impact, bounce)
        after = op('MAXIMUM', 0., sub(t, hit))
        flight2 = op('MINIMUM', after, mul(2./gravity, rebound))
        travel = plus(op('MINIMUM', t, hit), mul(.48, flight2))
        height = plus(radius, plus(op('MAXIMUM', height, 0.),
                                   op('MAXIMUM', arc(flight2, rebound), 0.)))
        rotation = xyz(mul(travel, rand(-9., 9., 5)), mul(6., travel), angle)
        shape = (.96, .57, .78)
    else:
        if wet:
            active = mul(active, op('GREATER_THAN', height, z))
        # Local X follows instantaneous velocity, including the downward arc.
        pitch = op('ARCTAN2', sub(mul(gravity, t), vz), radial)
        rotation = xyz(0., pitch, angle)
        shape = (1.65, .82, .82) if wet else (5., .55, .55)
    distance = mul(radial, travel)
    pos = xyz(plus(x, mul(distance, op('COSINE', angle))),
              plus(y, mul(distance, op('SINE', angle))), height)
    line = N.new('GeometryNodeMeshLine')
    line.inputs['Count'].default_value = count
    sp = N.new('GeometryNodeSetPosition')
    L.new(line.outputs[0], sp.inputs['Geometry'])
    L.new(pos, sp.inputs['Position'])
    mat = _mat_dust(name + '_mat', rgb, emit)
    if wet:
        mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .18
    ball = N.new('GeometryNodeMeshIcoSphere')
    ball.inputs['Radius'].default_value = 1.
    ball.inputs['Subdivisions'].default_value = 1 if solid else 2
    inst = N.new('GeometryNodeInstanceOnPoints')
    L.new(sp.outputs[0], inst.inputs['Points'])
    L.new(active, inst.inputs['Selection'])
    L.new(ball.outputs[0], inst.inputs['Instance'])
    rot = N.new('FunctionNodeEulerToRotation')
    L.new(rotation, rot.inputs[0])
    L.new(rot.outputs[0], inst.inputs['Rotation'])
    scale = _vmath(N, L, 'SCALE', shape)
    L.new(mul(radius, fade), scale.node.inputs['Scale'])
    L.new(scale, inst.inputs['Scale'])
    realize = N.new('GeometryNodeRealizeInstances')
    L.new(inst.outputs[0], realize.inputs[0])
    geo = realize.outputs[0]
    if wet:
        # Animate a horizontal annulus independently of the last droplet.
        circle = N.new('GeometryNodeCurvePrimitiveCircle')
        circle.inputs['Resolution'].default_value = 64
        L.new(plus(size, mul(t, ring_radius/dur)), circle.inputs['Radius'])
        tube = N.new('GeometryNodeCurvePrimitiveCircle')
        tube.inputs['Resolution'].default_value = 6
        L.new(mul(size*.55, op('MAXIMUM', 0., sub(1., mul(t, 1./dur)))), tube.inputs['Radius'])
        mesh = N.new('GeometryNodeCurveToMesh')
        L.new(circle.outputs[0], mesh.inputs['Curve'])
        L.new(tube.outputs[0], mesh.inputs['Profile Curve'])
        move = N.new('GeometryNodeTransform')
        move.inputs['Translation'].default_value = (x, y, z+.003)
        L.new(mesh.outputs[0], move.inputs['Geometry'])
        switch = N.new('GeometryNodeSwitch')
        switch.input_type = 'GEOMETRY'
        L.new(op('GREATER_THAN', mul(age, sub(dur, age)), 0.), switch.inputs['Switch'])
        L.new(move.outputs[0], switch.inputs['True'])
        join = N.new('GeometryNodeJoinGeometry')
        L.new(geo, join.inputs[0])
        L.new(switch.outputs[0], join.inputs[0])
        geo = join.outputs[0]
    sm = N.new('GeometryNodeSetMaterial')
    sm.inputs['Material'].default_value = mat
    L.new(geo, sm.inputs['Geometry'])
    host = _finish_fx(name, coll, ng, go, sm.outputs[0], solid)
    host['burst_frame'] = frame
    return host


def debris(name, origin, frame, count=17, speed=3., size=.032, dur=1.35,
           seed=12, coll=None, rgb=(.32,.18,.08), fps=None, gravity=9.81, bounce=.36):
    """Faceted chips. Origin z is bottom clearance. Bounce is restitution."""
    return _flight(name, 'debris', origin, frame, count, speed, size, dur,
                   seed, coll, rgb, fps, gravity, bounce=bounce)


def sparks(name, origin, frame, count=14, speed=4., size=.012, dur=.24,
           seed=13, coll=None, rgb=(1.,.48,.065), fps=None, gravity=9.81, emit=8.):
    """Short emissive streaks aligned with ballistic velocity."""
    return _flight(name, 'sparks', origin, frame, count, speed, size, dur,
                   seed, coll, rgb, fps, gravity, emit=emit)


def splash(name, origin, frame, count=24, speed=2.7, size=.019, dur=.8,
           seed=14, coll=None, rgb=(.5,.78,1.), fps=None, gravity=9.81, ring_radius=.82):
    """Spray returns to the horizontal water plane through origin."""
    return _flight(name, 'splash', origin, frame, count, speed, size, dur,
                   seed, coll, rgb, fps, gravity, ring_radius=ring_radius, emit=.45)

