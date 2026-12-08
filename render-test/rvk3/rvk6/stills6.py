# research stills (not a video render): verb-pose frames of rvk6q at 540x960
import bpy, json, sys
sc = bpy.context.scene; out = sys.argv[sys.argv.index('--') + 1]; frames = [int(x) for x in sys.argv[sys.argv.index('--') + 2].split(',')]
SH = json.loads(sc['shots']); mk = sorted([(m.frame, m.camera) for m in sc.timeline_markers if m.camera], key=lambda x: x[0])
print('MARKERS', len(mk))
r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 540, 960, 100; sc.cycles.samples = 24; sc.cycles.use_denoising = True
INK = json.loads(sc.get('inkside', '{}')); IPX = json.loads(sc.get('inkpx', '{}')); NT = sc.node_tree; S_ = r.resolution_x / 1440   # Dec 8: ring px are set for 1440 wide; unscaled at 540 the ring read 2.7x thick and lumpy
if NT and NT.animation_data: NT.animation_data_clear()
def setink(n):
    for k, v in IPX.items():
        nd = NT.nodes.get(k) if NT else None
        if nd is None: continue
        if k in ('ink_tr', 'key_tr', 'ink_tr10', 'key_tr10'): nd.inputs['X'].default_value = INK.get(n, 1) * (-1 if k.endswith('10') else 1) * v * S_
        else: nd.distance = int(round(v * S_)) or (1 if v > 0 else -1)
for n in sc.node_tree.nodes if sc.node_tree else []:
    if n.type == 'OUTPUT_FILE': n.mute = True
for f in frames:
    sc.frame_set(f)
    n = max([k for k, v in SH.items() if v[0] <= f], key=lambda k: SH[k][0]); sc.camera = bpy.data.objects['cam_' + n]; setink(n)
    r.filepath = f'{out}/v6_{f:04d}.png'; bpy.ops.render.render(write_still=True); print('STILL', f, sc.camera.name)
