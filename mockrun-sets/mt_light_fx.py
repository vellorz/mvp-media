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
def cam_for(f):
    ms = [m for m in sc.timeline_markers if m.camera and m.frame <= f]
    return max(ms, key=lambda m: m.frame).camera if ms else sc.camera
def lowest(objs):
    pts = [o.matrix_world @ mathutils.Vector(c) for o in objs for c in o.bound_box]
    p = min(pts, key=lambda v: v.z); return p
def ground_z(p):
    """top of the set surface under p (pavement vs street), ignoring character cards"""
    dg = bpy.context.evaluated_depsgraph_get(); o = mathutils.Vector((p.x, p.y, p.z + 1.5))
    for _ in range(6):
        hit, loc, nrm, i, ob, mx = sc.scene.ray_cast(dg, o, mathutils.Vector((0, 0, -1))) if hasattr(sc, 'scene') else sc.ray_cast(dg, o, mathutils.Vector((0, 0, -1)))
        if not hit: return max(p.z, 0.0)
        if ob and (ob.name.startswith(tuple(walkers)) or ob.name.startswith('fx_')): o = loc - mathutils.Vector((0, 0, 0.001)); continue
        return loc.z
    return max(p.z, 0.0)

def foot_pos(o, dg):
    ev = o.evaluated_get(dg)
    try:
        me = ev.to_mesh()
    except Exception:
        return None
    if me is None or not len(me.vertices): ev.to_mesh_clear(); return None
    pts = [ev.matrix_world @ v.co for v in me.vertices]; ev.to_mesh_clear()
    p = min(pts, key=lambda v: v.z)
    return p
for w in walkers:
    root = bpy.data.objects.get(w)
    if root is None: continue
    # walk legs are curves <root>_wleg(+1|-1)[F]; a footfall = the foot point goes from moving to planted
    feet = [o for o in bpy.data.objects if o.name.startswith(w + '_wleg') and not o.name.endswith('F') and not o.name.endswith('_SHW')]
    for ft in feet:
        prev = None; moving = False; last = -99
        for f in range(sc.frame_start, sc.frame_end + 1):
            sc.frame_set(f)
            if ft.hide_render: prev = None; moving = False; continue
            p = foot_pos(ft, bpy.context.evaluated_depsgraph_get())
            if p is None: continue
            if prev is not None:
                sp = (p - prev).length
                if sp > 0.012: moving = True
                elif moving and sp < 0.004 and f - last >= 8:
                    q = p.copy(); q.z = ground_z(q) + 0.01
                    envfx.burst(f'fx_step_{ft.name}_{f}', tuple(q), f, dur=0.7, count=7, speed=0.18, r0=0.04, r1=0.12, up=0.12, seed=f, coll=coll, alpha=0.45, cam=cam_for(f))
                    n += 1; moving = False; last = f
            prev = p
for c in contacts:
    if c.get('kind') != 'knock': continue
    f = c['grab']; sc.frame_set(f)
    hand = [o for o in bpy.data.objects if o.name.startswith(c['char'] + '_' + c['hand']) and o.type == 'MESH' and not o.hide_render and not o.name.endswith('_SHW')]
    if not hand: continue
    p = sum((o.matrix_world.translation for o in hand), mathutils.Vector()) / len(hand)
    envfx.burst(f'fx_knock_{f}', tuple(p), f, dur=0.6, count=8, speed=0.35, r0=0.02, r1=0.09, up=0.1, seed=f, coll=coll, alpha=0.4, flat=False, cam=cam_for(f))
    n += 1
sc['fx_events'] = n
print('MT_FX', n, 'events', flush=True)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print('MT_OK', out, flush=True)
