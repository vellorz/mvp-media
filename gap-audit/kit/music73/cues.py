"""G73 Rick-style music: a video is 4-5 CUES (mean 14 s), each a steady 4-bar loop of 3-4 chords changing every bar (86-138 BPM, own key,
own instrument set from 7 families: plucked strings, drums, bass, mallets/bells, pads/bowed, keys, brass/winds), swapped INSTANTLY on
narration tone/time cuts (90 %; 0.4-0.8 s crossfade 7 %; stop 3 %), plus 1-3 one-second stingers on punchlines/reveals.
Source: Antigravity T017 (8 videos, 38 cues). Original synthesis, no melody quoted.
usage: python3 cues.py plan.json out.wav"""
import sys, json, numpy as np, wave
SR=48000; rng=np.random.default_rng(7)
def mtof(m): return 440*2**((m-69)/12)
NOTE={'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}
PROG={'maj':[(0,'M'),(7,'M'),(9,'m'),(5,'M')],'maj2':[(0,'M'),(5,'M'),(7,'M'),(0,'M')],'min':[(0,'m'),(8,'M'),(3,'M'),(10,'M')],
      'min2':[(0,'m'),(5,'m'),(7,'M'),(0,'m')],'dark':[(0,'m'),(0,'m'),(8,'M'),(8,'M')],'quirky':[(0,'m'),(10,'M'),(8,'M'),(7,'M')]}
def env(n,a=0.003,d=6.0):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t*d)
def ks(m,dur=0.5,bright=0.7,decay=0.995):
    f=mtof(m); n=int(dur*SR); p=max(2,int(SR/f)); buf=rng.uniform(-1,1,p)*bright+(1-bright)*np.sin(np.linspace(0,2*np.pi,p,endpoint=False)); out=np.empty(n)
    for i in range(n): j=i%p; out[i]=buf[j]; buf[j]=decay*0.5*(buf[j]+buf[(j+1)%p])
    return out
KC={}
def pluck(m,dur,**k):
    key=(m,dur,tuple(sorted(k.items())))
    if key not in KC: KC[key]=ks(m,dur,**k)
    return KC[key]
def mallet(m,dur=0.6,d=6.0,bright=1.0):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    return (np.sin(2*np.pi*f*t)*np.exp(-t*d)+0.35*bright*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*d*3)+0.12*bright*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*d*6))*np.minimum(1,t/0.002)
def bell(m,dur=1.2): return mallet(m,dur,d=2.2,bright=1.6)
def bass(m,dur=0.45):
    n=int(dur*SR); t=np.arange(n)/SR; f=mtof(m)
    return (np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)+0.15*np.sin(2*np.pi*3*f*t))*np.minimum(1,t/0.004)*np.exp(-t*4.5)
def pad(ms,dur):
    n=int(dur*SR); t=np.arange(n)/SR; x=np.zeros(n)
    for m in ms:
        f=mtof(m)
        for dt in (-0.12,0.12): x+=sum(np.sin(2*np.pi*f*(1+dt/100)*k*t)/k**1.6 for k in range(1,5))
    return x/len(ms)*np.minimum(1,t/0.25)*np.minimum(1,(dur-t)/0.25)
def keys(m,dur=0.8): return 0.6*pluck(m,dur,bright=0.75,decay=0.996)+0.5*mallet(m,dur,d=3.5)
def brass(ms,dur=0.35):
    n=int(dur*SR); t=np.arange(n)/SR; x=np.zeros(n)
    for m in ms: f=mtof(m); x+=sum(np.sin(2*np.pi*f*k*t)/k*(1.0 if k<4 else 0.6) for k in range(1,8))
    return x/len(ms)*np.minimum(1,t/0.03)*np.exp(-t*3.5)
def noise(dur,d,hp=False):
    n=int(dur*SR); x=rng.normal(0,1,n)
    if hp: x=np.diff(np.concatenate([[0],x]))
    return x*np.exp(-np.arange(n)/SR*d)
def kick(): n=int(0.3*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(50+90*np.exp(-t*30))*t)*np.exp(-t*9)
def snare(brush=False):
    x=noise(0.25,22 if not brush else 14)*(0.5 if brush else 0.8); x[:int(0.12*SR)]+=0.3*mallet(50,0.12,d=30); return x
def hat(): return 0.35*noise(0.06,70,hp=True)
def rim(): x=0.5*mallet(84,0.05,d=60); x[:1440]+=0.2*noise(0.03,120,hp=True); return x
def chord_notes(root,q,base=60):
    third=3 if q=='m' else 4; return [base+root,base+root+third,base+root+7]
def render(plan):
    dur=plan['dur']; N=int(SR*(dur+0.5)); out=np.zeros((N,2))
    for ci,c in enumerate(plan['cues']):
        t0,t1=c['t0'],c['t1']; bpm=c['bpm']; beat=60/bpm; bar=4*beat; key=NOTE[c['key']]; prog=PROG[c.get('prog',c.get('mode','maj'))]; inst=set(c['inst'])
        buf=np.zeros((N,2))
        def put(t,x,g=1.0,pan=0.0):
            i=int(t*SR); j=min(N,i+len(x))
            if i>=N or j<=i: return
            buf[i:j,0]+=x[:j-i]*g*(1-pan)/1.0; buf[i:j,1]+=x[:j-i]*g*(1+pan)/1.0
        # cue starts on its own downbeat at t0 (instant swap): the loop restarts, never continues the old cue
        b=0
        while t0+b*bar<t1:
            tb=t0+b*bar; r,q=prog[b%4]; ch=chord_notes(key+r,q); ch=[ (m-12 if m>72 else m) for m in ch]
            if 'bass' in inst:
                for k,o in ((0,0),(2,7),(2.5,0),(3,0)): put(tb+k*beat,bass(36+(key+r)%12+o-(12 if (key+r)%12>7 else 0),beat*0.9),0.30)
            if 'pad' in inst: put(tb,pad(ch,bar),0.16)
            arp=[ch[0],ch[1],ch[2],ch[1]+12,ch[2],ch[1],ch[0]+12,ch[2]]
            for k in range(8):
                tt=tb+k*beat/2
                if 'pizz' in inst: put(tt,pluck(arp[k],0.35,bright=0.6,decay=0.985),0.34,pan=-0.3)
                if 'guitar' in inst and k%2==0: put(tt,pluck(arp[k]-12,0.7,bright=0.8,decay=0.994),0.20,pan=-0.2)
                if 'marimba' in inst and k in (0,3,4,6): put(tt,mallet(arp[(k+2)%8]+12,0.5,d=7),0.26,pan=0.3)
                if 'glock' in inst and k in (0,5): put(tt,bell(arp[k]+24,0.8),0.06,pan=0.4)
                if 'keys' in inst and k in (0,3,6): put(tt,sum(keys(m,0.6) for m in ch)/3,0.16,pan=0.1)
            if 'brass' in inst: put(tb,brass([m-12 for m in ch]),0.10); put(tb+2.5*beat,brass([m-12 for m in ch],0.2),0.07)
            if 'drums' in inst or 'brush' in inst:
                for k in range(4):
                    if k in (0,2): put(tb+k*beat,kick(),0.30)
                    if k in (1,3): put(tb+k*beat,snare('brush' in inst),0.25)
                for k in range(8): put(tb+k*beat/2,hat(),0.18 if k%2 else 0.25,pan=0.2)
            if 'rim' in inst:
                for k in (1,3): put(tb+k*beat,rim(),0.3)
            b+=1
        i0,i1=int(t0*SR),min(N,int(t1*SR)); xf=int(c.get('xfade_in',0)*SR)
        w=np.ones(i1-i0); 
        if xf: w[:xf]=np.linspace(0,1,xf)
        out[i0:i1]+=buf[i0:i1]*w[:,None]
        if ci+1<len(plan['cues']) and plan['cues'][ci+1].get('xfade_in',0):   # let this cue ring under the next one's fade-in
            xf2=int(plan['cues'][ci+1]['xfade_in']*SR); j1=min(N,i1+xf2); out[i1:j1]+=buf[i1:j1]*np.linspace(1,0,j1-i1)[:,None]
    for s in plan.get('stingers',[]):
        i=int(s['t']*SR)
        if s['kind']=='chime': x=sum(bell(84+k*3+(0 if k<3 else 5),1.2)*(0.8**k) for k in range(5)); x=np.concatenate([np.zeros(int(0.0*SR)),x])
        else: x=brass([48,55,60,64],0.9)*1.2+np.pad(kick(),(0,int(0.6*SR)))[:int(0.9*SR)]*0.8
        x=np.asarray(x,float); j=min(N,i+len(x)); out[i:j]+=x[:j-i,None]*0.35
    out/=max(1e-9,np.abs(out).max())/0.89
    return out
if __name__=='__main__':
    plan=json.load(open(sys.argv[1])); o=render(plan)
    with wave.open(sys.argv[2],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes())
    print('cues',len(plan['cues']),'swaps',len(plan['cues'])-1,'stingers',len(plan.get('stingers',[])))
