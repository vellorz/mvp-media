# Cloud handoff (owner Dec 16 05:17Z: free the PC now, continue in the cloud). Makes a self-contained copy of a PC blend:
# linked library data made local, every external image/font/sound packed, compressed save, then split into 95 MB parts + sha256.
#   blender -b X.blend -P pack7.py -- OUTDIR NAME      -> OUTDIR/NAME.blend.partNN + NAME.sha256 + NAME.report.txt
import bpy, sys, os, hashlib
a = sys.argv[sys.argv.index('--') + 1:]; OUT, NAME = a[0], a[1]; os.makedirs(OUT, exist_ok=True)
libs = [l.filepath for l in bpy.data.libraries]
n_local = 0
for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.node_groups, bpy.data.images,
             bpy.data.textures, bpy.data.collections, bpy.data.actions, bpy.data.armatures, bpy.data.fonts, bpy.data.worlds, bpy.data.lights):
    for i in list(coll):
        if i.library:
            try: i.make_local(); n_local += 1
            except Exception as e: print('MAKELOCAL_FAIL', i.name, e, flush=True)
missing = []
for im in bpy.data.images:
    if im.source in ('FILE', 'TILED') and not im.packed_file and im.filepath:
        p = bpy.path.abspath(im.filepath)
        if not os.path.exists(p): missing.append(p)
try: bpy.ops.file.pack_all()
except Exception as e: print('PACKALL_ERR', e, flush=True)
seq = [im.name for im in bpy.data.images if im.source in ('SEQUENCE', 'MOVIE')]
tmp = os.path.join(OUT, NAME + '.blend')
bpy.ops.wm.save_as_mainfile(filepath=tmp, compress=True, copy=True)
h = hashlib.sha256(); parts = []
with open(tmp, 'rb') as f:
    i = 0
    while True:
        b = f.read(95 * 1024 * 1024)
        if not b: break
        h.update(b); pn = os.path.join(OUT, '%s.blend.part%02d' % (NAME, i)); open(pn, 'wb').write(b); parts.append(pn); i += 1
os.remove(tmp)
open(os.path.join(OUT, NAME + '.sha256'), 'w').write(h.hexdigest() + '  ' + NAME + '.blend\n')
rep = 'libs %s\nmade_local %d\nmissing_images %d %s\nsequence_or_movie_images %s\nparts %d\n' % (libs, n_local, len(missing), missing[:40], seq, len(parts))
open(os.path.join(OUT, NAME + '.report.txt'), 'w').write(rep); print('PACK7_OK', NAME, rep, flush=True)
