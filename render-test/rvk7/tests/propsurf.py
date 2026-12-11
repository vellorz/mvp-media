# propsurf (motion thread Dec 11): 9x9 samples on N_journal vs every N_ set mesh (BVH, evaluated) per 3 f; flags points < 2 cm from/inside a surface.
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sc=bpy.context.scene;O=bpy.data.objects;J=O['N_journal'];dg=bpy.context.evaluated_depsgraph_get()
vs=[v.co for v in J.data.vertices];x0,x1=min(v.x for v in vs),max(v.x for v in vs);y0,y1=min(v.y for v in vs),max(v.y for v in vs)
pts=[Vector((x0+(x1-x0)*i/8,y0+(y1-y0)*j/8,0)) for i in range(9) for j in range(9)]
sets=[o for o in O if o.type=='MESH' and o.name.startswith('N_') and o!=J and not o.name.startswith('N_journal')]
for f in list(range(830,893,3)):
  sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();bad=[]
  W=[J.matrix_world@p for p in pts]
  mn=Vector([min(w[i] for w in W) for i in range(3)]);mx=Vector([max(w[i] for w in W) for i in range(3)])
  for o in sets:
    bb=[o.matrix_world@Vector(c) for c in o.bound_box]
    if any(min(v[i] for v in bb)>mx[i] or max(v[i] for v in bb)<mn[i] for i in range(3)): continue
    oe=o.evaluated_get(dg);m=oe.to_mesh();
    try:
      t=BVHTree.FromPolygons([o.matrix_world@v.co for v in m.vertices],[p.vertices[:] for p in m.polygons])
    finally: oe.to_mesh_clear()
    for w in W:
      loc,nor,i,d=t.find_nearest(w)
      if loc is not None and (w-loc).dot(nor)<0.02: bad.append((o.name,round((w-loc).length,3)));break
  print('JS',f,bad[:3])
