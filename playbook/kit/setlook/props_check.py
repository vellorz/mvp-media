"""props_check.py: does anything cut through anything while the parts move?  python(bpy) props_check.py
Every key, lock, lid and door pose is tested with the exact meshes (BVH overlap); exits 1 on any hit."""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Matrix
from mathutils.bvhtree import BVHTree
bpy.ops.wm.read_factory_settings(use_empty=True)
import rick_props as P
bad = 0; dg = lambda: bpy.context.evaluated_depsgraph_get()
def tree(o): return BVHTree.FromPolygons([o.matrix_world @ v.co for v in o.data.vertices], [p.vertices[:] for p in o.data.polygons])
def under(o): return [x for x in P._tree(o) if x.type == 'MESH']
def test(tag, move, fixed, poses):
    """poses: list of (label, function that sets the pose)"""
    global bad; hits = []
    for lb, fn in poses:
        fn(); bpy.context.view_layer.update(); A = [(o.name, tree(o)) for o in move]; B = [(o.name, tree(o)) for o in fixed]
        hits += [(lb, a, b, len(h)) for a, ta in A for b, tb in B for h in [ta.overlap(tb)] if h]
    bad += len(hits); print('%-34s %3d poses  %s' % (tag, len(poses), 'CLEAR' if not hits else 'HITS %s' % sorted({(h[1], h[2], h[0]) for h in hits})[:8]))
S = lambda o, **k: (lambda: [getattr(o, a).__setitem__(i, v) for (a, i), v in k['v'].items()])
# gate key
g = P.gate_lock(Matrix.Identity(4)); k = g['key']; km = under(k); fx = [o for o in under(g['root']) if o not in km]
def gk(out, roll): k.location.y = P.KEY_SEAT - out; k.rotation_euler = (math.pi / 2, math.pi / 2 + roll, 0)
test('gate key slides in (bit down)', km, fx, [('out %.3f' % u, lambda u=u: gk(u, 0)) for u in [i * .004 for i in range(26)]])
test('gate key turns while seated', km, fx, [('roll %d' % a, lambda a=a: gk(0, math.radians(a))) for a in range(-180, 181, 5)])
gk(.03, math.pi / 2); bpy.context.view_layer.update()
blocked = any(tree(a).overlap(tree(b)) for a in km for b in fx); print('  the slot stops a turned key:', 'YES' if blocked else 'NO'); bad += not blocked
for o in P._tree(g['root']): bpy.data.objects.remove(o)
# box
b = P.strong_box(Matrix.Identity(4)); L, H, W, B, K = b['lid_pv'], b['hasp_pv'], b['lock_swing'], b['lock_body'], b['key']
km = under(K); lk = [o for o in under(W) if o not in km]; body = [o for o in under(B) if o not in km]; sh = [b['shackle']]; hs = under(H); lid = [o for o in under(L) if o not in hs]
box = [o for o in under(b['root']) if o not in km + lk + hs + lid]
def bx(lidr=0, hasp=0, swing=0, op=0, turn=0, kz=0, kr=0):
    L.rotation_euler.x = lidr; H.rotation_euler.x = hasp; W.rotation_euler.x = swing; B.location.z = op; B.rotation_euler.z = turn; K.location.z = kz; K.rotation_euler.z = kr
A = lambda n, a, c: [a + (c - a) * i / n for i in range(n + 1)]
bx(); test('padlock key slides in', km, body + sh, [('kz %.3f' % u, lambda u=u: bx(kz=u)) for u in A(20, 0, .05)])
test('padlock key turns', km, body + sh, [('kr %.2f' % u, lambda u=u: bx(kr=u)) for u in A(24, 0, 1.5708)])
test('padlock pushed shut', body + km, sh, [('open %.3f' % u, lambda u=u: bx(op=u)) for u in A(12, -.018, 0)])
test('open padlock swings on long leg', body + km, sh, [('turn %.2f' % u, lambda u=u: bx(op=-.018, turn=u)) for u in A(12, 0, 1.2)])
test('locked padlock tips up', lk + km, box + hs + lid, [('swing %.2f' % u, lambda u=u: bx(swing=u)) for u in A(18, -.9, 0)])
test('hasp drops over the staple', hs, box, [('hasp %.2f' % u, lambda u=u: bx(hasp=u)) for u in A(24, -1.5, 0)])
test('lid opens, hasp lifted', lid + hs, box, [('lid %.2f' % u, lambda u=u: bx(lidr=u, hasp=-.6)) for u in A(24, -1.92, 0)])
bx(); bpy.context.view_layer.update(); bx(lidr=-.05); bpy.context.view_layer.update()
held = any(tree(x).overlap(tree(y)) for x in hs for y in sh + [b['staple']]); print('  the lock holds the lid shut:', 'YES' if held else 'NO'); bad += not held
for o in P._tree(b['root']): bpy.data.objects.remove(o)
d = P.oven_door(Matrix.Identity(4)); wall = P._box('wall', (-.32, .014, -.03), (.32, .05, .5), P.iron(), None, 0); bpy.context.view_layer.update()
test('oven door opens', under(d['pivot']), [wall], [('open %.2f' % u, lambda u=u: d['pivot'].rotation_euler.__setitem__(0, u)) for u in A(20, 0, 1.3)])
print('RESULT', 'PASS' if not bad else 'FAIL %d' % bad); sys.stdout.flush(); os._exit(1 if bad else 0)
