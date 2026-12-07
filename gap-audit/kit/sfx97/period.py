import numpy as np,sys,json; sys.path.insert(0,'.'); from onset import load,flux
p=sys.argv[1]; x,sr=load(p); d,dt=flux(x,sr); d=d-d.mean()
ac=np.correlate(d,d,'full')[len(d)-1:]; ac/=ac[0]
lo,hi=int(0.2/dt),int(0.8/dt); i=lo+np.argmax(ac[lo:hi])
print(json.dumps(dict(file=p.split('/')[-1][:24],periodicity=round(float(ac[i]),3),lag_s=round(i*dt,3),bpm_if_beat=round(60/(i*dt),1))))
