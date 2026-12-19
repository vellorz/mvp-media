import sys, glob, json, numpy as np, soundfile as sf, librosa, torch
from transformers import ClapModel, ClapProcessor
M='laion/larger_clap_music'; m=ClapModel.from_pretrained(M).eval(); pr=ClapProcessor.from_pretrained(M)
def emb_file(p, win=10, maxn=6, offset=0):
    y,sr=librosa.load(p,sr=48000,mono=True,offset=offset)
    segs=[y[s:s+48000*win] for s in range(0,max(1,len(y)-48000*win),48000*win)][:maxn]
    segs=[s/(np.sqrt(np.mean(s**2))+1e-9)*0.1 for s in segs if np.sqrt(np.mean(s**2))>1e-5]
    with torch.no_grad():
        e=m.get_audio_features(**pr(audio=segs,sampling_rate=48000,return_tensors='pt'))
    e=m.audio_projection(e.pooler_output) if hasattr(e,'pooler_output') else e; e=torch.nn.functional.normalize(e,dim=-1).numpy(); return e
out={}
paths=open(sys.argv[1]).read().split('\n') if sys.argv[1].endswith('.txt') else sys.argv[1:]
for p in [q for q in paths if q]:
    try: out[p]=emb_file(p).tolist(); print('ok',p,flush=True)
    except Exception as ex: print('ERR',p,ex)
json.dump(out,open(sys.argv[2] if len(sys.argv)>2 and sys.argv[2].endswith('.json') else '/tmp/sk/emb_out.json','w'))
