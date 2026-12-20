"""Execute test functions without pytest, using only the parametrizations in this suite."""
import ast,sys,tempfile,types,traceback
from pathlib import Path
import PIL.Image,os,uuid
d=Path(os.environ['TEMP'])/uuid.uuid4().hex
d.mkdir()
if len(sys.argv)>2:
    sys.path.insert(0,sys.argv[2])
    import lightonchar_check
p=Path('test_lightonchar.py').resolve()
tree=ast.parse(p.read_text())
env={'__file__':str(p),'__name__':'direct'}
tests={}
for node in tree.body[:]:
    if isinstance(node,ast.Import) and node.names[0].name=='pytest':
        tree.body.remove(node)
    if isinstance(node,ast.FunctionDef) and node.name.startswith('test_'):
        tests[node.name]=[node.args.args and node.args.args[0].arg=='tmp_path',
                          node.decorator_list.pop().args[1] if node.decorator_list else None]
exec(compile(tree,str(p),'exec'),env)
n=bad=0
with open(sys.argv[1],'w',newline='') as f:
    for name,(tmp,expr) in tests.items():
        for args in eval(compile(ast.Expression(expr),str(p),'eval'),env) if expr else [()]:
            q=Path(d)/str(n)
            q.mkdir()
            args=args if isinstance(args,tuple) else (args,)
            if name=='test_grid':
                m=env['case'](q/'disc.png',*args)
                if n==0:
                    w=env['csv'].DictWriter(f,m)
                    w.writeheader()
                w.writerow(m)
            try: env[name](*(([q] if tmp else [])+list(args)))
            except Exception:
                if bad<4: print(name,args);traceback.print_exc()
                bad+=1
            n+=1
print(n-bad,'passed',bad,'failed (direct)')
sys.exit(bool(bad))
