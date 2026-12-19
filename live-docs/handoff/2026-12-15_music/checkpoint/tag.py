import sys, numpy as np, soundfile as sf, librosa, json, collections
from transformers import pipeline
p=pipeline('audio-classification',model='MIT/ast-finetuned-audioset-10-10-0.4593',top_k=30,function_to_apply='sigmoid')
SKIP={'Speech','Male speech, man speaking','Narration, monologue','Female speech, woman speaking','Conversation','Speech synthesizer','Inside, small room','Music','Child speech, kid speaking'}
for path in sys.argv[1:]:
    y,sr=sf.read(path); y=y.mean(1) if y.ndim>1 else y; y=librosa.resample(y,orig_sr=sr,target_sr=16000); y=y/ (np.sqrt(np.mean(y**2))+1e-9)*0.1
    acc=collections.Counter(); n=0
    for s in range(0,len(y)-16000*5,16000*5):
        seg=y[s:s+16000*10]; seg=seg/(np.sqrt(np.mean(seg**2))+1e-9)*0.1
        for r in p(seg.astype(np.float32)):
            if r['label'] not in SKIP: acc[r['label']]+=r['score']
        n+=1
    print(path.split('/')[-2] if 'sep' in path else path.split('/')[-1], '|', ', '.join(f"{k} {v/n:.2f}" for k,v in acc.most_common(14)))
