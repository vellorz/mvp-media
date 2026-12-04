# projected poster corners per S17 frame (BL, BR, TR, TL by UV) -> /root/cc/r50/post/posterquad_sth8.json; post_sth.py pastes the shop file there (rule 196)
import bpy, json
from bpy_extras.object_utils import world_to_camera_view as w2c
sc=bpy.context.scene; SH=json.loads(sc['shots']); cam=bpy.data.objects['cam_S20']; po=bpy.data.objects['X_poster']; me=po.data
uv=me.uv_layers.active.data; vu={}
for poly in me.polygons:
    for li in poly.loop_indices: vu[me.loops[li].vertex_index]=tuple(uv[li].uv)
order=[min(vu,key=lambda v:(abs(vu[v][0]-a)+abs(vu[v][1]-b))) for a,b in ((0,0),(1,0),(1,1),(0,1))]
out={}; full=[]
for f in range(SH['S20'][0],SH['S20'][1]+1):
    sc.frame_set(f); q=[[round(c,5) for c in w2c(sc,cam,po.matrix_world@me.vertices[v].co)[:2]] for v in order]; out[f]=q
    if all(0.02<=x<=0.98 and 0.02<=y<=0.98 for x,y in q): full.append(f)
json.dump(out,open('/root/cc/r50/post/posterquad_sth8.json','w'))
q=out[SH['S20'][1]]; print('POSTERQUAD',len(out),'whole in frame from',full[0] if full else None,'frames',len(full),'last quad',q, 'height share',round(max(y for x,y in q)-min(y for x,y in q),3))
