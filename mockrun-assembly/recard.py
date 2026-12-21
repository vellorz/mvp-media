"""recard.py (track B): swap packed card images for newer drawings with the same file name.
  bpyrun.py -- X.blend recard.py OUT.blend DIR [DIR ...]     (first DIR that holds the name wins)
Refuses a card whose pixel size changed (the plane would stretch); prints every swap, and names not found."""
import bpy, sys, os, hashlib
a = sys.argv[1:]; i = max(k for k, x in enumerate(a) if x.endswith('.blend')); OUT, DIRS = a[i], a[i + 1:]
idx = {}
for d in reversed(DIRS):
    for r, _, fs in os.walk(d):
        for f in fs:
            if f.lower().endswith('.png'): idx[f] = os.path.join(r, f)
md = lambda b: hashlib.md5(b).hexdigest(); n = same = size = 0; miss = []
for im in bpy.data.images:
    nm = os.path.basename(im.filepath.replace('\\', '/')) or im.name
    if not nm.lower().endswith('.png'): continue
    if nm not in idx: miss.append(nm); continue
    new = open(idx[nm], 'rb').read()
    if im.packed_file and md(bytes(im.packed_file.data)) == md(new): same += 1; continue
    t = bpy.data.images.load(idx[nm], check_existing=False); ok = tuple(t.size) == tuple(im.size); s = (tuple(im.size), tuple(t.size)); bpy.data.images.remove(t)
    if not ok: size += 1; print('RECARD SIZE CHANGED, kept old', nm, *s); continue
    im.unpack(method='REMOVE') if im.packed_file else None
    im.filepath = idx[nm]; im.reload(); im.pack(); n += 1
print('RECARD swapped', n, 'same', same, 'size_changed', size, 'not in dirs', len(miss), miss[:8])
bpy.ops.wm.save_as_mainfile(filepath=OUT)
