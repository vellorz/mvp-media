# timing_export.py plan.json edl.json out.json wav : frame-based timing JSON for the 30 fps timeline (frame 0 = VO start)
import json,os,sys,soundfile as sf,numpy as np,pyloudnorm as pl
p=json.load(open(sys.argv[1])); edl=json.load(open(sys.argv[2])); wav=sys.argv[4]
H=os.path.dirname(os.path.abspath(__file__))+'/..'
cat={c['file']:c for c in json.load(open(H+'/checkpoint/sfx_catalog.json'))}
acts=sorted(edl['clips'][0]['actions'],key=lambda x:x['t']); ev=[]
for s,a in zip(sorted(p['sfx'],key=lambda x:x['t']),acts):
    rel=s['file'].split('sfx_kit/')[-1]; c=cat.get(rel,{})
    ev.append(dict(frame=a['frame'],t=s['t'],shot=a['shot'],kind=a['kind'],what=a['what'],file='checkpoint/sfx_kit/'+rel,gain_db=s['gain_db'],pan=s['pan'],licence=c.get('licence','CC0 1.0'),source=c.get('source_url','')))
y,sr=sf.read(wav); L=len(y)/sr
cues=[dict(file='assets/music/'+os.path.basename(c['file']),start_f=round(c['start']*30),end_f=round(min(c['end'],L)*30),file_in_s=round(c['in'],3),fade_in=c['fade_in'],fade_out=c['fade_out']) for c in p['cues']]
T=dict(fps=30,frame0='VO start (vo_final_v2_narrator690.wav, 56.50 s)',length_frames=round(L*30),wav=os.path.basename(wav)+' (48 kHz stereo, VO+bed+SFX premixed)',
 stems=[os.path.basename(wav).replace('.wav','_bed.wav'),os.path.basename(wav).replace('.wav','_sfx.wav')],
 note='SFX frames INFERRED from rvk6_shotplan; re-time on renders: edit edl_full.json frames (t=frame/30), run sfxsync.py then rickmix2.py, then this script',
 music_cues=cues,dips=[dict(start_f=round(d['t0']*30),end_f=round(d['t1']*30),db=d['db']) for d in p.get('dips',[])],sfx=ev,
 checks=dict(LUFS=round(pl.Meter(sr).integrated_loudness(y),1),peak_dbfs=round(20*np.log10(np.abs(y).max()),1),sfx_per_min=round(len(ev)/L*60,1)))
json.dump(T,open(sys.argv[3],'w'),indent=1); print(T['length_frames'],T['checks'])
