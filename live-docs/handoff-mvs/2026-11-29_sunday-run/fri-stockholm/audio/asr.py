import sys,json
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8')
import soundfile as sf,numpy as np,subprocess
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',sys.argv[1],'-ar','16000','-ac','1','/tmp/_a16.wav'])
a,_=sf.read('/tmp/_a16.wav',dtype='float32')
seg,_=m.transcribe(a,word_timestamps=True,language='en')
W=[]
for s in seg:
    for w in s.words: W.append([w.word.strip(),round(w.start,3),round(w.end,3)])
json.dump(W,open(sys.argv[2],'w')); print(len(W),'words', W[-1])
