import json,sys,os
T=json.load(open(os.path.dirname(__file__)+'/tempo_truth.json'))
T=[dict(file='/root/known/tempo/kt00_bf_bed.wav',bpm=120.0,key='F major')]+T
REL={'major':lambda t:(t+9)%12,'minor':lambda t:(t+3)%12}
N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
A={os.path.basename(a['file']):a for a in json.load(open(sys.argv[1]))}
ok_t=ok_s=ok_k=0
for t in T:
    a=A[os.path.basename(t['file'])]; b=float(a['tempo_bpm']); tn,mode=t['key'].split(); ti=N.index(tn)
    r=b/t['bpm']; tt='ok' if abs(r-1)<=0.01 else ('double/half' if abs(r-2)<=0.02 or abs(r-0.5)<=0.005 else 'MISS')
    # signature: tonic+mode -> major-root pitch class
    def sig(pc,m): return pc if m=='major' else (pc+3)%12
    at=N.index(a['tonic'].replace('Bb','A#').replace('Eb','D#').replace('Ab','G#').replace('Db','C#').replace('Gb','F#'))
    s=sig(at,a['mode'])==sig(ti,mode); k=(at==ti)
    ok_t+=tt!='MISS'; ok_s+=s; ok_k+=k
    print(os.path.basename(t['file']),'tempo',tt,'| signature','ok' if s else 'MISS','| tonic','ok' if k else 'MISS')
print('tempo',ok_t,'/9  signature',ok_s,'/9  tonic',ok_k,'/9')
