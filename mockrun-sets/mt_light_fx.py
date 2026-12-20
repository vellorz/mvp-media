"""mt_light_fx: track S pass on an assembled shot blend: rule 723 light pass + fxplan event FX (footfall puffs from the
walk-card swaps, knock dust from contacts.json). blender -b IN.blend -P mt_light_fx.py -- OUT.blend CONTACTS.json [walker_root ...]"""
import bpy, sys, os, json, mathutils
HERE = os.path.dirname(os.path.abspath(globals().get('__file__', '/home/user/mvp-media/mockrun-sets/x')))
sys.path.insert(0, HERE)
import envfx
a = sys.argv[sys.argv.index('--') + 1:]
out, contacts = a[0], json.load(open(a[1]))
walkers = a[2:] or ['S06_monk']
sc = bpy.context.scene
exec(open(os.path.join(HERE, 'lightonchar_pass.py')).read())
coll = bpy.data.collections.get('FX_EVENTS') or bpy.data.collections.new('FX_EVENTS')
if coll.name not in sc.collection.children: sc.collection.children.link(coll)
n = 0
def lowest(objs):
    pts = [o.matrix_world @ mathutils.Vector(c) for o in objs for c in o.bound_box]
    p = min(pts, key=lambda v: v.z); return p
for w in walkers:
    root = bpy.data.objects.get(w)
    if root is None: continue
    legs = [o for o in root.children_recursive if o.type == 'MESH' and 'blegs' in o.name and not o.name.endswith('_SHW')]
    prev = None
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f)
        vis = sorted(o.name for o in legs if not o.hide_render)
        if prev is not None and vis != prev and any('wk' in v for v in vis):
            p = lowest([o for o in legs if not o.hide_render]); p.z = max(p.z, 0.0) + 0.01
            envfx.burst(f'fx_step_{w}_{f}', tuple(p), f, dur=0.7, count=6, speed=0.5, r0=0.03, r1=0.13, up=0.15, seed=f, coll=coll, alpha=0.45)
            n += 1
        prev = vis
for c in contacts:
    if c.get('kind') != 'knock': continue
    f = c['grab']; sc.frame_set(f)
    hand = [o for o in bpy.data.objects if o.name.startswith(c['char'] + '_' + c['hand']) and o.type == 'MESH' and not o.hide_render and not o.name.endswith('_SHW')]
    if not hand: continue
    p = sum((o.matrix_world.translation for o in hand), mathutils.Vector()) / len(hand)
    envfx.burst(f'fx_knock_{f}', tuple(p), f, dur=0.6, count=8, speed=0.35, r0=0.02, r1=0.09, up=0.1, seed=f, coll=coll, alpha=0.4, flat=False)
    n += 1
sc['fx_events'] = n
print('MT_FX', n, 'events', flush=True)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print('MT_OK', out, flush=True)
