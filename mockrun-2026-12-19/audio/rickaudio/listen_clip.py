import numpy as np,soundfile as sf,librosa,pyloudnorm as pl,sys
S='../sep/out/';v=sys.argv[1]
def rd(p):
    y,sr=sf.read(p,dtype='float32'); return y,sr
def full(p,a,d):
    y,sr=rd(p); m=pl.Meter(sr).integrated_loudness(y); y=y*10**((-14-m)/20); y=y[int(a*sr):int((a+d)*sr)]
    return y if sr==48000 else librosa.resample(y.T,orig_sr=sr,target_sr=48000).T
def bed(n,a,d):
    sp,sr=rd(S+n+'_speech.wav');y=rd(S+n+'_music.wav')[0]+rd(S+n+'_sfx.wav')[0]
    m=pl.Meter(sr).integrated_loudness(sp); y=y*10**((-14-m+4)/20); y=y[int(a*sr):int((a+d)*sr)]
    return librosa.resample(y.T,orig_sr=sr,target_sr=48000).T
def fin(xs,out):
    f=int(.03*48000);r=[]
    for x in xs:
        x=x.copy();w=np.linspace(0,1,f)[:,None];x[:f]*=w;x[-f:]*=w[::-1];r+= [x,np.zeros((int(.7*48000),2),'float32')]
    y=np.concatenate(r);y/=max(1,abs(y).max()/.97);sf.write(out,y,48000);print(out,round(len(y)/48000,1))
D=13.5
R=[('r34',0,7),('r35',38,7),('r12',10,7),('r30',5,7),('r05',5,7)]
import os
R=[(n,a if a+d<sf.info(S+n+'_sfx.wav').duration else 5,d) for n,a,d in R]
fin([full('t6/mix.wav',0,D),full(v+'/mix.wav',0,D)]+[full('ref/%s.wav'%n,a,d) for n,a,d in R],'clip_full.wav')
fin([bed('in_v5',40.5,D)]+[bed(n,a,d) for n,a,d in R],'clip_bed.wav')
