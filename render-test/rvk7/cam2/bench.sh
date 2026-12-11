v=$1; cd /root/cam; python3 synthfit.py /root/syn/$v >/dev/null; python3 moves.py /tmp/syn_$v.json "/root/syn/$v/S*.npz" --auto-cuts >/dev/null 2>&1; python3 stats.py /tmp/syn_$v.json . any > /tmp/sst_$v.json; python3 -c "
import json,collections
x=json.load(open('/tmp/sst_$v.json'))['A']
print('$v','mov',x['moving'],'fast',x['fast'],'fam',{k:round(v*100) for k,v in x['family'].items()},'len',x['move_len_p10_50_90'][1],'m10',x['moves_per_10s'],'hold',x['hold_len_p50_90'],'pushz',x['push_zoom_p50_90'])
F=['hold','push','pull','pan','tilt','roll']
for r in json.load(open('/tmp/syn_$v.json')):
  for sh in r['shots']:
    x=sh['A'] or sh['B']
    if x: c=collections.Counter(F[f] for f,t in zip(x['fam'],x['tier']) if t>0 and f>0); n=len(x['fam']); print('  ',r['video'],{k:round(100*c[k]/n) for k in F[1:] if c[k]})
"
