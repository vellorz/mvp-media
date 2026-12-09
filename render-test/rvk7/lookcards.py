# lookcards (motion thread, Dec 9): pupil look variants of approved face2 head cards for eyeline.py.
#   python3 lookcards.py PLAN.json LOOKDIR      (needs the face2 cast env of gap-audit/kit/face2/rigsheet/genall.py; same load order)
# For each <kind>_h_<key>[@ang].png in the plan writes <stem>~lkL/~lkR.png = the same card with look=(-+LOOK, 0) W.
# Skips faces that carry their own look (side_eye, look_up, dazed...) and cards that come out identical (no pupils: closed/blink).
import sys, os, json, numpy as np
R31 = os.environ.get('R31', '/home/user/r31')
sys.path[:0] = [f'{R31}/gap-audit/kit/face2', '/root/cc/src', '/root/cc/kits/c16b', '/root/cc/kits/faces154'] + [f'{R31}/costumes16/{d}' for d in ('hats', 'fhair', 'roles', 'depth')]
os.chdir('/root/cc/src'); os.environ['HAIR16'] = '1'; os.environ['GLASSES16'] = '1'
import cast, hair16, glasses16, faces152, face2, hat3d_rick, role16, turn16, fh16, depth16
faces152.apply(cast, chars=tuple(cast.C)); hat3d_rick.strip(cast); role16.apply(cast); hair16.apply(cast); glasses16.apply(cast); face2.apply(cast)
fh16.apply(cast, force=True); turn16.apply(cast); depth16.apply(cast)
LOOK = float(os.environ.get('LOOK', 0.035))
P = json.load(open(sys.argv[1])); D = sys.argv[2]; os.makedirs(D, exist_ok=True)
need = sorted({(r['img'], r['side']) for v in P.values() for r in v})
done = skip = 0
for img, side in need:
    stem = os.path.splitext(img)[0]; out = os.path.join(D, f'{stem}~lk{side}.png')
    if os.path.exists(out): continue
    kind, key = stem.split('_h_', 1); base = key.split('@')[0]
    sp = face2.SPEC.get(base, {})
    if any(sp.get(x) for x in ('look', 'lookL', 'lookR')): skip += 1; print('SKIP own look', stem); continue
    a = cast.head(kind, key); b = cast.head(kind, key, P={'look': ((LOOK if side == 'R' else -LOOK), 0.0)})
    if np.array_equal(np.asarray(a), np.asarray(b)): skip += 1; print('SKIP no pupils', stem); continue
    b.save(out); done += 1
print('LOOKCARDS', done, 'written', skip, 'skipped ->', D)
