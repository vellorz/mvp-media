# facesanity.py (track C check for fix 5): EXACTLY ONE PAIR OF EYES, ONE PAIR OF BROWS, ONE MOUTH PER FACE; EYES INSIDE GLASSES.
# Card mode: every face card in a folder is split into its feature layer (card minus the kind's featureless back card, inside the face
# zone, dark strokes only: sweat, tears and blush are not counted) and its dark components are clustered into eye units (lid + pupil
# count as one eye), brow units and mouth units. Expected per view:
#   front @F / legacy @L1-3 @R1-3 / 3-4 @QL @QR : eyes 2, brows 0-2 (never more than 2), mouths 1
#   profile @PL @PR                              : eyes 1, brows 0-1, mouths 1
#   back @B / h_back                             : no features at all
# Moustache kinds: the moustache is the big mouth-zone stroke; a mouth inside or under it still counts as the one mouth.
# Glasses kinds: every eye unit's box must sit inside a lens opening (2 px margin).
# Frame mode (blend): per frame and character exactly one face drawing is visible and that drawing's card passed card mode.
#   python3 checks/facesanity.py cards SRC_DIR [EXTRA_DIR ...] --out REPORT.json [--kinds a,b] [--views F,QR,PR,B]
#   blender -b X.blend -P checks/facesanity.py -- frames CARDREPORT.json [REPORT.json]
import sys, os, re, glob, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

EXPECT = {'F': (2, 2, 1), 'Q': (2, 2, 1), 'P': (1, 1, 1), 'B': (0, 0, 0)}


def view_of_name(fn):
    if '_h_back' in fn and ('@B' in fn or fn.endswith('_h_back.png') or '_h_back@' in fn): return 'B'
    m = re.search(r'@(QL|QR|PL|PR|F|[LR]\d|B)\.png$', fn)
    if not m: return 'F'
    v = m.group(1)
    return {'QL': 'Q', 'QR': 'Q', 'PL': 'P', 'PR': 'P', 'B': 'B'}.get(v, 'F' if v == 'F' else 'Q')


def analyse(card, back, cy, hairzone, ey=None):
    import numpy as np, cv2
    import turncards as T
    fm, base = T.features(card, back, cy)
    rgb = card[..., :3].astype(int)
    lum = (rgb * [0.3, 0.59, 0.11]).sum(-1)
    # features are drawn on skin: drop pixels where the back card is hair, and hair-edge ink next to hair colour
    bskin = (T.cdist(back, T.SKIN) < 28) | (T.cdist(back, T.SHADE) < 22)
    X0 = np.arange(fm.shape[1])[None, :]
    fm = fm & bskin & ~hairzone & (np.abs(X0 - T.CX) < 0.78 * T.RX_IN)
    dark = fm & (lum < 150)
    ey = ey if ey is not None else 540 + (cy - 544)
    comps = [c for c in T.comps(dark) if c[1][cv2.CC_STAT_AREA] >= 40]
    big = [c for c in comps if c[1][cv2.CC_STAT_WIDTH] > 0.42 * 2 * T.RX_IN and c[2][1] < ey + 60]
    glasses = len(big) > 0
    lens = []
    if glasses:
        fr = big[0][0]
        fcol = np.median(rgb[fr], 0)
        if np.sqrt(((fcol - np.array(T.INK)) ** 2).sum()) > 45:      # coloured/grey frame: split eyes that touch it by colour
            frame = fr & (np.sqrt(((rgb - fcol) ** 2).sum(-1)) < 40)
        else:                                                        # ink-coloured frame: the frame is its own component
            frame = fr
        inv = (~cv2.dilate(frame.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)).astype(np.uint8)
        n, lab, st, cen = cv2.connectedComponentsWithStats(inv, 4)
        for i in range(1, n):
            x, y, w, h, a_ = st[i]
            if 1500 < a_ < 60000 and x > 0 and y > 0: lens.append((x, y, x + w, y + h))
        rest = dark & ~frame
        comps = [c for c in T.comps(rest) if c[1][cv2.CC_STAT_AREA] >= 40]
        big = []
    em = np.zeros(fm.shape, bool); bm = em.copy(); mm = em.copy()
    for m, st, cen in comps:
        if any(m is b_[0] for b_ in big): continue
        x, y = cen; w, h = st[cv2.CC_STAT_WIDTH], st[cv2.CC_STAT_HEIGHT]
        if y >= ey + 70: mm |= m
        elif y < ey - 55 or (y < ey - 18 and h < 0.45 * w): bm |= m
        else: em |= m

    def units(mask, r, min_area=120):
        if not mask.any(): return []
        d = cv2.dilate(mask.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
        n, lab, st, cen = cv2.connectedComponentsWithStats(d, 8)
        out = []
        for i in range(1, n):
            core = (lab == i) & mask
            if core.sum() < min_area: continue
            ys, xs = np.nonzero(core); out.append((xs.min(), ys.min(), xs.max(), ys.max()))
        return out
    X = np.arange(fm.shape[1])[None, :]; Y = np.arange(fm.shape[0])[:, None]
    blushy = (rgb[..., 0] > 170) & (rgb[..., 1] < 150) & (np.abs(X - T.CX) > 0.30 * T.RX_IN)
    mm = (mm | (fm & (lum < 200) & ~blushy & (Y >= ey + 70))) & (np.abs(X - T.CX) < 0.45 * T.RX_IN)
    E = units(em, 22); Bw = units(bm, 10); M = units(mm, 28, 60)
    out_lens = 0
    if lens:
        for x0, y0, x1, y1 in E:
            if not any(x0 >= lx0 - 2 and y0 >= ly0 - 2 and x1 <= lx1 + 2 and y1 <= ly1 + 2 for lx0, ly0, lx1, ly1 in lens): out_lens += 1
    return dict(eyes=len(E), brows=len(Bw), mouths=len(M), glasses=glasses, lenses=len(lens), eyes_outside_lens=out_lens)


def judge(view, a, key=''):
    e, b, m = EXPECT[view]
    why = []
    closed = any(k in key for k in ('asleep', 'blink', 'closed', 'squeeze', 'laugh', 'happy', 'content', 'wink'))
    if view == 'B':
        if a['eyes'] or a['brows'] or a['mouths'] or a['glasses']: why.append('features on a back view')
    else:
        if a['eyes'] > e: why.append('eyes %d > %d' % (a['eyes'], e))
        if a['eyes'] < e and not closed and 'wink' not in key: why.append('eyes %d < %d' % (a['eyes'], e))
        if a['brows'] > b: why.append('brows %d > %d' % (a['brows'], b))
        if a['mouths'] > m: why.append('mouths %d > %d' % (a['mouths'], m))
        if a['mouths'] < m and 'shades' not in key: why.append('no mouth')
        if a['glasses'] and a['eyes_outside_lens']: why.append('%d eye(s) outside the glasses' % a['eyes_outside_lens'])
    return why


def cards_mode(dirs, out, kinds=None, views=None):
    import turncards as T
    import numpy as np, cv2
    src = dirs[0]
    rep = {'cards': {}, 'n': 0, 'fail': 0}
    backs = {}
    files = []
    for d in dirs: files += sorted(glob.glob(os.path.join(d, '*_h_*.png')))
    for p in files:
        fn = os.path.basename(p); kind = fn.split('_h_')[0]
        if kinds and kind not in kinds: continue
        v = view_of_name(fn)
        if views and v not in views: continue
        if kind not in backs:
            bp = os.path.join(src, kind + '_h_back.png')
            if not os.path.exists(bp): continue
            b = T.load(bp); cyk = T.disc_cy(b)
            np_ = os.path.join(src, kind + '_h_neutral@F.png')
            hz = np.zeros(b.shape[:2], bool)
            for hsrc in ([b] + ([T.features(T.load(np_), b, cyk)[1]] if os.path.exists(np_) else [])):
                hm, _, _ = T.hair_info(hsrc, cyk); hz |= hm
            hz = cv2.dilate(hz.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
            # eye line of this kind (feat_drop moves features down under low fringes): neutral eye components
            eyk = 540 + (cyk - 544)
            if os.path.exists(np_):
                fmn, _ = T.features(T.load(np_), b, cyk)
                ys = [cen[1] for m, st, cen in T.comps(fmn) if (abs(cen[0] - 416) < 60 or abs(cen[0] - 625) < 60)
                      and abs(cen[1] - cyk) < 140 and st[cv2.CC_STAT_HEIGHT] > 0.5 * st[cv2.CC_STAT_WIDTH]]
                if ys: eyk = float(np.median(ys))
            backs[kind] = (b, cyk, hz, eyk)
        back, cy, hz, eyk = backs[kind]
        card = T.load(p)
        if card.shape != back.shape: continue
        key = fn.split('_h_', 1)[1].rsplit('@', 1)[0]
        if v == 'B':
            # back views: any dark stroke inside the face zone below the hair counts as a feature
            a = analyse(card, back, cy, hz, eyk) if fn != kind + '_h_back.png' else dict(eyes=0, brows=0, mouths=0, glasses=False, lenses=0, eyes_outside_lens=0)
        else:
            a = analyse(card, back, cy, hz, eyk)
        why = judge(v, a, key)
        rep['cards'][fn] = dict(view=v, **a, fail=why)
        rep.setdefault('eyeline', {})[kind] = eyk
        rep['n'] += 1; rep['fail'] += bool(why)
    rep['verdict'] = 'PASS' if rep['fail'] == 0 else 'FAIL'
    by = {}
    for fn, r in rep['cards'].items():
        k = (fn.split('_h_')[0], r['view']); s = by.setdefault('%s %s' % k, [0, 0]); s[0] += 1; s[1] += bool(r['fail'])
    rep['by_kind_view'] = by
    json.dump(rep, open(out, 'w'), indent=0)
    print('FACESANITY cards', rep['n'], 'fail', rep['fail'], rep['verdict'])
    return rep


def frames_mode(cardrep, out):
    import bpy
    O = bpy.data.objects; sc = bpy.context.scene
    cr = json.load(open(cardrep))['cards']
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc.get('shots', {'ALL': [sc.frame_start, sc.frame_end]}))

    def hid(o, f):
        ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
        return fc.evaluate(f) > .5 if fc else o.hide_render

    def card_of(o):
        for s in o.material_slots:
            m = s.material
            if m and m.use_nodes:
                for n in m.node_tree.nodes:
                    if n.type == 'TEX_IMAGE' and n.image: return os.path.basename(bpy.path.abspath(n.image.filepath) or n.image.name)
    rep = {'fail_frames': 0, 'frames': 0, 'first': []}
    for S, (a, b) in sorted(shots.items()):
        for r in [o for o in O if o.type == 'EMPTY' and any(x.name.startswith(o.name + '_d_') for x in O) and (S == 'ALL' or o.name.startswith(S + '_'))]:
            ch = r.name
            faces = [o for o in O if (o.name.startswith(ch + '_d_') or o.name.startswith(ch + '_h_back')) and o.type == 'MESH' and not o.name.endswith('_SHW')]
            for f in range(a, b + 1):
                vis = [o for o in faces if not hid(o, f)]
                if not vis: continue
                rep['frames'] += 1
                why = None
                if len(vis) > 1: why = 'layers %d: %s' % (len(vis), [o.name for o in vis])
                else:
                    c = card_of(vis[0]); r_ = cr.get(c)
                    if r_ is None: why = 'card not checked: %s' % c
                    elif r_['fail']: why = '%s: %s' % (c, r_['fail'])
                if why:
                    rep['fail_frames'] += 1
                    if len(rep['first']) < 20: rep['first'].append([ch, f, why])
    rep['verdict'] = 'PASS' if rep['fail_frames'] == 0 else 'FAIL'
    print('FACESANITY frames', rep['frames'], 'fail', rep['fail_frames'], rep['verdict'], rep['first'][:3])
    if out: json.dump(rep, open(out, 'w'), indent=1)
    return rep


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if argv[0] == 'cards':
        args = argv[1:]
        out = args[args.index('--out') + 1]; kinds = args[args.index('--kinds') + 1].split(',') if '--kinds' in args else None
        views = args[args.index('--views') + 1].split(',') if '--views' in args else None
        dirs = [a for a in args if not a.startswith('--') and a not in (out, ','.join(kinds or []), ','.join(views or []))]
        r = cards_mode(dirs, out, kinds, views)
    else:
        r = frames_mode(argv[1], argv[2] if len(argv) > 2 else None)
    sys.exit(0 if r['verdict'] == 'PASS' else 1)
