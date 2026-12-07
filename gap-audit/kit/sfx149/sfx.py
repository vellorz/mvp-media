# G149 Rick SFX: events in the non-vocal stem that rise > 6 dB over the rolling bed level
import numpy as np, soundfile as sf, sys, json, glob, subprocess
def env(x,sr,hop=441):   # 10 ms RMS in dB
    n=len(x)//hop; e=np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1)+1e-12); return 20*np.log10(e)
def cent(x,sr,a,b):
    seg=x[int(a*sr):int(b*sr)]
    if len(seg)<256: return 0
    S=np.abs(np.fft.rfft(seg*np.hanning(len(seg)))); f=np.fft.rfftfreq(len(seg),1/sr); return float((S*f).sum()/(S.sum()+1e-9))
out={}
for v in sys.argv[1:]:
    nv,sr=sf.read(f'/root/g149/sep/htdemucs/r{v}/no_vocals.wav'); vo,_=sf.read(f'/root/g149/sep/htdemucs/r{v}/vocals.wav')
    nv=nv.mean(1); vo=vo.mean(1); E=env(nv,sr); V=env(vo,sr)
    from scipy.ndimage import median_filter
    bed=median_filter(E,size=301)   # 3 s rolling median = bed level
    on=E-bed>6
    ev=[]; i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and (on[j] or (j+1<len(on) and on[j+1])): j+=1
            if j-i>=3:
                a,b=i/100,j/100; pk=float(E[i:j].max()); vl=float(np.percentile(V[max(0,i-50):j+50],90))
                ev.append(dict(t=round(a,2),dur=round(b-a,2),peak_db=round(pk,1),over_bed=round(pk-float(bed[i]),1),vs_vo=round(pk-vl,1),cent=round(cent(nv,sr,a,min(b,a+0.3)))))
            i=j
        else: i+=1
    dur=len(nv)/sr
    out[v]=dict(dur=dur,bed_db=round(float(np.median(E)),1),vo_db=round(float(np.percentile(V,90)),1),events=ev)
    print(v,'dur',round(dur,1),'events',len(ev),'per min',round(len(ev)/dur*60,1),'bed',out[v]['bed_db'],'vo p90',out[v]['vo_db'])
json.dump(out,open('/root/g149/sfx.json','w'),indent=0)
