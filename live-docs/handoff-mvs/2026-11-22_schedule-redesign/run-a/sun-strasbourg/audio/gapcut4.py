# gapcut4: pause window = ASR word end -0.05 s .. next word start +0.05 s; logs the loudest 10 ms of every removed piece (dB re speech peak)
# pause tightening: in each pause between words, cut only inside the longest run that is unvoiced AND >= REL dB under the speech peak
# (breath and room tone), keep MAXG s of it, 20 ms guards, 4 ms crossfades; speech is never stretched or cut.
import sys,json,numpy as np,soundfile as sf,parselmouth
x,sr=sf.read(sys.argv[1]); W=json.load(open(sys.argv[2])); out=sys.argv[3]; MAXG=float(sys.argv[4]); REL=float(sys.argv[5]) if len(sys.argv)>5 else 22
snd=parselmouth.Sound(x,sr); p=snd.to_pitch(time_step=0.005,pitch_floor=75,pitch_ceiling=500)
f0=p.selected_array['frequency']; t=p.xs(); hop=0.005
e=np.array([np.sqrt(np.mean(x[max(0,int(tt*sr)-110):int(tt*sr)+110]**2)+1e-12) for tt in t]); db=20*np.log10(e); pk=np.percentile(db,98)
inact=(f0==0)&(db<pk-REL)
def fi(tt): return int(np.clip(round((tt-t[0])/hop),0,len(t)-1))
cuts=[(0,int(max(0,W[0][1]-0.05)*sr))]; log=[]
for i in range(len(W)-1):
    a,b=W[i][2]-0.05,W[i+1][1]+0.05
    fa,fb=fi(a),fi(b); best=(0,0); s=None
    for f in range(fa,fb+1):
        if inact[f]:
            if s is None: s=f
            if f-s+1>best[1]-best[0]: best=(s,f+1)
        else: s=None
    run=(best[1]-best[0])*hop; g=0.02
    if run>MAXG+2*g:
        rs=t[best[0]]+g; re_=t[best[1]-1]-g; rem=(re_-rs)-(MAXG)
        if rem>0.01:
            mid=(rs+re_)/2; c0,c1=int((mid-rem/2)*sr),int((mid+rem/2)*sr); seg=x[c0:c1]; mx=max(20*np.log10(np.sqrt(np.mean(seg[k:k+441]**2))+1e-12) for k in range(0,max(1,len(seg)-441),220))-pk; cuts.append((c0,c1)); log.append((W[i][0],round(run,3),round(rem,3),round(float(mx),1)))
cuts.append((int((W[-1][2]+0.3)*sr),len(x)))
cuts=sorted(c for c in cuts if c[1]>c[0]); fade=int(0.004*sr); segs=[];p_=0
for cs,ce in cuts: segs.append(x[p_:cs]); p_=ce
segs.append(x[p_:]); y=segs[0]
for s_ in segs[1:]:
    if len(y)>fade and len(s_)>fade:
        r=np.linspace(0,1,fade); y=np.concatenate([y[:-fade],y[-fade:]*(1-r)+s_[:fade]*r,s_[fade:]])
    else: y=np.concatenate([y,s_])
sf.write(out,y,sr); json.dump(dict(maxg=MAXG,rel=REL,cuts=log),open(out+'.cutlog.json','w'))
print('in',round(len(x)/sr,2),'out',round(len(y)/sr,2),'cuts',len(log))
