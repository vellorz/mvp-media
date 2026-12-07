import sys,json,numpy as np,glob,os
sys.path.insert(0,'/root/g152'); from parse import parse
R=json.load(open('/root/g152/rick_parse.json')); M=json.load(open('/root/g152/meta.json'))
out={}
for i,r0 in R.items():
    r=parse(f'/root/g154/rick/{int(i):03d}.png'); 
    if r: r['type']=r0['type']; r['v']=r0['v']; r['t']=r0['t']; r['aspect']=M[int(i)]['box'][2]/M[int(i)]['box'][3]
    out[i]=r
json.dump(out,open('/root/g154/scratch/rick_parse_sq.json','w'),default=float)
