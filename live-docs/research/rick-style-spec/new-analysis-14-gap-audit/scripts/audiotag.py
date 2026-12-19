"""AudioSet tagging (PANNs Cnn14, CC-BY 4.0 model) of a stem: whole-file top tags + 1 s windows (hop .5 s).
usage: audiotag.py WAV OUT.json"""
import sys,json,numpy as np,librosa,torch
from panns_inference import AudioTagging, labels
wav,out=sys.argv[1],sys.argv[2]
y,_=librosa.load(wav,sr=32000,mono=True)
at=AudioTagging(checkpoint_path=None,device='cuda' if torch.cuda.is_available() else 'cpu')
clip,_=at.inference(y[None,:]); clip=clip[0]
W=32000; H=16000; segs=[y[i:i+W] for i in range(0,len(y)-W,H)]
win=[]
for b in range(0,len(segs),64):
    p,_=at.inference(np.stack(segs[b:b+64])); win+=list(p)
win=np.array(win)
top=np.argsort(-clip)[:25]
res=dict(file=wav,clip=[(labels[i],round(float(clip[i]),3)) for i in top],
         win_top=[[(labels[i],round(float(w[i]),3)) for i in np.argsort(-w)[:5]] for w in win],
         mean_win=[(labels[i],round(float(win[:,i].mean()),3)) for i in np.argsort(-win.mean(0))[:40]])
json.dump(res,open(out,'w')); print(wav.split('/')[-2], [t for t,_ in res['clip'][:12]])
