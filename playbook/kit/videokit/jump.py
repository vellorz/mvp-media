"""jump.py BLEND...: hands that jump and arms that change length from one frame to the next (visible frames only)"""
import bpy,sys
from mathutils import Vector
def fcs(a):
    try: return list(a.fcurves)
    except Exception: return [c for l in a.layers for st in l.strips for b in st.channelbags for c in b.fcurves]
for p in sys.argv[1:]:
    bpy.ops.wm.open_mainfile(filepath=p); sc=bpy.context.scene; out=[]; arms=0
    for o in bpy.data.objects:
        if o.type!='CURVE' or '_arm' not in o.name or not o.data.animation_data: continue
        F={}; arms+=1
        for c in fcs(o.data.animation_data.action):
            j=int(c.data_path.split('points[')[1].split(']')[0]); F[j,c.array_index]=c
        n=max(j for j,_ in F)+1; vis=None
        if o.animation_data and o.animation_data.action: vis=next((c for c in fcs(o.animation_data.action) if c.data_path=='hide_render'),None)
        prev=None
        for f in range(sc.frame_start,sc.frame_end+1):
            if vis and vis.evaluate(f)>.5: prev=None; continue
            P=[Vector([F[j,i].evaluate(f) for i in range(3)]) for j in range(n)]; L=sum((a-b).length for a,b in zip(P,P[1:])); 
            if prev:
                d=(P[-1]-P[0])-(prev[0][-1]-prev[0][0]); r=L/max(1e-3,prev[1])
                if d.length>.20 or not .74<r<1.35: out.append((f,o.name,round(d.length,2),round(r,2)))
            prev=(P,L)
    print('JUMP' if arms else 'JUMP NOT RUN no arms found in',p.split('/')[-1],len(out),out[:14],'arms checked:',arms,flush=True)
