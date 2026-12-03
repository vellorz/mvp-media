# ===== sth7 part C: semi-realistic CC0 props (rule 480; Poly Haven 1k glTF, licences in render-test/sth7/ASSETS_LICENSES.md).
# Principle P1: the world gets the quality, the characters stay flat 2D cards. Props are scene objects (pass_index 0, no character ink).
PH = '/root/cc/ph/'
_main_coll = bpy.data.objects['P_table_top'].users_collection[0] if bpy.data.objects.get('P_table_top') else sc.collection
def ph(model, name, loc, rotz_deg, size, axis='z', tag=''):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'{PH}{model}/{model}.gltf')
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(name, None); _main_coll.objects.link(root)
    for o in new:
        for c in list(o.users_collection): c.objects.unlink(o)
        _main_coll.objects.link(o)
        if o.parent is None: o.parent = root
        if o.type == 'MESH':
            o.name = f'{name}_{tag}{o.name}'; o.pass_index = 0; o['noink'] = 1
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in new if o.type == 'MESH' for c in o.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    dim = {'x': mx.x - mn.x, 'y': mx.y - mn.y, 'z': mx.z - mn.z}[axis]; k = size / max(dim, 1e-4)
    for o in new:
        if o.parent is root: o.location -= Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))
    root.scale = (k, k, k); root.location = loc; root.rotation_euler = (0, 0, math.radians(rotz_deg))
    PROPLOG.append((model, name, round(k, 3))); return root
PROPLOG = []
for o_ in ('P_sofa', 'P_sofaback'):
    if bpy.data.objects.get(o_): bpy.data.objects[o_].hide_render = True; bpy.data.objects[o_].hide_viewport = True
ph('Sofa_01', 'P_sofaPH', (PX - 2.2, 2.75, 0), 0, 2.3, 'x', tag='sofa_')
ph('ArmChair_01', 'P_armchair', (PX + 2.7, 2.6, 0), -35, 1.0, 'z', tag='sofa_')
ph('scandinavian_masonry_heater', 'P_heater', (PX + 2.95, 3.0, 0), 0, 2.5, 'z')
ph('tea_set_01', 'P_teaset', (PX + 0.75, 1.5, 0.79), 15, 0.45, 'x')
ph('chemistry_set', 'O_chem', (OX + 1.55, 2.0, 0.93), 0, 0.6, 'x')
ph('bunsen_burner', 'O_bunsen', (OX - 0.1, 2.05, 0.93), 0, 0.28, 'z')
ph('GothicCabinet_01', 'T_cabinet', (TX - 3.0, 3.05, 0), 0, 2.0, 'z')
ph('book_encyclopedia_set_01', 'T_books', (TX - 1.35, 1.2, 0.79), 0, 0.5, 'x')
ph('brass_candleholders', 'C_candles', (CX + 0.55, 1.25, 0.79), 0, 0.35, 'z')
for i_, x_ in enumerate((-9.0, -3.0, 4.0, 10.0)): ph('street_lamp_01', f'Q_lamp{i_}', (QX + x_, 5.9, 0), 0, 4.0, 'z')
for i_, (x_, y_) in enumerate(((3.6, 5.7), (-3.3, 5.8))): ph('Barrel_01', f'Q_barrel{i_}', (QX + x_, y_, 0), 20 * i_, 0.9, 'z')
for i_, x_ in enumerate((-3.6, 3.6)): ph('Chandelier_02', f'H_chandPH{i_}', (HX + x_, 1.0, 4.4), 0, 1.4, 'z')
for i_, x_ in enumerate((-5.2, 5.2)): ph('potted_plant_01', f'H_plant{i_}', (HX + x_, 4.3, 0), 0, 1.5, 'z')
# fir_tree_01 dropped: 465 MB of geometry, OOM in the cloud (Dec 3)
for i_, x_ in enumerate((-7.0, 7.0)): ph('street_lamp_01', f'X_lamp{i_}', (XX + x_, 4.4, 0), 0, 4.0, 'z')
sc['proplog'] = json.dumps(PROPLOG); print('PROPS_OK', len(PROPLOG))
