"""reoutfit.py: gives one queue person another costume of queuecast.py on a finished blend (torso pictures only).
  CARDPY=python-with-cv2 python bpyrun.py -- X.blend reoutfit.py OUT.blend CHARFIX_DIR BODYDIR OLDCOSTUME NEWCOSTUME
First use: the mustard coat over a red waistcoat on the round body read as a hot dog."""
import bpy, sys, os, json, subprocess, tempfile
out, cf, bd, old, new = sys.argv[sys.argv.index('--') + 1:][:5]; tmp = tempfile.mkdtemp(); jobs = []
ims = [i for i in bpy.data.images if i.name.startswith(f'q_{old}_btop')]
for i in ims: tail = i.name[len(f'q_{old}_btop'):].split('.png')[0] + '.png'; jobs.append(['crowd1_btop' + tail, new, f'q_{new}_btop' + tail])
json.dump(jobs, open(tmp + '/j.json', 'w')); subprocess.run([os.environ['CARDPY'], cf + '/queuecast.py', bd, tmp, tmp + '/j.json'], check=True)
for i, j in zip(ims, jobs): n = bpy.data.images.load(f'{tmp}/{j[2]}'); n.name = j[2]; n.pack(); n.alpha_mode = i.alpha_mode; n.colorspace_settings.name = i.colorspace_settings.name; i.user_remap(n); bpy.data.images.remove(i)
for o in bpy.data.objects:
    if o.get('costume') == old: o['costume'] = new
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); print('REOUTFIT_OK' if ims else 'REOUTFIT_FAIL', len(ims), old, '->', new)
