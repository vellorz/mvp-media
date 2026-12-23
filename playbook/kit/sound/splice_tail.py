import numpy as np, subprocess, sys
from scipy.io import wavfile
def rd(p):
    x=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(x,np.float32).reshape(-1,2).astype(float)
for k,o,n in(('A','/home/user/snd/A/mix/t_balloon/mix.wav','/home/user/snd/A/mix/t_balloon2/mix.wav'),('B','/home/user/snd/B/mix/t_beethoven/mix.wav','/home/user/snd/B/mix/t_beethoven2/mix.wav')):
    m=rd(f'/tmp/w/mix_{k}.wav'); a=rd(o); b=rd(n); N=min(len(a),len(b),len(m)); d=np.zeros_like(m); d[:N]=b[:N]-a[:N]
    e=np.abs(d).max(1); i=np.where(e>.01)[0]; print(k,'diff from',i[0]/48000,'to',i[-1]/48000,'max',e.max())
    t0=int(64.3*48000); w=np.zeros(len(m)); w[t0:]=1; w[t0:t0+4800]=np.linspace(0,1,4800); out=m+d*w[:,None]; print('peak',np.abs(out).max(), 'old',np.abs(m).max()); out=np.clip(out,-.83,.83) if np.abs(out).max()>.83 else out
    wavfile.write(f'/tmp/w/mix2_{k}.wav',48000,out.astype(np.float32))
