"""j2_acting.py: owner notes on the rough cut (Dec 21 22:33Z): a belly laugh you can see, and arms that hang still by the door.
  bpyrun.py -- X.blend j2_acting.py      (in place; run after j2_post.py, before knockfix / legjoin / hipjoin --fix)
LAUGH (shop man, "laughed so hard his belly shook", f602-664): small dip, snap back on "laughed", bounces on the ha-beats, doubles over on
  "so hard", then rocks back harder on "belly shook" and settles. Rick (catalogue 01/638, 05/130): head goes back .24-.34 head widths, one
  hand crosses the belly, no belly scaling. Doubling over is INVENTED in his method.
ARMS: every arm control (hand, two elbow points, shoulder) of both men is low-passed while they stand, so nothing jitters."""
import bpy, math
O = bpy.data.objects; sc = bpy.context.scene
CTL = ('h3', 'b3', 'b3b', 'ap')
def curve(o, path, i): return next((c for c in o.animation_data.action.fcurves if c.data_path == path and c.array_index == i), None)
def write(fc, vals):
    for f, v in vals.items(): fc.keyframe_points.insert(f, v, options={'FAST'}).interpolation = 'LINEAR'
    fc.update()
def smooth(o, a, b, sig):
    for i in range(3):
        fc = curve(o, 'location', i)
        if not fc: continue
        r = int(3 * sig); src = {f: fc.evaluate(min(max(f, a), b)) for f in range(a - r, b + r + 1)}
        w = [math.exp(-.5 * (k / sig) ** 2) for k in range(-r, r + 1)]; W = sum(w)
        raw = {f: fc.evaluate(f) for f in range(a, b + 1)}; out = {}
        for f in range(a, b + 1):
            s = sum(w[k + r] * src[f + k] for k in range(-r, r + 1)) / W
            e = min(1, (f - a) / 5, (b - f) / 5) if b < 748 else min(1, (f - a) / 5)   # meets the untouched keys at the ends
            out[f] = raw[f] + (s - raw[f]) * e
        write(fc, out)
def arms(ch): return [O[f'{ch}_{c}{sd}'] for c in CTL for sd in ('-1', '1') if f'{ch}_{c}{sd}' in O]
for o in arms('S06_monk'): smooth(o, 556, 748, 5)
for o in arms('S06_shopman'): smooth(o, 552, 600, 4); smooth(o, 664, 748, 4)
# ---- laugh
A, B = 600, 666
for o in arms('S06_shopman'):                       # one held arm pose inside the laugh: near hand on the belly
    for i in range(3):
        fc = curve(o, 'location', i)
        if not fc: continue
        v0, v1 = fc.evaluate(A), fc.evaluate(B); hold = sum(fc.evaluate(f) for f in range(608, 645)) / 37.0
        if o.name.endswith('h3-1'): hold = (-0.045, -0.034, 0.035)[i]
        ss = lambda u: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, u)))
        write(fc, {f: (v0 + (hold - v0) * ss((f - A) / 6)) if f < 640 else (hold + (v1 - hold) * ss((f - 655) / 11)) for f in range(A, B + 1)})
import json
mh = [m for m in json.loads(sc.get('move_hold', '[]')) if m[0] != 'S06_shopman' or m[1] != '-1']
sc['move_hold'] = json.dumps(mh + [['S06_shopman', '-1', 606, 652]])      # planned hand: armpose / limbroot / handjitter leave it on the belly
def env(f, pts):
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if a <= f <= b: u = (f - a) / (b - a); return x + (y - x) * u * u * (3 - 2 * u)
    return pts[0][1] if f < pts[0][0] else pts[-1][1]
base = [(600, 0), (602, -4), (605, 13), (619, 9), (624, -11), (633, -9), (637, 15), (650, 11), (658, 4), (666, 0)]       # degrees, + = back
amp = [(600, 0), (605, 0), (608, 4), (619, 4), (624, 2.5), (632, 3), (637, 5.5), (650, 4.5), (660, 1.0), (666, 0)]
lean, hp = O['S06_shopman_lean'], O['S06_shopman_hp']
rz, lz, hr = curve(lean, 'rotation_euler', 1), curve(lean, 'location', 2), curve(hp, 'rotation_euler', 1)
z0, r0, r1, h0, h1 = lz.evaluate(A), rz.evaluate(A), rz.evaluate(B), hr.evaluate(A), hr.evaluate(B); z1 = lz.evaluate(B)
SIDE = 1                                             # + about Y tips the top to camera right = away from the monk
R, Z, Hh = {}, {}, {}
for f in range(A, B + 1):
    u = (f - A) / (B - A); ph = 2 * math.pi * (f - 605) / 6.5; k = env(f, amp)
    R[f] = SIDE * math.radians(env(f, base) + k * math.cos(ph)) + r0 + (r1 - r0) * u
    Z[f] = z0 + (z1 - z0) * u + .0075 * k * max(0, math.cos(ph)) - .035 * max(0, -env(f, base)) / 11
    Hh[f] = h0 + (h1 - h0) * u + SIDE * math.radians(.35 * env(f - 1, base) + .5 * env(f - 1, amp) * math.cos(ph - .9))
write(rz, R); write(lz, Z); write(hr, Hh)
print('J2_ACTING ok, torso swing deg', round(math.degrees(max(R.values()) - min(R.values())), 1), 'bounce m', round(max(Z.values()) - min(Z.values()), 3))
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
