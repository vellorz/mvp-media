# rvk7 S12 (owner Dec 9 5:54 PM CT): "arms tweaking when the family sits" + "weird object glitch on the table".
# 1) seated family hands: the page-turn keys flick the hand targets 0.15-0.2 m in 3 f and drag the arm cards diagonally across the
#    torso. Rick's seated readers hold still: every hand/bezier target (h3, hr3, b3, b3b + _SHW) of the S12 family is held at its
#    pre-sit rest pose (frame REST, lean-local so it follows the sit) from the sit frame on. Idempotent.
# 2) the family's floor shadow blobs (CS_S12_*_shadow) stay on the floor plane under the moved/seated roots and read as a pale
#    oval on the table/sofa -> hidden (seated characters get contact shadows from the sofa lighting). S12FIX=0 = off.
import bpy, sys, os, re
OUT = sys.argv[sys.argv.index('--') + 1]
if os.environ.get('S12FIX', '1') != '0':
    sc = bpy.context.scene; REST = int(os.environ.get('S12REST', '777')); SIT = int(os.environ.get('S12SIT', '779'))
    n = 0
    for o in bpy.data.objects:
        m = re.match(r'S12_(dad|grandma|mum)_(h3|hr3|b3|b3b)-?1(_SHW)?$', o.name)
        if not m: continue
        ad = o.animation_data
        fcs = [fc for fc in (ad.action.fcurves if ad and ad.action else []) if fc.data_path == 'location']
        if not fcs: continue
        for fc in fcs:
            v = fc.evaluate(REST)
            while True:
                ks = [i for i, k in enumerate(fc.keyframe_points) if k.co.x >= SIT]
                if not ks: break
                fc.keyframe_points.remove(fc.keyframe_points[ks[-1]])
            fc.keyframe_points.insert(SIT, v); fc.keyframe_points.insert(899, v)
            for k in fc.keyframe_points: k.interpolation = 'BEZIER'
            fc.update()
        n += 1
    hid = 0
    for o in bpy.data.objects:
        if o.name.startswith('CS_S12_') and 'shadow' in o.name:
            o.hide_render = True
            if o.animation_data and o.animation_data.action:
                for fc in list(o.animation_data.action.fcurves):
                    if fc.data_path == 'hide_render': o.animation_data.action.fcurves.remove(fc)
            hid += 1
    # 3) the pale floating oval on the coffee table = the lamp shade's mirror reflection in the glossy PBR top (owner's "weird object
    #    glitch"); Rick's furniture is matte -> CoffeeTable roughness 0.85, specular 0 (the pale oval is the N_key point-light highlight on the dark top)
    mt = 0
    for ma in bpy.data.materials:
        if 'coffeetable' in ma.name.lower().replace('_', '') and ma.use_nodes:
            for nd in ma.node_tree.nodes:
                if nd.type == 'BSDF_PRINCIPLED':
                    for l in list(nd.inputs['Roughness'].links): ma.node_tree.links.remove(l)
                    nd.inputs['Roughness'].default_value = 0.85
                    k = 'Specular IOR Level' if 'Specular IOR Level' in nd.inputs else 'Specular'
                    for l in list(nd.inputs[k].links): ma.node_tree.links.remove(l)
                    nd.inputs[k].default_value = 0.0; mt += 1
                    bc = nd.inputs['Base Color']   # without specular the near-black PBR top reads as a hole: matte dark-wood tone
                    if bc.links:
                        mx = ma.node_tree.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'ADD'; mx.inputs[0].default_value = 1.0
                        ma.node_tree.links.new(bc.links[0].from_socket, mx.inputs[6]); mx.inputs[7].default_value = (0.05, 0.028, 0.015, 1)
                        ma.node_tree.links.new(mx.outputs[2], bc)
    # the hard-edged disc is the N_key point light (r 0.12 m) through the hanging lamp shade's round opening: soften its edge
    for nm in ('N_key', 'N_key_CHR'):
        L = bpy.data.objects.get(nm)
        if L and L.type == 'LIGHT': L.data.shadow_soft_size = float(os.environ.get('S12KEYR', '0.6'))
    # 4) THE table glitch: N_journal (Journal of Books, cat1944n plane) lies exactly ON the table top (z 0.37 = top) -> z-fight
    #    flicker/blotch the owner saw twice ("the thing on the table clips through the table"). Lift it 12 mm (keys too).
    J = bpy.data.objects.get('N_journal'); dz = float(os.environ.get('S12JDZ', '0.012'))
    if J:
        J.location.z += dz
        if J.animation_data and J.animation_data.action:
            for fc in J.animation_data.action.fcurves:
                if fc.data_path == 'location' and fc.array_index == 2:
                    for k in fc.keyframe_points: k.co.y += dz; k.handle_left.y += dz; k.handle_right.y += dz
        # once visible it burns white under N_key (it was built to glow as a hero card): paper, not a lamp
        for sl in J.material_slots:
            m = sl.material
            if not (m and m.use_nodes): continue
            for nd in m.node_tree.nodes:
                if nd.type == 'BSDF_PRINCIPLED': nd.inputs['Emission Strength'].default_value = 0.0
                if nd.type == 'EMISSION': nd.inputs['Strength'].default_value = float(os.environ.get('S12JEM', '0.12'))
        print('S12FIX journal lifted', dz)
    print('S12FIX matte coffee table nodes', mt)
    print('S12FIX_OK held', n, 'targets from', SIT, 'at rest', REST, '; blobs hidden', hid)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
