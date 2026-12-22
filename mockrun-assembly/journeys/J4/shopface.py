"""shopface.py: IN shopface.py OUT  - the shop man's face drawings are the same as in S18/S19/S25 (C kit_lisbon, even brown
moustache), and he SAYS the quoted word: talk mouths (C lipplan timing) over his turned deadpan face. Run on fin/pre.blend.
env: KIT = kit_lisbon/face2cards, QUOTES = quotes json, LIPDIR = folder of lipplan.py"""
import bpy, os, sys, json
E = os.environ
sys.path.insert(0, E['LIPDIR']); import lipplan
O = bpy.data.objects; sc = bpy.context.scene; KIT = E['KIT']; out = sys.argv[sys.argv.index('--') + 1]
new = {}
def load(b):
    if b not in new:
        p = os.path.join(KIT, b)
        if not os.path.exists(p): new[b] = None; print('SHOPFACE no card', b); return None
        im = bpy.data.images.load(p); im.name = 'lis_' + b; im.pack(); new[b] = im
    return new[b]
def texs(o):
    for s in o.material_slots:
        if s.material and s.material.use_nodes:
            for n in s.material.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image: yield s, n
n = 0
for o in O:
    if o.type == 'MESH' and '_shopman_d_' in o.name:
        for s, t in texs(o):
            b = os.path.basename(t.image.filepath.replace('\\', '/'))
            if b.startswith('shopman_h_') and not t.image.name.startswith('lis_'):
                im = load(b)
                if im: t.image = im; n += 1
print('SHOPFACE swapped', n)
def hfc(o): return o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
def hid(o, f):
    c = hfc(o); return c.evaluate(f) > .5 if c else o.hide_render
def setkeys(o, a, b, fn):
    """hide state per frame on a..b, the rest as it was"""
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
    old = {f: hid(o, f) for f in range(sc.frame_start - 1, sc.frame_end + 2)}
    c = hfc(o)
    if c: ad.action.fcurves.remove(c)
    c = ad.action.fcurves.new('hide_render'); last = None
    for f in sorted(old):
        v = bool(fn(f)) if a <= f <= b else old[f]
        if v != last:
            k = c.keyframe_points.insert(f, float(v)); k.interpolation = 'CONSTANT'; last = v
shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
for li, line in enumerate(json.load(open(E['QUOTES']))['lines']):
    if line['ch'] != 'shopman': continue
    for S, (a, b) in shots.items():
        plan = {f: m for f, m in lipplan.schedule(line, seed=li).items() if a <= f <= b}
        ch = S + '_shopman'
        if not plan or ch not in O: continue
        f0, f1 = min(plan), b
        faces = [o for o in O if o.type == 'MESH' and o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW')]
        base = O[ch + '_d_deadpan_tick~QL']; tw = {}
        for m in sorted({m[0] for m in plan.values()}):
            for x in ('', '_SHW'):
                so = O.get(base.name + x)
                if not so: continue
                no = so.copy(); no.name = '%s_d_deadpan+t%s~QL%s' % (ch, m, x)
                if so.animation_data and so.animation_data.action: no.animation_data.action = so.animation_data.action.copy()
                for c in so.users_collection:
                    st = dict(zip(c.objects.keys(), [x.light_linking.link_state for x in c.collection_objects])).get(so.name)
                    c.objects.link(no)          # a light-linking list keeps its state: a default INCLUDE in an EXCLUDE list switches the sun off for the street
                    if st: c.collection_objects[c.objects.keys().index(no.name)].light_linking.link_state = st
                for sl in no.material_slots:
                    mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
                    for t in mt.node_tree.nodes:
                        if t.type == 'TEX_IMAGE' and t.image: t.image = load('shopman_h_deadpan+t%s@QL.png' % m)
                setkeys(no, sc.frame_start - 1, sc.frame_end + 1, lambda f, m=m: not (f in plan and plan[f][0] == m))
        for o in faces:
            for x in ('', '_SHW'):
                oo = O.get(o.name + x)
                if oo: setkeys(oo, f0, f1, (lambda f: f in plan) if o is base else (lambda f: True))
        print('SHOPFACE says', line['text'], S, plan)
for f in range(sc.frame_start, sc.frame_end + 1):
    v = [o.name for o in O if '_shopman_d_' in o.name and o.type == 'MESH' and not o.name.endswith('_SHW') and not hid(o, f)]
    S = [s for s, (a, b) in shots.items() if a <= f <= b and s + '_shopman' in O]
    if S and len(v) != 1: print('SHOPFACE BAD', f, v)
for c in bpy.data.collections:
    st = dict(zip(c.objects.keys(), [x.light_linking.link_state for x in c.collection_objects]))
    if c.name.startswith('LL_') and len(set(st.values())) > 1: print('SHOPFACE BAD mixed light list', c.name)
bpy.ops.wm.save_as_mainfile(filepath=out); print('SHOPFACE_OK')
