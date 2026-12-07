import sys,os,json,numpy as np
sys.path.insert(0,'/root/cc/src'); os.chdir('/root/cc/src')
import cast
from PIL import Image
sys.path.insert(0,'/home/user/mm/costumes16/shade'); import measure as Mz
tag=sys.argv[1]; out='/home/user/mm/costumes16/shade/ours_'+tag; os.makedirs(out,exist_ok=True)
if tag!='now':
    import shade16; shade16.apply(cast)
res={}
for n in cast.C:
    im=cast.body(n); t=im.crop((0,80,800,575)); t.save(f'{out}/{n}.png')
    a=np.asarray(t); r=Mz.probe(a[...,:3],a[...,3]); r.update(Mz.stats(r['map'])); res[n]={k:(v.tolist() if hasattr(v,'tolist') else v) for k,v in r.items()}
json.dump(res,open(f'/home/user/mm/costumes16/shade/data/ours_{tag}.json','w'))
for k,r in res.items(): print('%-12s med %5.1f C %5.1f lr %+5.1f tb %+5.1f edge %+5.1f hem %+5.1f rng %4.1f'%(k,r['med'],r['chroma'],r['lr'],r['tb'],r['edge'],r['hem'],r['rng']))
