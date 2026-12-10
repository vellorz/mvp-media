# hatsleak (motion thread, Dec 10): hat3d_rick.post links every 3D hat to CHR_<shot> AND to a top-level HATS70 collection. Shot renders
# exclude other shots' CHR_/SHC_ collections only, so through HATS70 every shot's hats rendered in EVERY shot (S06 f360: S07
# fisherman's bowler floating in the sky). This pass excludes HATS70 in every view layer; each hat still renders through its own
# CHR_<shot>.   blender -b X.blend -P hatsleak.py -- OUT.blend     env HATSLEAK=0 off
import bpy, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]
def walk(lc):
    yield lc
    for c in lc.children: yield from walk(c)
if os.environ.get('HATSLEAK', '1') != '0':
    for sc in bpy.data.scenes:
        for vl in sc.view_layers:
            for lc in walk(vl.layer_collection):
                if lc.name.startswith('HATS'): lc.exclude = True; print('HATSLEAK excluded', lc.name, 'in', vl.name)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('HATSLEAK_OK', OUT)
