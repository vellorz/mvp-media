"""s24_tray.py: the oven fire light sits 7 cm above the tray and bleaches the burnt tart tops; take the tray out of that one light.
  bpyrun.py -- X.blend s24_tray.py OUT.blend"""
import bpy, sys
OUT = sys.argv[sys.argv.index('--') + 1:][0]
L = bpy.data.objects['S2_oven_fire_CHR']; ob = [o for o in bpy.data.objects if o.type == 'MESH' and (o.name.startswith('S24_tray') or o.name.startswith('S2_oven_tray'))]
c = L.light_linking.receiver_collection
print('TRAY had', c and c.name, 'objects', len(ob))
if c is None:
    c = bpy.data.collections.new('S24_fire_not_tray'); L.light_linking.receiver_collection = c
    for o in ob: c.objects.link(o)
    for co in c.collection_objects: co.light_linking.link_state = 'EXCLUDE'
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('TRAY_OK')
