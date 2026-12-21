"""walkink.py: walkrig's legs use a bluer, darker black than the kit's standing leg card, so legs change colour when a walk stops. Same ink for both."""
import bpy, sys
n = 0
for m in bpy.data.materials:
    if m.name.startswith('walkleg_') and m.use_nodes:
        for nd in m.node_tree.nodes:
            if nd.type == 'EMISSION': nd.inputs[0].default_value = (0.028, 0.017, 0.022, 1); n += 1
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1]); print('WALKINK_OK', n)
