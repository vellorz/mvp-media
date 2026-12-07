"""C16 hat ink without the whole-scene Freestyle view map (Reykjavik 20:24Z: Freestyle on the main layer OOM'd at 13.7 GB on a
full rvk set). Freestyle builds its view map from every object in the view layer it runs on, whatever the lineset selects. So:
  * a second view layer 'hatink' where every collection except the hats collection is EXCLUDED (view map = hats only),
  * Freestyle as a render pass (v2; a holdout material_override blanked the main layer's cards in 4.2), 1 sample, cost ~0 (memory test: whole-scene
    lineset +400 MB at 1.3 M faces and grows with the set; hats layer +0 MB over no Freestyle),
  * compositor: strokes are clipped to the hats' own visible area (IndexOB == pass_index on the main layer, grown by the line
    half-width) so a prop or arm in front of a hat still hides its lines, then alpha-over the main image.
Usage (after the scene and the hats collection exist, before render):
    import hatink_layer; hatink_layer.setup(scene, hats_collection, pass_index=7, px=None, crease_deg=120, silhouette=True)
px None = 0.026 D at the current framing is not known here, so pass px from your shot (Rick hat outline ~0.026 D; head 0.40 m).
silhouette=False draws only interior lines (crease + border) if the comp already inks the character matte."""
import bpy, math

INK = (0.0189, 0.0080, 0.0123)   # Rick (38,22,30) linear

def _holdout():
    m = bpy.data.materials.get('C16_hatink_holdout')
    if m: return m
    m = bpy.data.materials.new('C16_hatink_holdout'); m.use_nodes = True; N = m.node_tree.nodes; N.clear()
    o = N.new('ShaderNodeOutputMaterial'); h = N.new('ShaderNodeHoldout'); m.node_tree.links.new(h.outputs[0], o.inputs[0]); return m

def setup(sc, hats, pass_index=7, px=3.0, crease_deg=120, silhouette=True, main=None):
    r = sc.render; r.use_freestyle = True; r.line_thickness_mode = 'ABSOLUTE'
    main = main or sc.view_layers[0]
    main.use_freestyle = False; main.use_pass_object_index = True
    for o in hats.all_objects: o.pass_index = pass_index
    hl = sc.view_layers.get('hatink') or sc.view_layers.new('hatink')
    hl.use_freestyle = True; hl.samples = 1
    hl.freestyle_settings.as_render_pass = True   # v2 (Reykjavik 20:48Z): a holdout material_override blanked character cards on the MAIN layer in 4.2; read the Freestyle pass instead
    def walk(lc):
        for c in lc.children:
            if c.collection == hats: c.exclude = False
            elif hats.name in [x.name for x in c.collection.children_recursive]: c.exclude = False; walk(c)
            else: c.exclude = True
    walk(hl.layer_collection)
    for o in list(sc.collection.objects):          # loose objects in the scene root can't be excluded: hide them in this layer
        if o.name not in hats.all_objects and o.type != 'CAMERA': hl.objects[o.name].hide_set(True) if hl.objects.get(o.name) else None
    fs = hl.freestyle_settings; fs.crease_angle = math.radians(crease_deg)
    for x in list(fs.linesets): fs.linesets.remove(x)
    ls = fs.linesets.new('hat'); ls.select_by_collection = True; ls.collection = hats; ls.select_by_visibility = True
    ls.select_silhouette = silhouette; ls.select_border = True; ls.select_crease = True
    st = ls.linestyle; st.color = INK; st.thickness = px; st.thickness_position = 'CENTER'
    # compositor
    sc.use_nodes = True; nt = sc.node_tree
    rl = [n for n in nt.nodes if n.type == 'R_LAYERS' and n.layer == main.name]
    rl = rl[0] if rl else nt.nodes.new('CompositorNodeRLayers'); rl.layer = main.name
    comp = [n for n in nt.nodes if n.type == 'COMPOSITE']; comp = comp[0] if comp else nt.nodes.new('CompositorNodeComposite')
    src = comp.inputs[0].links[0].from_socket if comp.inputs[0].links else rl.outputs['Image']
    hk = nt.nodes.new('CompositorNodeRLayers'); hk.layer = hl.name; hk.name = 'C16_hatink'
    idm = nt.nodes.new('CompositorNodeIDMask'); idm.index = pass_index; idm.use_antialiasing = True
    nt.links.new(rl.outputs['IndexOB'], idm.inputs[0])
    grow = nt.nodes.new('CompositorNodeDilateErode'); grow.mode = 'DISTANCE'; grow.distance = max(1, int(math.ceil(px / 2 + 1)))
    nt.links.new(idm.outputs[0], grow.inputs[0])
    sa = nt.nodes.new('CompositorNodeSetAlpha'); sa.mode = 'APPLY'
    fsout = hk.outputs['Freestyle']
    nt.links.new(fsout, sa.inputs['Image'])
    sep = nt.nodes.new('CompositorNodeSeparateColor'); nt.links.new(fsout, sep.inputs[0])
    mul = nt.nodes.new('CompositorNodeMath'); mul.operation = 'MULTIPLY'
    nt.links.new(sep.outputs['Alpha'], mul.inputs[0]); nt.links.new(grow.outputs[0], mul.inputs[1])
    nt.links.new(mul.outputs[0], sa.inputs['Alpha'])
    ao = nt.nodes.new('CompositorNodeAlphaOver'); ao.name = 'C16_hatink_over'
    nt.links.new(src, ao.inputs[1]); nt.links.new(sa.outputs[0], ao.inputs[2]); nt.links.new(ao.outputs[0], comp.inputs[0])
    return hl
