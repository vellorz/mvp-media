"""legswap.py (J1): walkrig names the legs of a character's 2nd / 3rd walk wleg+1.001 / .002 and the leg tools only read wleg+1.
Swaps the names of span N with the base span, so legfix can repair that walk; run it again with the same N to swap back.
  bpyrun.py -- X.blend legswap.py N OUT.blend"""
import bpy, sys, re
N = int(next(x for x in sys.argv[1:] if x.isdigit())); OUT = sys.argv[-1]; O = bpy.data.objects; n = 0
for o in [o for o in O if re.search(r'_wleg[+-]1F?\.%03d$' % N, o.name)]:
    b = O[o.name[:-4]]; hi, lo = o.name, b.name
    o.name = '__tmp'; b.name = '__tmp2'; o.name = lo; b.name = hi; n += o.name == lo and b.name == hi
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('LEGSWAP_OK', N, n)
