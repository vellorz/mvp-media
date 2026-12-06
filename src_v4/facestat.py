import bpy, json, collections
sc=bpy.context.scene; SH=json.loads(sc['shots'])
for inst in ('S07_fisherman','S08_bookseller','S02_bookseller','S26_grandma'):
    n=inst.split('_')[0]; f0,f1=SH[n]
    ds=[o for o in bpy.data.objects if o.name.startswith(inst+'_d_') and not o.name.endswith('_SHW')]
    seq=[]
    for f in range(f0,f1+1):
        sc.frame_set(f)
        dg=bpy.context.evaluated_depsgraph_get(); vis=[o.name[len(inst)+3:] for o in ds if not o.evaluated_get(dg).hide_render]
        seq.append(vis[0] if len(vis)==1 else ('MULTI' if vis else '-'))
    runs=[];cur=None
    for f,k in zip(range(f0,f1+1),seq):
        if k!=cur: runs.append([f,k,1]);cur=k
        else: runs[-1][2]+=1
    bl=[r for r in runs if 'blink' in r[1]]; tk=[r for r in runs if 'talk' in r[1]]
    print('FS',inst,'frames',f1-f0+1,'runs',len(runs),'blinks',len(bl),'blink_frames',[r[0] for r in bl][:20],'talk_runs',len(tk),'talk_len_hist',dict(collections.Counter(r[2] for r in tk)),'multi',seq.count('MULTI'),'none',seq.count('-'),'longest_hold',max(r[2] for r in runs if 'talk' not in r[1] and 'blink' not in r[1]) if runs else 0, flush=True)
