"""Last pass on a finished mix folder (stem_vo, stem_bed, stem_sfx, ...): python3 premium_master.py IN OUT [json params]
Why each step (35 Rick videos, premium.py + gapfill.py): his voice keeps breath, consonant tails and air between words where ours fell 8-10 dB lower;
his bass moves (pulses) where ours droned 7 dB too loud under every word gap; his music has more sparkle at 2-4 kHz; his peaks are left alone."""
import sys,os,json,shutil,numpy as np,scipy.signal as ss,soundfile as sf,pyloudnorm as pyln
sys.path.insert(0,os.environ.get('RICKAUDIO','/home/user/mvp-media/mockrun-2026-12-19/audio/rickaudio')); import mixer
SR=48000; H=240; db=lambda x:20*np.log10(x+1e-9)
def env(x,att,rel):
    m=x if x.ndim==1 else np.abs(x).max(0); n=len(m)//H; e=np.sqrt((m[:n*H].reshape(n,H)**2).mean(1)); return e
def smooth(g,att,rel):   # g in dB per hop; quick when it falls, slow when it rises
    a,r=np.exp(-H/SR/att),np.exp(-H/SR/rel); o=np.empty_like(g); c=g[0]
    for i,v in enumerate(g): k=a if v<c else r; c=k*c+(1-k)*v; o[i]=c
    return o
def ap(x,gdb): N=x.shape[-1]; return x*10**(np.interp(np.arange(N),np.arange(len(gdb))*H+H/2,gdb)/20)
def split(x,f):
    lo=ss.sosfiltfilt(ss.butter(2,f,'lp',fs=SR,output='sos'),x); return lo,x-lo
P=dict(vo_slope=1.,vo_ref=53,vo_low_up=2.,vo_air_up=15.,vo_hz=2500,vo_floor=-58,deharsh=.08,mid_deharsh=.35,air_db=.8,warm_db=1.2,bass_hz=115,bass_db=-3.5,bass_move=.8,sheen_db=5.,sheen_top=7500,sfx_punch=1.8,room_db=-10.,sfx_db=-1.,room_s=.45,ceil=-1.2,lim_trim=.5)
def master(src,out,**kw):
    p={**P,**kw}; os.makedirs(out,exist_ok=True); L={k:mixer.load(f'{src}/stem_{k}.wav') for k in('vo','bed','sfx','layers','knock')}
    V,B,S=L['vo'],L['bed'],L['sfx']
    lo,hi=split(V,p['vo_hz']); e=db(env(V,0,0)); top=np.percentile(e,95); rel=e-top
    act=np.clip((rel-p['vo_floor'])/12,0,1)                                   # nothing is lifted in true silence, so no hiss
    up=lambda mx,x,r:np.clip((np.percentile(db(env(x,0,0)),r)-db(env(x,0,0)))*p['vo_slope'],0,mx)*act
    lo=ap(lo,-smooth(-up(p['vo_low_up'],lo,75),.12,.004)); hi=ap(hi,-smooth(-up(p['vo_air_up'],hi,p['vo_ref']),.12,.004))
    eh=db(env(hi,0,0)); q=np.percentile(eh,88); hi=ap(hi,smooth(-np.maximum(eh-q,0)*p['deharsh'],.002,.05))
    md,tp=split(hi,4500); em=db(env(md,0,0)); q=np.percentile(em,88); md=ap(md,smooth(-np.maximum(em-q,0)*p['mid_deharsh'],.002,.05)); tp=tp*10**(p['air_db']/20)
    wb=ss.sosfiltfilt(ss.butter(1,[110,230],'bp',fs=SR,output='sos'),lo); lo=lo+wb*(10**(p['warm_db']/20)-1); V=lo+md+tp
    b,r=split(B,p['bass_hz']); eb=db(env(b,0,0)); eb=np.convolve(eb,np.ones(7)/7,'same'); med=np.median(eb)
    b=ap(b,p['bass_db']+np.clip((eb-med)*p['bass_move'],-2.5,7))
    bp=ss.sosfiltfilt(ss.butter(2,[700,2200],'bp',fs=SR,output='sos'),r); sc=np.abs(bp).max(1,keepdims=True)*.35+1e-9
    ex=np.tanh(bp/sc)*sc-bp; ex=ss.sosfiltfilt(ss.butter(2,[2200,p['sheen_top']],'bp',fs=SR,output='sos'),ex)
    hb=ss.sosfiltfilt(ss.butter(2,[2000,p['sheen_top']],'bp',fs=SR,output='sos'),r); k=np.sqrt((hb**2).mean()/((ex**2).mean()+1e-12)); r=r+hb*(10**(p['sheen_db']/20)-1)*.5+ex*k*(10**(p['sheen_db']/20)-1)
    B=b+r
    es=db(env(S,0,0)); fast=es-np.maximum.accumulate(np.zeros_like(es)-200); sl=np.array([es[max(0,i-16):i-1].mean() if i>3 else es[i] for i in range(len(es))]); g=smooth(np.clip((es-sl)*.25,0,p['sfx_punch'])*(es>np.percentile(es,60)),.03,.002)
    g=g+p['sfx_db']; S=ap(S,g); K=ap(L['knock'],g); Y=ap(L['layers'],g); 
    rg=np.random.default_rng(7); n=int(p['room_s']*SR*1.2); t=np.arange(n)/SR; c=rg.standard_normal(n); ir=np.stack([.94*c+.34*rg.standard_normal(n) for _ in 'LR'])*10**(-3*t/p['room_s'])   # one small room for every effect, so hits ring 0.15-0.3 s like his instead of stopping dead
    ir=ss.sosfiltfilt(ss.butter(2,[300,8000],'bp',fs=SR,output='sos'),ir); ir=np.pad(ir,((0,0),(int(.008*SR),0))); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); w=10**(p['room_db']/20)
    rm=lambda z:z+w*np.stack([ss.fftconvolve(z.mean(0),ir[i])[:z.shape[1]] for i in(0,1)]); S,Y=rm(S),rm(Y); M=V+B+S; m=pyln.Meter(SR)
    for _ in range(4):
        k=10**((-14-m.integrated_loudness(M.T))/20); V,B,S,K,Y=(z*k for z in(V,B,S,K,Y)); M=M*k
        if mixer.true_peak_db(M)>p['ceil']: M=mixer.limiter(M,ceil_db=p['ceil']+p['lim_trim'])
    for n,z in dict(vo=V,bed=B,sfx=S,layers=Y,knock=K).items(): sf.write(f'{out}/stem_{n}.wav',z.T,SR,subtype='PCM_24')
    sf.write(f'{out}/mix.wav',M.T,SR,subtype='PCM_24'); shutil.copy(f'{src}/mix_report.json',out)
if __name__=='__main__': master(sys.argv[1],sys.argv[2],**(json.loads(sys.argv[3]) if len(sys.argv)>3 else {}))
