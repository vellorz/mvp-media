"""Merge G70 uniforms (cowboy, gunslinger, conductor, pirate_capt, captain_navy, chef) into rick_outfits.json: python3 merge_outfits_g57.py PATH/rick_outfits.json
Writes PATH.bak_g70 first; idempotent. Per-view keys ('oldrail@qL') are added beside the front key for builders
that support per-view outfits (rule 605); angleq.py stays the fallback for kinds without one."""
import json,sys,os,shutil
p=sys.argv[1]; new=json.load(open(os.path.join(os.path.dirname(__file__),'outfits70/outfits_g70.json')))
if not os.path.exists(p+'.bak_g70'): shutil.copy(p,p+'.bak_g70')
d=json.load(open(p))
for k,v in new.items():
    if k.startswith('_'): continue
    if k in d and 'top' in d[k] and 'top' not in v: v['top']=d[k]['top']
    d[k]=v
json.dump(d,open(p,'w')); print('merged',[k for k in new if not k.startswith('_')])
