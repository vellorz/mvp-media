"""Merge outfits_c16.json (src/base/details per re-traced id) over rick_outfits.json; keeps top/glasses. Never edits the source."""
import json,copy
SRC='/home/user/rvksrc/rick_outfits.json'; NEW='/home/user/mm/costumes16/outfits/outfits_c16.json'; OUT='/home/user/mm/costumes16/outfits/rick_outfits_c16.json'
d=copy.deepcopy(json.load(open(SRC))); n=json.load(open(NEW))
for k,e in n.items():
    d.setdefault(k,{}).update({f:e[f] for f in ('src','base','details')})
json.dump(d,open(OUT,'w')); print('merged',sorted(n),'->',OUT)
