import sys, json, numpy as np, librosa, torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification
M='MIT/ast-finetuned-audioset-10-10-0.4593'; fe=ASTFeatureExtractor.from_pretrained(M); m=ASTForAudioClassification.from_pretrained(M).eval()
paths=[p for p in open(sys.argv[1]).read().split('\n') if p]; out={}
for p in paths:
    try:
        y,_=librosa.load(p,sr=16000,mono=True,duration=90)
        segs=[y[s:s+160000] for s in range(0,max(1,len(y)-160000),160000)][:6]
        segs=[s/(np.sqrt(np.mean(s**2))+1e-9)*0.1 for s in segs]
        with torch.no_grad():
            pr=torch.sigmoid(m(**fe(segs,sampling_rate=16000,return_tensors='pt')).logits).numpy()
        out[p]=pr.mean(0).tolist(); print('ok',p,flush=True)
    except Exception as e: print('ERR',p,e,flush=True)
json.dump(out,open(sys.argv[2],'w')); json.dump(m.config.id2label,open('/tmp/sk/ast_labels.json','w'))
