"""gate_look.py - folded into gate.py (track S) from claude/project-thread-08p9yu@7e826b4 rick-set-look/gate_rickpass.py.
Changes: side sun moved to gate.py at the source (sun_dir), banners clear the lanterns (x +-3.25), AO on the gate wood
(plank gaps), new objects relinked into SET_GATE, called by gate.py before the set gates.
Original note: push the monastery gate toward Rick's set look.

Findings it answers (setmatch on 4 cams @8389b36, Rick #22 castle gate as the visual reference):
  * too little MID detail: flat whitewash wall, identical clean voussoir cubes -> whitewashed ashlar
    courses + per-stone tone variation (Rick's walls always read as blocks with dark joints)
  * no dark contacts (set_ink 0.000 vs Rick 0.004-0.011) -> AO multiply on all set materials + darker mortar
  * flat frontal light, lifted shadows (L10 .36 vs .12-.29) -> side sun (Rick side key ~60 %), fill x0.6
  * one beige hue (warm .91, 2 hue families, 0 strong-colour px) -> two saturated banners + green verges
    (Rick #22: blue banners + green grass against grey stone)
  * too few strong shapes (strong edges .018 vs .036-.073) -> banners, verges, lanterns on the buttresses
Usage: blender -b gate_GATE.blend -P gate_rickpass.py -- OUT.blend   (or import and call apply())
Track S: fold these into gate.py at the source; values are first guesses checked with setmatch.
"""
import bpy, sys, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def _bsdf(m):
    return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')


def _ao_mul(m, link_from, amount=0.45, dist=0.18):
    N, L = m.node_tree.nodes, m.node_tree.links
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = dist; ao.samples = 8
    mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs[0].default_value = amount
    L.new(link_from, mul.inputs[6]); L.new(ao.outputs['AO'], mul.inputs[7])
    return mul.outputs[2]


def ashlar(m):
    """whitewashed stone courses: blocks 0.5 x 0.24 m, tone varies per block, dark joints, grime at the base."""
    N, L = m.node_tree.nodes, m.node_tree.links; b = _bsdf(m)
    tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
    comb = N.new('ShaderNodeCombineXYZ')  # wall runs along X, up Z -> brick UV = (x, z)
    L.new(sep.outputs['X'], comb.inputs['X']); L.new(sep.outputs['Z'], comb.inputs['Y'])
    br = N.new('ShaderNodeTexBrick'); br.offset = 0.5
    br.inputs['Color1'].default_value = (0.407, 0.438, 0.508, 1); br.inputs['Color2'].default_value = (0.303, 0.326, 0.378, 1)   # S: same lightness, cool grey: Rick's shaded stone is Lab b -3, the warm stone gave +15 (set-look, Dec 21)
    br.inputs['Mortar'].default_value = (0.016, 0.015, 0.014, 1); br.inputs['Scale'].default_value = 1.0
    br.inputs['Mortar Size'].default_value = 0.02; br.inputs['Mortar Smooth'].default_value = 0.3
    br.inputs['Bias'].default_value = 0.0; br.inputs['Brick Width'].default_value = 0.85; br.inputs['Row Height'].default_value = 0.40   # S: monastery ashlar, not brick
    L.new(comb.outputs[0], br.inputs['Vector'])
    # grime band at the base (0-0.6 m): warm grey-green
    mr = N.new('ShaderNodeMapRange'); L.new(sep.outputs['Z'], mr.inputs['Value'])
    mr.inputs['From Min'].default_value = 0.0; mr.inputs['From Max'].default_value = 0.7
    mr.inputs['To Min'].default_value = 0.55; mr.inputs['To Max'].default_value = 0.0
    g = N.new('ShaderNodeMix'); g.data_type = 'RGBA'; g.blend_type = 'MULTIPLY'
    L.new(mr.outputs[0], g.inputs[0]); L.new(br.outputs['Color'], g.inputs[6]); g.inputs[7].default_value = (0.55, 0.52, 0.42, 1)
    out = _ao_mul(m, g.outputs[2], 0.7, 0.3)
    L.new(out, b.inputs['Base Color'])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.8; bump.inputs['Distance'].default_value = 0.015; bump.invert = True   # joints read recessed and self-shadow
    L.new(br.outputs['Fac'], bump.inputs['Height']); L.new(bump.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.85


def varied_stone(m):
    """per-object tone: each voussoir / jamb / buttress block a slightly different warm-grey stone."""
    N, L = m.node_tree.nodes, m.node_tree.links; b = _bsdf(m)
    oi = N.new('ShaderNodeObjectInfo'); ramp = N.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (0.42, 0.39, 0.34, 1); ramp.color_ramp.elements[1].color = (0.80, 0.73, 0.60, 1)
    L.new(oi.outputs['Random'], ramp.inputs['Fac'])
    L.new(_ao_mul(m, ramp.outputs['Color'], 0.7, 0.3), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.8


def flat_mat(name, rgb, rough=0.7):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = _bsdf(m)
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    return m


def banner_image(name, rgb, trim, emblem, W=288, H=704):
    """Rick #22/#35 banner graphic (our own design): field colour, gold side trim + top band, gold chevron,
    swallowtail bottom with gold edge, centred emblem. emblem 'cross' = red cross pattee with white inner cross on a
    white disc (Order of Christ style, Lisbon monastery); 'sphere' = gold armillary sphere. Drawn with numpy, packed."""
    import numpy as np
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); u = (x + .5) / W; v = (y + .5) / H   # v = 0 bottom (Blender pixel rows)
    mx = (u - .5) * W / H; my = v                         # square metric units (height = 1)
    img = np.zeros((H, W, 4), np.float32); img[..., :3] = rgb; img[..., 3] = 1
    gold = np.array(trim, np.float32); dark = np.array(rgb, np.float32) * .45
    def put(mask, c): img[mask, :3] = c
    tip = 0.15 * (1 - np.abs(2 * u - 1))                  # swallowtail notch height at u
    img[v < tip, 3] = 0
    put((v >= tip) & (v < tip + .022), gold)              # gold edge along the notch
    put((u < .05) | (u > .95), gold); put((u >= .05) & (u < .065) | (u > .935) & (u <= .95), dark)
    put((v > .90) & (v < .935), gold); put((v > .955), gold)
    ch = .26 + .13 * (1 - np.abs(2 * u - 1))              # chevron
    put(np.abs(v - ch) < .016, gold)
    cx, cy = 0.0, .60; dx = mx - cx; dy = my - cy; r = np.hypot(dx, dy)
    if emblem == 'cross':
        R = .155; put(r < R + .012, gold); put(r < R, (0.92, 0.90, 0.84))
        a = lambda d: .022 + .06 * (np.abs(d) / R)          # flared arms
        arms = ((np.abs(dx) < a(dy)) & (np.abs(dy) < R * .92)) | ((np.abs(dy) < a(dx)) & (np.abs(dx) < R * .92))
        put(arms, (0.70, 0.05, 0.05)); put(((np.abs(dx) < .008) & (np.abs(dy) < R * .7)) | ((np.abs(dy) < .008) & (np.abs(dx) < R * .7)), (0.95, 0.94, 0.9))
    else:
        R = .15; w = .013
        put(np.abs(r - R) < w, gold)
        put((np.abs(np.hypot(dx, dy / .32) - R) < w * 1.6) & (r < R), gold)          # equator
        t = .5; rx = dx * np.cos(t) + dy * np.sin(t); ry = -dx * np.sin(t) + dy * np.cos(t)
        put((np.abs(np.hypot(rx, ry / .28) - R) < w * 1.6) & (r < R), gold)          # ecliptic band
        put((np.abs(dx) < w * .8) & (r < R + .04), gold); put(r < .025, (0.92, 0.88, 0.80))
    # soft cloth shading: faint vertical folds
    img[..., :3] *= (0.93 + 0.07 * np.cos(u * 6.283 * 3))[..., None]
    im = bpy.data.images.new(name + '_img', W, H, alpha=True); im.pixels.foreach_set(img.ravel()); im.pack()
    return im


def banner(name, x, z_top, rgb, trim=(0.85, 0.62, 0.18), k=1.3, emblem='cross'):
    """hanging cloth banner on the wall face (y = 2.98), 0.9 x 2.2 m, with a painted graphic (banner_image)."""
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, 2.97, z_top - 1.1 * k), rotation=(math.pi / 2, 0, 0))
    o = bpy.context.active_object; o.name = name; o.scale = (0.9 * k, 2.2 * k, 1)
    m = bpy.data.materials.new(name + '_mat'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = _bsdf(m)
    t = N.new('ShaderNodeTexImage'); t.image = banner_image(name, rgb, trim, emblem); t.interpolation = 'Linear'
    L.new(t.outputs['Color'], b.inputs['Base Color']); L.new(t.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 0.9; b.inputs['Sheen Weight'].default_value = 0.3
    o.data.materials.append(m)
    sol = o.modifiers.new('thick', 'SOLIDIFY'); sol.thickness = 0.015
    bpy.ops.mesh.primitive_cylinder_add(radius=0.025, depth=1.1 * k, location=(x, 2.93, z_top), rotation=(0, math.pi / 2, 0))
    r = bpy.context.active_object; r.name = name + '_rod'; r.data.materials.append(bpy.data.materials['gt_iron'])
    return o


def verge(name, x0, x1):
    """green grass/moss verge along the wall base (Rick: green against stone in most exterior frames)."""
    bpy.ops.mesh.primitive_plane_add(size=1, location=((x0 + x1) / 2, 2.05, 0.012))   # S: lies on the paving
    o = bpy.context.active_object; o.name = name; o.scale = (x1 - x0, 1.8, 1)   # S: 1.8 m lawn strip (Rick green 15-40 % of gate frames)
    m = bpy.data.materials.new(name + '_mat'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = _bsdf(m)
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9.0; nz.inputs['Detail'].default_value = 3
    ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = (0.10, 0.30, 0.04, 1); ramp.color_ramp.elements[1].color = (0.25, 0.55, 0.06, 1)
    L.new(nz.outputs['Fac'], ramp.inputs['Fac']); L.new(_ao_mul(m, ramp.outputs['Color'], 0.4, 0.2), b.inputs['Base Color'])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.6; L.new(nz.outputs['Fac'], bump.inputs['Height']); L.new(bump.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.95
    o.data.materials.append(m)
    # scattered clumps for a real silhouette (hair-free: small displaced icospheres)
    for i in range(int((x1 - x0) * 4)):
        x = x0 + 0.15 + i / 4.0
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.2 + 0.07 * ((i * 7) % 3), location=(x, 2.2 + 0.25 * ((i * 5) % 3), 0.06))
        c = bpy.context.active_object; c.name = f'{name}_clump{i}'; c.scale = (1.2, 0.8, 0.7); c.data.materials.append(m)
    # grass blades + real flower clumps (close up the flat strip read as plastic and the flower heads as pebbles, Dec 21)
    import random as _r, street as S; rf = _r.Random(int(x0 * 10) + 99)
    me = bpy.data.meshes.get('gt_tuft')
    if me is None:
        vs, fs = [], []; rt = _r.Random(4)
        for q in range(16):
            a = rt.uniform(0, 6.28); d = rt.uniform(0, 0.09); hx = rt.uniform(0.09, 0.19); lx, ly = rt.uniform(-.05, .05), rt.uniform(-.05, .05)
            bx, by = d * math.cos(a), d * math.sin(a); t = rt.uniform(0, 3.14); wx, wy = 0.009 * math.cos(t), 0.009 * math.sin(t); n0 = len(vs)
            vs += [(bx - wx, by - wy, -0.01), (bx + wx, by + wy, -0.01), (bx + wx * .7 + lx * .4, by + wy * .7 + ly * .4, hx * .55), (bx - wx * .7 + lx * .4, by - wy * .7 + ly * .4, hx * .55), (bx + lx, by + ly, hx)]
            fs += [(n0, n0 + 1, n0 + 2, n0 + 3), (n0 + 3, n0 + 2, n0 + 4)]
        me = bpy.data.meshes.new('gt_tuft'); me.from_pydata(vs, [], fs); me.materials.append(flat_mat('gt_blade', (0.17, 0.42, 0.06), 0.8))
    for i in range(int((x1 - x0) * 34)):
        t = bpy.data.objects.new(f'{name}_clumptuft', me); t.location = (rf.uniform(x0 + 0.1, x1 - 0.1), rf.uniform(1.2, 2.75), 0.012); t.rotation_euler[2] = rf.uniform(0, 6.28); k_ = rf.uniform(0.7, 1.3); t.scale = (k_, k_, k_)
        bpy.context.scene.collection.objects.link(t)
    for i in range(int((x1 - x0) * 1.6)):
        S.blossoms(f'{name}_clumpflower', (rf.uniform(x0 + 0.2, x1 - 0.2), rf.uniform(1.3, 2.3), 0.012), i % 3, r=rf.uniform(0.09, 0.13))
    return o


def _flower_mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = _bsdf(m); b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = 0.6
    return m


def vista(name='RK_vista'):
    """far mountains (Rick #22: low-res hills behind the arch/wall add depth): two hazy ridge strips far behind the
    monastery, pale blue-green with aerial perspective; partly emissive so they read as distance, not lit props."""
    import bmesh
    for i, (yd, h0, amp, rgb, emi) in enumerate(((420.0, 215.0, 70.0, (0.16, 0.27, 0.25), 0.12),
                                                  (700.0, 380.0, 110.0, (0.30, 0.40, 0.55), 0.25))):
        me = bpy.data.meshes.new(f'{name}{i}'); bm = bmesh.new(); top = []; bot = []
        for k in range(141):
            x = -1400 + k * 20.0
            z = h0 + amp * (0.55 * math.sin(x * 0.006 + i * 1.7) + 0.3 * math.sin(x * 0.017 + 0.4 + i) + 0.15 * math.sin(x * 0.041 + 2.0 * i))
            bot.append(bm.verts.new((x, yd, -5.0))); top.append(bm.verts.new((x, yd + 0.02 * x * i, max(z, 12.0))))
        for k in range(140): bm.faces.new((bot[k], bot[k + 1], top[k + 1], top[k]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(f'{name}{i}', me); bpy.context.scene.collection.objects.link(o)
        m = bpy.data.materials.new(f'{name}{i}_mat'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = _bsdf(m)
        tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.035; nz.inputs['Detail'].default_value = 6   # forest/field patches
        L.new(tc.outputs['Object'], nz.inputs['Vector'])
        ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = (*[c * 0.82 for c in rgb], 1); ramp.color_ramp.elements[1].color = (*[min(1, c * 1.12) for c in rgb], 1)
        L.new(nz.outputs['Fac'], ramp.inputs['Fac'])
        # aerial perspective: the low slopes fade into the horizon haze (a flat teal band read as a wall behind the roof)
        sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
        hz = N.new('ShaderNodeMapRange'); hz.inputs['From Min'].default_value = 0.0; hz.inputs['From Max'].default_value = h0 * 1.1
        hz.inputs['To Min'].default_value = 0.85; hz.inputs['To Max'].default_value = 0.0; L.new(sep.outputs['Z'], hz.inputs['Value'])
        mh = N.new('ShaderNodeMix'); mh.data_type = 'RGBA'; L.new(hz.outputs['Result'], mh.inputs[0])
        L.new(ramp.outputs['Color'], mh.inputs[6]); mh.inputs[7].default_value = (0.62, 0.72, 0.84, 1)
        L.new(mh.outputs[2], b.inputs['Base Color']); L.new(mh.outputs[2], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = emi; b.inputs['Roughness'].default_value = 1.0
        o.data.materials.append(m); o.visible_shadow = False


def ao_wrap(m, amount=0.5, dist=0.06):
    """route whatever feeds Base Color through an AO multiply (plank gaps / strap edges read as dark contacts)."""
    b = _bsdf(m); L = m.node_tree.links
    lk = next((l for l in L if l.to_socket == b.inputs['Base Color']), None)
    if lk is None: return
    src = lk.from_socket; L.remove(lk); L.new(_ao_mul(m, src, amount, dist), b.inputs['Base Color'])


def apply(set_coll='SET_GATE'):
    mats = bpy.data.materials
    ashlar(mats['gt_whitewash'])
    for n in ('gt_lime', 'gt_lime0', 'gt_lime1', 'gt_lime2'):
        if n in mats: varied_stone(mats[n])
    ao_wrap(mats['gt_gatewood'], 0.7, 0.08)
    ao_wrap(mats['gt_iron'], 0.7, 0.05) if mats['gt_iron'].node_tree and any(l.to_socket.name == 'Base Color' for l in mats['gt_iron'].node_tree.links) else None
    bpy.data.objects['GT_fill'].data.energy *= 0.3
    w = bpy.context.scene.world.node_tree.nodes
    for n in w:
        if n.type == 'BACKGROUND':
            n.inputs['Strength'].default_value *= 0.7
        if n.type == 'TEX_SKY':   # S: a deeper blue sky (setmatch chroma)
            n.dust_density = 0.0; n.ozone_density = 2.5
        if n.type == 'HUE_SAT':
            n.inputs['Saturation'].default_value = max(n.inputs['Saturation'].default_value, 1.3)
    import mats as M; M.ambient_cut(0.6)   # deeper shade, same sky (setmatch L10 Dec 21)
    before = set(bpy.data.objects)
    banner('RK_banner_L', -3.35, 5.75, (0.05, 0.22, 0.62), k=1.1)   # hangs above the lantern (its shadow read as a scribble)
    banner('RK_banner_R', 3.35, 5.75, (0.50, 0.04, 0.05), k=1.1, emblem='sphere')
    verge('RK_verge_L', -14.0, -2.4); verge('RK_verge_R', 2.3, 14.0)
    vista()
    for c in bpy.data.cameras: c.clip_end = max(c.clip_end, 2000.0)   # the far ridges sit 420-700 m out
    sc = bpy.data.collections[set_coll]
    for o in set(bpy.data.objects) - before:   # bpy.ops adds to the active collection; the set gates read SET_GATE
        for c in list(o.users_collection): c.objects.unlink(o)
        sc.objects.link(o)
    for n in ('gt_whitewash', 'gt_lime', 'gt_lime0', 'gt_lime1', 'gt_lime2'):
        if n in mats: mats[n]['rickified'] = 1
    import rickify
    rickify.P['SAT'] = 1.15
    rickify.apply()


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    apply()
    if argv:
        bpy.ops.wm.save_as_mainfile(filepath=argv[0])
