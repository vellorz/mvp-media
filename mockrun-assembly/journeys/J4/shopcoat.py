"""shopcoat.py: IN shopcoat.py OUT - the shop man's coat drawings from the shared kit (env COATS = kit_lisbon/bodycards), as in S18, S19, S25."""
import bpy, os, sys
out = sys.argv[sys.argv.index('--') + 1]; n = 0; miss = set()
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    for s in o.material_slots:
        if not (s.material and s.material.use_nodes): continue
        for t in s.material.node_tree.nodes:
            if t.type != 'TEX_IMAGE' or not t.image or t.image.name.startswith('lis_'): continue
            b = os.path.basename(t.image.filepath.replace('\\', '/'))
            if not b.startswith('shopman_btop'): continue
            p = os.path.join(os.environ['COATS'], b)
            if not os.path.exists(p): miss.add(b); continue
            im = bpy.data.images.get('lis_' + b)
            if im is None: im = bpy.data.images.load(p); im.name = 'lis_' + b; im.pack()
            t.image = im; n += 1
print('SHOPCOAT_OK', n, 'missing', sorted(miss)); bpy.ops.wm.save_as_mainfile(filepath=out)
