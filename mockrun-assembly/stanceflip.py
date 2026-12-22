"""stanceflip.py: run right after C's bl_stance. A figure whose leg card is mirrored (negative x scale) shows "faceR" toes pointing LEFT.
Swaps faceR <-> faceL on those cards (same stance, same hips).   env CHARFIX, BODYDIRS   bpyrun.py -- X.blend stanceflip.py"""
import bpy, os, re, sys, tempfile
sys.path.insert(0, os.environ.get('CHARFIX', '/home/user/w/8lsacm/charfix')); import stancecards as SC
D = os.environ['BODYDIRS'].split(':'); n = 0; T = tempfile.mkdtemp()
for o in list(bpy.data.objects):
    if '_body_blegs' not in o.name: continue
    for s in o.material_slots:
        for x in (s.material.node_tree.nodes if s.material and s.material.use_nodes else ()):
            m = re.fullmatch(r'(\w+?)_blegsS(\w+?)face([RL])\.png', x.image.name) if x.type == 'TEX_IMAGE' and x.image else None
            if not m or o.matrix_basis.to_scale().x * o.matrix_basis.determinant() == 0: continue
            if o.scale.x > 0 or o.get('stance_flip'): continue
            k, legs, fc = m.groups(); f2 = 'L' if fc == 'R' else 'R'; src = next(os.path.join(d, k + '_blegs.png') for d in D if os.path.exists(os.path.join(d, k + '_blegs.png')))
            nm = f'{k}_blegsS{legs}face{f2}_mirrored.png'; im = bpy.data.images.get(nm)
            if not im:
                p = os.path.join(T, nm); SC.save(p, SC.draw(SC.spec(src), SC.STANCES[legs], f2)); im = bpy.data.images.load(p); im.name = nm; im.pack()
            im.alpha_mode = x.image.alpha_mode; im.colorspace_settings.name = x.image.colorspace_settings.name; x.image = im; o['stance_flip'] = 1; n += 1
print('STANCEFLIP_OK', n, 'cards'); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
