# research still: compositor ink ring colour + scaled px test (no video render)
import bpy, json, sys, os
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; f = int(a[1]); cols = [tuple(int(v) for v in c.split(',')) for c in a[2:]]
sc = bpy.context.scene; SH = json.loads(sc['shots']); r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 540, 960, 100; sc.cycles.samples = 24; sc.cycles.use_denoising = True
NT = sc.node_tree; INK = json.loads(sc['inkside']); IPX = json.loads(sc['inkpx']); S = 540 / 1440
if NT.animation_data: NT.animation_data_clear()
sc.frame_set(f); n = max([k for k, v in SH.items() if v[0] <= f], key=lambda k: SH[k][0]); sc.camera = bpy.data.objects['cam_' + n]
for k, v in IPX.items():
    nd = NT.nodes.get(k)
    if nd is None: continue
    sg = INK.get(n, 1) * (-1 if k.endswith('10') else 1)
    if k in ('ink_tr', 'key_tr', 'ink_tr10', 'key_tr10'): nd.inputs['X'].default_value = sg * v * S
    else: nd.distance = int(round(v * S)) or (1 if v > 0 else -1)
for nd in NT.nodes:
    if nd.type == 'OUTPUT_FILE': nd.mute = True
inkc = [nd for nd in NT.nodes if nd.type == 'MIX_RGB' and nd.blend_type == 'MIX' and abs(nd.inputs[2].default_value[0] - 0.027) < 0.002][0]
ring = [nd for nd in NT.nodes if nd.type == 'BLUR' and nd.inputs['Image'].links and nd.inputs['Image'].links[0].from_node.type == 'MATH' and nd.outputs[0].links and nd.outputs[0].links[0].to_node == inkc][0]
fo = NT.nodes.new('CompositorNodeOutputFile'); fo.base_path = out; fo.format.file_format = 'PNG'; fo.format.color_mode = 'BW'; fo.file_slots[0].path = 'ringmask_'
NT.links.new(ring.outputs[0], fo.inputs[0])
lin = lambda c: ((c / 255) / 12.92) if c / 255 <= 0.04045 else ((c / 255 + 0.055) / 1.055) ** 2.4
for i, c in enumerate(cols):
    inkc.inputs[2].default_value = (*[lin(x) for x in c], 1.0)
    r.filepath = f'{out}/ink_{f}_{c[0]}_{c[1]}_{c[2]}.png'; bpy.ops.render.render(write_still=True); print('INKT', f, c)
    fo.mute = True
