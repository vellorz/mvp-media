# G147/G130 3D hats for rvk (owner Dec 7 17:23Z: flat hat cards look cheap; Rick's hats are real lit 3D models with an ink rim).
# Post-pass on a built blend, BEFORE hatdrag71: every <inst>_hat70 card is replaced by a lathed mesh (kit hat3d style: satin/felt
# materials, inverted-hull ink) with the same name, parent (head pivot) and visibility keys. Kinds: peaked cap (police, captain),
# flatcap, bandana. Seat (G130 fitted): band bottom 0.30 D under the head top, centred on the head disc, straddling the card plane.
# usage: blender -b in.blend --python hat3d_rvk.py -- out.blend
import bpy, bmesh, math, sys, json
sys.path.insert(0, '/root/cc/kits/hat3d'); import hat3d as K
OUT = sys.argv[sys.argv.index('--') + 1]
CJ = json.load(open('/root/cc/src/cast.json')); CJ = CJ.get('chars', CJ)
HEADW = 0.43; HS = 0.43 / 0.586; D0 = 0.82 * HEADW; ZC = 0.2535 * HS   # visible head disc diameter (m, unscaled) and its centre above hp
SEAT = 0.30
SCALE = {'postman': 1.22}
def _arc(name, r0, r1, a0, a1, tilt, D, segs=40):
    """visor/brim: annular sector in front of the head (toward the camera = -y), tilted down by `tilt` deg, with thickness"""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); top = []; bot = []
    for i in range(segs + 1):
        a = math.radians(a0 + (a1 - a0) * i / segs)
        for r, L in ((r0, top), (r1, top)):
            pass
    rows = []
    for i in range(segs + 1):
        a = math.radians(a0 + (a1 - a0) * i / segs); row = []
        for r in (r0, r1):
            x = r * math.sin(a); y = -r * math.cos(a); d = (r - r0) / (r1 - r0); z = -math.tan(math.radians(tilt)) * (r - r0) - 0.02 * D * d * d
            row.append(bm.verts.new((x, y, z))); row.append(bm.verts.new((x, y, z - 0.018 * D)))
        rows.append(row)
    for i in range(segs):
        a, b = rows[i], rows[i + 1]
        bm.faces.new((a[0], a[2], b[2], b[0])); bm.faces.new((a[1], b[1], b[3], a[3])); bm.faces.new((a[2], a[3], b[3], b[2])); bm.faces.new((a[0], b[0], b[1], a[1]))
    bm.faces.new((rows[0][0], rows[0][1], rows[0][3], rows[0][2])); bm.faces.new((rows[-1][0], rows[-1][2], rows[-1][3], rows[-1][1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    for p in me.polygons: p.use_smooth = True
    return ob
def _join(objs, name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); objs[0].name = name; return objs[0]
def peaked(name, D, crown, band=(0.03, 0.035, 0.07), badge=(0.85, 0.62, 0.15)):
    rb, rt, hb, ht = 0.50 * D, 0.56 * D, 0.17 * D, 0.40 * D
    prof = [(0.0, ht + 0.015 * D), (rt * 0.7, ht + 0.01 * D), (rt, ht - 0.01 * D), (rt * 0.99, ht - 0.05 * D), (rb * 1.01, hb), (rb, hb * 0.98), (rb, 0.0), (rb * 0.96, 0.0), (0.0, 0.02 * D)]
    C = K._mat(name + '_crown', crown, rough=0.42, spec=0.5, coat=0.2); B = K._mat(name + '_band', band, rough=0.5)
    I = K._mat(name + '_inner', (0.05, 0.04, 0.05), rough=0.8, spec=0.2); V = K._mat(name + '_visor', (0.015, 0.015, 0.02), rough=0.18, spec=0.8, coat=0.6)
    G = K._mat(name + '_gold', badge, rough=0.3, metal=0.6)
    n = len(prof); ob = K._lathe(name, prof, mats=[C, B, I, V, G], matidx=lambda i: 1 if i in (4, 5) else (2 if i >= n - 3 else 0))
    vi = _arc(name + '_v', 0.46 * D, 0.70 * D, -62, 62, 22, D); vi.data.materials.append(V)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045 * D, location=(0, -rb - 0.01 * D, hb + 0.05 * D), segments=16, ring_count=8)
    bd = bpy.context.active_object; bd.scale = (1, 0.45, 1); bd.data.materials.append(G)
    for o in (vi, bd): o.data.materials.clear(); [o.data.materials.append(m) for m in (C, B, I, V, G)]
    for p in vi.data.polygons: p.material_index = 3
    for p in bd.data.polygons: p.material_index = 4
    ob = _join([ob, vi, bd], name); return K._outline(ob, 0.008 * D)
def flatcap(name, D, cloth=(0.30, 0.19, 0.12)):
    r, h = 0.53 * D, 0.20 * D
    prof = [(0.0, h), (r * 0.6, h * 0.98), (r * 0.95, h * 0.8), (r, h * 0.4), (r * 0.99, 0.0), (r * 0.95, 0.0), (0.0, 0.03 * D)]
    F = K._mat(name + '_cloth', cloth, rough=0.85, spec=0.25); I = K._mat(name + '_inner', (0.06, 0.04, 0.03), rough=0.9)
    n = len(prof); ob = K._lathe(name, prof, mats=[F, I], matidx=lambda i: 1 if i >= n - 2 else 0)
    for v in ob.data.vertices:   # the crown slopes forward and down over the peak (Rick flat cap)
        if v.co.z > 0.05 * D and v.co.y < 0: v.co.y -= 0.12 * D * (v.co.z / h) * (-v.co.y / r); v.co.z -= 0.06 * D * (-v.co.y / r) * (v.co.z / h)
    pk = _arc(name + '_p', 0.48 * D, 0.66 * D, -55, 55, 14, D); pk.data.materials.append(F); pk.data.materials.append(I)
    ob = _join([ob, pk], name); return K._outline(ob, 0.008 * D)
def bandana(name, D, base=(0.10, 0.36, 0.95)):
    r, h = 0.535 * D, 0.36 * D
    prof = [(0.0, h)] + [(r * math.sin(math.radians(a)), h * math.cos(math.radians(a))) for a in range(12, 91, 12)] + [(r, 0.0), (r * 0.96, 0.0), (0.0, 0.03 * D)]
    m = bpy.data.materials.new(name + '_dots'); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 9.0 / D
    ra = nt.nodes.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position = 0.26; ra.color_ramp.elements[0].color = (0.95, 0.95, 0.95, 1)
    ra.color_ramp.elements[1].position = 0.27; ra.color_ramp.elements[1].color = (*base, 1); ra.color_ramp.interpolation = 'CONSTANT'
    nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(vo.outputs['Distance'], ra.inputs['Fac']); nt.links.new(ra.outputs['Color'], bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = 0.7
    I = K._mat(name + '_inner', (0.04, 0.08, 0.2), rough=0.9); n = len(prof)
    ob = K._lathe(name, prof, mats=[m, I], matidx=lambda i: 1 if i >= n - 2 else 0)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07 * D, location=(0.42 * D, 0.30 * D, 0.10 * D), segments=16, ring_count=8); kn = bpy.context.active_object
    tails = []
    for k, (dx, ang) in enumerate(((0.0, 18), (0.06 * D, 38))):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0.48 * D + dx, 0.32 * D, -0.07 * D)); t = bpy.context.active_object
        t.scale = (0.08 * D, 0.012 * D, 0.22 * D); t.rotation_euler = (0, math.radians(ang), 0); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True); tails.append(t)
    for o in [kn] + tails: o.data.materials.append(m); o.data.materials.append(I)
    ob = _join([ob, kn] + tails, name); return K._outline(ob, 0.008 * D)
BUILD = {'police': lambda n, D: peaked(n, D, (0.05, 0.09, 0.33)), 'flatcap': flatcap, 'bandana': bandana}
CAPTAIN = lambda n, D: peaked(n, D, (0.92, 0.91, 0.88), band=(0.02, 0.03, 0.10))
nn = 0
for card in [o for o in bpy.data.objects if o.name.endswith('_hat70')]:
    kind = card.data.materials[0].name.split('hat70_')[-1].split('.')[0]; hc = CJ[kind]['hatcard']
    mk = CAPTAIN if kind == 'gent' else BUILD.get(hc)
    if mk is None: print('HAT3D_SKIP', card.name, hc); continue
    nm = card.name; par = card.parent; ad = card.animation_data.action if card.animation_data else None; colls = list(card.users_collection)
    card.name = nm + '_card'; D = D0
    h = mk(nm, D)
    for c in list(h.users_collection): c.objects.unlink(h)
    for c in colls: c.objects.link(h)
    for c in colls:   # light linking: in LL_chr_cards every member is an EXCLUDE entry (set lights skip character cards); a new INCLUDE
        if c.name == 'LL_chr_cards':   # entry would switch every set light to include-only mode and darken the whole frame
            for co in c.collection_objects: co.light_linking.link_state = 'EXCLUDE'
    h.parent = par; h.location = (0.0, 0.0, ZC + D / 2 - SEAT * D); h['chr'] = card.get('chr', ''); h.visible_shadow = False
    if ad: h.animation_data_create(); h.animation_data.action = ad.copy()   # hide_render keys (shot range)
    inst = nm[:-6]; hd = bpy.data.objects.get(inst + '_head')
    h.pass_index = hd.pass_index if hd else 7   # join the character's compositor matte (pass 0 cut ink tabs into the head ring)
    h.scale = (SCALE.get(kind, 1.0),) * 3   # the postman's dark hair dome rises above a 1.0 D cap
    h.hide_render = card.hide_render; bpy.data.objects.remove(card); nn += 1; print('HAT3D', nm, hc, 'captain' if kind == 'gent' else '')
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('HAT3D_OK', nn)
