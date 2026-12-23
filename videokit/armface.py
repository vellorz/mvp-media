"""armface.py PART.. : frames on which an arm lies across a face (eyes and mouth), seen from the lens. Run in the kit folder (vk or vkb).
Every pose with raised hands needs this: a round-trip of the elbow through the face reads as a moustache or a black bar. Hands that cover the face on purpose go in OK."""
import sys, os; H = os.getcwd(); sys.path.insert(0, H); import run; from run import *; import rig, math
from mathutils import Vector
OK = {}
for n in (sys.argv[1:] or sorted(places.PARTS)):
    a, b, _ = places.PARTS[n]; rig.ACT.clear(); sc = build(n, (270, 480), 1); cam = sc.camera
    for s in rig.ACT:
        for k in (1, -1):
            bad = []
            for f in range(a, b):
                if f not in s.AP[k] or f not in s.HM or f not in s.AON[k] or f not in s.on: continue
                if getattr(s, 'back', 0) and s.back == 1: continue
                sc.frame_set(f); c = cam.matrix_world.translation; M = s.HM[f]; I = M.inverted(); ce = I @ c; P = [Vector(p) for p in s.AP[k][f]]; hit = 0
                for p, q in zip(P, P[1:]):
                    for i in range(6):
                        w = I @ p.lerp(q, i / 6.); t = (0 - ce.y) / (w.y - ce.y) if abs(w.y - ce.y) > 1e-6 else 0; x, z = ce.x + (w.x - ce.x) * t, ce.z + (w.z - ce.z) * t; hit += (x / .125) ** 2 + ((z - .17) / .115) ** 2 < 1
                if hit >= 2: bad.append(f)
            if bad:
                R = []; [R[-1].__setitem__(1, f) if R and f - R[-1][1] <= 1 else R.append([f, f]) for f in bad]; print('ARMFACE', n, s.n, 'arm%+d' % k, ' '.join('%d-%d' % tuple(r) for r in R), flush=True)
print('done'); sys.stdout.flush(); os._exit(0)
