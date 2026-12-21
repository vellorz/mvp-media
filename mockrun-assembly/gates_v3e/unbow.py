import bpy, sys, re
O=bpy.data.objects; sc=bpy.context.scene
TORSO=re.compile(r'_btop(_y([+-]\d+))?$'); cam=O['cam_S06']
c='S06_monk'; torsos=[o for o in O if o.name.startswith(c) and o.type=='MESH' and TORSO.search(o.name) and '_SHW' not in o.name]
def setw(o,f,W):
    pm=o.parent.matrix_world@o.matrix_parent_inverse; loc=pm.inverted()@W
    for fc in o.animation_data.action.fcurves:
        if fc.data_path=='location': k=fc.keyframe_points.insert(f,loc[fc.array_index]); k.interpolation='LINEAR'
n=0
for sd in ('1','-1'):
  ap,b3,b3b,h3=[O['%s_%s%s'%(c,k,sd)] for k in ('ap','b3','b3b','h3')]
  for f in list(range(476,484))+list(range(520,558)):
    sc.frame_set(f)
    tv=[o for o in torsos if not o.hide_render and o.visible_get()]
    if not tv: continue
    m=TORSO.search(tv[0].name); yaw=int(m.group(2)) if m.group(2) else 0
    F=(1 if yaw>0 else -1) if abs(yaw)>=22 else 0
    if not F: continue
    R=cam.matrix_world.to_3x3().col[0].normalized()
    A=ap.matrix_world.translation.copy(); H=h3.matrix_world.translation.copy(); rel=H-A; nv=rel.normalized()
    out=[]
    for o,t in ((b3,1/3),(b3b,2/3)):
      P=o.matrix_world.translation.copy(); w=P-(A+rel*t); w=w-nv*w.dot(nv)
      wr=w.dot(R)*F
      if wr>0: out.append((o,P-2*wr*F*R))
    if out and (b3.matrix_world.translation-(A+rel/3)).dot(R)*F>0:
      for o,W in out: setw(o,f,W)
      n+=1; print('UNBOW',sd,f)
print('UNBOW_N',n); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1])
