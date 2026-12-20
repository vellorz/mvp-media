"""Exercise plan dispatch without pretending to evaluate Blender transforms."""
import ast,json
from pathlib import Path
out=Path(__file__).resolve().parent
root=out.parents[1]
from types import SimpleNamespace as NS
results={}
for label,src in [('original',out/'baseline'),('fixed',root)]:
    calls=[]
    def capture(name):
        def call(*args,**kwargs):
            calls.append([name,args,kwargs])
        return call
    env={k:capture(k) for k in ['chain','follow','whip','crash']}
    env.update(bpy=NS(data=NS(objects={'A':NS(data=True),'B':NS(data=False)})),_curve=lambda data,*args: True if data else None)
    node=next(n for n in ast.parse((src/'camfollow.py').read_text()).body if getattr(n,'name','')=='apply_plan')
    exec(compile(ast.Module([node],[]),str(src), 'exec'),env)
    plan={'shots':[dict(shot='a',cam='A',f0=1,f1=120,follow=[dict(subject='second',f0=80,f1=145),dict(subject='first',f0=20,f1=75)]),dict(shot='b',cam='B',f0=121,f1=240,whip_in={'dir':1})]}
    env['apply_plan'](plan)
    results[label]=calls
    assert plan['shots'][0]['follow'][0]['f1']==145
(out/'dispatch.json').write_text(json.dumps(results,indent=2))
f=[(a[1],a[2],a[3],kw['shot_start']) for k,a,kw in calls if k=='follow']
assert f==[('first',20,75,1),('second',80,120,76)]
assert calls[-1][1][:3]==('A',121,'B')
assert [kw['preserve_lens'] for k,a,kw in calls if k=='chain']==[True,False]
print(f)
