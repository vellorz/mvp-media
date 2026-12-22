"""embed_inputs.py: put the contacts list and the camera plan inside a finished blend, so the queue's checks can use them.
  blender -b X.blend -P embed_inputs.py -- CONTACTS.json [PLAN.json]      (saves X.blend; run it last, before pushing)"""
import bpy, json, sys
a = sys.argv[sys.argv.index('--') + 1:]
for key, p in zip(('gate_contacts', 'gate_plan'), a): bpy.context.scene[key] = json.dumps(json.load(open(p)), separators=(',', ':'))
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('EMBED ok', [k for k in ('gate_contacts', 'gate_plan') if bpy.context.scene.get(k)])
