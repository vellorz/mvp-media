# Convert selected sources to 48 kHz wav in /tmp/lib/sfx/<cat>/, trim leading silence, write catalog.json
import json, os, re, subprocess
OUT = '/tmp/lib/sfx'
CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'
MAXLEN = {'ambience_room_street_wind': 45, 'crowd': 30}
items = []
for l in open('/tmp/lib/scripts_sfx/oga_manifest.tsv'):
    p, c, s, d = l.rstrip('\n').split('\t')
    items.append(dict(src=p, cat=c, source_url=s, licence='CC0 1.0', licence_url=CC0, desc=d,
                      name='oga_' + re.sub(r'[^A-Za-z0-9]+', '_', os.path.splitext(os.path.basename(p))[0]).strip('_')))
for l in open('/tmp/lib/dl/fs/meta.jsonl'):
    r = json.loads(l)
    slug = re.sub(r'[^A-Za-z0-9]+', '_', os.path.splitext(r['title'])[0]).strip('_')[:40]
    items.append(dict(src='/tmp/lib/dl/fs/%s.mp3' % r['id'], cat=r['cat'], source_url=r['page'] + ' (preview ' + r['mp3'] + ')',
                      licence='CC0 1.0', licence_url=r['licence_url'],
                      desc='freesound "%s" by %s (query: %s; 128k mp3 preview)' % (r['title'], r['user'], r['query']),
                      name='fs%s_%s' % (r['id'], slug)))
def probe(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().replace('N/A','0') or 0)
def peak(f):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.search(r'max_volume: ([-\d.]+) dB', e); return float(m.group(1)) if m else None
cat = []
for it in items:
    od = os.path.join(OUT, it['cat']); os.makedirs(od, exist_ok=True)
    of = os.path.join(od, it['name'] + '.wav')
    mx = MAXLEN.get(it['cat'], 8)
    af = 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.003,atrim=0:%d,aresample=48000' % mx
    if probe(it['src']) > mx + 0.5: af += ',afade=t=out:st=%.2f:d=0.5' % (mx - 0.5)
    r = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', it['src'], '-af', af, '-ar', '48000', '-c:a', 'pcm_s16le', of], capture_output=True, text=True)
    if r.returncode: print('ERR', it['src'], r.stderr[:200]); continue
    L = probe(of)
    if L < 0.03: print('EMPTY', of); os.remove(of); continue
    cat.append(dict(file=os.path.relpath(of, OUT), category=it['cat'], source_url=it['source_url'], licence=it['licence'],
                    licence_url=it['licence_url'], length_s=round(L, 3), peak_dbfs=peak(of), description=it['desc']))
json.dump(cat, open(os.path.join(OUT, 'catalog.json'), 'w'), indent=1)
from collections import Counter
print(len(cat), Counter(c['category'] for c in cat))
