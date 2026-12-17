"""nogloss.py - Dec 17 (owner card 01:05Z "Yes, remove the streak"): swap the body-card images of a BUILT blend
from bodycards16b (painted bean16 gloss streak) to bodycards16c (BEAN16GLOSS=0; same names, only torso cards differ).
  blender -b X.blend -P nogloss.py [-- SAVE]    env NG_DIR=<abs path to render-test/rvk3/bodycards16c>
Matches every image by file name; replaces pixels from NG_DIR when the file exists there, keeps it packed. Idempotent."""
import bpy, os, sys
D = os.environ.get('NG_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../render-test/rvk3/bodycards16c'))
D = os.path.abspath(D)
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
names = set(os.listdir(D)); n = 0
for im in bpy.data.images:
    fn = os.path.basename(im.filepath_raw or im.filepath or im.name)
    if fn not in names or 'bodycards16' not in (im.filepath_raw or ''): continue
    src = bpy.data.images.load(os.path.join(D, fn), check_existing=False)
    if tuple(src.size) != tuple(im.size): im.scale(*src.size)
    im.pixels.foreach_set(src.pixels[:]); im.pack(); bpy.data.images.remove(src); n += 1
print('NOGLOSS images swapped', n, 'from', D)
if 'SAVE' in argv or os.environ.get('NG_SAVE') == '1': bpy.ops.wm.save_mainfile(); print('NOGLOSS saved')
