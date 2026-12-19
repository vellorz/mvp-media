# rule 339 pause cutter: only removes 10 ms frames at or under -45 dBFS (or breath frames -45..-35 dBFS with <50% energy above 4 kHz)
# inside inter-word gaps; keeps KEEP_END s of each sentence-end pause and KEEP_MID s of other pauses; 10 ms guards, 10 ms equal-power crossfades.
import sys,json,subprocess,numpy as np
src,words_json,out=sys.argv[1:4]; KEEP_END=float(sys.argv[4]) if len(sys.argv)>4 else 0.24; KEEP_MID=float(sys.argv[5]) if len(sys.argv)>5 else 0.12
SR=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',src,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
W=json.load(open(words_json)); F=int(0.01*SR)
peak=np.max(np.abs(x))+1e-9
def frame_ok(a):
    r=np.sqrt(np.mean(a**2))+1e-12; db=20*np.log10(r)   # dBFS
    if db<=-45: return True
    if db<=-35:
        sp=np.abs(np.fft.rfft(a*np.hanning(len(a))))**2; fr=np.fft.rfftfreq(len(a),1/SR)
        return sp[fr>4000].sum()<0.5*sp.sum()
    return False
cuts=[]
for i in range(len(W)-1):
    g0,g1=W[i]['e'],W[i+1]['s']; gap=g1-g0
    keep=KEEP_END if W[i]['w'][-1:] in '.?!:' else KEEP_MID
    if W[i]['w']=='yet.' and W[i+1]['w'].startswith("That's"): keep=0.46   # dramatic beat before the turn (rule 325 turn >= 70 %)
    if gap<=keep+0.04: continue
    # frames inside the gap (10 ms guards from each word)
    a=int((g0+0.01)*SR); b=int((g1-0.01)*SR); fr=[(s,frame_ok(x[s:s+F])) for s in range(a,b-F,F)]
    # longest run of ok frames
    best=(0,0);cur=None
    for s,ok in fr:
        if ok: cur=(cur[0],s+F) if cur else (s,s+F)
        else:
            if cur and cur[1]-cur[0]>best[1]-best[0]: best=cur
            cur=None
    if cur and cur[1]-cur[0]>best[1]-best[0]: best=cur
    run=(best[1]-best[0])/SR; rm=min(run-0.02, gap-keep)   # leave >=20 ms of silence in the run
    if rm<=0.03: continue
    c0=best[0]+int((run-rm)/2*SR); cuts.append((c0,c0+int(rm*SR),W[i]['w'],round(gap,3),round(rm,3)))
# apply with 10 ms equal-power crossfades
XF=int(0.01*SR); y=[]; pos=0
for c0,c1,*_ in cuts:
    seg=x[pos:c0]; 
    if y:
        t=np.linspace(0,1,XF); prev=y[-1]; tail=prev[-XF:]*np.cos(t*np.pi/2)+seg[:XF]*np.sin(t*np.pi/2); y[-1]=prev[:-XF]; seg=np.concatenate([tail,seg[XF:]])
    y.append(seg); pos=c1
seg=x[pos:]; t=np.linspace(0,1,XF); prev=y[-1]; tail=prev[-XF:]*np.cos(t*np.pi/2)+seg[:XF]*np.sin(t*np.pi/2); y[-1]=prev[:-XF]; y.append(np.concatenate([tail,seg[XF:]]))
y=np.concatenate(y)
subprocess.run(['ffmpeg','-v','quiet','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le',out],input=y.astype(np.float32).tobytes())
def above(z): fr=z[:len(z)//F*F].reshape(-1,F); return float((20*np.log10(np.sqrt((fr**2).mean(1))+1e-12)>-40).sum()*0.01)
json.dump({'cuts':[(round(c0/SR,3),round((c1-c0)/SR,3),w,g) for c0,c1,w,g,_ in cuts],'removed_s':round(sum((c1-c0) for c0,c1,*_ in cuts)/SR,3),
           'above_-40dBFS_src_s':above(x),'above_-40dBFS_dst_s':above(y),'keep_end':KEEP_END,'keep_mid':KEEP_MID},open(out+'.cutlog.json','w'),indent=0)
print('cuts',len(cuts),'removed',round(sum((c1-c0) for c0,c1,*_ in cuts)/SR,2),'s; >-40dBFS src',above(x),'dst',above(y),'len',len(y)/SR)
