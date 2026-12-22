"""soot.py IN soot.py OUT [CHARREGEX]: the soot smudge from the oven (S11) stays on the monk's cheek (S12, S13). Painted into every face drawing he uses, on the same cheek, so it turns with the head.
Place in 1/256 of the card: front (58,158), turned right (86,168), turned left (56,160). Default people: S12_monk, S13_monk."""
import bpy, sys, re, cv2, numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; rx = A[1] if len(A) > 1 else r'S1[23]_monk'; done = {}
def paint(im):
    if im.name in done: return done[im.name]
    w, h = im.size; px = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[::-1].copy(); k = w / 256
    x, y = (86, 168) if '@QR' in im.name else (56, 160) if '@QL' in im.name else (58, 158)
    skin = (px[..., :3].min(2) > .6) & (px[..., 3] > .9); m = np.zeros((h, w), np.uint8)
    for dx, dy, L, t in ((-5, -5, 15, 5.0), (0, 0, 19, 5.5), (5, 5.5, 12, 4.5)):      # three finger strokes, slanted
        a = (int((x + dx - L * .46) * k), int((y + dy + L * .22) * k)); b = (int((x + dx + L * .46) * k), int((y + dy - L * .22) * k)); cv2.line(m, a, b, 255, int(t * k), cv2.LINE_AA)
    v = cv2.GaussianBlur(m, (0, 0), .7 * k).astype(np.float32) / 255 * .78 * skin
    c = np.array((.20, .16, .16), np.float32); px[..., :3] = px[..., :3] * (1 - v[..., None]) + c * v[..., None]
    ni = bpy.data.images.new(im.name.replace('.png', '') + '_soot', w, h, alpha=True); ni.colorspace_settings.name = im.colorspace_settings.name; ni.alpha_mode = im.alpha_mode
    ni.pixels = px[::-1].ravel().tolist(); ni.update(); ni.pack(); done[im.name] = ni; return ni
n = 0
for o in O:
    if o.type != 'MESH' or not re.match(rx + r'_d_', o.name) or o.name.endswith('_SHW'): continue
    for s in o.material_slots:
        if not s.material: continue
        mt = s.material.copy(); s.link = 'OBJECT'; s.material = mt; n += 1
        for nd in mt.node_tree.nodes:
            if nd.type == 'TEX_IMAGE' and nd.image and nd.image.size[0]: nd.image = paint(nd.image)
print('SOOT_OK', n, 'cards', len(done), 'pictures'); bpy.ops.wm.save_as_mainfile(filepath=A[0])
