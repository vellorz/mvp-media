"""leadtrack.py (camera thread, Dec 16 2026, gap AY.27): does the LEAD character's head stay where the plan puts it?
Reroll gate for generated clips (raw, moving camera) and locked-camera composites. Exit code 2 on FAIL (like charmask).
PATH (Blender):  blender -b X.blend -P leadtrack.py -- path SHOT A B OUT.json [LEAD]
  Per frame A..B the lead head (*_hp; default = nearest in-view head at A) projected through the REAL camera ('raw') and
  through the FROZEN start camera ('lock'), as image fractions x,y (0..1, y down) + head width w (fraction of W, HEADW .35 m).
CHECK (python3): python3 leadtrack.py check CLIP.mp4 PATH.json [raw|lock] [OUT.json]
  Tracks the head by multi-scale template matching (template = clip frame 0 at the path's A position, 1.5 head widths,
  so cap/hair make it specific), choosing among the best peaks the one closest to the previous position; a frame is LOST
  when the best score < LOST_SCORE. Clip time is mapped onto A..B linearly (generated clips are resampled).
  FAIL if any of: LOST (head not found / out of frame) on > LOST_MAX of frames or on the last frame; a JUMP > JUMP_W
  of frame width within < 3 clip frames; STRAY = distance to the planned path (nearest point within +-SLACK of clip time)
  > STRAY_W on > STRAY_MAX of frames; END = last-frame head > END_W from the planned end position.
  Env: LOST_SCORE .45, LOST_MAX .1, JUMP_W .3, STRAY_W .2, STRAY_MAX .15, SLACK .25, END_W .12
"""
import sys, os, json, math
import numpy as np
E = lambda k, d: float(os.environ.get(k, d))

def blender_path(argv):
    import bpy, re
    from bpy_extras.object_utils import world_to_camera_view as w2c
    from mathutils import Vector
    S, A, B, OUT = argv[0], int(argv[1]), int(argv[2]), argv[3]; LEAD = argv[4] if len(argv) > 4 else ''
    sc = bpy.context.scene; O = bpy.data.objects; cam = O['cam_' + S]; sc.camera = cam
    chars = sorted({o.name for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O and not o.hide_render})
    sc.frame_set(A)
    if not LEAD:
        vis = []
        for c in chars:
            v = w2c(sc, cam, O[c + '_hp'].matrix_world.translation)
            if v.z > 0 and 0 <= v.x <= 1 and 0 <= v.y <= 1: vis.append((v.z, c))
        LEAD = sorted(vis)[0][1]
    cd = cam.data.copy(); cd.animation_data_clear(); c0 = bpy.data.objects.new('lt_cam0', cd); sc.collection.objects.link(c0)
    c0.matrix_world = cam.matrix_world.copy(); hp = O[LEAD + '_hp']; fr = []
    for t in range(A, B + 1):
        sc.frame_set(t); p = hp.matrix_world.translation.copy(); d = {'f': t}
        for key, cm in (('raw', cam), ('lock', c0)):
            R = (cm.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()
            v = w2c(sc, cm, p); v2 = w2c(sc, cm, p + R * 0.175)
            d[key] = [round(v.x, 4), round(1 - v.y, 4), round(abs(v2.x - v.x) * 2, 4)] if v.z > 0 else None
        fr.append(d)
    bpy.data.objects.remove(c0); bpy.data.cameras.remove(cd)
    json.dump(dict(shot=S, a=A, b=B, lead=LEAD, frames=fr), open(OUT, 'w'))
    print('LEADTRACK_PATH', S, A, B, LEAD, fr[0]['raw'], fr[-1]['raw'])

def read(mp4):
    import cv2
    cap = cv2.VideoCapture(mp4); out = []
    while True:
        ok, f = cap.read()
        if not ok: break
        out.append(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY))
    return out

def check(clip, pathf, mode='raw', outf=None):
    import cv2
    P = json.load(open(pathf)); fr = read(clip); n = len(fr); H, W = fr[0].shape
    pts = np.array([d[mode][:2] if d[mode] else [np.nan, np.nan] for d in P['frames']]); ws = np.array([d[mode][2] if d[mode] else np.nan for d in P['frames']])
    m = len(pts); tp = lambda i: i * (m - 1) / max(n - 1, 1)               # clip frame -> path index
    def plan(i): j = tp(i); return np.array([np.interp(j, range(m), pts[:, 0]), np.interp(j, range(m), pts[:, 1])])
    hw = np.nanmedian(ws) * W; s = int(max(12, 1.5 * hw)); x0, y0 = plan(0) * [W, H]
    x0 = int(min(max(x0 - s / 2, 0), W - s)); y0 = int(min(max(y0 - s / 2, 0), H - s)); T0 = fr[0][y0:y0 + s, x0:x0 + s]
    LS, JW, SW, SM, SL, LM, EW = E('LOST_SCORE', .45), E('JUMP_W', .3), E('STRAY_W', .2), E('STRAY_MAX', .15), E('SLACK', .25), E('LOST_MAX', .1), E('END_W', .12)
    track, prev = [], np.array([x0 + s / 2, y0 + s / 2]); Tp = T0; RAD = int(E('SEARCH_W', .25) * W)
    def t0score(g, c):   # head-likeness vs the frame-0 template at position c (multi-scale)
        bs = -1
        for k in (.85, 1.0, 1.18):
            T = cv2.resize(T0, None, fx=k, fy=k); th, tw = T.shape; x, y = int(c[0] - tw / 2), int(c[1] - th / 2)
            xa, ya = max(0, x - 4), max(0, y - 4); xb, yb = min(W, x + tw + 4), min(H, y + th + 4)
            if xb - xa < tw or yb - ya < th: continue
            bs = max(bs, cv2.minMaxLoc(cv2.matchTemplate(g[ya:yb, xa:xb], T, cv2.TM_CCOEFF_NORMED))[1])
        return bs
    def glob(g):         # global re-acquire with the frame-0 template
        best = None
        for k in (.8, .9, 1.0, 1.12, 1.25):
            T = cv2.resize(T0, None, fx=k, fy=k); th, tw = T.shape
            if th >= H or tw >= W: continue
            _, mv, _, ml = cv2.minMaxLoc(cv2.matchTemplate(g, T, cv2.TM_CCOEFF_NORMED))
            if best is None or mv > best[0]: best = (mv, np.array([ml[0] + tw / 2, ml[1] + th / 2]))
        return best
    for i, g in enumerate(fr):
        c = None
        if i == 0: c = prev
        elif track and track[-1] is not None:
            th, tw = Tp.shape; xa, ya = int(max(0, prev[0] - RAD - tw / 2)), int(max(0, prev[1] - RAD - th / 2))
            xb, yb = int(min(W, prev[0] + RAD + tw / 2)), int(min(H, prev[1] + RAD + th / 2))
            if xb - xa > tw and yb - ya > th:
                _, mv, _, ml = cv2.minMaxLoc(cv2.matchTemplate(g[ya:yb, xa:xb], Tp, cv2.TM_CCOEFF_NORMED))
                cc = np.array([xa + ml[0] + tw / 2, ya + ml[1] + th / 2])
                if mv >= E('FOLLOW_SCORE', .5) and t0score(g, cc) >= LS * .7: c = cc
        if c is None:
            gb = glob(g)
            if gb and gb[0] >= LS: c = gb[1]
        if c is None: track.append(None); continue
        track.append(c); prev = c
        x, y = int(c[0] - s / 2), int(c[1] - s / 2)
        if 0 <= x and 0 <= y and x + s <= W and y + s <= H: Tp = g[y:y + s, x:x + s]
    lost = [i for i, c in enumerate(track) if c is None]; fails = []
    if len(lost) > LM * n: fails.append('LOST on %d/%d frames' % (len(lost), n))
    if track[-1] is None: fails.append('LOST at the last frame')
    for i in range(n):
        for k in (1, 2):
            if i + k < n and track[i] is not None and track[i + k] is not None and np.linalg.norm(track[i + k] - track[i]) / W > JW:
                fails.append('JUMP %.2f W at f%d-%d' % (np.linalg.norm(track[i + k] - track[i]) / W, i, i + k)); break
    seq = [None if c is None else (c / [W, H]) for c in track]
    stray = []
    for i, c in enumerate(seq):
        if c is None: continue
        js = np.linspace(max(0, tp(i) - SL * m), min(m - 1, tp(i) + SL * m), 25)
        cand = np.stack([np.interp(js, range(m), pts[:, 0]), np.interp(js, range(m), pts[:, 1])], 1)
        dd = np.nanmin(np.hypot((cand[:, 0] - c[0]), (cand[:, 1] - c[1]) * H / W)); stray.append(dd)
    stray = np.array(stray)
    if len(stray) and (stray > SW).mean() > SM: fails.append('STRAY > %.2f W on %d %% of frames (max %.2f)' % (SW, 100 * (stray > SW).mean(), stray.max()))
    if seq[-1] is not None:
        e = plan(n - 1); de = math.hypot(seq[-1][0] - e[0], (seq[-1][1] - e[1]) * H / W)
        if de > EW: fails.append('END %.2f W from planned end' % de)
    fails = list(dict.fromkeys(fails))[:6]
    res = dict(clip=os.path.basename(clip), mode=mode, lead=P['lead'], frames=n, lost=len(lost), stray_max=round(float(stray.max()) if len(stray) else -1, 3),
               track=[None if c is None else [round(float(c[0]), 3), round(float(c[1]), 3)] for c in seq], fails=fails, verdict='PASS' if not fails else 'FAIL')
    if outf: json.dump(res, open(outf, 'w'))
    print('LEADTRACK', res['verdict'], res['clip'], P['lead'], 'lost %d/%d stray_max %.2f' % (len(lost), n, res['stray_max']), json.dumps(fails))
    return 0 if not fails else 2

if __name__ == '__main__':
    if '--' in sys.argv:
        a = sys.argv[sys.argv.index('--') + 1:]
        if a[0] == 'path': blender_path(a[1:])
    else:
        a = sys.argv[1:]
        if a[0] == 'check': sys.exit(check(a[1], a[2], a[3] if len(a) > 3 else 'raw', a[4] if len(a) > 4 else None))
