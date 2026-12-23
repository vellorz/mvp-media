"""cardrefresh.py (track M): reload every packed character card image in a built blend from the CURRENT kit folders, so a build made
before a card fix (C: hip tabs removed, feet v2, leg strokes .062 HW) picks the fix up without a rebuild. Matches by file name.
  python bpyrun.py -- X.blend cardrefresh.py OUT.blend KITDIR [KITDIR ...]"""
import bpy, sys, os
a = sys.argv[sys.argv.index('--') + 1:]; OUT, KITS = a[0], a[1:]
idx = {}
for k in KITS:
    for root, _, fs in os.walk(k):
        for f in fs:
            if f.endswith('.png'): idx.setdefault(f, os.path.join(root, f))
n = 0
for im in bpy.data.images:
    nm = os.path.basename(im.filepath) or im.name
    if nm in idx:
        src = bpy.data.images.load(idx[nm], check_existing=False)
        if tuple(src.size) == tuple(im.size):
            im.pixels[:] = src.pixels[:]; im.update(); im.pack(); n += 1
        else: print('CARDREFRESH size differs, skipped', nm, tuple(src.size), tuple(im.size))
        bpy.data.images.remove(src)
print('CARDREFRESH %d images reloaded from %s' % (n, KITS)); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('CARDREFRESH_OK', OUT)
