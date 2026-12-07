#!/usr/bin/env python3
"""ambientCG (CC0) fetch: acgfetch.py ASSET_ID [res=2K-JPG] -> dict diff/nor/rough/disp/ao paths. Same keys as phfetch.tex."""
import sys, os, json, zipfile, urllib.request, urllib.parse
_o = urllib.request.build_opener(); _o.addheaders = [("User-Agent", "mvp-asset-fetch/1.0")]; urllib.request.install_opener(_o)
CACHE = os.environ.get("PH_CACHE", "/home/user/kit/cache")
def search(q, n=10, typ="Material"):
    d = json.load(urllib.request.urlopen(f"https://ambientcg.com/api/v2/full_json?type={typ}&q={urllib.parse.quote(q)}&limit={n}&sort=Popular"))
    return [a["assetId"] for a in d.get("foundAssets", [])]
def tex(aid, res="2K-JPG"):
    d = f"{CACHE}/acg/{aid}_{res}"; z = d + ".zip"
    if not os.path.isdir(d):
        os.makedirs(os.path.dirname(z), exist_ok=True)
        urllib.request.urlretrieve(f"https://ambientcg.com/get?file={aid}_{res}.zip", z + ".part"); os.replace(z + ".part", z)
        zipfile.ZipFile(z).extractall(d); os.remove(z)
    out = {}
    for f in os.listdir(d):
        lf = f.lower()
        for key, tag in (("diff", "_color."), ("nor", "_normalgl."), ("rough", "_roughness."), ("disp", "_displacement."), ("ao", "_ambientocclusion.")):
            if tag in lf: out[key] = os.path.join(d, f)
    return out
if __name__ == "__main__":
    import urllib.parse
    if sys.argv[1] == "search": print(search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10))
    else: print(tex(sys.argv[1], *(sys.argv[2:3] or [])))
