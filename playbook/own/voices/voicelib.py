import sherpa_onnx,librosa,numpy as np,glob,os
M=os.environ.get('PB_MODELS',os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/models')+'/'   # getkit.sh puts them there
D=M+'sherpa-onnx-whisper-small.en/small.en-'
_r=None
def asr(y,sr):
    global _r
    if _r is None:_r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
    y=librosa.resample(y,orig_sr=sr,target_sr=16000) if sr!=16000 else y
    s=_r.create_stream();s.accept_waveform(16000,np.pad(y,(3200,8000)).astype('f'));_r.decode_stream(s);return s.result.text.strip()
_e=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model=M+'wespeaker_en_voxceleb_resnet34_LM.onnx',num_threads=1))
def emb(y,sr):
    y=librosa.resample(y,orig_sr=sr,target_sr=16000) if sr!=16000 else y
    if len(y)<24000: y=np.tile(y,int(np.ceil(24000/len(y))))
    s=_e.create_stream();s.accept_waveform(16000,y.astype('f'));s.input_finished();v=np.array(_e.compute(s));return v/np.linalg.norm(v)
def segs(y,sr,top=38,gap=.28):
    iv=librosa.effects.split(y,top_db=top,frame_length=1024,hop_length=256);o=[]
    for a,b in iv:
        if o and (a-o[-1][1])/sr<gap:o[-1][1]=b
        else:o.append([a,b])
    return [(a/sr,b/sr) for a,b in o if (b-a)/sr>.12]
def f0(y,sr):
    f,v,_=librosa.pyin(y,fmin=60,fmax=450,sr=sr,frame_length=2048);f=f[v];return (np.median(f),np.percentile(f,10),np.percentile(f,90)) if len(f) else (0,0,0)
