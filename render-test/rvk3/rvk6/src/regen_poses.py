# pose leg cards (gap kit poses_g61) under the same cast patches as regen_prop.py (rule 674 + ink legs). usage: env as regen_prop; python3 regen_poses.py TEXDIR k1 k2 ...
import sys, os
sys.path.insert(0, '/root/cc/src'); sys.path.insert(0, '/root/cc/kits/c16b'); sys.path.insert(0, '/root/cc/kits'); os.chdir('/root/cc/src')
import cast, shade16, sil16, view16, fabric16
cast.T = sys.argv[1].rstrip('/') + '/'
HY = int(os.environ.get('HEMYT', '0'))
if HY:
    for k in cast.HEMY: cast.HEMY[k] = HY
    cast.HIP_ROW = int(os.environ.get('HIPT', '455'))
    for _c in ('capsule_r', 'capsule_w'): sil16.CLASSES[_c]['hem'] = HY
shade16.apply(cast); fabric16.apply(cast); sil16.apply(cast); view16.apply(cast)
import poses_g61 as P
for n in sys.argv[2:]:
    sil16._CUR[0] = n if hasattr(sil16, '_CUR') else None
    for p in P.POSE_D:
        for sd, t in ((1, 'R'), (-1, 'L')): P.pose_legs(n, p, sd).save(f'{cast.T}{n}_blegsP{p}{t}.png')
    print('POSES', n)
