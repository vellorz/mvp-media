# fetch Poly Haven 1k glTF models (CC0) into /root/cc/ph/<id>/, skip if over MAXMB
import json, os, sys, urllib.request
MAXMB = float(os.environ.get('MAXMB', '60'))
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'blender-asset-fetch/1.0'}), timeout=120).read()
for mid in sys.argv[1:]:
    d = f'/root/cc/ph/{mid}'
    if os.path.exists(f'{d}/{mid}.gltf'): print('HAVE', mid); continue
    try: f = json.loads(get(f'https://api.polyhaven.com/files/{mid}'))['gltf']['1k']['gltf']
    except Exception as e: print('NOFILE', mid, e); continue
    tot = f.get('size', 0) + sum(v.get('size', 0) for v in f.get('include', {}).values())
    if tot > MAXMB * 1e6: print('TOOBIG', mid, round(tot / 1e6, 1)); continue
    os.makedirs(d, exist_ok=True)
    open(f'{d}/{mid}.gltf', 'wb').write(get(f['url']))
    for p, v in f.get('include', {}).items():
        os.makedirs(os.path.dirname(f'{d}/{p}'), exist_ok=True); open(f'{d}/{p}', 'wb').write(get(v['url']))
    print('OK', mid, round(tot / 1e6, 1))
