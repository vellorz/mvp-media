import numpy as np, subprocess, wave
SR=48000; DUR=10.0; N=int(SR*DUR)
def load(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.int16).astype(np.float32)/32768
def onset(x,th=0.08):
    a=np.abs(x); i=np.argmax(a>th*a.max()); return i
def db(x): return 10**(x/20)
vo=load('vo.mp3'); mus=load('music.wav')
out=np.zeros(N); 
def put(x,t,g,align=True):
    if align: x=x[max(0,onset(x)-int(0.01*SR)):]
    i=int(t*SR); j=min(N,i+len(x)); out[i:j]+=x[:j-i]*g
put(vo,0.15,1.0,align=False)
voice=out.copy()
sfx=np.zeros(N)
def sput(name,t,gdb,dur=None,align=True,fade=0.05):
    x=load(name+'.mp3')
    if align: x=x[max(0,onset(x)-int(0.005*SR)):]
    if dur: x=x[:int(dur*SR)]; x[-int(fade*SR):]*=np.linspace(1,0,int(fade*SR))
    i=int(t*SR); j=min(N,i+len(x)); sfx[i:j]+=x[:j-i]*db(gdb)
sput('swoop',1.15,-14,dur=1.0)
sput('shimmer',2.80,-20,dur=0.6); sput('shimmer',4.93,-20,dur=0.6); sput('shimmer',7.30,-19,dur=0.7)
sput('thunk',97/30,-6); sput('thunk',132/30,-6)
sput('chuckle',7.04,-12,dur=0.7)
sput('twinkle',219/30,-20,dur=0.5)
# normalise stems: VO peaks reference
v_rms=np.sqrt(np.mean(voice[np.abs(voice)>0.02]**2))
m=mus/ (np.sqrt(np.mean(mus**2))+1e-9) * v_rms * db(-21)   # bed ~21 dB under voice (refs measured -22/-23)
mixd=voice+m+sfx*(v_rms/ (np.sqrt(np.mean(load('thunk.mp3')**2))+1e-9))*0.0 + sfx
# keep SFX under VO peaks
pk=np.percentile(np.abs(voice),99.5); sfx_pk=np.abs(sfx).max()
if sfx_pk>pk*0.8: mixd=voice+m+sfx*(pk*0.8/sfx_pk)
st=np.stack([mixd,mixd],1)
w=wave.open('mix_pre.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st,-1,1)*32767).astype(np.int16).tobytes()); w.close()
print('vo rms',v_rms,'sfx pk',sfx_pk,'vo pk',pk)
