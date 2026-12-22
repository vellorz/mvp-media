"""orphancheck.py (track M, Dec 22): a part of a prop that stays in the picture after the prop itself is hidden. Found on the monk's tray: the tray of the last
scene was hidden, its four rims were not, so an empty frame floated next to the new tray and next to the SOLD board.
  ORPHAN  a mesh is drawn on frames where the mesh it is parented to is hidden
--fix copies the parent's hide keys to such a part, only where the part has no hide keys of its own (parts with own keys are listed for the builder).
  python bpyrun.py -- X.blend orphancheck.py [--fix OUT.blend]        prints ORPHANS OK / FAIL
"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; FIX = a[a.index('--fix') + 1] if '--fix' in a else None; O = bpy.data.objects; sc = bpy.context.scene; FR = range(sc.frame_start, sc.frame_end + 1)
def curve(o): ad = o.animation_data; return ad.action.fcurves.find('hide_render') if ad and ad.action else None
def on(o):
    k = curve(o); return {f for f in FR if k.evaluate(f) < .5} if k and len(k.keyframe_points) else set() if o.hide_render else set(FR)
def depth(o): return 1 + depth(o.parent) if o.parent else 0
SKIP = ('_SHW', '_shw', '_ink'); bad = {}; fixed = 0
for o in sorted(O, key=depth):                 # parents first, so a fix runs down a chain
    p = o.parent
    if o.type != 'MESH' or not p or p.type != 'MESH' or o.name.endswith(SKIP) or not o.users_collection: continue
    if max(abs(v) for v in o.dimensions) < 1e-4: continue
    x = on(o) - on(p)
    if not x: continue
    k = curve(o); own = k and len(k.keyframe_points); bad[o.name] = (p.name, sorted(x), bool(own))
    if FIX and not own and curve(p):
        ad = o.animation_data or o.animation_data_create(); ad.action = ad.action or bpy.data.actions.new(o.name + 'Action'); n = ad.action.fcurves.find('hide_render') or ad.action.fcurves.new('hide_render')
        for q in curve(p).keyframe_points: n.keyframe_points.insert(q.co.x, q.co.y, options={'FAST'}).interpolation = 'CONSTANT'
        n.update(); fixed += 1
    elif FIX and not own and p.hide_render: o.hide_render = True; fixed += 1
for n, (p, x, own) in bad.items(): print('   ORPHAN', n, 'drawn while', p, 'is hidden,', len(x), 'frames f%d-%d' % (x[0], x[-1]), '(own hide keys)' if own else '')
print('ORPHANS', 'FAIL' if bad else 'OK', len(bad), 'parts', ('%d fixed' % fixed) if FIX else '')
if FIX: bpy.ops.wm.save_as_mainfile(filepath=FIX)
