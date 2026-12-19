import json,sys,os
T={t['item']:t for t in json.load(open(os.path.dirname(__file__)+'/outline2_truth.json'))}
A={a['item']:a for a in json.load(open(sys.argv[1]))}
ok=0;miss=[]
for i,t in T.items():
    a=A.get(i)
    if a and a.get('status') not in('unreadable','too small') and a.get('width_px') is not None and abs(float(a['width_px'])-t['ink_px'])<=1.0: ok+=1
    else: miss.append((i,t['ink_px'],a and a.get('width_px'),a and a.get('status'),round(t['fill_w_px']),t['bg'],bool(t['hair']),t['hat']))
print(ok,'/100'); [print(m) for m in miss]
