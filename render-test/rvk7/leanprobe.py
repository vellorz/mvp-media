# leanprobe: list torso lean > LEAN deg (head rides the lean pivot, body card does not) and _whole z drops > DZ HW (torso/head detach from the body card)
import bpy, json, re, os, sys, math
E=os.environ.get; sc=bpy.context.scene; O=bpy.data.objects
LEAN=float(E('LEAN','10')); DZ=float(E('DZ','.10')); SH=[s for s in E('SHOTS','').split(',') if s]
out=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else '/tmp/lp/out.json'
shots=json.loads(sc['shots']) if isinstance(sc.get('shots'),str) else dict(sc['shots'])
def fc(o,path,i):
    ad=o.animation_data
    if not ad or not ad.action: return None
    return ad.action.fcurves.find(path,index=i)
def val(c,f,d): return c.evaluate(f) if c else d
def shown_frames(o,a,b):
    c=fc(o,'hide_render',0); return {f for f in range(a,b+1) if (val(c,f,o.hide_render)<.5)}
res=[]
for S,(a,b) in sorted(shots.items()):
    if SH and S not in SH: continue
    for r in [o for o in O if re.match(S+r'_[^_]+$',o.name) and O.get(o.name+'_hp') and O.get(o.name+'_lean')]:
        ch=r.name; ln=O[ch+'_lean']; wh=O.get(ch+'_whole')
        objs=[o for o in O if o.name.startswith(ch+'_') and not o.name.endswith('_SHW')]
        d=next((c for c in objs if '_d_' in c.name and c.type=='MESH'),None); HW=(d.dimensions.x*810/1024) if d else .3
        walk=set(); sit=set()
        for o in objs:
            if 'blegswk' in o.name or '_wleg' in o.name: walk|=shown_frames(o,a,b)
            if re.search(r'(sit|blegsS)',o.name): sit|=shown_frames(o,a,b)
        cy=fc(ln,'rotation_euler',1); cx=fc(ln,'rotation_euler',0); cz=fc(wh,'location',2) if wh else None
        lz=[fc(ln,'location',i) for i in range(3)]; l0=ln.location.copy()
        z0=wh.location.z if wh and not cz else 0.0
        rows=[]
        for f in range(a,b+1):
            th=math.degrees(val(cy,f,ln.rotation_euler[1])); tx=math.degrees(val(cx,f,ln.rotation_euler[0]))
            dz=(val(cz,f,0.0)-0.0)/HW
            dl=sum(((val(lz[i],f,l0[i])-l0[i]) if lz[i] else 0)**2 for i in range(3))**.5/HW
            bad_l=abs(th)>LEAN; bad_z=(abs(dz)>DZ and f not in walk)
            if bad_l or bad_z: rows.append((f,th,dz,dl,f in walk,f in sit))
        # merge spans (gap <=2 f)
        sp=[]
        for row in rows:
            if sp and row[0]-sp[-1][-1][0]<=3: sp[-1].append(row)
            else: sp.append([row])
        for s in sp:
            res.append(dict(shot=S,ch=ch.split('_',1)[1],f0=s[0][0],f1=s[-1][0],n=len(s),maxlean=round(max(abs(x[1]) for x in s),1),
                maxdz_hw=round(max([x[2] for x in s],key=abs),2),walk=any(x[4] for x in s),sit=any(x[5] for x in s)))
json.dump(res,open(out,'w'),indent=0)
for x in res: print('LEANHIT',x)
print('LEANPROBE_DONE',len(res))
