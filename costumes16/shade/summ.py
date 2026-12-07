import json,sys,numpy as np
R=json.load(open(sys.argv[1])); EX=set(sys.argv[2].split(',')) if len(sys.argv)>2 and sys.argv[2] else set()
ks=[k for k in R if k not in EX]; M=np.array([np.array(R[k]['map'],float) for k in ks])
print('n',len(ks))
for f in ('lr','tb','edge','hem','top','rng','chroma','med'):
    v=np.array([R[k][f] for k in ks],float); v=v[~np.isnan(v)]
    print('%-6s median %+6.1f  IQR %+6.1f..%+6.1f'%(f,np.median(v),*np.percentile(v,[25,75])))
print('left-lit share', np.mean([R[k]['lr']<-3 for k in ks]),'right-lit',np.mean([R[k]['lr']>3 for k in ks]))
mm=np.nanmedian(M,0); np.set_printoptions(precision=0,suppress=True,linewidth=150); print(mm)
np.save(sys.argv[1].replace('.json','_meanmap.npy'),mm)
