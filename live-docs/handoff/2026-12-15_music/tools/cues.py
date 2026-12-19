# count music cue changes: novelty on chroma+mfcc of the music stem (demucs music.wav = other+bass+drums)
import sys,json,numpy as np,librosa,scipy.signal as ss
def cues(p,K=6.0,hop=0.25):
    y,sr=librosa.load(p,sr=22050,mono=True)
    H=int(sr*hop); C=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=H); M=librosa.feature.mfcc(y=y,sr=sr,n_mfcc=13,hop_length=H)[1:]
    X=np.vstack([C/ (C.std()+1e-9), (M-M.mean(1,keepdims=1))/(M.std(1,keepdims=1)+1e-9)])
    X=ss.medfilt2d(X,(1,9)); X=X/ (np.linalg.norm(X,axis=0)+1e-9); S=X.T@X
    k=int(K/2/hop); g=np.outer(np.r_[-np.ones(k),np.ones(k)],np.r_[-np.ones(k),np.ones(k)])
    w=np.hanning(2*k); g=g*np.outer(w,w); n=S.shape[0]; nov=np.zeros(n)
    for i in range(k,n-k): nov[i]=(S[i-k:i+k,i-k:i+k]*g).sum()
    nov=nov/ (np.abs(g).sum()); pk,_=ss.find_peaks(nov,height=float(__import__("os").environ.get("TH","0.02")),distance=int(6/hop))
    D=len(y)/sr; return D,[(round(float(i*hop),2),round(float(nov[i]),3)) for i in pk if K/2+0.6<i*hop<D-K/2-0.6]
for p in sys.argv[1:]:
    d,c=cues(p); print(p.split('/')[-2], round(d,1), len(c), c)
