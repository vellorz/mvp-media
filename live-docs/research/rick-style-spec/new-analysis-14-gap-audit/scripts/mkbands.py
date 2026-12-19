"""Build rick_bands.json (p10/p50/p90 across Rick's 24 videos) for rickcheck.py."""
import json,glob,os,csv,numpy as np,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rickcheck import summ_csv
OUT='/root/gap/out'; B={}
vals={}
for f in sorted(glob.glob(OUT+'/*.csv')):
    n=os.path.basename(f)[:-4]
    if not n[:2].isdigit(): continue
    for k,v in summ_csv(f).items(): vals.setdefault(k,[]).append(v)
for k,v in vals.items(): B[k]=[float(x) for x in np.percentile(v,[10,50,90])]
a=list(csv.DictReader(open(OUT+'/audio_stats.csv'))); a=[x for x in a if x['video'][:2].isdigit()]
for k in ['vo_minus_bed_med','bed_range_p5_p95','bed_low250','bed_hi4k','strong_onsets_per10s','tempo']:
    B['audio_'+k]=[float(x) for x in np.percentile([float(x[k]) for x in a],[10,50,90])]
B['cap_centre_y']=[0.691,0.703,0.706]; B['cap_xheight']=[0.0198,0.0206,0.0208]; B['cap_stroke_px540']=[3.8,3.8,4.6]
B['head_w_p50']=[0.18,0.219,0.26]; B['head_w_p75']=[0.24,0.287,0.33]; B['head_centre_y']=[0.40,0.444,0.48]
json.dump(B,open(os.path.dirname(os.path.abspath(__file__))+'/rick_bands.json','w'),indent=1); print(json.dumps(B))
