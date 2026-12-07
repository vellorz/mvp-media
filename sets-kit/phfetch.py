#!/usr/bin/env python3
"""Fetch Poly Haven (CC0) assets into a cache. usage: phfetch.py hdri|tex|model ID [res]"""
import sys, os, json, urllib.request
_o=urllib.request.build_opener(); _o.addheaders=[("User-Agent","mvp-asset-fetch/1.0")]; urllib.request.install_opener(_o)
CACHE = os.environ.get("PH_CACHE", "/root/gap/kit/cache")
def get(url, dst):
    if os.path.exists(dst) and os.path.getsize(dst) > 0: return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    urllib.request.urlretrieve(url, dst + ".part"); os.replace(dst + ".part", dst); return dst
def files(i): return json.load(urllib.request.urlopen(f"https://api.polyhaven.com/files/{i}"))
def hdri(i, res="2k"):
    f = files(i)["hdri"][res]["hdr"]["url"]; return get(f, f"{CACHE}/hdri/{i}_{res}.hdr")
def tex(i, res="2k"):
    f = files(i); out = {}
    if "Diffuse" not in f:
        for alt in ("col_1", "col_01", "col_2", "col_03"):
            if alt in f: f["Diffuse"] = f[alt]; break
    for key, name in (("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough"), ("Displacement", "disp"), ("AO", "ao")):
        if key in f and res in f[key]:
            v = f[key][res].get("jpg") or f[key][res].get("png")
            out[name] = get(v["url"], f"{CACHE}/tex/{i}/{name}_{res}.{v['url'].rsplit('.', 1)[1]}")
    return out
def model(i, res="1k"):
    g = files(i)["gltf"][res]["gltf"]; d = f"{CACHE}/model/{i}_{res}"
    main = get(g["url"], f"{d}/{os.path.basename(g['url'])}")
    for rel, v in g.get("include", {}).items(): get(v["url"], f"{d}/{rel}")
    return main
if __name__ == "__main__":
    kind, i = sys.argv[1], sys.argv[2]; res = sys.argv[3] if len(sys.argv) > 3 else None
    r = {"hdri": hdri, "tex": tex, "model": model}[kind](i, *( [res] if res else []))
    print(json.dumps(r))
