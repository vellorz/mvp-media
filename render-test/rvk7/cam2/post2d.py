"""post2d.py (camera thread, Dec 15 2026, gap AY.26): apply the intended Blender camera move AFTERWARDS, in 2D, on a
locked-camera composite (AI characters over a static Blender plate rendered from the clip's START camera with overscan).

FIT (Blender):  blender -b X.blend -P post2d.py -- fit SHOT A B OUT.json [OVERSCAN=1.15] [WCHAR=3]
  Per frame t in A..B: scene points (ray-cast grid from the start camera, character hits skipped) and character points
  (each named head *_hp + its root, at their frame-t positions) are projected through the FROZEN start camera and through
  the real camera at t. A weighted least-squares SIMILARITY (scale, roll, pan x/y) maps start-image -> t-image coords.
  Residuals (px at output size) say how much parallax a flat warp cannot reproduce. Also writes per-character transforms
  (projected root shift + size ratio) for variant B (plate sequence along the real path + 2D character layer).
  Coverage: 'need_overscan' = how far the inverse-mapped output corners reach into the composite (must be <= OVERSCAN);
  'need_res' = max zoom = composite pixels needed per output pixel (a 4x dive on a 1x composite is 4x upscaled = soft).
APPLY (python3, opencv + numpy):
  A) python3 post2d.py apply FIT.json COMPOSITE OUT.mp4 [W H FPS]   COMPOSITE = overscan still (png) or video (A..B frames)
  B) python3 post2d.py applyB FIT.json PLATESEQ.mp4 CHARLAYER.(mov|png dir w/ alpha) OUT.mp4 [W H FPS] [CHAR]
     plate sequence rendered along the real path (no overscan); RGBA character layer from the locked start camera,
     moved/scaled per frame by CHAR's (default lead) projected root/size.
Coordinates: centred, in units of output frame HEIGHT, x right, y down.
"""
import sys, json, math
import numpy as np

def simfit(P, Q, w):
    w = w / w.sum(); mp = (w[:, None] * P).sum(0); mq = (w[:, None] * Q).sum(0); p = P - mp; q = Q - mq
    a = (w * (p[:, 0] * q[:, 0] + p[:, 1] * q[:, 1])).sum(); b = (w * (p[:, 0] * q[:, 1] - p[:, 1] * q[:, 0])).sum()
    n = (w * (p ** 2).sum(1)).sum(); a /= n; b /= n
    R = np.array([[a, -b], [b, a]]); t = mq - R @ mp
    return a, b, t, Q - (P @ R.T + t)

# ---------------------------------------------------------------- Blender part
def blender_fit(argv):
    import bpy, re
    from bpy_extras.object_utils import world_to_camera_view as w2c
    from mathutils import Vector
    S, A, B, OUT = argv[0], int(argv[1]), int(argv[2]), argv[3]
    OVER = float(argv[4]) if len(argv) > 4 else 1.15; WCHAR = float(argv[5]) if len(argv) > 5 else 3.0
    FOCUS = argv[6] if len(argv) > 6 else ''   # e.g. S06_bookseller: fit the move on THIS character (dives: the dive target), weight 30
    sc = bpy.context.scene; O = bpy.data.objects; cam = O['cam_' + S]; sc.camera = cam
    rx, ry = sc.render.resolution_x, sc.render.resolution_y; asp = rx / ry
    def _inb(v, m=.1): return -m <= v.x <= 1 + m and -m <= v.y <= 1 + m      # only content visible at t matters
    def nc(v): return ((v.x - .5) * asp, (.5 - v.y))          # centred, height units, y down
    sc.frame_set(A); dg = bpy.context.evaluated_depsgraph_get()
    cd = cam.data.copy(); cd.animation_data_clear(); c0 = bpy.data.objects.new('post2d_cam0', cd)
    sc.collection.objects.link(c0); c0.matrix_world = cam.matrix_world.copy()
    chars = sorted({o.name for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O and not o.hide_render})
    # scene grid from the start camera
    fr = [cam.matrix_world @ v for v in cam.data.view_frame(scene=sc)]   # tr, br, bl, tl
    org = cam.matrix_world.translation.copy(); pts = []
    RV = (cam.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized(); UV = (cam.matrix_world.to_3x3() @ Vector((0, 1, 0))).normalized()
    for i in range(14):
        for j in range(24):
            u, v = (i + .5) / 14, (j + .5) / 24
            top = fr[3].lerp(fr[0], u); bot = fr[2].lerp(fr[1], u); p = top.lerp(bot, v); d = (p - org).normalized(); o = org.copy()
            for _ in range(4):
                hit, loc, nor, idx, ob, mx = sc.ray_cast(dg, o, d)
                if not hit: break
                if ob.name.startswith(S + '_') or ob.name.split('.')[0] in chars: o = loc + d * 1e-3; continue
                pts.append(loc.copy()); break
    print('POST2D grid points', len(pts), 'chars', chars, flush=True)
    frames = []
    for t in range(A, B + 1):
        sc.frame_set(t); P, Q, W, tags = [], [], [], []
        for p in pts:
            v0, v1 = w2c(sc, c0, p), w2c(sc, cam, p)
            if v0.z > 0 and v1.z > 0 and _inb(v1) and _inb(v0): P.append(nc(v0)); Q.append(nc(v1)); W.append(1.0); tags.append('s')
        cx = {}
        for c in chars:
            hp = O.get(c + '_hp'); ex = []
            if hp is not None:   # head disc: centre + 4 rim points (HEADW .35 m) so a lone head still fixes scale
                hc = hp.matrix_world.translation
                ex = [(c + '_rim', hc + d * 0.175) for d in (RV, -RV, UV, -UV)]
            if hp is not None:   # variant-B anchor = head centre, recorded even off-frame so the anchor never switches
                hv0, hv1 = w2c(sc, c0, hp.matrix_world.translation), w2c(sc, cam, hp.matrix_world.translation)
                if hv0.z > 0 and hv1.z > 0: cx[c] = dict(x0=nc(hv0), x1=nc(hv1), size=round(hv0.z / hv1.z, 4), at='hp')
            for nm, p in [(c + '_hp', hp.matrix_world.translation if hp else None), (c, O[c].matrix_world.translation)] + ex:
                if p is None: continue
                p = p.copy(); v0, v1 = w2c(sc, c0, p), w2c(sc, cam, p)
                if v0.z > 0 and v1.z > 0 and _inb(v1):
                    P.append(nc(v0)); Q.append(nc(v1)); W.append(max(30.0, 0.6 * len(pts)) if c == FOCUS else WCHAR); tags.append('c')

        P, Q, W = np.array(P), np.array(Q), np.array(W); a, b, tv, res = simfit(P, Q, W)
        rpx = np.hypot(*res.T) * ry; tg = np.array(tags)
        frames.append(dict(f=t, s=round(math.hypot(a, b), 5), rot=round(math.degrees(math.atan2(b, a)), 3), tx=round(float(tv[0]), 5), ty=round(float(tv[1]), 5),
                           res_scene_px=round(float(np.sqrt((rpx[tg == 's'] ** 2).mean())) if (tg == 's').any() else 0, 2),
                           res_char_px=round(float(np.sqrt((rpx[tg == 'c'] ** 2).mean())) if (tg == 'c').any() else 0, 2),
                           res_max_px=round(float(rpx.max()), 1), chars={k: dict(x0=[round(x, 4) for x in v['x0']], x1=[round(x, 4) for x in v['x1']], size=v['size'], at=v['at']) for k, v in cx.items()}))
    bpy.data.objects.remove(c0); bpy.data.cameras.remove(cd)
    # coverage: inverse-map output corners into start coords
    need = 1.0
    for F in frames:
        a = F['s'] * math.cos(math.radians(F['rot'])); b = F['s'] * math.sin(math.radians(F['rot'])); R = np.array([[a, -b], [b, a]])
        for cxy in ([-asp / 2, -.5], [asp / 2, -.5], [asp / 2, .5], [-asp / 2, .5]):
            u = np.linalg.solve(R, np.array(cxy) - [F['tx'], F['ty']]); need = max(need, abs(u[0]) / (asp / 2), abs(u[1]) / .5)
    summ = dict(shot=S, a=A, b=B, res=[rx, ry], overscan=OVER, need_overscan=round(need, 3), need_res=round(max(F['s'] for F in frames), 3),
                res_scene_px_max=max(F['res_scene_px'] for F in frames), res_char_px_max=max(F['res_char_px'] for F in frames))
    # Mode A warps characters and plate TOGETHER, so it can never mis-register them: the residual only says how much the
    # dolly's parallax is lost (the move reads as a lens zoom/pan). Limits are coverage and resolution.
    pl = max(summ['res_scene_px_max'], summ['res_char_px_max']) / ry; summ['parallax_loss_H'] = round(pl, 4)
    v = []
    if need > OVER: v.append('NEEDS_OVERSCAN_%.2f' % need)
    if summ['need_res'] > 1.25: v.append('SOFT_x%.2f' % summ['need_res'])
    if pl > 0.03: v.append('LENS_LOOK')
    summ['verdict'] = 'A_OK' if not v else 'A_' + '+'.join(v)
    json.dump(dict(summary=summ, frames=frames), open(OUT, 'w'), indent=0)
    print('POST2D_FIT', json.dumps(summ), flush=True)

# ---------------------------------------------------------------- apply part
def _M(F, W, H, CW, CH, over):
    """affine mapping OUTPUT pixel -> COMPOSITE pixel for frame F (composite = start view with `over` overscan)."""
    a = F['s'] * math.cos(math.radians(F['rot'])); b = F['s'] * math.sin(math.radians(F['rot']))
    R = np.array([[a, -b], [b, a]]); Ri = np.linalg.inv(R); t = np.array([F['tx'], F['ty']])
    k_out = H; k_c = CH / over                    # pixels per height unit
    # out px -> centred units: u = (px - [W/2,H/2]) / k_out ; start u0 = Ri (u - t) ; comp px = u0 * k_c + [CW/2, CH/2]
    A2 = Ri * (k_c / k_out); off = -Ri @ t * k_c + np.array([CW / 2, CH / 2]) - A2 @ np.array([W / 2, H / 2])
    return np.hstack([A2, off[:, None]])

def _reader(path):
    import cv2, os
    if os.path.isdir(path):
        fs = sorted(x for x in os.listdir(path) if x.lower().endswith('.png'))
        return lambda i: cv2.imread(os.path.join(path, fs[min(i, len(fs) - 1)]), cv2.IMREAD_UNCHANGED)
    if path.lower().endswith(('.png', '.jpg')):
        im = cv2.imread(path, cv2.IMREAD_UNCHANGED); return lambda i: im
    cap = cv2.VideoCapture(path); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    return lambda i: fr[min(i, len(fr) - 1)]

def _writer(out, W, H, fps):
    import subprocess
    return subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                             '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)

def apply_A(fit, comp, out, W=None, H=None, fps=30):
    import cv2
    J = json.load(open(fit)); S = J['summary']; W = int(W or S['res'][0]); H = int(H or S['res'][1]); rd = _reader(comp)
    first = rd(0); CH, CW = first.shape[:2]; p = _writer(out, W, H, fps)
    for i, F in enumerate(J['frames']):
        im = rd(i)[:, :, :3]; M = _M(F, W, H, CW, CH, S['overscan'])
        o = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
        p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait(); print('POST2D_A', out, S['verdict'], 'need_overscan', S['need_overscan'], 'need_res', S['need_res'])

def apply_B(fit, plate, layer, out, W=None, H=None, fps=30, char=None):
    """plate sequence along the real path + RGBA character layer (locked start camera, same size as output) moved per frame
    by the character's projected root shift and size ratio (scaled about its root)."""
    import cv2
    J = json.load(open(fit)); S = J['summary']; W = int(W or S['res'][0]); H = int(H or S['res'][1])
    rp, rl = _reader(plate), _reader(layer); p = _writer(out, W, H, fps)
    for i, F in enumerate(J['frames']):
        bg = cv2.resize(rp(i)[:, :, :3], (W, H)).astype(np.float32); L = cv2.resize(rl(i), (W, H))
        c = F['chars'].get(char) if char else (next(iter(F['chars'].values())) if F['chars'] else None)
        if c is None or L.shape[2] < 4: p.stdin.write(bg.astype(np.uint8).tobytes()); continue
        k = c['size']; x0 = np.array(c['x0']) * H + [W / 2, H / 2]; x1 = np.array(c['x1']) * H + [W / 2, H / 2]
        M = np.array([[k, 0, x1[0] - k * x0[0]], [0, k, x1[1] - k * x0[1]]])
        Lw = cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0)).astype(np.float32)
        al = Lw[:, :, 3:4] / 255.0; o = bg * (1 - al) + Lw[:, :, :3] * al
        p.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print('POST2D_B', out)

if __name__ == '__main__':
    if '--' in sys.argv:
        blender_fit(sys.argv[sys.argv.index('--') + 2:]) if sys.argv[sys.argv.index('--') + 1] == 'fit' else None
    else:
        a = sys.argv[1:]
        if a[0] == 'apply': apply_A(a[1], a[2], a[3], *(a[4:7]))
        elif a[0] == 'applyB': apply_B(a[1], a[2], a[3], a[4], *(a[5:8]))
