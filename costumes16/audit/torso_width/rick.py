import numpy as np, json
# name, video, type, shoulder(10%), mid(50%), widest(50-95%), torsoH/HW  (None = hidden)
R=[('cowboy07','#07','regular',.76,.79,None,None),('redshirt07','#07','regular',.64,.78,.78,.92),('woman09','#09','regular',.61,.66,.66,.97),
('police13','#13','round',.74,.84,.84,.88),('glasses13','#13','regular',.65,.75,.74,.95),('candle17','#17','robe',.80,.90,None,None),
('yellow21','#21','regular',.68,.70,.70,.84),('white22','#22','tunic',.79,.77,.77,1.14),('greenR22','#22','round',.75,.91,.94,.77),
('blue22','#22','tunic',.65,.71,.72,1.24),('vest23','#23','slim',.57,.55,None,None),('tophat23','#23','regular',.61,.74,.74,.83),
('small23','#23','slim',.56,.58,.58,.86),('ranger24','#24','regular',.56,.69,.72,.86),('purple25','#25','regular',.74,.84,.86,.86),
('tealL25','#25','regular',.61,.75,.75,.86),('armour25','#25','round',.75,.86,.87,.76),('whitehat25','#25','slim',.58,.67,.67,.95),
('farmer05','#05','regular',.61,.66,.66,.92),('bicorne04','#04','round',.93,1.00,1.00,1.10)]
def st(v):
    v=[x for x in v if x is not None]
    if not v: return None
    q=np.percentile(v,[25,50,75]); return dict(n=len(v),med=round(float(q[1]),3),iqr=[round(float(q[0]),3),round(float(q[2]),3)])
out={}
groups={'all_capsule':[r for r in R if r[2] in('regular','slim','round')],'regular':[r for r in R if r[2]=='regular'],'slim':[r for r in R if r[2]=='slim'],'round':[r for r in R if r[2]=='round'],'tunic/robe':[r for r in R if r[2] in('tunic','robe')],'all':R}
for g,rs in groups.items():
    out[g]={k:st([r[i] for r in rs]) for k,i in (('shoulder',3),('mid',4),('widest',5),('torsoH',6))}
    print(g,{k:(v['med'],v['iqr'],v['n']) if v else None for k,v in out[g].items()})
json.dump(dict(rows=R,stats=out),open('rick_tw.json','w'),indent=1)
