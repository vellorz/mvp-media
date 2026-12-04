import bpy,mathutils
def desc(o):
    for c in o.children:
        yield c; yield from desc(c)
for o in bpy.data.objects:
    if o.type=='EMPTY' and o.parent is None and any(c.type=='MESH' and 'noink' in c for c in desc(o)):
        pts=[c.matrix_world@mathutils.Vector(b) for c in desc(o) if c.type=='MESH' for b in c.bound_box]
        d=[round(max(p[i] for p in pts)-min(p[i] for p in pts),2) for i in range(3)]
        print('PHS',o.name,d)
