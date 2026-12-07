import numpy as np,sys,json; sys.path.insert(0,'.'); from onset import load,flux
p=sys.argv[1]; x,sr=load(p); d,dt=flux(x,sr); d=d-d.mean()
ac=np.correlate(d,d,'full')[len(d)-1:]; ac/=ac[0]
lo,hi=int(0.2/dt),int(0.8/dt)
pk=[j for j in range(lo,hi) if ac[j]>ac[j-1] and ac[j]>=ac[j+1]]   # local maxima only (Reykjavik 12:23Z: the lower bound picked up smooth SFX tails)
i=max(pk,key=lambda j:ac[j]) if pk else lo
print(json.dumps(dict(file=p.split('/')[-1][:24],periodicity=round(float(ac[i]),3),lag_s=round(i*dt,3),bpm_if_beat=round(60/(i*dt),1))))
