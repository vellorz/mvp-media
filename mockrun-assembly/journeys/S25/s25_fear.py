"""s25_fear.py: the verifier's sense note (Dec 23 00:29Z) on the passed S25 blend (mvp-bridge f04387a5 final_q/S25_final_q.blend).
  python s25_fear.py IN.blend OUT.blend
The narrator says he never laughed at a monk again, so after the spoon scares him he doesn't laugh or shut his eyes:
shocked f1922-1929, then a small closed smile with open eyes, worried brows and the sweat drop until he leaves the picture. Faces only, no pose is touched.
The light tart gets the scorch marks of the other two on a golden brown top; it read as a slice of lemon."""
import bpy, sys
import numpy as np
IN, OUT = sys.argv[-2:]
bpy.ops.wm.open_mainfile(filepath=IN); O = bpy.data.objects; I = bpy.data.images
def pixels(im): a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], 4)[::-1]      # row 0 = top
a, b = pixels(I['shopman_h_smile@QR.png']).copy(), pixels(I['shopman_h_nervous@QR.png'])
for y0, y1, x0, x1 in ((365, 484, 455, 812), (385, 525, 812, 884)): a[y0:y1, x0:x1] = b[y0:y1, x0:x1]                                     # brows, sweat drop
c = pixels(I['shopman_h_smug_laugh@QR.png']); a[630:840, 470:760] = c[630:840, 470:760]                                                # moustache with a plain closed curve under it
new = I['shopman_h_smile@QR.png'].copy(); new.name = 'shopman_h_nervous_smile@QR.png'
new.pixels.foreach_set(np.ascontiguousarray(a[::-1]).ravel()); new.update(); new.pack()
n = {}
for o in O:
    if o.type != 'MESH' or not o.name.startswith('S25_shopman_d_'): continue
    for m in o.data.materials:
        for x in m.node_tree.nodes if m else ():
            if x.type != 'TEX_IMAGE' or not x.image: continue
            to = new if x.image.name == 'shopman_h_nervous@QR.png' else I['shopman_h_stunned@QR.png'] if x.image.name in ('shopman_h_wince_o@QR.png', 'shopman_h_squeeze@QR.png') else None
            if to: x.image = to; n[o.name] = to.name
print('FACES', n); new.filepath_raw = '/tmp/nervous_smile.png'; new.file_format = 'PNG'; new.save(); new.pack()
col = lambda o, c: setattr(o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', (*c, 1))
top, spots, ref = O['S25_plate_tart_top_good'], O['tartspots_S25_plate_tart_top_good'], O['tartspots_S25_plate_tart_top']
col(top, (.50, .235, .045)); col(spots, (.045, .018, .008)); spots.scale = ref.scale
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); print('S25_FEAR_OK')
