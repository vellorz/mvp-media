# Freestyle off (hatink line art took ~4.5 min/frame on one CPU core; the Dec 8 pilot rendered without it). Saves in place.
# FIX Dec 9: a disabled hatink layer feeds WHITE into C16_hatink_over (alpha = character mask) -> blank white characters.
# So the overlay node is bypassed too (passes the main image through).
import bpy
for sc in bpy.data.scenes:
    sc.render.use_freestyle = False
    for v in sc.view_layers:
        if v.name == 'hatink': v.use = False
    if sc.use_nodes:
        nt=sc.node_tree; ov=nt.nodes.get('C16_hatink_over')
        if ov and ov.outputs[0].links:
            src=[l.from_socket for l in ov.inputs[1].links]   # main image (ink_col.001)
            dst=[l.to_socket for l in ov.outputs[0].links]
            if src:
                for d in dst: nt.links.new(src[0], d)
                print('NOFS bypass C16_hatink_over ->', [d.node.name for d in dst])
# INKRING (Dec 11, faces thread v7 QA: double outline = compositor ring dilated 5 px + shifted, outside the bean cards' own drawn
# outline, with a 1 px light seam between). Rick = ONE clean line. Ring dilate 0 + shift 0 -> the card outline alone (cloud A/B S12 f840).
import os as _os
if _os.environ.get('INKRING', '1') != '0':
    for sc in bpy.data.scenes:
        if not sc.use_nodes: continue
        for nd in sc.node_tree.nodes:
            if nd.name.startswith('ink_dil') and hasattr(nd, 'distance'): nd.distance = 0
            if nd.name.startswith('ink_tr'):
                for i in nd.inputs:
                    if i.name in ('X', 'Y'): i.default_value = 0
    print('INKRING single line (ink_dil 0, ink_tr 0)')
print('NOFS_OK', [(s.name, s.render.use_freestyle) for s in bpy.data.scenes]); bpy.ops.wm.save_mainfile()
