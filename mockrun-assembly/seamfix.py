"""seamfix.py (track B, owner 22:49Z 'black seams where the white pillars meet'): pilasters, jambs and bands that share a
face plane with the wall base they sit on z-fight in Cycles (black seams). Inset every pilaster/jamb mesh 3 mm per side in
x and y about its own centre, so no face is coplanar with its neighbour; nothing visible moves more than 3 mm.
  blender -b X.blend -P seamfix.py -- OUT.blend     env SEAMPAT (regex, default _pil|_jamb|pilaster)"""
import bpy, sys, os, re
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1:][0]; P = re.compile(os.environ.get('SEAMPAT', r'_pil|_jamb|pilaster'))
n = 0
for o in bpy.data.objects:
    if o.type != 'MESH' or not P.search(o.name) or o.get('seamfix'): continue
    d = o.dimensions
    if d.x < .01 or d.y < .01: continue
    o.scale.x *= (d.x - .006) / d.x; o.scale.y *= (d.y - .006) / d.y; o['seamfix'] = 1; n += 1
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SEAMFIX_OK', n)
