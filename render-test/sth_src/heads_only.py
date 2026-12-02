# r29: regenerate only the head/face textures (cast.head) after a head_shade change; bodies/arms untouched
import sys, time, os
sys.path.insert(0, '/root/cc/src')
import cast as CA
t0 = time.time(); n_ = 0
ONLY = [x for x in os.environ.get('ONLY', '').split(',') if x]
for n, c in CA.C.items():
    if ONLY and n not in ONLY: continue
    for fk in c['faces']:
        CA.head(n, fk).save(f'{CA.T}{n}_h_{fk}.png'); n_ += 1
    print('HEADS', n, n_, round(time.time() - t0, 1), flush=True)
print('HEADS_OK', n_)
