"""facepaint.py: redraw the mouth (and eyes, brows) of a packed face picture in an open blend. Units: 0..480 from the top left, as seen in a 480 px copy."""
import bpy, math
import numpy as np
K = 1024 / 480.; INK = (.176, .100, .150)
def get(name): im = bpy.data.images[name]; px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px); return px.reshape(im.size[1], im.size[0], 4)[::-1].copy()
def put(name, q): im = bpy.data.images[name]; im.pixels.foreach_set(q[::-1].ravel().astype(np.float32)); im.update(); im.pack()
def copy(dst, src, b): x0, y0, x1, y1 = [int(v * K) for v in b]; dst[y0:y1, x0:x1] = src[y0:y1, x0:x1]
def clear(q, b): x0, y0, x1, y1 = [int(v * K) for v in b]; q[y0:y1, x0:x1] = q[y0 - 3, x0 - 3]
def smile(q, cx, cy, w, h, t=4.2):
    """arc with round ends: w wide, h deep, t = half line width"""
    H, W = q.shape[:2]; y, x = np.mgrid[0:H, 0:W]; d = np.full((H, W), 1e9, np.float32)
    for i in range(41): u = i / 20. - 1; px, py = (cx + u * w / 2) * K, (cy + h * (1 - u * u)) * K; r = t * K * (1 - .28 * abs(u)); d = np.minimum(d, np.hypot(x - px, y - py) - r)
    a = np.clip(.5 - d, 0, 1)[..., None]; q[..., :3] = q[..., :3] * (1 - a) + np.array(INK, np.float32) * a
