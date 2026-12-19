# rvk: regenerate only the standing body + split torso/legs cards (legs changed), for the kinds given in ONLY
import os, sys
sys.argv=[sys.argv[0]]; import cast as CA
T=CA.T; ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]
for n in ONLY:
    CA.body(n).save(f'{T}{n}_body.png'); CA.body(n,1).save(f'{T}{n}_bodyw1.png'); CA.body(n,2).save(f'{T}{n}_bodyw2.png')
    c=CA.C[n]
    if c.get('combos') or c.get('combos_approved'):
        _t,_l=CA.split_body(n); _t.save(f'{T}{n}_btop.png'); _l.save(f'{T}{n}_blegs.png')
        for _s in (1,2): CA.split_body(n,_s)[1].save(f'{T}{n}_blegsw{_s}.png')
        for _st,_W in CA.WALK_STYLES.items():
            for _i in range(_W['n']): CA.walk2_legs(n,_st,_i,'F').save(f'{T}{n}_blegswkF{_st}{_i}.png')
    print('LEGS_OK',n,flush=True)
