import sys,os; sys.argv=['x']; sys.path.insert(0,'/root/cc/src'); os.chdir('/root/cc/src')
import cast
for n in os.environ['ONLY'].split(','):
    for fk in cast.C[n]['faces']: cast.head(n,fk).save(f'{cast.T}{n}_h_{fk}.png')
    print('HEADS',n,flush=True)
