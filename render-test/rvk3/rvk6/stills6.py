# research stills (not a video render): verb-pose frames of rvk6q at 540x960
import bpy, json, sys
sc = bpy.context.scene; out = sys.argv[sys.argv.index('--') + 1]; frames = [int(x) for x in sys.argv[sys.argv.index('--') + 2].split(',')]
SH = json.loads(sc['shots']); mk = sorted([(m.frame, m.camera) for m in sc.timeline_markers if m.camera], key=lambda x: x[0])
print('MARKERS', len(mk))
r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 540, 960, 100; sc.cycles.samples = 24; sc.cycles.use_denoising = True
for n in sc.node_tree.nodes if sc.node_tree else []:
    if n.type == 'OUTPUT_FILE': n.mute = True
for f in frames:
    sc.frame_set(f)
    n = max([k for k, v in SH.items() if v[0] <= f], key=lambda k: SH[k][0]); sc.camera = bpy.data.objects['cam_' + n]
    r.filepath = f'{out}/v6_{f:04d}.png'; bpy.ops.render.render(write_still=True); print('STILL', f, sc.camera.name)
