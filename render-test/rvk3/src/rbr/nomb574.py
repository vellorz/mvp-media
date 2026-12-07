# rule 574 (clean face swaps, owner-approved): character cards never motion-blur (Rick never smears faces; G118 found
# dithered double faces on swap frames in rvk4c). Camera/set blur stays for whips. Post-pass: blender -b in.blend --python nomb574.py -- out.blend
import bpy, sys
OUT = sys.argv[sys.argv.index('--') + 1]
roots = {o.name[:-3] for o in bpy.data.objects if o.name.endswith('_hp')}
n = 0
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    if o.get('chr') or any(o.name.startswith(r + '_') or o.name == r for r in roots):
        if o.cycles.use_motion_blur: o.cycles.use_motion_blur = False; n += 1
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('NOMB574_OK', n)
