import sys, numpy as np, soundfile as sf
sys.path.insert(0,'/root/mm/gap-audit/kit'); import harmony as H
SR=22050
def mtof(m): return 440*2**((m-69)/12)
def pluck(m,dur):
    n=int(dur*SR); f=mtof(m); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+0.4*np.sin(4*np.pi*f*t)+0.2*np.sin(6*np.pi*f*t))*np.exp(-t*5)
def render(plan,dur):
    y=np.zeros(int(dur*SR)+SR)
    for c in plan:
        spb=60/c['bpm']; t=c['t0']; k=0
        while t<c['t1']-1e-6:
            m=c['notes'][k%len(c['notes'])]; i=int(t*SR); x=pluck(m,0.5); y[i:i+len(x)]+=0.25*x
            if k%2==0: b=pluck(c['root_midi'],spb*0.9); y[i:i+len(b)]+=0.35*b
            t+=spb/2; k+=1
    return y[:int(dur*SR)]
mode=sys.argv[1]
if mode=='rich': p=H.plan(57,[19.0,41.4],seed=1)
else:
    G_=(43,[67,71,74]); C_=(36,[64,67,72]); D=(38,[66,69,74]); PROG=[G_,G_,D,G_,C_,G_,D,G_]; p=[];t=0;i=0
    while t<57: r,n=PROG[i%8]; span=6*60/92/2; p.append(dict(t0=t,t1=min(57,t+span*2),root_midi=r,notes=n,bpm=92)); t+=span*2; i+=1
sf.write(sys.argv[2],render(p,57),SR)
