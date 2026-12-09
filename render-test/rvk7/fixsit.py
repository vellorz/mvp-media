# fix for rvk7patch2 on Windows: the bodysit swap kept the stale packed card. Remap every user of the old image to a freshly loaded, packed card.
#   blender -b X.blend -P fixsit.py -- SITDIR   (saves in place)
import bpy, sys, os
D = sys.argv[sys.argv.index('--') + 1]
for k in ('guestM', 'grandma', 'womanS'):
    old = next(i for i in bpy.data.images if i.name.startswith(f'{k}_bodysit'))
    new = bpy.data.images.load(os.path.join(D, f'{k}_bodysit.png')); new.pack()
    old.user_remap(new); print('FIXSIT', k, old.name, '->', new.name, new.size[:], 'packed', bool(new.packed_file))
bpy.ops.wm.save_mainfile(); print('FIXSIT_OK')
