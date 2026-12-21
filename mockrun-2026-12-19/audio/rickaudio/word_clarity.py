import sherpa_onnx,glob,soundfile as sf,librosa,sys,json,re,difflib,numpy as np
D=glob.glob('sherpa-onnx-whisper*')[0]+'/small.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=3)
W=json.load(open('/mnt/project-files/mock-run-2026-12-19/lead/vo/take2_final.words.json'));W=W if isinstance(W,list) else W['words']
T=[(re.sub(r'[^a-z0-9]','',x.get('word',x.get('text','')).lower()),x.get('start',x.get('t0',0))) for x in W]
# cut at sentence starts into <=25 s pieces
cuts=[0,15.6,31.0,45.25,56.6,66]
def tr(p):
    y,sr=sf.read(p,dtype='float32');y=librosa.resample(y.mean(1),orig_sr=sr,target_sr=16000);o=[]
    for a,b in zip(cuts,cuts[1:]):
        s=r.create_stream();s.accept_waveform(16000,y[int(a*16000):int(b*16000)]);r.decode_stream(s);o+=re.findall(r"[a-z0-9]+",s.result.text.lower().replace("'",''))
    return o
ref=[w for w,_ in T]
def miss(h):
    m=difflib.SequenceMatcher(None,ref,h,autojunk=False);ok=set()
    for a,b,n in m.get_matching_blocks(): ok|=set(range(a,a+n))
    return {i for i in range(len(ref)) if i not in ok},h
base=None
for p in sys.argv[1:]:
    ms,h=miss(tr(p))
    if base is None: base=ms
    print(p.split('rich/')[-1],'words not matched',len(ms),'of',len(ref),'| lost only here vs voice alone:',[(ref[i],T[i][1]) for i in sorted(ms-base)])
    if p==sys.argv[1]: print('  voice-alone mismatches',[(ref[i],T[i][1]) for i in sorted(ms)],'\n ',' '.join(h))
