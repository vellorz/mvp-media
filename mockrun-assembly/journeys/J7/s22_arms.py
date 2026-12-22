"""s22_arms.py: nobody's resting arm stays frozen (movecheck ARMSTILL): every free arm sways with its own rhythm and makes one or two small moves of its own.
Runs after limbfix/armrest on delta channels.   bpyrun.py -- X.blend s22_arms.py OUT.blend CONTACTS.json"""
import bpy, sys, json, math, random
a = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; F0, F1 = sc.frame_start, sc.frame_end
ev = json.load(open(a[1])); ev = ev.get('events', ev) if isinstance(ev, dict) else ev; busy = {(e['char'], e['hand']) for e in ev}
def e(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def pulse(f, f0, up, hold, dn): return e((f - f0) / up) * (1 - e((f - f0 - up - hold) / dn))
n = 0
for i in range(1, 13):
    c = 'S22_crowd_%d' % i
    for k, hd in enumerate(('h31', 'h3-1')):
        h = O.get(c + '_' + hd)
        if not h or (c, hd) in busy: continue
        g = random.Random(i * 10 + k); T, ph = g.uniform(30, 52), g.uniform(0, 6.28); s = 1 if hd == 'h31' else -1
        t1 = F0 + g.randint(6, 30); t2 = t1 + g.randint(42, 58); up, out = g.uniform(.05, .10), g.uniform(.02, .06)
        for f in range(F0, F1 + 1, 2):
            p = pulse(f, t1, 6, g.choice((12,)), 7) + .8 * pulse(f, t2, 5, 10, 8)
            h.delta_location = (.022 * math.sin(6.283 * f / T + ph) + s * out * p, 0, .008 * math.sin(12.566 * f / T + ph) + up * p); h.keyframe_insert('delta_location', frame=f)
        n += 1
for i in (8, 10, 12): O['S22_crowd_%d' % i].location.y -= .10      # shoes clear of the curb side
for i, z in ((2, -.040), (4, -.043), (6, -.049), (8, -.037), (10, .005), (12, -.116)): O['S22_crowd_%d' % i].location.z += z   # off the curb now, so the soles come down to the street
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('ARMS22_OK', n)
