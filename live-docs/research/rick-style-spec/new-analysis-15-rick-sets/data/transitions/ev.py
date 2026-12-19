import numpy as np, json
from scipy.ndimage import median_filter
M=json.load(open('meta.json'));R={}
for v in M:
    d,hd=np.load(f'd{v}.npy')
    med=median_filter(d,15)
    hard=[i for i in range(1,len(d)-1) if d[i]>max(22,3*med[i]) and d[i]>=d[i-1] and d[i]>=d[i+1] and hd[i]>.25]
    # soft: sum hd over 12 frames large, excluding hard cut windows
    cs=np.convolve(hd,np.ones(12),'valid')
    soft=[]
    i=0
    while i<len(cs):
        if cs[i]>1.2 and not any(abs(i+6-h)<10 for h in hard):
            j=i+np.argmax(cs[i:i+12]); soft.append(int(j+6)); i=j+18
        else: i+=1
    R[v]=dict(hard=[int(h+1) for h in hard],soft=soft)
    print(v,len(hard),len(soft),[round(h/30,1) for h in hard][:40]); print('  soft',[round(s/30,1) for s in soft])
json.dump(R,open('ev.json','w'))
