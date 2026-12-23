"""castgate.py SCRIPT.txt [LINES.json CAST.wav LISTEN.md] : the one check for character voices, runs checkvoices.py too.
No quoted line in the script = PASS with the script alone. Otherwise LISTEN.md holds the results of listen_test.md, one row each:
  TRAP 1                                   score of the known bad voice, must be 4 or less
  VOICE "I can bake" 9 8 accept            every line a character speaks: two separate listens, all 8 or more
  VOICE "Burnt" 8 8 8 accept              a line of one or two words: three listens, two can pass by luck
  NARRATOR "Burnt" 3 rounds: why           a line given back to the narrator after 3 failed rounds"""
import os, re, subprocess, sys, tempfile
norm = lambda s: ' '.join(re.findall(r"[a-z0-9']+", s.lower().replace('\u2019', "'")))
QUOTE = r'[\u201c"]([^\u201d"]+)[\u201d"]'
text = open(sys.argv[1], encoding='utf-8').read(); quoted = re.findall(QUOTE, text)
if not quoted: print('CASTGATE PASS no quoted lines'); sys.exit(0)
if len(sys.argv) < 5: sys.exit('CASTGATE FAIL %d quoted lines, but no lines file, voice track or listening test' % len(quoted))
listen = open(sys.argv[4], encoding='utf-8').read().replace('\u201c', '"').replace('\u201d', '"'); bad = []
trap = re.search(r'^TRAP (\d+)\s*$', listen, re.M)
if not trap or int(trap[1]) > 4: bad.append('the listener did not reject the known bad voice')
voice = {norm(t): [int(x) for x in n.split()] for t, n in re.findall(r'^VOICE "([^"]+)" ((?:\d+ ){2,})accept\s*$', listen, re.M)}
back = {norm(t) for t in re.findall(r'^NARRATOR "([^"]+)" 3 rounds: \S.*$', listen, re.M)}
for q in quoted:
    k = norm(q)
    if k in back: text = re.sub('[\u201c"]' + re.escape(q) + '[\u201d"]', ' ', text); continue
    if k not in voice: bad.append(f'no accepted listening test: "{q}"')
    elif len(k.split()) < 3 and len(voice[k]) < 3: bad.append(f'one or two words need three listens: "{q}"')
    elif min(voice[k]) < 8: bad.append(f'scored below 8: "{q}"')
if set(map(norm, quoted)) - back:
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False, encoding='utf-8') as t: t.write(text)
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'checkvoices.py'), sys.argv[2], sys.argv[3], t.name], capture_output=True, text=True); os.unlink(t.name)
    print(r.stdout, end='')
    if r.returncode or 'CASTCHECK PASS' not in r.stdout: bad.append('checkvoices.py: ' + (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or ['no output'])[-1])
print('CASTGATE', 'FAIL ' + '; '.join(bad) if bad else 'PASS'); sys.exit(bool(bad))
