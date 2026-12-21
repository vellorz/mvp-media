# rep.py ROWS.json : insert rows at the end of a section of the shared report (re-reads right before writing)
import json,sys
P='/mnt/project-files/mock-run-2026-12-19/assembly/DRAFT_CHECK_REPORT.md'; R=json.load(open(sys.argv[1])); s=open(P).read()
i2=s.index('## 2. Faults caught'); i3=s.index('## 3. Found by the owner')
s1,s2,s3=s[:i2],s[i2:i3],s[i3:]
for x in R.get('checks',[]): s1=s1.rstrip('\n')+'\n- '+x+'\n'
for r in R.get('faults',[]):
    s2=s2.rstrip('\n')+'\n| '+' | '.join(r)+' |\n'
for a,b in R.get('replace',[]): assert a in s2,a; s2=s2.replace(a,b)
open(P,'w').write(s1.rstrip('\n')+'\n\n'+s2.rstrip('\n')+'\n\n'+s3); print('ok',len(s))
