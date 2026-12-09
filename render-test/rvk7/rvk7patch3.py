# rvk7 patch 3: S06 bookseller back in frame (patch2 pushed him off the left edge); the crate + basket move instead
import bpy, sys
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects
for n in ('S06_bookseller', 'S06_bookseller_SHW'):
    if n in O: O[n].location.x += 0.55; O[n].location.y += 0.25
for n in [o.name for o in O if o.parent is None and (o.name.startswith('W_bookcrate') or o.name.startswith('W_basket'))]:
    O[n].location.x += 0.95; print('RVK7 moved', n)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('RVK7PATCH3_OK')
