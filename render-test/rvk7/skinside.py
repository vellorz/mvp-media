# skinside (v10): lightside.sides() -> skinpass.apply(sides=...) in one Blender run, so the skin shade lands on the same side as
# inkshadow's auto heavy line (faces AU.27). env C16 (dir holding gap-audit/kit/face2), SK_* as skinpass.
#   blender -b X.blend -P skinside.py -- X.blend
import bpy, sys, os
K = os.path.join(os.environ['C16'], 'gap-audit', 'kit', 'face2')
sys.path.insert(0, K); sys.path.insert(0, os.path.join(K, 'skin'))
import lightside, skinpass
s = lightside.sides(); print('LIGHTSIDE', ','.join('%s:%+d' % kv for kv in sorted(s.items())), flush=True)
skinpass.apply(sides={k: float(v) for k, v in s.items()})
a = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('SKINSIDE_OK', a[0])
