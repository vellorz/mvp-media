import json,glob,collections,statistics as st,sys
R='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2'
def key(c): return c.lower().split('(')[0].strip()
def part(c):
    c=c.lower()
    if c.startswith('turn') or 'nod' in c: return 'head'
    if any(k in c for k in ['walk','run','jump','climb','sit','stand-up','fall','stumble','ride','kick','step']): return 'legs'
    if any(k in c for k in ['lean','recoil','bow','rock','bend','react','emote']): return 'body'
    return 'arm'
out=[];vids={}
for f in sorted(glob.glob(R+'/*/data_f*.json')):
    d=json.load(open(f)); v=d['video']
    V=vids.setdefault(v,{'actions':[],'faces':[],'holds':[]})
    V['actions']+= d.get('actions',[]); V['faces']+=d.get('faces',[]); V['holds']+=d.get('holds',[])
res=collections.defaultdict(list); pairs=collections.Counter(); faceoff=collections.defaultdict(list); multi=0; tot=0
lead=collections.Counter()
for v,V in vids.items():
    A=V['actions']
    for a in A:
        p=part(a['class']); tot+=1
        k=key(a['character'])
        fs=[x['frame']-a['start_f'] for x in V['faces'] if key(x['character'])==k and -12<=x['frame']-a['start_f']<=12]
        if fs: faceoff[p].append(min(fs,key=abs))
        others=[b for b in A if b is not a and key(b['character'])==k and abs(b['start_f']-a['start_f'])<=12]
        if others:
            multi+=1
            for b in others:
                q=part(b['class'])
                if q!=p: pairs[tuple(sorted([p,q]))]+=1
                if p=='head' and q!='head': lead['head-first' if a['start_f']<b['start_f'] else ('same' if a['start_f']==b['start_f'] else 'other-first')]+=1
print('actions',tot,'with another same-char action within 12f',multi)
for p,l in faceoff.items(): print(p,'face swap within 12f:',len(l),'median off',st.median(l),'abs<=2:',sum(abs(x)<=2 for x in l))
print(pairs); print('head vs other lead',lead)
cnt=collections.Counter(part(a['class']) for V in vids.values() for a in V['actions']); print(cnt)
json.dump({'tot':tot,'multi':multi,'faceoff':{k:v for k,v in faceoff.items()},'pairs':{'+'.join(k):v for k,v in pairs.items()},'lead':lead,'parts':cnt},open('mine_out.json','w'),indent=1)
