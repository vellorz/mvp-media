# sideface.py (J4): boyL's profile face drawings (@PR/@PL) have the ear over half the eye and a stray cheek line. Swap the pictures on those cards for
# the clean three-quarter drawing @R3 (mirrored for the left side); timings, turns and cards stay.  bpyrun.py -- X.blend sideface.py OUT.blend KITDIR boyL
import bpy, sys, os, re
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
kit, who = os.path.join(a[1], 'face2cards'), a[2]; n = fb = 0; miss = []
for im in list(bpy.data.images):
    m = re.match(re.escape(who) + r'_h_([^@]+)@(PR|PL)\.png', im.name)
    if not m or not im.users: continue
    ex, side = m.groups(); p = os.path.join(kit, f'{who}_h_{ex}@R3.png')
    if not os.path.exists(p): p = os.path.join(kit, f"{who}_h_{ex.split('+')[0]}@R3.png"); fb += 1
    if not os.path.exists(p): miss.append(im.name); continue
    src = bpy.data.images.load(p, check_existing=False); w, h = src.size; assert (w, h) == tuple(im.size), (im.name, w, h, tuple(im.size))
    import numpy as np
    px = np.empty(w * h * 4, np.float32); src.pixels.foreach_get(px); px = px.reshape(h, w, 4)
    if side == 'PL': px = px[:, ::-1]
    new = bpy.data.images.new(im.name.replace('@' + side, '@R3' if side == 'PR' else '@L3'), w, h, alpha=True); new.alpha_mode = im.alpha_mode; new.colorspace_settings.name = im.colorspace_settings.name
    new.pixels.foreach_set(np.ascontiguousarray(px).ravel()); new.pack(); im.user_remap(new); bpy.data.images.remove(src); n += 1
print('SIDEFACE', who, 'swapped', n, 'expression variant missing, plain one used', fb, 'missing', miss)
bpy.ops.wm.save_as_mainfile(filepath=a[0])
