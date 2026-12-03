# lyn1 character-ID masks for the post grade (contour / rim / skin passes need per-character silhouettes), every frame pcrender renders.
# Same setup as mask_lyn.py (style frames): non-character meshes are holdouts, 1 spp, box filter, Raw view; PNG R = Object Index
# (20+3k limbs, 21+3k torso, 22+3k head for the k-th character root of the shot, sorted by name), A = card alpha. ids.json maps shot -> {k+1: name}.
# blender.exe -b --threads 8 lyn.blend --python pcmask.py -- OUTDIR [shot ...]
import bpy, sys, os, json, time
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; only = a[1:]; os.makedirs(out, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import speed_lyn
pr = speed_lyn.gpu_only(); speed_lyn.speed(); bpy.context.scene.render.use_persistent_data = False   # holdout/pass-index edits per shot
# Dec 3 PC test: the whole film's cards/textures (9.8 GB) overflow the 3070's 8 GB. Each shot now renders in its OWN Blender process,
# which first drops every object hidden for that shot and purges unused images (speed_lyn.shot_only; cloud test S05b: peak 4.17 -> 1.71 GB,
# pixels identical). Run with no shot names and this script starts one child Blender per shot in order (resume-safe).
SH = json.loads(bpy.context.scene['shots'])
if len(only) != 1:
    import subprocess
    for n in (only or list(SH.keys())):
        r = subprocess.run([bpy.app.binary_path, '-b', '--threads', '8', bpy.data.filepath, '--python', os.path.abspath(__file__), '--', out, n])
        if r.returncode != 0: print('SHOT_FAILED', n, r.returncode, flush=True); sys.exit(1)
    print('MASK_ALL_DONE', flush=True); sys.exit(0)
_f0, _f1 = SH[only[0]]; bpy.context.scene.camera = bpy.data.objects['cam_' + only[0]]
speed_lyn.shot_only(_f0 - 3, _f1 + 2)
sc = bpy.context.scene; sc.cycles.device = 'GPU'; sc.render.resolution_percentage = 50; sc.cycles.samples = 1; sc.render.film_transparent = True
sc.cycles.use_denoising = False; sc.cycles.pixel_filter_type = 'BOX'; sc.cycles.filter_width = 0.01
sc.view_settings.view_transform = 'Raw'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0; sc.view_settings.gamma = 1
chr_ = set()
for c in bpy.data.collections:
    if c.name.startswith('CHR_'): chr_ |= {o.name for o in c.all_objects}
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name not in chr_: o.is_holdout = True
vl = bpy.context.view_layer; vl.use_pass_object_index = True
sc.use_nodes = True; nt = sc.node_tree; nt.nodes.clear()
rl = nt.nodes.new('CompositorNodeRLayers'); dv = nt.nodes.new('CompositorNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = 255.0
sa = nt.nodes.new('CompositorNodeSetAlpha'); co = nt.nodes.new('CompositorNodeComposite'); co.use_alpha = True
nt.links.new(rl.outputs['IndexOB'], dv.inputs[0]); nt.links.new(dv.outputs[0], sa.inputs['Image']); nt.links.new(rl.outputs['Alpha'], sa.inputs['Alpha'])
nt.links.new(sa.outputs[0], co.inputs['Image'])
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '8'; sc.render.dither_intensity = 0
SH = json.loads(sc['shots']); order = only or list(SH.keys()); EXT_END = {'S04': 3, 'S19': 3, 'S22': 3}; EXT_START = {'S05': 3, 'S20': 3, 'S23': 3}
sc.render.use_overwrite = False; sc.render.use_placeholder = True
IDS = json.load(open(f'{out}/ids.json')) if os.path.exists(f'{out}/ids.json') else {}
for n in order:
    col = bpy.data.collections.get('CHR_' + n); ids = {}
    roots = sorted([o for o in (col.objects if col else []) if o.type == 'EMPTY' and o.parent is None and o.name.startswith(n + '_')], key=lambda o: o.name)
    for o in bpy.data.objects:
        if hasattr(o, 'pass_index'): o.pass_index = 0
    for i, r in enumerate(roots):
        for k in r.children_recursive:
            nm = k.name; part = 1 if (nm.endswith('_body') or '_btop' in nm or '_bodyw' in nm) else (2 if ('_head' in nm or '_d_' in nm or 'hair' in nm or 'hat' in nm) else 0)
            k.pass_index = 20 + 3 * i + part
        ids[i + 1] = r.name.split('_', 1)[1]
    IDS[n] = ids; json.dump(IDS, open(f'{out}/ids.json', 'w'), indent=1)
    f0, f1 = SH[n]; f0 -= EXT_START.get(n, 0); f1 = f1 - 1 + EXT_END.get(n, 0)
    sc.camera = bpy.data.objects['cam_' + n]; sc.frame_start = f0; sc.frame_end = f1
    os.makedirs(f'{out}/{n}', exist_ok=True); sc.render.filepath = f'{out}/{n}/m_'; t = time.time()
    bpy.ops.render.render(animation=True); print('MASK_DONE', n, f0, f1, round(time.time() - t, 1), flush=True)
print('CHILD_DONE', only[0], flush=True)
