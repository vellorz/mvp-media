"""s25_toss.py: two small notes of the verifier (Dec 22 21:39Z) on the finished S25 blend (mvp-bridge 12bc3800 final_q/S25_final_q.blend or newer).
  python s25_toss.py IN.blend OUT.blend CONTACTS_IN.json CONTACTS_OUT.json
1. The plate spun on a still hand. Now he gives it a flick: hand dips, tosses the plate 8 cm up, it turns half round in the air, he catches it and the hand gives way.
2. The open grin before "never laughed" is a small closed smile."""
import bpy, sys, json, math
IN, OUT, CI, CO = sys.argv[-4:]
bpy.ops.wm.open_mainfile(filepath=IN); sc = bpy.context.scene; O = bpy.data.objects
UP, CATCH, HIGH = 1930, 1936, .085            # last frame on the hand, first frame back on it, height of the toss
def curve(o, path, i): return next(f for f in o.animation_data.action.fcurves if f.data_path == path and f.array_index == i)
def put(o, path, i, vals):                   # overwrite whole frames, leave the others
    c = curve(o, path, i)
    for f, v in vals.items(): k = c.keyframe_points.insert(f, v, options={'REPLACE'}); k.interpolation = 'LINEAR'
    c.update()
def path(keys):                              # smooth between keys
    def g(f):
        for (a, x), (b, y) in zip(keys, keys[1:]):
            if a <= f <= b: t = (f - a) / (b - a); return x + (y - x) * t * t * (3 - 2 * t)
        return 0.
    return g
dip = path([(1926, 0), (1928, -.035), (1930, .025), (1933, .0), (1935, .012), (1937, -.030), (1940, 0)]); R = range(1926, 1941)
for n, k in (('S25_shopman_h3-1', 1.), ('S25_shopman_b3-1', .5)):
    c = curve(O[n], 'location', 2); put(O[n], 'location', 2, {f: c.evaluate(f) + k * dip(f) for f in R})
pl, hand = O['S25_plate'], O['S25_shopman_h3-1']
src = {}                                     # where the plate sits against the hand in the file as it came
old = {f: [curve(pl, 'location', i).evaluate(f) for i in range(3)] for f in R}
rise = {}
for f in R:
    sc.frame_set(f); a = hand.matrix_world.translation.z; hand.location.z -= dip(f); bpy.context.view_layer.update(); rise[f] = a - hand.matrix_world.translation.z
new = {f: [old[f][0], old[f][1], old[f][2] + rise[f]] for f in R}
d = {f: [curve(pl, 'delta_location', i).evaluate(f) for i in range(3)] for f in R}
full = {f: [x + y for x, y in zip(new[f], d[f])] for f in R}
for f in range(UP + 1, CATCH):
    t = (f - UP) / (CATCH - UP); w = [x + (y - x) * t for x, y in zip(full[UP], full[CATCH])]; w[2] += 4 * HIGH * t * (1 - t); new[f] = [x - y for x, y in zip(w, d[f])]
for i in range(3): put(pl, 'location', i, {f: new[f][i] for f in R})
put(pl, 'rotation_euler', 2, {f: math.radians(-180 * max(0., min(1., (f - UP) / (CATCH - UP)))) for f in range(1926, sc.frame_end + 1)})
im = bpy.data.images['shopman_h_smile@QR.png']; n = 0
for o in O:
    if o.type == 'MESH' and o.name.startswith('S25_shopman_d_nervous'):
        for m in o.data.materials:
            for x in m.node_tree.nodes:
                if x.type == 'TEX_IMAGE' and x.image and 'nervous' in x.image.name: x.image = im; n += 1
print('SMILE on', n)
ct = json.load(open(CI)); out = []
for c in ct:
    if c.get('prop') == 'S25_plate': out += [dict(c, release=UP), dict(c, grab=CATCH)]
    else: out.append(c)
json.dump(out, open(CO, 'w'), indent=1)
sc['details'] = json.dumps([dict(shot='S25', what='he flicks the plate round and offers the monk the one good tart', has='S25_plate_tart_good', f0=1927, f1=1943)])
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); print('S25_TOSS_OK')
