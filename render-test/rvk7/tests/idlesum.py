import json,sys
for line in open(sys.argv[1]):
    if not line.startswith('IDLE '): continue
    for s,ch in json.loads(line[5:]).items():
        for c,v in ch.items():
            if not v: continue
            ok=sum(x>1.0 for x in v)/len(v); st=mx=0
            for x in v:
                st = st+1 if x<=1.0 else 0; mx=max(mx,st)
            print('%s %-16s >1px %3.0f%%  maxfrozen %3d f %s'%(s,c.split('_',1)[1],ok*100,mx,'PASS' if ok>=.95 and mx<=3 else 'FAIL'))
