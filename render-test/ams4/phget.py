import json, os, sys, urllib.request
op = urllib.request.build_opener(); op.addheaders = [("User-Agent", "Mozilla/5.0 (blender-asset-fetch)")]; urllib.request.install_opener(op)
M = sys.argv[1:]
for m in M:
    d = f'/root/cc/ph/{m}'
    if os.path.exists(f'{d}/{m}.gltf'): print('have', m); continue
    try:
        info = json.load(urllib.request.urlopen(f'https://api.polyhaven.com/files/{m}', timeout=60))
        g = info['gltf']['1k']['gltf']
        os.makedirs(d, exist_ok=True)
        for rel, v in g['include'].items():
            p = f'{d}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True)
            urllib.request.urlretrieve(v['url'], p)
        urllib.request.urlretrieve(g['url'], f'{d}/{m}.gltf')
        print('ok', m, flush=True)
    except Exception as e: print('FAIL', m, e, flush=True)
