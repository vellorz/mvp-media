"""render one card: python3 run_v2.py before|after <role or rick id> front|qL <out.png>  (after = DETAIL16 + LEGINK16)"""
import sys, os, json, copy
MODE, who, view, out = sys.argv[1:5]
K = '/home/user/mm/costumes16'
for k in ('FABRIC16', 'SIL16CAP', 'SHADE16'): os.environ[k] = '1'
sys.path[:0] = ['/root/cc/src', K + '/sil', K + '/shade', K + '/fabric', K + '/views', K + '/outfits', K + '/limbs']
os.chdir('/root/cc/src')
import cast, expressions as X, sil16, shade16, fabric16, view16, details16, legink16
RO = json.load(open(K + '/outfits/rick_outfits_c16.json'))
for f in ('lib_21_24.json', 'lib_22_25.json', 'lib_23_old.json'): RO.update(json.load(open(K + '/outfits/' + f)))
X.RICKOF = RO
if MODE == 'after': details16.apply(X, force=True); legink16.apply(cast, force=True)
sil16.apply(cast); shade16.apply(cast, force=True); view16.apply(cast, force=True); fabric16.apply(cast, force=True)
if who in cast.C: n = who
else:
    e = X.RICKOF[who]; n = 'p_' + who; c = copy.deepcopy(cast.C['teacher'])
    c.update({'rick': who, 'coat': list(e['base']), 'sil': (e.get('c16') or {}).get('sil', 'capsule_r'), 'props': []}); cast.C[n] = c
b = cast.body(n) if view == 'front' else view16.q_top(cast, n, view)
b.save(out); print(MODE, who, view, b.size)
