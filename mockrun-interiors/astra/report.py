from measure_interiors import *
from collections import Counter
from datetime import date
groups=dict(subtype=['shop/counter','kitchen/bakery','office','room/home','vault/dungeon/dim room','other'],
    key=['L','R','top','front','none'],face=['yes','no','no face visible'],framing=['wide','medium','close','insert'],ceiling_visible=['yes','no'])
fx=['dust motes','steam','smoke','fire flicker','light beams']
lights=['window','lamp_ceiling','fire_candle_lantern','screen_sign','other_light']
def measure(id):
    im=c.imread(str(frames/(id+'.jpg')))
    assert im.shape==(854,480,3)
    y=im.astype('f')@np.array([.0722,.7152,.2126],'f')
    p,q,r,s,t=np.percentile(y,[10,30,50,70,90])
    hsv=c.cvtColor(im,c.COLOR_BGR2HSV)
    lab=c.cvtColor(im,c.COLOR_BGR2LAB)
    out=dict(luma_p10=p,luma_p50=r,luma_p90=t,saturation=hsv[:,:,1].mean()/255)
    for label,m in [('lit',y>=s),('shadow',y<=q)]:
        h=hsv[:,:,0][m & (hsv[:,:,1]>0)].astype(float)*np.pi/90
        out['hue_'+label]=np.degrees(np.angle(np.exp(1j*h).mean()))%360 if h.size else None
        out['b_'+label]=lab[:,:,2][m].mean()-128
    out['delta_b']=out['b_lit']-out['b_shadow']
    blocks=y[:560].reshape(35,16,30,16)
    mask=blocks.std((1,3))<5
    mask[19:,7:23]=False
    n,labels,stats,_=c.connectedComponentsWithStats(mask.astype('uint8'),connectivity=4)
    out['plain_wall_pct']=100*256*sum(int(a) for a in stats[1:,4] if a>=12)/y.size
    return {k:round(float(v),5) if v is not None else None for k,v in out.items()}


def checkpoint(stage,left):
    meta.update(stage=stage,interior_count=len(data['shots']) if stage!='detection' else None)
    Path('rick_interiors.json').write_text(json.dumps(data,indent=2,allow_nan=False))
    Path('PARTIAL.md').write_text(f"""# Rick interiors | {meta['date']}
Done through {stage}. Videos {', '.join(ids)}.
{len(allshots)} shot samples. Interior count {meta['interior_count'] if meta['interior_count'] is not None else 'pending'}.
Remaining work includes {left}.
"""+json.dumps(data['aggregate'].get('percentiles',{}),indent=2))
ids=Path('selection.txt').read_text().split()
allshots=[]
for k in ids:
    rr=json.loads(Path('work/'+k+'shots.json').read_text())
    assert rr[0]['start_frame']==0 and rr[-1]['end_exclusive']==json.loads(Path('work/'+k+'.json').read_text())[1]
    assert all(a['end_exclusive']==b['start_frame'] for a,b in zip(rr,rr[1:]))
    assert all((frames/(a['id']+'.jpg')).exists() for a in rr)
    allshots.extend(rr)
meta=dict(date=str(date.today()),threshold=threshold,min_seconds=.32,step_fps=10,wall_std_max_exclusive=5,wall_min_blocks=12,lit_percentile=70,shadow_percentile=30,video_count=len(ids),videos=ids,sample_count=len(allshots),per_video=Counter(a['video'] for a in allshots))
data=dict(meta=meta,shots=[],aggregate={},examples={},review=allshots)
checkpoint('detection','visual classification, metrics, aggregation and examples')
if 'detect_only' in sys.argv: sys.exit()


notes={}
reviewed={}
for line in Path('annotations.txt').read_text().splitlines():
    if not line.strip(): continue
    k,count,*entries=line.split()
    assert k not in reviewed
    reviewed[k]=int(count)
    for item in entries:
        num,code=item.split(':')
        id=k+'_'+num.zfill(2)
        assert id not in notes
        tags=code[:4]
        row={key:groups[key][alphabet.index(ch)] for key,alphabet,ch in zip(groups,['skohdx','lrtfn','ynx','wmci'],tags)}
        row.update(zip(lights,(int(ch,36) for ch in code[4:9])))
        ceiling,*effects=code[9:].split('.')
        row.update(ceiling_pct=int(ceiling),ceiling_visible='yes' if int(ceiling) else 'no',fx=[fx['dsvfb'.index(ch)] for ch in ''.join(effects)])
        row['total_lights']=sum(row[i] for i in lights)
        notes[id]=row
assert reviewed==Counter(a['id'][:2] for a in allshots)
shots=data['shots']
for a in allshots:
    a['decision']='interior' if a['id'] in notes else 'exterior/other'
    if a['id'] in notes: shots.append(dict(**a,**notes.pop(a['id'])))
assert not notes
meta['interiors_by_video']={k:sum(a['id'][:2]==k for a in shots) for k in ids}
checkpoint('classification','metrics, aggregation and examples')
for k in ids:
    ram()
    for a in shots:
        if a['id'][:2]==k: a.update(measure(a['id']))
checkpoint('metrics','aggregation and examples')


metrics=['length_s',*lights,'total_lights','hue_lit','hue_shadow','b_lit','b_shadow','delta_b','luma_p10','luma_p50','luma_p90','saturation','plain_wall_pct','ceiling_pct']
agg=data['aggregate']
agg['percentiles']={m:dict(zip(['p10','median','p90'],np.percentile([a[m] for a in shots if a[m]!=None],[10,50,90]).round(4).tolist())) for m in metrics}
def share(n): return round(100*n/len(shots),2)
shares={key:{v:share(sum(a[key]==v for a in shots)) for v in values} for key,values in groups.items()}
shares['fx']={v:share(sum(v in a['fx'] for a in shots)) for v in fx}
agg['shares_pct']=shares
agg['face_yes_visible_only_pct']=round(100*sum(a['face']=='yes' for a in shots)/sum(a['face']!='no face visible' for a in shots),2)
checkpoint('aggregates','examples and final report')
md=['| Interior shot metric | p10 | Median | p90 |','|---|---:|---:|---:|']
labels=['Duration (s)','Windows','Lamps / ceiling lights','Fire / candles / lanterns','Screens / signs','Other sources','Total practicals','Lit hue (degrees)','Shadow hue (degrees)','Lit Lab b*','Shadow Lab b*','Lit minus shadow b*','Luma p10','Luma p50','Luma p90','Mean saturation','Plain wall proxy (%)','Ceiling (%)']
for label,vals in zip(labels,agg['percentiles'].values()):
    md.append('| '+label+' | '+' | '.join(f'{x:g}' for x in vals.values())+' |')
md+=['',f'One midpoint per detected shot. {len(shots)} interiors among {len(allshots)} shots from {len(ids)} selected videos.','', '## Shares of interior shots','']
for key,dist in shares.items():
    md+=['**'+key.replace('_',' ').capitalize()+'**  '+', '.join(f'{k} {v:g}%' for k,v in dist.items()),'']
md+=[f"Among shots with a visible face, {agg['face_yes_visible_only_pct']}% show directional shading.",'','## Examples in order of fit']


Path('sheets').mkdir(exist_ok=True)
for title,items in json.loads(Path('picks.json').read_text()).items():
    assert len(items)==5
    md+=['','### '+title.replace('_',' ').title(),'']
    pics=[]
    data['examples'][title]=[]
    for id,note in items.items():
        row=next(a for a in shots if a['id']==id)
        entry={k:row[k] for k in ['video','id','timestamp_s']}
        entry['note']=note
        data['examples'][title].append(entry)
        md.append(f"- `{row['video']}` at {row['timestamp_s']:.3f} s. {note}")
        im=c.resize(c.imread(str(frames/(id+'.jpg'))),(216,384),interpolation=c.INTER_AREA)
        im=c.copyMakeBorder(im,0,28,0,0,c.BORDER_CONSTANT)
        c.putText(im,f"{id}   {row['timestamp_s']:.2f}s",(8,404),0,.52,(255,255,255),1,c.LINE_AA)
        pics.append(im)
    for quality in [92,85,75,60]:
        buf=c.imencode('.jpg',np.hstack(pics),[1,quality])[1]
        if buf.size<300000: break
    assert buf.size<300000
    Path('sheets/'+title+'.jpg').write_bytes(buf.tobytes())
md+=['','## Caveats','','The sample favors indoor settings. Fast movement can create cuts, and similar compositions can merge. Midpoints can miss brief effects. Flame appearance is a flicker proxy. Flat backgrounds, costumes and sky through windows can inflate the wall estimate. Linear percentiles of hue can split reds across zero. See METHOD.md for definitions and sampling.']
Path('RICK_INTERIORS.md').write_text('\n'.join(md)+'\n')
checkpoint('final report and sheets','no further measurement steps for the selected sample')
print('\n'.join(md[:21]))


