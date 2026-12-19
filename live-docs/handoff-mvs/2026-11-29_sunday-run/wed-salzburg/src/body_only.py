# regenerate body/torso/leg cards only (faces and arms untouched): python3 body_only.py name,name
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
import cast as X
from cast import *
for n in sys.argv[1].split(','):
    c=C[n]
    body(n).save(f'{T}{n}_body.png'); body(n,1).save(f'{T}{n}_bodyw1.png'); body(n,2).save(f'{T}{n}_bodyw2.png')
    if c.get('combos') or c.get('combos_approved'):
        _t,_l=split_body(n); _t.save(f'{T}{n}_btop.png'); _l.save(f'{T}{n}_blegs.png')
        for _s in (1,2): split_body(n,_s)[1].save(f'{T}{n}_blegsw{_s}.png')
        for _k,_t in TOP_TURNS.items():
            if _k=='back': turn_top(n,180).save(f'{T}{n}_btopback.png')
            else: turn_top(n,_t).save(f'{T}{n}_btop{_k}R.png'); turn_top(n,-_t).save(f'{T}{n}_btop{_k}L.png')
    print('BODY_OK',n,flush=True)
