"""legmatch.py (track M; draft rows Q58, Q75: legs jump from thick and brown to thin and black in one frame when a character starts or
stops walking). Standing legs are a card in the body ink; walk legs are curves that walkrig drew in near-black, the far one 10 % thinner.
Rick keeps one stroke for arms, legs and outline, standing or walking.
  INKJUMP   walk leg / foot ink differs from the character's standing leg (or arm) ink by > .004 linear in any channel
  WIDTHJUMP walk leg thickness differs from the standing leg stroke by > 5 %
--fix gives every walk leg the character's own ink and the standing width (feet keep walkrig's 1.15 ratio).
  python bpyrun.py -- X.blend legmatch.py OUT.json [--fix OUT.blend]"""
import bpy, sys, os, re, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard
a = sys.argv[sys.argv.index('--') + 1:]; FIX = a[a.index('--fix') + 1] if '--fix' in a else None
O = bpy.data.objects; faults = []; todo = {}
def emis(m): return next((n for n in m.node_tree.nodes if n.type == 'EMISSION' and not n.inputs[0].is_linked), None) if m and m.use_nodes else None
def ink(o):
    for s in o.material_slots:
        n = emis(s.material)
        if n: return tuple(n.inputs[0].default_value)[:3], n.inputs[1].default_value
def rad(o): return o.data.bevel_depth * abs(o.matrix_world.to_scale().x)
def stroke(card):
    """radius of the standing leg stroke: median run width over the straight part of the painted legs"""
    im = beancard.image_of(card)
    if im is None: return None
    al = beancard.raw(im)[:, :, 3] > .5; ys = np.nonzero(al.any(1))[0]; W = []
    if not len(ys): return None
    for y in range(int(ys.min() + .3 * np.ptp(ys)), int(ys.min() + .8 * np.ptp(ys)), 8):
        xs = np.nonzero(al[y])[0]
        if len(xs): W += [len(k) for k in np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1)]
    return float(np.median(W)) * card.dimensions.x / al.shape[1] / 2 if W else None
for leg in [o for o in O if o.type == 'CURVE' and re.search(r'_wleg[+-]1$', o.name)]:
    ch = leg.name.rsplit('_wleg', 1)[0]
    card = next((o for o in O if o.name.startswith(ch + '_') and re.search(r'_blegs$', o.name) and o.type == 'MESH'), None)
    arm = O.get(ch + '_n31') or O.get(ch + '_n3-1'); ref = (card and ink(card)) or (arm and ink(arm)); R = (card and stroke(card)) or (arm and rad(arm))
    foot = O.get(leg.name + 'F')
    if not ref or not R: print('   REVIEW %s has no standing leg or arm to match' % leg.name); continue
    c = ink(leg); why = []
    if not c or max(abs(x - y) for x, y in zip(c[0], ref[0])) > .004 or abs(c[1] - ref[1]) > .05: why.append('INKJUMP')
    if abs(rad(leg) / R - 1) > .05: why.append('WIDTHJUMP')
    for w in why: faults.append(dict(kind=w, leg=leg.name, r=round(rad(leg), 4), want=round(R, 4), ink=c and [round(v, 3) for v in c[0]], want_ink=[round(v, 3) for v in ref[0]]))
    if why: todo[leg.name] = (ch, ref, R)
print('LEGMATCH %s %d faults' % ('FAIL' if faults else 'OK', len(faults)))
for x in faults[:12]: print('   %s %s radius %.4f (standing %.4f) ink %s (standing %s)' % (x['kind'], x['leg'], x['r'], x['want'], x['ink'], x['want_ink']))
json.dump(faults, open(a[0], 'w'), indent=1)
if FIX:
    for nm, (ch, ref, R) in todo.items():
        mn = 'walkleg_' + ch; m = bpy.data.materials.get(mn)
        for o, k in ((O[nm], 1.0), (O.get(nm + 'F'), 1.15)):
            if not o: continue
            if not m: m = o.material_slots[0].material.copy(); m.name = mn
            e = emis(m)
            if e: e.inputs[0].default_value = ref[0] + (1.0,); e.inputs[1].default_value = ref[1]
            o.material_slots[0].material = m
            if o.data.users > 1: o.data = o.data.copy()
            o.data.bevel_depth = R * k / abs(o.matrix_world.to_scale().x)
    bpy.ops.wm.save_as_mainfile(filepath=FIX); print('LEGMATCH_FIX %d legs\nLEGMATCH_FIX_OK %s' % (len(todo), FIX))
