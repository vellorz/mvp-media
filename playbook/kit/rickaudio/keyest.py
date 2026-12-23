import numpy as np, librosa
MAJ=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);MIN=np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
N=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
def key(y,sr,win=6.0):
    out=[]
    for a in range(0,max(1,int(len(y)/sr/win))):
        seg=y[int(a*win*sr):int((a+1)*win*sr)]
        if len(seg)<sr: break
        c=librosa.feature.chroma_cqt(y=seg,sr=sr).mean(1)
        best=max(((np.corrcoef(np.roll(p,k),c)[0,1],m,k) for m,p in (('maj',MAJ),('min',MIN)) for k in range(12)))
        out.append((N[best[2]]+best[1],round(best[0],2)))
    return out
