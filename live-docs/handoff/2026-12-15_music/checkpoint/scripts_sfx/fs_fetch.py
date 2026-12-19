# usage: python3 -I fs_fetch.py results.jsonl outdir "excl_ids" "recat id:cat,..."
# dedupes, verifies CC0 on sound page, downloads hq preview mp3 -> outdir/<id>.mp3, writes outdir/meta.jsonl
import sys, json, subprocess, os, re
src, outdir, excl, recat = sys.argv[1], sys.argv[2], set(sys.argv[3].split()), dict(x.split(':') for x in sys.argv[4].split(',') if x)
os.makedirs(outdir, exist_ok=True)
seen, meta = set(), open(os.path.join(outdir, 'meta.jsonl'), 'w')
for l in open(src):
    r = json.loads(l)
    if r['id'] in seen or r['id'] in excl: continue
    seen.add(r['id'])
    r['cat'] = recat.get(r['id'], r['cat'])
    page = subprocess.run(['curl', '-s', '-m', '40', '-L', r['page']], capture_output=True, text=True).stdout
    lic = re.findall(r'creativecommons\.org/(?:publicdomain|licenses)/[a-z0-9.\-/]+', page)
    r['licence_url'] = lic[0] if lic else ''
    if not lic or 'publicdomain/zero' not in lic[0]:
        print('SKIP licence', r['id'], lic[:1]); continue
    r['licence_url'] = 'https://' + lic[0].rstrip('/') + '/'
    f = os.path.join(outdir, r['id'] + '.mp3')
    rc = subprocess.run(['curl', '-s', '-m', '120', '-f', '-o', f, r['mp3']]).returncode
    if rc: print('FAIL dl', r['id']); continue
    meta.write(json.dumps(r) + '\n')
print('done', len(seen))
