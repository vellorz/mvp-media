# align raw take -> locked final: phrases of the final located in the raw (tempo per phrase + offset)
import numpy as np, soundfile as sf, librosa, json
SR=48000; H=240
def feat(x):
    M=librosa.feature.melspectrogram(y=x,sr=SR,n_fft=1024,hop_length=H,n_mels=40,fmin=150,fmax=7000); return librosa.power_to_db(M+1e-9)
F,_=sf.read('fin48.wav',dtype='float32'); R,_=sf.read('raw48.wav',dtype='float32')
R=R/np.abs(R).max()*.8
# raw resampled so formants match final (x0.94): slows it by 1/0.94
Rs=librosa.resample(R,orig_sr=48000*0.94,target_sr=48000) if False else np.interp(np.arange(0,len(R)-1,0.94),np.arange(len(R)),R).astype('float32')
fF=feat(F); fR=feat(Rs)
n=lambda X:(X-X.mean(1,keepdims=True))/X.std(1,keepdims=True)
fF,fR=n(fF),n(fR)
D,wp=librosa.sequence.dtw(X=fF,Y=fR,metric='cosine',step_sizes_sigma=np.array([[1,1],[1,0],[0,1],[1,2]]),weights_mul=np.array([1,1.3,1.3,1.1]))
wp=wp[::-1]; tf=wp[:,0]*H/SR; tr=wp[:,1]*H/SR*0.94
np.save('wp.npy',np.stack([tf,tr]))
W=json.load(open('/mnt/project-files/mock-run-2026-12-19/lead/vo/take2_final.words.json')); W=W.get('words',W) if isinstance(W,dict) else W
db=librosa.power_to_db(librosa.feature.rms(y=F,frame_length=960,hop_length=H)[0]**2); act=db>np.percentile(db,95)-24
seg=[];i=0
while i<len(act):
    if act[i]:
        j=i
        while j<len(act) and act[j]: j+=1
        seg.append([i,j]); i=j
    else:i+=1
m=[seg[0]]
for s in seg[1:]:
    if s[0]-m[-1][1]<10: m[-1][1]=s[1]
    else: m.append(s)
for a,b in m:
    k=(wp[:,0]>=a)&(wp[:,0]<b); 
    if (b-a)<30: continue
    p=np.polyfit(tf[k],tr[k],1); print(f'{a*H/SR:6.2f}-{b*H/SR:6.2f} raw {np.interp(a*H/SR,tf,tr):6.2f}-{np.interp(b*H/SR,tf,tr):6.2f} tempo {p[0]:.4f} resid {1000*np.abs(np.polyval(p,tf[k])-tr[k]).max():.0f} ms')
