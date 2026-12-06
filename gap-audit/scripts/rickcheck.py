#!/usr/bin/env python3
"""One gate against Rick's measured bands (gap audit Dec 6 2026).
usage: rickcheck.py VIDEO.mp4 [--vo VO.wav --bed BED.wav]   (stems from the mix; without them audio is skipped)
Runs vstats (every frame at 540x960) + caption, head and audio probes; prints PASS/FAIL per measure vs Rick p10-p90.
Head/caption bands with few samples are guidance (marked ~)."""
import sys,os,json,subprocess,tempfile,glob,csv
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
def summ_csv(f):
    r=list(csv.DictReader(open(f))); d={k:np.array([float(x[k]) for x in r]) for k in r[0]}
    g,p,hd=d['gmot'],d['p90mot'],d['hd']; cuts=int(((hd>0.45)&(np.r_[0,hd[:-1]]<0.45)).sum()); dur=d['t'][-1]
    return dict(luma=np.median(d['luma']),sat=np.median(d['sat']),p2=np.median(d['p2']),p98=np.median(d['p98']),edge=np.median(d['edge']),
                tex=np.median(d['tex']),colorful=np.median(d['colorful']),cam_moving=np.mean(g>0.5),cam_fast=np.mean(g>3.0),
                hardcuts_per10s=cuts/dur*10,blank_frames=np.mean(d['edge']<0.02),dark_frames=np.mean(d['luma']<0.25))
def main():
    a=sys.argv[1:]; vid=a[0]; vo=bed=None
    if '--vo' in a: vo=a[a.index('--vo')+1]
    if '--bed' in a: bed=a[a.index('--bed')+1]
    B=json.load(open(HERE+'/rick_bands.json')); tmp=tempfile.mkdtemp()
    subprocess.run([sys.executable,HERE+'/vstats.py',vid,tmp],check=True,stdout=subprocess.DEVNULL)
    name=os.path.splitext(os.path.basename(vid))[0]; M=summ_csv(f'{tmp}/{name}.csv')
    sys.path.insert(0,HERE)
    import cv2; from heads import heads; from captions import cap; from capxh import xh
    st=sorted(glob.glob(f'{tmp}/stills/{name}/*.jpg')); W=[];Y=[];C=[];X=[];S=[]
    for f in st:
        im=cv2.imread(f); hs=heads(im)
        if hs: b=max(hs,key=lambda t:t[2]); W.append(b[2]/540); Y.append((b[1]+b[3]/2)/960)
        c=cap(im)
        if c: C.append(c['cy']); S.append(c['stroke'])
        x=xh(im)
        if x: X.append(x[0])
    from shotcolour import shotcol
    sc_=shotcol(vid); M.update(shot_luma_sd=sc_['luma_sd'],shot_luma_step=sc_['step_luma'],shot_sat_sd=sc_['sat_sd'],shot_hue_step=sc_['step_hue'])
    if W: M['head_w_p50']=np.median(W); M['head_w_p75']=np.percentile(W,75); M['head_centre_y']=np.median(Y)
    if C: M['cap_centre_y']=np.median(C); M['cap_stroke_px540']=np.median(S)
    if X: M['cap_xheight']=np.median(X)
    if vo and bed:
        import soundfile as sf, librosa
        v,sr=sf.read(vo); b,sr2=sf.read(bed); v=v.mean(1) if v.ndim>1 else v; b=b.mean(1) if b.ndim>1 else b
        if sr2!=sr: b=librosa.resample(b,orig_sr=sr2,target_sr=sr)
        n=min(len(v),len(b)); v,b=v[:n],b[:n]; hop=int(sr*0.1); db=lambda x:20*np.log10(np.maximum(x,1e-6))
        rv=librosa.feature.rms(y=v,frame_length=hop*2,hop_length=hop)[0]; rb=librosa.feature.rms(y=b,frame_length=hop*2,hop_length=hop)[0]
        sp=db(rv)>db(rv).max()-25; M['audio_vo_minus_bed_med']=float(np.median(db(rv[sp])-db(rb[sp])))
        bw=np.array([db(np.sqrt(np.mean(rb[i:i+10]**2))) for i in range(0,len(rb)-10,10)]); M['audio_bed_range_p5_p95']=float(np.percentile(bw,95)-np.percentile(bw,5))
        S_=np.abs(librosa.stft(b,n_fft=4096,hop_length=2048))**2; fr=librosa.fft_frequencies(sr=sr,n_fft=4096)
        M['audio_bed_low250']=float(S_[fr<250].sum()/S_.sum()); M['audio_bed_hi4k']=float(S_[fr>4000].sum()/S_.sum())
        oe=librosa.onset.onset_strength(y=b,sr=sr,hop_length=512); on=librosa.onset.onset_detect(onset_envelope=oe,sr=sr,hop_length=512,wait=4)
        M['audio_strong_onsets_per10s']=len([o for o in on if oe[o]>oe.mean()+3*oe.std()])/(n/sr)*10
        M['audio_tempo']=float(np.atleast_1d(librosa.beat.beat_track(y=b,sr=sr)[0])[0])
    soft={'shot_luma_sd','shot_luma_step','shot_sat_sd','shot_hue_step','head_w_p50','head_w_p75','head_centre_y','cap_xheight','cap_stroke_px540'}
    NB=json.load(open(HERE+'/rick_bands_newest5.json')) if os.path.exists(HERE+'/rick_bands_newest5.json') else {}
    fails=0; print(f'{"measure":28s} {"ours":>9s}   Rick p10 / p50 / p90 (24 videos)   newest-5 median')
    for k,(lo,md,hi) in B.items():
        if k not in M: continue
        x=float(M[k]); ok=lo-1e-9<=x<=hi+1e-9
        if k in ('blank_frames','dark_frames'): ok=x<=max(hi,0.05 if k=='blank_frames' else 0.02)
        if k=='p98': ok=x>=0.98
        tag='PASS' if ok else ('~' if k in soft else 'FAIL'); fails+=(not ok and k not in soft)
        nb=f'{NB[k][1]:.3f}' if k in NB else '  -  '
        print(f'{k:28s} {x:9.3f}   {lo:.3f} / {md:.3f} / {hi:.3f}   {tag:4s}   {nb}')
    print('RESULT', 'PASS' if not fails else f'{fails} FAIL'); return fails
if __name__=='__main__': sys.exit(1 if main() else 0)
