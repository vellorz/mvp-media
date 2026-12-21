"""linkfix.py (track B, Dec 21): light-link collections must not mix EXCLUDE and INCLUDE.
  bpyrun.py -- X.blend linkfix.py [--fix OUT.blend]
One INCLUDE member in an exclude-only receiver (LL_chr_cards) makes Blender light ONLY that member: the sun and shop glow drop off the
whole set. Happens when a late step links new objects (armcap.py's round arm ends) into every collection of its parent object."""
import bpy, sys
fix = sys.argv[sys.argv.index('--fix') + 1] if '--fix' in sys.argv else None
cols = {c for o in bpy.data.objects if o.type == 'LIGHT' for c in (o.light_linking.receiver_collection, o.light_linking.blocker_collection) if c}
bad = 0
for c in cols:
    st = [m.light_linking for m in c.collection_objects] + [m.light_linking for m in c.collection_children]
    ex = [m for m in st if m.link_state == 'EXCLUDE']; inc = [m for m in st if m.link_state == 'INCLUDE']
    if len(ex) > len(inc) > 0:
        bad += len(inc); print('LINKFIX mixed', c.name, 'exclude', len(ex), 'include', len(inc))
        if fix:
            for m in inc: m.link_state = 'EXCLUDE'
print('LINKCHECK', 'PASS' if not bad else ('FIXED' if fix else 'FAIL'), 'stray members', bad, 'collections', len(cols))
if fix: bpy.ops.wm.save_as_mainfile(filepath=fix)
