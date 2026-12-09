import bpy, sys
OUT = sys.argv[sys.argv.index('--') + 1]
w = bpy.data.worlds['w']; N = w.node_tree.nodes
r = next(n for n in N if n.type == 'VALTORGB').color_ramp
print('RAMP before', [(round(e.position, 2), tuple(round(c, 2) for c in e.color)) for e in r.elements])
els = sorted(r.elements, key=lambda e: e.position)
els[0].color = (.62, .80, .98, 1); els[-1].color = (.10, .40, 1.0, 1)
for e in els[1:-1]:
    t = e.position; e.color = tuple(.62 + (.10 - .62) * t if i == 0 else (.80 + (.40 - .80) * t if i == 1 else .98 + (1.0 - .98) * t) for i in range(3)) + (1,)
N['Background.001'].inputs['Strength'].default_value = 0.8
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('DAYSKY_OK')
