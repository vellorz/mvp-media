"""faceink.py: the kit's face drawings carry a pale plum stripe and a near-black patch across mouths, brows and outlines (invisible at 720, clear at 1440).
Back to one ink colour, only for face pictures (<person>_h_*).  bpyrun.py -- X.blend faceink.py      Same colours as S25's s25_act.py; safe to run twice."""
import bpy, numpy as np, os
# crumbs of an erased older mouth or brow (4-9 px) that sit on or next to the new stroke; places in picture pixels from the top left
SPECK = {('monk', '@QR'): [(632, 684)], ('monk', '@F'): [(533, 684)], ('soldier', '@QR'): [(455, 450), (455, 434)], ('soldier', '@QL'): [(568, 450), (568, 434)]}
DISC = [(y, x) for y in range(-5, 6) for x in range(-5, 6) if x * x + y * y <= 27]
def specks(pic, at, r=14):                    # what an 11 px pen could not have drawn there goes back to skin
    c = 0
    for x, y in at:
        b = pic[y - r - 12:y + r + 12, x - r - 12:x + r + 12]; ink = (b[..., 3] > .5) & (b[..., :3].max(2) < .62); red = b[..., 0] - b[..., 1] > .2
        if red.any() or not ink.any(): continue
        er = np.all([np.roll(ink, s, (0, 1)) for s in DISC], 0); op = np.any([np.roll(er, s, (0, 1)) for s in DISC], 0)
        soft = np.any([np.roll(op, s, (0, 1)) for s in ((0, 0), (0, 2), (2, 0), (0, -2), (-2, 0), (1, 1), (-1, -1), (1, -1), (-1, 1))], 0); skin = np.median(b[~ink][:, :3], 0)
        go = (np.abs(b[..., :3] - skin).max(2) > .03) & ~soft; go[:12] = go[-12:] = False; go[:, :12] = go[:, -12:] = False
        if go.any(): b[go, :3] = skin; c += int(go.sum())
    return c
n = m = 0
for im in bpy.data.images:
    if '_h_' not in im.name or not im.size[0]: continue
    px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px); q = px.reshape(-1, 4); r, g, b = q[:, 0], q[:, 1], q[:, 2]
    bad = (q[:, 3] > .5) & (((r > .20) & (r < .40) & (r - g > .035) & (r - g < .12) & (b - g > .025)) | (q[:, :3].max(1) < .085))
    if bad.any(): q[bad, :3] = (.176, .100, .150)
    spk = specks(q.reshape(im.size[1], im.size[0], 4)[::-1], [(x, y) for k, L in SPECK.items() if im.name.startswith(k[0]) and k[1] in im.name for x, y in L])
    if bad.any() or spk: im.pixels.foreach_set(px); im.update(); im.pack(); n += 1; m += spk > 0
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath, compress=True); print('FACEINK_OK', n, 'faces', m, 'with crumbs removed', flush=True); os._exit(0)
