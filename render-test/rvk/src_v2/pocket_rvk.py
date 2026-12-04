import numpy as np, soundfile as sf, json
from scipy.signal import butter, sosfilt
m,sr=sf.read('/root/cc/audio/mix.wav'); m=m.mean(1) if m.ndim>1 else m
b=sosfilt(butter(4,[250,3500],'bp',fs=sr,output='sos'),m)
W=json.load(open('/root/cc/vo/vo_final.words.json')); W=W.get('words',W) if isinstance(W,dict) else W
db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); win=int(0.05*sr)
lv=[db(b[int((w[1]+.1)*sr)+k:int((w[1]+.1)*sr)+k+win]) for w in W for k in range(0,max(1,int((w[2]-w[1])*sr)-win),win)]
p75=np.percentile(lv,75); med=np.median(lv); pk=[];dp=None
for a,c in zip(W,W[1:]):
    g=c[1]-a[2]; i=int((a[2]+.14)*sr); j=int((c[1]+.06)*sr)
    if g>=0.15 and j>i:
        v=p75-db(b[i:j])
        if abs(a[2]-41.361)<0.05: dp=v
        elif g<=0.39: pk.append(v)
print('POCKET median %.1f p10 %.1f p90 %.1f | dip pause 41.361 %.1f | VO median-p75 %.1f'%(np.median(pk),np.percentile(pk,10),np.percentile(pk,90),dp,p75-med))
