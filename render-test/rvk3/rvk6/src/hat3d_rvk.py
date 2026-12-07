# G147/G130 3D hats for rvk, v2 (Dec 7 19:40Z): builds from the costume thread's hat module (3xxwx9 b6e3aeb costumes16/hats,
# local copy /root/cc/kits/hats16): police = hats_caps.police, captain (gent/customs) = hats_caps.conductor with a white crown,
# flatcap = hats_soft.flatcap, bandana = hats_soft.bandana (sailor blue). v1 (own lathes) kept as hat3d_rvk_v1.py.
# Post-pass on a built blend, BEFORE hatdrag71: every <inst>_hat70 card is replaced by the hat hierarchy (root mesh + child parts)
# with the same root name, parent (head pivot), collections and hide_render keys; EVERY descendant gets the collections,
# the LL_chr_cards EXCLUDE state, pass_index 7 (char matte), no shadow and the visibility action.
# Seat (module convention: origin = band bottom centre): band bottom SEAT D under the head top (caps 0.32, soft per hats_soft.SEAT).
# Ink: Freestyle on a hats-only collection (HATFS=1, default), silhouette+border+crease 120, plum-black (38,22,30), HATPX px at 1440 w.
# usage: blender -b in.blend --python hat3d_rvk.py -- out.blend
import bpy, math, sys, json, os
sys.path.insert(0, '/root/cc/kits/hats16'); import hats_caps as HC, hats_soft as HSo
OUT = sys.argv[sys.argv.index('--') + 1]
CJ = json.load(open('/root/cc/src/cast.json')); CJ = CJ.get('chars', CJ)
HEADW = 0.43; HS = 0.43 / 0.586; D0 = 0.82 * HEADW; ZC = 0.2535 * HS   # visible head disc diameter (m) and its centre above hp
SCALE = {'postman': float(os.environ.get('POSTSC', '1.12'))}   # postman's dark hair dome (v1 needed 1.22 on a 0.40 D cap; module cap is 0.44 D tall)
INK = (0.0189, 0.0080, 0.0123)
def captain(n, D):
    ob = HC.conductor(n, D); m = bpy.data.materials.get(n + '_navy')
    if m: m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.83, 0.82, 0.79, 1)   # white top (Rick captain_navy)
    return ob
BUILD = {'police': (HC.police, 0.32), 'flatcap': (HSo.flatcap, HSo.SEAT['flatcap']),
         'bandana': (lambda n, D: HSo.bandana(n, D, base=(40, 92, 210)), HSo.SEAT['bandana'])}
hcoll = bpy.data.collections.get('HATS70') or bpy.data.collections.new('HATS70')
if hcoll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(hcoll)
nn = 0
for card in [o for o in bpy.data.objects if o.name.endswith('_hat70')]:
    kind = card.data.materials[0].name.split('hat70_')[-1].split('.')[0] if card.type == 'MESH' and card.data.materials else None
    if kind is None: print('HAT3D_SKIP nonmesh', card.name); continue
    hc = CJ[kind]['hatcard']; mk, seat = (captain, 0.32) if kind == 'gent' else BUILD.get(hc, (None, 0))
    if mk is None: print('HAT3D_SKIP', card.name, hc); continue
    nm = card.name; par = card.parent; ad = card.animation_data.action if card.animation_data else None; colls = list(card.users_collection)
    card.name = nm + '_card'; D = D0
    h = mk(nm, D); parts = [h] + list(h.children_recursive)
    inst = nm[:-6]; hd = bpy.data.objects.get(inst + '_head'); pidx = hd.pass_index if hd else 7
    for o in parts:
        for c in list(o.users_collection): c.objects.unlink(o)
        for c in colls: c.objects.link(o)
        hcoll.objects.link(o)
        o.pass_index = pidx; o.visible_shadow = False; o['chr'] = card.get('chr', ''); o.hide_render = card.hide_render
        for md in o.modifiers:
            if md.type == 'SOLIDIFY' and md.name == 'ink': md.show_render = md.show_viewport = False
        if ad: o.animation_data_create(); o.animation_data.action = ad.copy()   # hide_render keys; OWN copy per part (hatdrag keys loc/rot into the root's action; a shared action lifted every child off the cap)
    for c in colls:   # light linking: every LL_chr_cards member must be EXCLUDE, or every set light turns include-only (-33 % frame)
        if c.name == 'LL_chr_cards':
            for co in c.collection_objects: co.light_linking.link_state = 'EXCLUDE'
    h.parent = par; h.location = (0.0, 0.0, ZC + D / 2 - seat * D)
    h.scale = (SCALE.get(kind, 1.0),) * 3
    bpy.data.objects.remove(card); nn += 1; print('HAT3D', nm, hc, 'captain' if kind == 'gent' else '', 'parts', len(parts))
sc = bpy.context.scene
if os.environ.get('HATFS', '0') == '1':
    r = sc.render; r.use_freestyle = True; r.line_thickness_mode = 'ABSOLUTE'
    px = float(os.environ.get('HATPX', '5')) * r.resolution_x * r.resolution_percentage / 100 / 1440
    for vl in sc.view_layers:
        vl.use_freestyle = True; fs = vl.freestyle_settings; fs.crease_angle = math.radians(120)
        for ls_ in list(fs.linesets): fs.linesets.remove(ls_)
        ls = fs.linesets.new('hats70'); ls.select_by_collection = True; ls.collection = hcoll; ls.select_by_visibility = True
        ls.select_silhouette = ls.select_border = ls.select_crease = True
        ls.linestyle.color = INK; ls.linestyle.thickness = px; ls.linestyle.thickness_position = 'CENTER'
    print('HAT3D_FS px', round(px, 2))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('HAT3D_OK', nn)
