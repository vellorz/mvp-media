# post-pass: set the compositor character ink ring colour on a built blend (same value as scene_rvk4 CINK_RGB)
import bpy, os
sc = bpy.context.scene; lin = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
col = (*[lin(int(v) / 255) for v in os.environ.get('CINK_RGB', '45,28,37').split(',')], 1.0); n = 0
for nd in sc.node_tree.nodes:
    if nd.type == 'MIX_RGB' and nd.blend_type == 'MIX' and (nd.name == 'ink_col' or abs(nd.inputs[2].default_value[0] - 0.027) < 0.002 and abs(nd.inputs[2].default_value[2] - 0.036) < 0.002):
        nd.name = 'ink_col'; nd.inputs[2].default_value = col; n += 1
print('CINK_OK', n, col); bpy.ops.wm.save_mainfile()
