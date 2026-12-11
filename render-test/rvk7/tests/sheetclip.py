# sheetclip (motion thread Dec 11): 9x9 sample grid on G_journal vs pressbed/platen ink boxes per S10 frame (owner v6 0:15). blender -b X.blend -P tests/sheetclip.py
import bpy
from mathutils import Vector
sc=bpy.context.scene;J=bpy.data.objects['G_journal'];bad={}
vs=[v.co for v in J.data.vertices];x0,x1=min(v.x for v in vs),max(v.x for v in vs);y0,y1=min(v.y for v in vs),max(v.y for v in vs)
pts=[Vector((x0+(x1-x0)*i/8,y0+(y1-y0)*j/8,0)) for i in range(9) for j in range(9)]
for f in range(582,703):
  sc.frame_set(f)
  for nm in ('G_pressbed_ink','G_platen_ink'):
    bd=bpy.data.objects[nm];bb=[bd.matrix_world@Vector(c) for c in bd.bound_box]
    mn=[min(v[i] for v in bb) for i in range(3)];mx=[max(v[i] for v in bb) for i in range(3)]
    if any(all(mn[i]<(J.matrix_world@p)[i]<mx[i] for i in range(3)) for p in pts): bad.setdefault(nm,[]).append(f)
print('CLIPFRAMES',{k:(v[0],v[-1],len(v)) for k,v in bad.items()})
