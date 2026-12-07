# head cards only, with costume kits HAIR16 (hair stays on the skull at 3/4) + GLASSES16 v2 (rigid lens pair). usage: HAIR16=1 GLASSES16=1 python3 regen_heads.py TEXDIR k1 k2 ...
import sys, os, time
sys.path.insert(0, '/root/cc/src'); sys.path.insert(0, '/root/cc/kits/c16b'); os.chdir('/root/cc/src')
import cast, hair16, glasses16
sys.path.insert(0, '/root/cc/kits/faces154')
if os.environ.get('FACES152') == '1':   # rule 633 (owner 22:00Z): faces152 round 2 first (rewrites TRACES + wraps head), then hair/glasses wrap it
    import faces152; faces152.apply(cast, chars=tuple(sys.argv[2:])); print('FACES152 new', len(cast.FACES152['new']))
cast.T = sys.argv[1].rstrip('/') + '/'
print('PATCH', hair16.apply(cast), glasses16.apply(cast))
for n in sys.argv[2:]:
    t = time.time(); c = cast.C[n]
    for fk in c['faces']: cast.head(n, fk).save(f'{cast.T}{n}_h_{fk}.png')
    print('HEADS', n, len(c['faces']), round(time.time() - t), 's', flush=True)
