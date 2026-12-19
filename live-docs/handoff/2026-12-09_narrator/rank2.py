import sys,json,csv,numpy as np,glob
sys.path.insert(0,'/root/voscripts'); from emb import emb
C=dict(np.load('/root/vo/cand_emb.npz')); ids=list(C); M=np.stack([C[i] for i in ids])
names={r[0]:r for r in csv.reader(open('/root/vo/candidates.tsv'),delimiter='\t')}
refs={'orig':['sep/htdemucs/rick_10_GM9UKnZ6JFw/vocals.wav','sep/htdemucs/rick_22_i4hYq1oSXTg/vocals.wav','sep/htdemucs/rick_25_R-mWVMM-LAs/vocals.wav']}
for f in ['0.89','0.94','1.06']: refs[f]=sorted(glob.glob(f'var_*_{f}.wav'))
res={}
for k,ps in refs.items():
    R=np.stack([emb(p) for p in ps]); s=(M@R.T).mean(1); o=np.argsort(-s)[:8]
    print(k,[ (round(float(s[i]),3),names[ids[i]][1][:28],ids[i]) for i in o[:5]])
    res[k]=[(float(s[i]),ids[i],names[ids[i]][1]) for i in o]
json.dump(res,open('/root/vo/rank2.json','w'))
