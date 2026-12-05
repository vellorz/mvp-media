# Owner 21:58Z Dec 5: every face keeps BOTH brows. Where Rick's brow was hidden (hat/hair/cut) or lost in the trace:
# mirror the face's own other brow across its eye midline, else draw a Rick-style brow (thick curved stroke) chosen by mood.
import sys, json, math, copy; sys.path.insert(0,'/root/cc/src'); import os; os.chdir('/root/cc/src')
import cast
T=json.load(open(sys.argv[1])); A=json.load(open('/root/cc/brows/audit.json')); FIX=json.load(open('/root/cc/brows/fixes.json'))
def cen(p): xs=[q[0] for q in p['pts']]; ys=[q[1] for q in p['pts']]; return sum(xs)/len(xs),sum(ys)/len(ys)
def stroke(path,w):   # thick tapered stroke polygon along a polyline
    L=[];R=[]; n=len(path)
    for i,(x,y) in enumerate(path):
        a=path[min(i+1,n-1)]; b=path[max(i-1,0)]; dx,dy=a[0]-b[0],a[1]-b[1]; l=math.hypot(dx,dy) or 1
        t=i/(n-1); ww=w*(0.55+0.45*math.sin(math.pi*t))
        L.append([round(x-dy/l*ww/2,1),round(y+dx/l*ww/2,1)]); R.append([round(x+dy/l*ww/2,1),round(y-dx/l*ww/2,1)])
    return L+R[::-1]
def tmpl(kind,ex,ey,side,s=1.0):   # side -1 = left of face (screen), +1 = right
    hw=62*s; up={'flat':92,'raised':128,'worried':105,'strain':88,'angry':80}[kind]*s
    if kind=='worried': yi,yo=-18,14      # inner end up
    elif kind in('strain','angry'): yi,yo=16,-14   # inner end down
    else: yi,yo=0,0
    xi,xo=ex-side*hw,ex+side*hw; arc=-14*s if kind in('flat','raised') else -6*s
    P=[]
    for k in range(9):
        t=k/8; x=xi+(xo-xi)*t; y=ey-up+yi+(yo-yi)*t+arc*math.sin(math.pi*t); P.append([x,y])
    return stroke(P,22*s)
log={}
for k,f in FIX.items():
    t=T[k]; a=A[k]; ex=f.get('eyes') or a['eyes']; ey=f.get('ey',a['ey']); EY=f.get('eys',[ey,ey]); mx=(ex[0]+ex[-1])/2 if len(ex)>=2 else a['mx']
    for side in ('L','R'):
        how=f.get(side)
        if not how: continue
        sg=-1 if side=='L' else 1; exs=ex[0] if side=='L' else ex[-1]
        if how=='mirror':
            bx=f['box']; mx=f.get('mx',mx)
            src=[i for i,p in enumerate(t['polys']) if p['fill']=='K' and bx[0]<cen(p)[0]<bx[2] and bx[1]<cen(p)[1]<bx[3]]
            assert src, k
            for i in src:
                p=copy.deepcopy(t['polys'][i]); p['pts']=[[round(2*mx-q[0]+f.get('dx',0),1),q[1]+f.get('mdy',0)] for q in p['pts']][::-1]; p['brow_fix']=side; t['polys'].append(p)
        else:
            t['polys'].append({'fill':'K','pts':tmpl(how,exs,(EY[0] if side=='L' else EY[1])+f.get('dy',0),sg,f.get('s',1.0)),'z':2,'brow_fix':side})
        log.setdefault(k,[]).append(f'{side}:{how}')
json.dump(T,open(sys.argv[2],'w')); print(json.dumps(log))
