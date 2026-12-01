# r22: replace projected card boxes in boxes.json with the visible-silhouette mask boxes (+ ink ring pad)
import json,sys
B=json.load(open('/root/cc/boxes.json')); M=json.load(open('/root/cc/maskbox/maskbox.json')); PX,PY=0.022,0.012; n=0
for k,cs in B.items():
    if k.endswith('_fg') or not isinstance(cs,list): continue
    for c in cs:
        m=M.get(k,{}).get(c['name'])
        if not m: continue
        b=m['box']; c['card_box']=c['box']; c['box']=[round(max(0,b[0]-PX),4),round(max(0,b[1]-PY),4),round(min(1,b[2]+PX),4),round(min(1,b[3]+PY),4)]; c['mask_area']=m['area']; n+=1
json.dump(B,open('/root/cc/boxes.json','w'),indent=1); print('MASKMERGE',n)
