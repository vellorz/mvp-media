import numpy as np, subprocess, glob, json, soundfile as sf, sys
D=json.load(open('/root/g149/sfx.json'))
def vis(v):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0] if v!='rvk' else '/root/gap/ours/rvk4c.mp4'
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=30,scale=90:160','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=len(raw)//(90*160*3); F=np.frombuffer(raw[:n*90*160*3],np.uint8).reshape(n,160,90,3).astype(np.float32); F[:,128:]=0
    return np.abs(np.diff(F,axis=0)).mean((1,2,3))
for v in sys.argv[1:]:
    d=vis(v); med=np.array([np.median(d[max(0,i-45):i+45]) for i in range(len(d))])
    vo,sr=sf.read(f'/root/g149/sep/htdemucs/r{v}/vocals.wav'); vo=vo.mean(1); hop=441; n=len(vo)//hop; V=20*np.log10(np.sqrt((vo[:n*hop].reshape(n,hop)**2).mean(1))+1e-9)
    E=[e for e in D[v]['events'] if e['over_bed']>12]
    onvis=0; ingap=0; offs=[]
    for e in E:
        fi=int(e['t']*30); w=d[max(0,fi-6):fi+4]
        if len(w) and w.max()>2.0*med[min(fi,len(med)-1)]:
            onvis+=1; offs.append(int(fi-(max(0,fi-6)+int(np.argmax(w)))))
        vi=int(e['t']*100)
        if V[vi:vi+5].max()< -35: ingap+=1
    print(v,'SFX>12dB',len(E),'with a visual spike within -4..+6 f',onvis,'| SFX offset vs spike (f) median',np.median(offs) if offs else None,'| in a VO gap',ingap,'| vs VO p90 dB median',np.median([e['vs_vo'] for e in E]).round(1),'| centroid median Hz',int(np.median([e['cent'] for e in E])))
