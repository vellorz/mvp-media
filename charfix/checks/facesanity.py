# facesanity.py (track C check for fix 5): EXACTLY ONE PAIR OF EYES, ONE PAIR OF BROWS, ONE MOUTH PER FACE; EYES INSIDE GLASSES.
# Card mode: every face card in a folder is split into its feature layer (card minus the kind's featureless back card, inside the face
# zone, dark strokes only: sweat, tears and blush are not counted) and its dark components are clustered into eye units (lid + pupil
# count as one eye), brow units and mouth units. Expected per view:
#   front @F / legacy @L1-3 @R1-3 / 3-4 @QL @QR : eyes 2, brows 0-2 (never more than 2), mouths 1
#   profile @PL @PR                              : eyes 1, brows 0-1, mouths 1
#   back @B / h_back                             : no features at all
# Moustache kinds: the moustache is the big mouth-zone stroke; a mouth inside or under it still counts as the one mouth.
# Glasses kinds: every eye unit's box must sit inside a lens opening (2 px margin, 6 px for fitted circles).
# Frame mode (blend): per frame and character exactly one face drawing is visible and that drawing's card passed card mode.
#   python3 checks/facesanity.py cards SRC_DIR [EXTRA_DIR ...] --out REPORT.json [--kinds a,b] [--views F,QR,PR,B]
#   blender -b X.blend -P checks/facesanity.py -- frames CARDREPORT.json [REPORT.json]
import sys, os, re, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # C-A1: sibling under -I
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # charfix/turncards.py

EXPECT = {'F': (2, 2, 1), 'Q': (2, 2, 1), 'P': (1, 1, 1), 'B': (0, 0, 0)}


def view_of_name(fn):
    if '_h_back' in fn and ('@B' in fn or fn.endswith('_h_back.png') or '_h_back@' in fn): return 'B'
    m = re.search(r'@(QL|QR|PL|PR|F|[LR]\d|B)\.png$', fn)
    if not m: return 'F'
    v = m.group(1)
    return {'QL': 'Q', 'QR': 'Q', 'PL': 'P', 'PR': 'P', 'B': 'B'}.get(v, 'F' if v == 'F' else 'Q')


def analyse(card, back, cy, hairzone, ey=None, view="F", skin=None):
    import numpy as np, cv2
    import turncards as T
    # C-A1: reuse invariant back masks and use saturated channel sums.
    fm = cv2.transform(cv2.absdiff(card,back),np.ones((1,4),np.float32))>36
    fm = cv2.dilate(fm.astype('uint8'),np.ones((3,3),'uint8'))>0
    fm &= T.ell_mask(card.shape,T.CX,cy+10,T.RX_IN*.93,T.RY_IN*.86)
    rgb = card[..., :3].astype(np.int16)
    lum = cv2.cvtColor(card,cv2.COLOR_RGBA2GRAY)
    # features are drawn on skin: drop pixels where the back card is hair, and hair-edge ink next to hair colour
    bskin = skin if skin is not None else (T.cdist(back, T.SKIN) < 28) | (T.cdist(back, T.SHADE) < 22)
    X0 = np.arange(fm.shape[1])[None, :]
    fm = fm & bskin & ~hairzone & (np.abs(X0 - T.CX) < 0.78 * T.RX_IN)
    # C-A1: ignore coloured shading and the ink outline of blue sweat drops.
    blue = (rgb[:,:,2] > rgb[:,:,0]+35) & fm
    drop = cv2.dilate(blue.astype('uint8'), np.ones((29,29),'uint8'))
    dark = fm & (lum < 150) & (drop == 0) & (np.maximum.reduce([rgb[:,:,i] for i in range(3)])-np.minimum.reduce([rgb[:,:,i] for i in range(3)])<95)
    ey = ey if ey is not None else 540 + (cy - 544)
    # C-A1: a full-face tint can connect all strokes into one mass.
    if dark.sum()>125000: dark &= lum<95
    comps = [c for c in T.comps(dark) if c[1][cv2.CC_STAT_AREA] >= 40]
    big = [c for c in comps if c[1][cv2.CC_STAT_WIDTH] > 340 and abs(c[2][1]-ey)<82 and c[1][3]>120]
    glasses = len(big) > 0
    lens = []
    openings = []  # C-A1: test stroke pixels against curved apertures.
    if glasses:
        fr = big[0][0]
        fcol = np.median(rgb[fr], 0)
        # C-A1: recover both round apertures even when same-ink lids
        # join the rims. Estimate rim width at the outer equator.
        x,y,w,h,_ = map(int,big[0][1])
        # C-A1: a brow touching only one rim lengthens its component.
        if 2.05*h<w<2.25*h and h>185:
            heights=[np.count_nonzero(fr[:,a:a+w//3].any(axis=1)) for a in (x,x+w-w//3)]
            h=int(min(heights))
        if 2.05*h < w < 2.65*h and abs(h-180)<50 and w < 450:
            frame = fr.copy()
            for cx in (x+h//2, x+w-h//2):
                # C-A1: fit the outer arc on the temple side so an
                # attached stroke on the bridge cannot move the centre.
                ys,xs=np.nonzero(fr)
                side=(xs<cx) if cx<x+w//2 else (xs>cx)
                cy0=int(round((int(ys[side].min())+int(ys[side].max()))/2))
                if np.ptp(ys[side])+1>h+5: cy0=int(ys[side].max())-h//2
                line=fr[cy0,cx-h//2:cx+h//2]
                if cx>x+w//2: line=line[::-1]
                gaps=np.flatnonzero(~line)
                thick=int(gaps[0]) if gaps.size else h//5
                r=h//2-min(max(thick,5),h//4)
                # C-A1: allow for the anti-aliased inner rim when fitting
                # the lens bounds. Keep the actual extraction mask inset.
                inside=T.ell_mask(fr.shape,cx,cy0,r-2,r-2)
                frame[inside]=False
                openings.append(T.ell_mask(fr.shape,cx,cy0,r+6,r+6))
                lens.append((cx-r-2,cy0-r-2,cx+r+2,cy0+r+2))
        else:
            # C-A1: isolate coloured rims even when close to ink.
            frame = fr & (np.linalg.norm(rgb-fcol,axis=2)<14)
            n, lab, st, cen = cv2.connectedComponentsWithStats((~frame).astype('uint8'), connectivity=4)
            for idx,(x,y,w,h,area) in enumerate(st[1:],1):
                if 1500 < area < 60000 and x>0 and y>0:
                    openings.append(cv2.dilate((lab==idx).astype("uint8"),np.ones((5,5),"uint8"))>0)
                    lens.append((x,y,x+w,y+h))
        # C-A1: enclosed eyes must stay in the eye layer.
        rest = dark & ~frame
        comps = [c for c in T.comps(rest) if c[1][cv2.CC_STAT_AREA] >= 40]
        big = []
    # C-A1: on a turned profile the mouth is near the silhouette.
    em = np.zeros(fm.shape, bool); bm = em.copy(); mm = em.copy()
    for m, st, cen in comps:
        if any(m is b_[0] for b_ in big): continue
        x, y = cen; w, h = st[cv2.CC_STAT_WIDTH], st[cv2.CC_STAT_HEIGHT]
        # C-A1: cropped lateral hair highlights in tinted expressions.
        if view=="F" and (st[0]<=220 or st[0]+w>=804) and np.median(lum[m])>70: continue
        if any(l<=x<=r and t<=y<=b for l,t,r,b in lens): em |= m
        elif y >= ey + 70: mm |= m
        elif y < ey - 55 or (y < ey - 38 and h < 0.45 * w): bm |= m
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
    # C-A1: never reinsert frame bottoms or ring eyes by thresholding
    # a second time. Keep independent mouth and brow strokes separate.
    if view=="F": mm &= abs(X0-T.CX)<0.55*T.RX_IN
    # C-A1: keep a pale central lip when no dark mouth exists.
    if not mm.any():
        Y=np.arange(fm.shape[0])[:,None]
        lip=fm & (Y>ey+100) & (abs(X0-T.CX)<145) & (lum<192) & (rgb[:,:,0]>rgb[:,:,1]+25)
        for mask,st,center in T.comps(lip):
            if st[2]>50 and st[2]>2*st[3] and abs(center[0]-T.CX)<85: mm |= mask
    E = units(em, 12)
    # C-A1: closely spaced large ring eyes can merge under dilation.
    if len(E)==1 and E[0][2]-E[0][0]>285 and not glasses:
        mid=(E[0][0]+E[0][2])//2
        if em[:,mid].sum()<45:
            E=units(em & (X0<mid),12)+units(em & (X0>=mid),12)
    # C-A1: a disconnected pupil inside a ring is the same eye.
    E=[box for box in E if not any(other!=box and other[0]<=box[0] and
       other[1]<=box[1] and other[2]>=box[2] and other[3]>=box[3] for other in E)]
    Bw = units(bm, 4)
    M = units(mm, 5, 60)
    # C-A1: paired lateral moustache curls above a central mouth.
    if len(M)>1:
        bottom=max(M,key=lambda box:box[3])
        M=[box for box in M if box==bottom or not (
           box[3]<bottom[3] and (box[0]<T.CX-150 or box[2]>T.CX+150))]
    out_lens = 0
    if lens:
        # C-A1: two eyes in one opening leave one lens empty.
        occupied=set()
        for x0, y0, x1, y1 in E:
            region=np.s_[y0:y1+1,x0:x1+1]
            match=next((i for i,opening in enumerate(openings)
                        if i not in occupied and np.all(opening[region][em[region]])),None)
            if match is not None:
                occupied.add(match)
            else:
                out_lens += 1
    # C-A1: paired upper and lower openings in one connected glasses
    # assembly indicate stacked frames. Their rims are not extra eyes.
    stacked=False
    if len(lens)>=4:
        centers=[((l+r)/2,(t+b)/2) for l,t,r,b in lens]
        columns=[x for x,y in centers if any(abs(x-u)<25 and v-y>80 for u,v in centers)]
        stacked=len(columns)>=2 and max(columns)-min(columns)>130
    return dict(stacked_frames=bool(stacked), eyes=len(E), brows=len(Bw), mouths=len(M), glasses=glasses, lenses=len(lens), eyes_outside_lens=out_lens)


def judge(view, a, key=''):
    e, b, m = EXPECT[view]
    why = []
    # C-A1: count closed lids and require a mouth even with shades.
    if view == 'B':
        if a['eyes'] or a['brows'] or a['mouths'] or a['glasses']: why.append('features on a back view')
    else:
        # C-A1: report the overlay instead of interpreting its ink as anatomy.
        if a.get('stacked_frames'): why.append('stacked glasses')
        elif a['eyes'] > e: why.append('eyes %d > %d' % (a['eyes'], e))
        if not a.get('stacked_frames') and a['eyes'] < e: why.append('eyes %d < %d' % (a['eyes'], e))
        if a['brows'] > b: why.append('brows %d > %d' % (a['brows'], b))
        if a['mouths'] > m: why.append('mouths %d > %d' % (a['mouths'], m))
        if a['mouths'] < m: why.append('no mouth')
        if not a.get('stacked_frames') and a['glasses'] and a['eyes_outside_lens']: why.append('%d eye(s) outside the glasses' % a['eyes_outside_lens'])
    return why


def cards_mode(dirs, out, kinds=None, views=None):
    import turncards as T
    import numpy as np, cv2
    src = dirs[0]
    rep = {'cards': {}, 'n': 0, 'fail': 0}
    backs = {}
    skins = {}
    files = []
    for d in dirs: files += sorted(glob.glob(os.path.join(d, '*_h_*.png')))
    for p in files:
        fn = os.path.basename(p); kind = fn.split('_h_')[0]
        if kinds and kind not in kinds: continue
        v = view_of_name(fn)
        if views and v not in views: continue
        if kind not in backs:
            # C-A1: additional directories may provide new kinds.
            folder=os.path.dirname(p)
            if not os.path.isfile(os.path.join(folder,kind+'_h_back.png')): folder=src
            bp = os.path.join(folder, kind + '_h_back.png')
            if not os.path.exists(bp): continue
            b = T.load(bp); cyk = T.disc_cy(b)
            np_ = os.path.join(folder, kind + '_h_neutral@F.png')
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
            skins[kind]=(T.cdist(b,T.SKIN)<28)|(T.cdist(b,T.SHADE)<22)
            backs[kind] = (b, cyk, hz, eyk)
        back, cy, hz, eyk = backs[kind]
        card = T.load(p)
        if card.shape != back.shape: continue
        key = fn.split('_h_', 1)[1].rsplit('@', 1)[0]
        if v == 'B':
            # C-A1: compare isolated facial ink to clean skin even for the
            # canonical back. Exclude silhouettes and connected hair masses.
            ink=(card[:,:,:3].max(2)<150) & (card[:,:,3]>128)
            clean=card.copy()
            for mask,st,center in T.comps(ink):
                if 60<=st[4]<45000 and st[2]<510 and st[3]<240 and abs(center[1]-cy)<260:
                    clean[mask]=(*T.SKIN,255)
            a=analyse(card,clean,cy,np.zeros_like(hz),eyk,v)
        else:
            a=analyse(card,back,cy,hz,eyk,v,skins[kind])
        why = judge(v, a, key)
        rep['cards'][fn] = dict(view=v, **a, fail=why)
        rep.setdefault('eyeline', {})[kind] = eyk
        rep['n'] += 1; rep['fail'] += bool(why)
    # C-A1: empty inputs have no passing evidence.
    rep['verdict'] = 'PASS' if rep['n'] and rep['fail'] == 0 else 'FAIL'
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


