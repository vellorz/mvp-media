"""cuepick.py: rank CC0 library cues for each story beat (genre-fit step, RECIPE v2.1 + BA.5/BA.8).
usage: cuepick.py beats.json [--top 5] [--fetch]
beats.json = [{"t0": 0.0, "t1": 15.7, "mood": "quirky|suspense|warm|triumphant|mischief|wonder", "note": "hook: bookseller"}...]
Score = Rick fit (AST similarity rank, ast_rank.json) + mode (Rick ~97 % minor: minor +1) + tempo window per mood + low-band sanity,
minus repeats (a track is used once per video). --fetch downloads the picks from archive.org (CC0 FreePD mirror) to assets/music/.
All picks are CC0; licence rows come from checkpoint/music_catalog.json (copy them into LICENCES_used.json)."""
import json, os, sys, subprocess, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)) + '/..'
cat = {os.path.basename(c['file']).rsplit('.', 1)[0]: c for c in json.load(open(H + '/checkpoint/music_catalog.json'))}
key = {os.path.basename(k).rsplit('.', 1)[0]: v for k, v in json.load(open(H + '/libkey.json')).items()}
ast = {n.rsplit('.', 1)[0]: s for s, n in json.load(open(H + '/checkpoint/ast_rank.json'))}
amin, amax = min(ast.values()), max(ast.values())
TEMPO = {'quirky': (105, 130), 'mischief': (105, 135), 'suspense': (80, 120), 'warm': (78, 108), 'triumphant': (108, 135), 'wonder': (80, 115)}
STYLE = {'quirky': ('comedy', 'quirky', 'upbeat'), 'mischief': ('comedy', 'quirky'), 'suspense': ('scoring', 'mystery', 'horror', 'comedy'),
         'warm': ('misc', 'scoring', 'world', 'upbeat'), 'triumphant': ('upbeat', 'comedy', 'world'), 'wonder': ('scoring', 'misc')}
SPARSE = {'Cartoon Pizzicato'}   # internal silences -> owner 'dead space' (BA.5); always run GAPCHECK on the mix
def score(n, mood):
    k = key.get(n); c = cat.get(n, {}); s = 0.0; why = []
    if n in SPARSE: s -= 2; why.append('SPARSE (dead space)')
    if n in ast: a = (ast[n] - amin) / (amax - amin + 1e-9); s += 2 * a; why.append(f'rick-AST {a:.2f}')
    if k and 'key' in k:
        if k['key'].endswith('m'): s += 1; why.append('minor ' + k['key'])
        else: why.append('major ' + k['key'])
        lo, hi = TEMPO[mood]; t = k['tempo']; t2 = [t, t * 2, t / 2]
        if any(lo <= x <= hi for x in t2): s += 0.7; why.append(f'tempo {t}')
        if k['low250'] > .9: s -= .4; why.append('bassy')
        if k['dur'] < 25: s -= 1; why.append('short')
    if any(w in c.get('style_guess', '').lower() for w in STYLE[mood]): s += .4
    return s, why
beats = json.load(open(sys.argv[1])); top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 5
used = set(); plan = []
for b in beats:
    r = sorted(((score(n, b['mood']), n) for n in set(cat) | set(key)), reverse=True)
    r = [x for x in r if x[1] not in used]
    print(f"\n{b['t0']:.2f}-{b['t1']:.2f} {b['mood']} {b.get('note','')}")
    for (s, why), n in r[:top]: print(f'  {s:4.2f}  {n}  ({", ".join(why)})')
    used.add(r[0][1]); plan.append(dict(b, pick=r[0][1], url=cat.get(r[0][1], {}).get('source_url'), licence=cat.get(r[0][1], {}).get('licence')))
json.dump(plan, open(sys.argv[1].replace('.json', '_picks.json'), 'w'), indent=1)
if '--fetch' in sys.argv:
    os.makedirs(H + '/assets/music', exist_ok=True)
    for p in plan:
        out = f"{H}/assets/music/{p['pick']}.flac"
        if os.path.exists(out) or not p['url']: continue
        tmp = '/tmp/cuepick_dl.mp3'; subprocess.run(['curl', '-sL', '-o', tmp, p['url']], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, out], check=True); print('fetched', out)
