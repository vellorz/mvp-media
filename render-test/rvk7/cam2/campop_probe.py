import bpy, json
sc=bpy.context.scene; sh=json.loads(sc['shots']) if isinstance(sc['shots'],str) else dict(sc['shots'])
for S,(a,b) in sorted(sh.items()):
    if S not in ('S04','S06','S07','S11'): continue
    c=bpy.data.objects.get('cam_'+S); t=bpy.data.objects.get('tgt_'+S)
    if not c: continue
    P=[];Q=[]
    for f in range(int(a),int(b)+1): sc.frame_set(f); P.append(c.matrix_world.translation.copy()); Q.append(t.matrix_world.translation.copy())
    st=[(P[i+1]-P[i]).length for i in range(len(P)-1)]; tq=[(Q[i+1]-Q[i]).length for i in range(len(Q)-1)]
    import statistics
    mc=max(st) if st else 0; i=st.index(mc) if st else 0; med=statistics.median(st) if st else 0
    mt=max(tq) if tq else 0; j=tq.index(mt) if tq else 0
    print('JUMP',S,'cam max step %.3f at %d (median %.3f)'%(mc,a+i,med),'tgt max %.3f at %d'%(mt,a+j))
