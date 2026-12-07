import csv,subprocess,sys
TY=('walk','carry','sit','stand-up','body-turn','startle','flinch','hit','bend','kneel','celebrate','jump','fall','run','creep','pick-up','put-down','throw','push','lean (talk','wave','point','grab')
rows=[r for r in csv.reader(open('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/motion/catalog/ALL.tsv'),delimiter='\t') if len(r)>9 and r[9].startswith('yes') and r[4].startswith(TY)]
print(len(rows),flush=True)
for r in rows:
    v,t0,t1,ty=r[0],float(r[1]),float(r[2]),r[4]
    if v=='20': continue
    st=max(0,t0-0.2); du=max(1.2,t1-t0+0.7); lab=f"{v}_{t0}_{ty.split('/')[0].split(' ')[0]}"
    p=subprocess.run(['python3','autohead.py',v,str(st),str(du),lab],capture_output=True,text=True); q=subprocess.run(['python3','discauto.py',lab],capture_output=True,text=True); p.stdout=p.stdout.strip()+' || '+q.stdout.strip()
    print(ty,'|',(p.stdout.strip() or p.stderr.strip().splitlines()[-1] if (p.stdout.strip() or p.stderr.strip()) else 'none'),flush=True)
