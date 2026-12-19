import sys, torch, torchaudio, numpy as np, json, librosa
from speechbrain.inference.speaker import EncoderClassifier
m = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="/root/ecapa")
def emb(p, seg=None):
    y,_ = librosa.load(p, sr=16000, mono=True)
    if seg: y=y[:int(seg*16000)]
    with torch.no_grad(): e = m.encode_batch(torch.tensor(y)[None]).squeeze().numpy()
    return e/np.linalg.norm(e)
if __name__=="__main__":
    E={p:emb(p).tolist() for p in sys.argv[2:]}
    json.dump(E, open(sys.argv[1],'w'))
