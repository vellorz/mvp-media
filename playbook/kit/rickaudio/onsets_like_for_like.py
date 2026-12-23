import sys,os,numpy as np,soundfile as sf,librosa
from concurrent.futures import ProcessPoolExecutor as P
SR=48000
def st(x):
    oe=librosa.onset.onset_strength(y=x,sr=SR,hop_length=512);on=librosa.onset.onset_detect(onset_envelope=oe,sr=SR,hop_length=512,wait=4)
    return len([o for o in on if oe[o]>oe.mean()+3*oe.std()])/(len(x)/SR)*10
def f(p):
    rd=lambda k: librosa.resample(sf.read(f'{p}_{k}.wav',dtype='float32')[0].mean(1),orig_sr=44100,target_sr=SR,res_type='soxr_mq')
    m,s=rd('music'),rd('sfx');return os.path.basename(p),st(m+s),st(m),st(s)
if __name__=='__main__':
    with P(2) as e: R=list(e.map(f,sys.argv[1:]))
    r=np.array([x[1:] for x in R if x[0][0]=='r']);print('RICK n',len(r),'nov/music/sfx p10,med,p90',np.percentile(r,[10,50,90],0).T.round(1).tolist())
    for x in R:
        if x[0][0]!='r': print(x[0],np.round(x[1:],1))
