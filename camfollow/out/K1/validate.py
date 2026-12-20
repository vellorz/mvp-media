from pathlib import Path
import ast, json, subprocess,sys
out=Path('out/K1')
files=['camfollow.py','camfollow_check.py','camgate.py','rickfollow.py','test/test_cases.py','out/K1/tool.py']
for f in files: ast.parse(Path(f).read_text())
data=json.loads((out/'new').glob('*.json').__next__().read_text())
data['follow_share']=None
(out/'missing.json').write_text(json.dumps(data))
def gate(*args):
    return subprocess.run([sys.executable,'-I','-B','camgate.py','selftest',*args],capture_output=True).returncode
r=dict(parsed=files,missing=gate(out/'missing.json'),empty=gate(),explicit=gate('--band','rickband.json',*sorted((out/'new').glob('*.json'))))
print(r)
(out/'validation.json').write_text(json.dumps(r))
assert (r['missing'],r['empty'],r['explicit'])==(1,2,0)
