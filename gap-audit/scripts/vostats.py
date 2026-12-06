import json,glob,re,os,numpy as np
def rick_words(p):
    j=json.load(open(p)); ws=[]
    for e in j.get('events',[]):
        t0=e.get('tStartMs',0)
        for s in e.get('segs',[]) or []:
            w=s.get('utf8','').strip()
            if w and w!='\n': ws.append((( t0+s.get('tOffsetMs',0))/1000.0,w))
    return ws
def ours_words(p):
    j=json.load(open(p)); L=j['words'] if isinstance(j,dict) and 'words' in j else j
    return [(float(w[1]),w[0]) for w in L]
def stats(ws,name,text=None):
    t=np.array([a for a,_ in ws]); dur=t[-1]-t[0]; n=len(ws)
    gaps=np.diff(t)
    # pauses: word-to-word onset gap > 0.55 s (normal onset spacing ~0.28 s)
    long=(gaps>0.55).sum()/dur*10
    txt=text or ' '.join(w for _,w in ws)
    cuts=np.where(gaps>0.45)[0]; b=[0]+list(cuts+1)+[n]; sl=[b[i+1]-b[i] for i in range(len(b)-1)]; sents=sl
    low=txt.lower()
    return dict(name=name,words=n,dur=round(dur,1),wps=round(n/dur,2),pauses10=round(long,2),
      onset_cv=round(float(np.std(gaps[gaps<0.55])/np.mean(gaps[gaps<0.55])),2),
      sents=len(sents),sent_med=float(np.median(sl)) if sl else 0,sent_p90=float(np.percentile(sl,90)) if sl else 0,
      you=len(re.findall(r'\byou\b|\byour\b',low)),nums=len(re.findall(r'\d',re.sub(r'\d+',' 0 ',txt))) ,
      quest=txt.count('?'),quotes=txt.count('"')//2)
rows=[]
for p in sorted(glob.glob('/root/gap/rick/*.json3')):
    ws=rick_words(p)
    if len(ws)>30: rows.append(stats(ws,os.path.basename(p)[:2]))
W='/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/'
ow=ours_words(W+'audio/vo_final.words.json'); rows.append(stats(ow,'rvk',open(W+'vo_text.txt').read()))
import csv
for r in rows: print(r)
json.dump(rows,open('/root/gap/vo/vostats.json','w'))
