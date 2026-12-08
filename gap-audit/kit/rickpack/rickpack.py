"""rickpack (G165): ONE opt-in module that wires the new Rick-style kits into the production builder library (/root/cc/src/lib.py).

    import sys; sys.path.insert(0, '/root/mm/gap-audit/kit/rickpack')
    import lib as L, rickpack as rp
    rp.apply(L)                                  # once, BEFORE L.init / L.char
    sc = L.init(N); cam, tg = L.cam('S', 35)
    g = L.char('S0', 'teacher', 'S', (0, 0, 0), (0, N - 1), 'deadpan_tick@F')
    rp.say(g, words)                             # talk: plan_face + Composer (blink-covered swaps, speaker blinks, mouths on ones)
    rp.face_change(g, 37, 'smug')                # expression change, hidden under a blink by default
    rp.gesture(g, -1, 54, 'raise', hold_to=66)   # 623: pose lands ON frame 54, held to the next phrase; react147 runs by itself
    ev = rp.action(g, 'prop_show', 164)          # recipe classes: prop_show sit stand airborne tool_rotary startle cheer
    rp.cam_hold(cam, tg, 0, N - 1); rp.cam_action(cam, tg, 'prop_show', 164, ev['target'])   # 634 table (G162) + G148 shapes
    L.finish(g)                                  # the pack resolves faces, cards, reacts and blinks here

Kits reused (not copied): faces154/faces152 (633 drawings, any cast), face161/facelife161 (plan_face, Composer, patch_finish,
half/shut lid drawings), lib_faces_patch (LF.apply), gest75/gesture623 (inb_frames), react147/react (whole-body reactions),
plan92/verbplan (word-timed keys), startle78/hatfx (hat launch), hat3d, air156 / sit155 / act159 card sets and recipes.
Card drawing needs cv2 + PIL (system python3, not Blender's), so the pack builds missing cards in ONE batched subprocess
(`python3 rickpack.py build jobs.json`) and caches them in SCRATCH/tex/. Never writes to /root/cc/src or /root/cc/tex.
Doc: research/.../new-analysis-14-gap-audit/motion/G165_RICKPACK.md
"""
import os, sys, json, math, re, subprocess, hashlib, zlib

KIT = '/root/mm/gap-audit/kit'
HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.environ.get('RICKPACK_SCRATCH', '/root/g165/rp/')
KIT_TEX = ['/root/g164/tex/', '/root/g157/tex/', '/root/g161/tex/', '/root/g156/tex/', '/root/g159/tex/', KIT + '/air156/']
BASE_TEX = '/root/cc/tex/'
for _p in ('/root/cc/src', KIT, KIT + '/faces154', KIT + '/face161', KIT + '/react147', KIT + '/gest75', KIT + '/plan92',
           KIT + '/startle78', KIT + '/hat3d'):
    if _p not in sys.path: sys.path.append(_p)


class RickPackError(RuntimeError):
    """a known integration trap (G163 table): raised instead of rendering a silently wrong shot"""


def _warn(*a): print('RICKPACK WARN', *a, flush=True)


# =============================================================================================== card builder (system python3)
def _build_cast(kinds):
    sys.argv = ['x']; cwd = os.getcwd(); os.chdir('/root/cc/src')
    import cast, faces152, facelife161 as FL
    faces152.apply(cast, chars=tuple(sorted(set(kinds) | {'teacher'})))
    # ---- FACE2 HOOK (faces thread, G165 section 7): face2 replaces faces152's face-card drawing and installs AFTER it.
    # OFF by default: with RICKPACK_FACE2 unset this line does nothing and the cards are faces152's, as in int165/smoke165.
    # Turn on with rp.apply(L, face2=True) (sets RICKPACK_FACE2=1, which this build subprocess inherits). Face code is not here.
    if os.environ.get('RICKPACK_FACE2') == '1':   # faces thread README load order: faces152 -> hair16 -> glasses16 -> face2 (G174)
        for d_ in os.environ.get('RICKPACK_FACE2_PATH', '/root/ext/f2/gap-audit/kit/face2:/root/ext/c16/costumes16/hair:/root/ext/c16/costumes16/glasses').split(':'):
            if d_ and d_ not in sys.path: sys.path.insert(0, d_)
        import hair16, glasses16, face2
        hair16.apply(cast); glasses16.apply(cast); face2.apply(cast)
    os.chdir(cwd); FL._CAST = cast
    return cast, FL


def _run_jobs(jobs):
    """jobs: list of dicts. kinds: head (kind, fk, out), lid (kind, fk, out), comp (kind, ang, states, out), pose (kind, poses, out),
    flip (src, dst), hands (kind). Returns {job index: result}."""
    from PIL import Image
    kinds = set(j['kind'] for j in jobs if 'kind' in j)
    cast = FL = None
    if any(j['op'] in ('head', 'head2', 'lid', 'comp', 'pose', 'hands', 'split') for j in jobs): cast, FL = _build_cast(kinds)
    res = {}; comps = {}
    for i, j in enumerate(jobs):
        op = j['op']
        try:
            if op == 'flip':
                Image.open(j['src']).transpose(Image.FLIP_LEFT_RIGHT).save(j['dst']); res[i] = j['dst']
            elif op == 'head':
                p = f"{j['out']}{j['kind']}_h_{j['fk']}.png"
                if j['fk'] not in cast.C[j['kind']]['faces']: res[i] = None; continue
                cast.head(j['kind'], j['fk']).save(p); res[i] = p
            elif op == 'head2':   # G174 face2 card with per-frame motion params (facemotion.plan P: open_, bdy, browL/R, look, mouth sizes)
                P = dict(j['P'])
                if 'look' in P: P['look'] = tuple(P['look'])
                p = f"{j['out']}{j['kind']}_h_{j['name']}.png"; cast.head(j['kind'], j['fk'], P).save(p); res[i] = p
            elif op == 'lid':   # facelife161 half / shut drawings for ANY cast member (G163 bug 7: the kit wrote teacher only)
                fk = j['fk']; b = fk.split('@')[0]; a = fk[len(b):]
                full = FL.render(fk, name=j['kind']); ne = FL.render(fk, ('eyes',), j['kind'])
                m = FL.layer_mask(full, ne); typ = FL.eye_type(fk)
                if len(FL.eye_groups(m)) != 2 and FL.OP.get(typ) != 'self': res[i] = None; continue   # eyes not found: no lid card
                h = FL.half_from(full, ne, m, typ); s = FL.shut_from(full, ne, m, typ)
                ph = f"{j['out']}{j['kind']}_h_{b}_half{a}.png"; ps = f"{j['out']}{j['kind']}_h_{b}_shut{a}.png"
                Image.fromarray(h).save(ph); Image.fromarray(s).save(ps); res[i] = [ph, ps]
            elif op == 'comp':
                key = (j['kind'], j['ang'], j['out'])
                C = comps.get(key) or comps.setdefault(key, FL.Composer(j['out'], ang=j['ang'], name=j['kind']))
                res[i] = [C.card(s) for s in j['states']]
            elif op == 'pose':
                out = []
                for p_ in j['poses']:
                    for suf, kw in (('', {}), ('_m', dict(mix=0.5)), ('_o', dict(over=9))):
                        fn = f"{j['out']}{j['kind']}_arm_pose_{p_}{suf}.png"
                        im = cast.pose_arm(j['kind'], p_, **kw); im.save(fn); im.transpose(Image.FLIP_LEFT_RIGHT).save(fn[:-4] + '_L.png'); out.append(fn)
                res[i] = out
            elif op == 'split':   # split torso / legs cards for the lean rig (react147, combos): only 3 kinds have them in cc/tex
                t, l_ = cast.split_body(j['kind']); out = [f"{j['out']}{j['kind']}_btop.png", f"{j['out']}{j['kind']}_blegs.png"]
                t.save(out[0]); l_.save(out[1])
                for s_ in (1, 2): p_ = f"{j['out']}{j['kind']}_blegsw{s_}.png"; cast.split_body(j['kind'], s_)[1].save(p_); out.append(p_)
                res[i] = out
            elif op == 'hands':   # hand position (px from the drawn shoulder, x out, z up) of every cast.POSES card, as int163/gen_arms156
                H = {}
                for nm, P in cast.POSES.items():
                    a, cc = P[:2]; U, Fa = (P[2], P[3]) if len(P) > 3 else (330, 372)
                    H[nm] = (round(U * math.sin(math.radians(a)) + Fa * math.sin(math.radians(cc)), 1),
                             round(-(U * math.cos(math.radians(a)) + Fa * math.cos(math.radians(cc))), 1))
                res[i] = H
        except Exception as e:   # one bad card must not kill the batch: the Blender side decides (fail loudly there)
            print('RICKPACK JOB FAIL', j.get('op'), j.get('kind'), j.get('fk'), repr(e), flush=True); res[i] = None
    return res


def build(jobs):
    """run card jobs in system python3 (cv2/PIL), one subprocess for the whole batch"""
    if not jobs: return {}
    os.makedirs(SCRATCH + 'jobs/', exist_ok=True)
    h = hashlib.md5(json.dumps(jobs, sort_keys=True, default=str).encode()).hexdigest()[:12]
    if os.environ.get('RICKPACK_FACE2') == '1': h = 'f2_' + h          # face2 cards never reuse a faces152 job cache
    jp, rp_ = f'{SCRATCH}jobs/{h}.json', f'{SCRATCH}jobs/{h}.out.json'
    if not os.path.exists(rp_):
        json.dump(jobs, open(jp, 'w'), default=str)
        print(f'RICKPACK building {len(jobs)} card jobs in python3 ...', flush=True)
        r = subprocess.run(['python3', os.path.abspath(__file__), 'build', jp, rp_], capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(rp_):
            raise RickPackError('card build subprocess failed:\n' + r.stdout[-2000:] + r.stderr[-3000:])
        for ln in r.stdout.splitlines():
            if 'FAIL' in ln: _warn(ln)
    return {int(k): v for k, v in json.load(open(rp_)).items()}


# =============================================================================================== texture farm
_S = dict(L=None)   # pack state


def _tex_dirs(): return [SCRATCH + 'tex/'] + _S['tex_dirs'] + KIT_TEX + [BASE_TEX]


def find_tex(fn, head_ok_base=True):
    """first texture dir that has fn (scratch, builder dirs, kit dirs, then /root/cc/tex). Non-teacher face cards skip cc/tex
    unless head_ok_base (cc/tex face drawings predate rule 633)."""
    for d in _tex_dirs():
        if d == BASE_TEX and not head_ok_base: continue
        if os.path.exists(d + fn): return d + fn
    return None


def _farm_link(path):
    p = _S['farm'] + os.path.basename(path)
    if os.path.lexists(p):
        if os.path.realpath(p) == os.path.realpath(path): return
        os.unlink(p)
    os.symlink(path, p)


def kind_tex(kind):
    """G172: the G155/G156/G159/G160 action cards for ANY cast kind (the kits drew the teacher only). Builds them once with
    kinds172/kindcards.py (system python3) into SCRATCH/kind172/KIND/ and links every KIND arm card into the farm. Returns the dir."""
    d = f"{SCRATCH}kind172/{kind}/"
    if kind == 'teacher': return None
    if not os.path.exists(d + f"{kind}_blegsXdangle.png") or not os.path.exists(d + 'legs/sit/plan.json'):
        r = subprocess.run(['python3', KIT + '/kinds172/kindcards.py', kind, d], capture_output=True, text=True)
        if r.returncode != 0 or 'KINDCARDS OK' not in r.stdout:
            raise RickPackError(f'kindcards for {kind} failed:\n' + r.stdout[-1500:] + r.stderr[-2500:])
    if _S.get('farm'):
        for fn in os.listdir(d):
            if fn.startswith(kind + '_arm_pose_'): _farm_link(d + fn)
    return d


def _make_farm():
    """L.TX farm of symlinks, first source wins (scratch, builder tex_dirs, kit dirs, cc/tex). Never touches cc/tex."""
    sig = hashlib.md5(repr(_tex_dirs()).encode()).hexdigest()[:8]
    farm = f'{SCRATCH}farm_{sig}/'; os.makedirs(farm, exist_ok=True); os.makedirs(SCRATCH + 'tex/', exist_ok=True)
    have = set(os.listdir(farm))
    for d in _tex_dirs():
        if not os.path.isdir(d): _warn('tex dir missing', d); continue
        for fn in os.listdir(d):
            if fn.endswith('.png') and fn not in have: os.symlink(d + fn, farm + fn); have.add(fn)
    return farm


# =============================================================================================== apply
def apply(L, cast=None, tex_dirs=(), react=True, gesture623=True, rise=2, strict=True, rate=0.68, prebuild=True, face2=False):
    """Wire the kits into lib. Call ONCE, before L.init / L.char.
    cast: {kind: dict(faces=[...], poses=[...])} or [kinds] to pre-build cards for (optional: missing cards are built on demand).
    tex_dirs: extra texture dirs (searched before the kit dirs and /root/cc/tex).
    react: every pose gesture gets a react147 whole-body reaction (opt out per call with react=False, per character with
           ch['rp_react']=False). gesture623: rule 623 timing (default rise = 1 + `rise` in-between frames = 3 f).
    strict: raise RickPackError on the known traps; False = print RICKPACK WARN and carry on. rate: speaker/listener blink rate."""
    if getattr(L, '_rickpack', False): return L
    # face2 hook point (OFF by default): face2.apply(cast) runs right after faces152.apply(cast) in _build_cast, i.e. in the card
    # build subprocess. NOTE for the faces thread: the farm (L.TX) and scratch tex/ still hold faces152 cards from earlier runs;
    # point RICKPACK_SCRATCH at a fresh dir for face2 runs. facelife161._cast (Composer) applies faces152 on its own: hook it there too.
    if face2: os.environ['RICKPACK_FACE2'] = '1'
    import lib_faces_patch as LF, facelife161 as FL, react as RX
    _S.update(L=L, LF=LF, FL=FL, RX=RX, tex_dirs=[d if d.endswith('/') else d + '/' for d in tex_dirs], react=react,
              strict=strict, rate=rate, rise=rise if gesture623 else 1, track={}, hands=None)
    _S['farm'] = _make_farm()
    L.TX = _S['farm']                    # (6b) BEFORE LF.apply: it globs L.TX for <face>_t<l> talk cards
    LF.apply(L)                          # (6a) LF first ...
    FL.patch_finish(L, rate=rate)        # ... then the face-life blink hook (reversed, both blink layers run)
    if gesture623:
        import gesture623 as G6; G6.apply(L)
    _S['char0'], _S['face0'], _S['gest0'], _S['fin0'] = L.char, L.face, L.gesture, L.finish
    L.char, L.face, L.gesture, L.finish = _char, _face, _gesture, _finish
    L._setface = _face                   # lib.combo keys faces through _setface
    L._rickpack = True
    if prebuild and cast:
        kinds = cast if isinstance(cast, dict) else {k: {} for k in cast}
        jobs = []
        for k, spec in kinds.items():
            jobs += _asset_jobs(k)
            for fk in spec.get('faces', ()):
                if not find_tex(f'{k}_h_{fk}.png', k == 'teacher'): jobs.append(dict(op='head', kind=k, fk=fk, out=SCRATCH + 'tex/'))
        _link_results(build(jobs))
    return L


def _trap(msg):
    if _S['strict']: raise RickPackError(msg)
    _warn(msg)


def _link_results(res):
    for v in res.values():
        for p in (v if isinstance(v, list) else [v]):
            if isinstance(p, str) and p.endswith('.png') and os.path.exists(p):
                _farm_link(p)
                if os.path.basename(p).find('_arm') > 0 and not p.endswith('_L.png') and os.path.exists(p[:-4] + '_L.png'): _farm_link(p[:-4] + '_L.png')


def _asset_jobs(kind):
    """G163 bug 8: mirrored rest arms; and pose cards for kinds that have none (organbuilder had 0)"""
    jobs = []
    for nm in (f'{kind}_arm', f'{kind}_armS'):
        if not find_tex(nm + '_L.png'):
            src = find_tex(nm + '.png')
            if not src: _trap(f'{kind}: no {nm}.png in any tex dir (lib.char cannot build this character)'); continue
            jobs.append(dict(op='flip', src=src, dst=SCRATCH + 'tex/' + nm + '_L.png'))
    if not find_tex(f'{kind}_btop.png'):   # G165: organbuilder (and 18 other kinds) cannot take react147 / combos without these
        jobs.append(dict(op='split', kind=kind, out=SCRATCH + 'tex/'))
    if not find_tex(f'{kind}_arm_pose_raise.png'):
        jobs.append(dict(op='pose', kind=kind, poses=['hang', 'raise', 'up', 'shrug', 'palm', 'point_out', 'lift', 'belly', 'fling',
                                                       'akimbo', 'chin', 'scratch', 'windup', 'point_up'], out=SCRATCH + 'tex/'))
    return jobs


# =============================================================================================== lib wrappers
def _char(inst, kind, shot, loc, rng, face0=None, *a, **k):
    L = _S['L']
    if kind not in L.CI: raise RickPackError(f'unknown character kind {kind!r}')
    _link_results(build(_asset_jobs(kind)))
    # (5) register only what is used: char() builds NO face card here; every face the shot keys (plus its _half/_shut lid
    # drawings and composite talk cards) is added at finish() time, when the whole list is known.
    full = L.CI[kind]['faces']; L.CI[kind]['faces'] = {}
    try: ch = _S['char0'](inst, kind, shot, loc, rng, None, *a, **k)
    finally: L.CI[kind]['faces'] = full
    ch['rp'] = dict(say=[], swaps=[], acc=[], listen=None, reacts=[], returns={-1: [], 1: []}, spec=full, holds=[], gests=[], blocked=[])
    if face0: _face(ch, rng[0], face0)
    return ch


def _face(ch, f, k):
    """lib.face without the silent FACEFALLBACK: the key is kept, its card is found or built at finish (or it fails loudly)"""
    if 'rp' not in ch: return _S['face0'](ch, f, k)
    ch['faces'].append((f, k))


def _react_kind(pose, both):
    p = (pose or '').split('_m')[0]
    if both and p in ('up', 'fling'): return 'lift'
    if p in ('shrug', 'palm') and both: return 'shrug'
    if p.startswith('point'): return 'point'
    if p in ('scratch', 'chin', 'hands_head') or p.startswith('touch'): return 'touch_head'
    if p.startswith('reach'): return 'reach'
    if p in ('up',): return 'lift'
    return 'raise_one'


_QUIET = [0]


def _held(ch, sx, f, hang):
    """G169 prop-hold rule: the prop_show hold (rp.action('prop_show')) owns BOTH arms over its frames. The prop arm keeps its
    pose (a swap would carry or drop the prop), and the free arm stays at hang: Rick #02 14.24-22.24 holds the stopwatch up for
    the whole beat with the other arm hanging still (burst f26-f239, G169). Returns the blocking hold or None."""
    for h in ch.get('rp', {}).get('holds', ()):
        if h['f0'] <= f <= h['f1'] and (not hang or sx == h['sx']): return h
    return None


def _gesture(ch, sx, f, pose, inb=True, settle=0, anticip=0, inb_frames=None, react=None, react_kind=None, prop_ok=False):
    """L.gesture + 623 rise (inb_frames) + automatic react147. Returns the frame the pose lands on, or None when the G169
    prop-hold rule drops it (a prop_show hold covers f). prop_ok=True = Rick gestures here while holding the prop (cite it)."""
    L = _S['L']
    if inb_frames is None: inb_frames = _S['rise'] if inb else 1
    hang = pose in (None, 'hang')
    if 'rp' in ch and not _QUIET[0] and not prop_ok:
        h = _held(ch, sx, f, hang)
        if h is not None:
            side = 'prop' if sx == h['sx'] else 'free'
            _warn(f"{ch['inst']}: gesture {pose!r} on the {side} arm (sx={sx}) at f{f} dropped: prop_show holds f{h['f0']}-{h['f1']} "
                  f"(G169 rule: Rick keeps the prop arm held and the free arm still; pass prop_ok=True only where Rick gestures)")
            ch['rp']['blocked'].append((sx, f, pose)); return None
    if not hang:
        if pose == 'point_up': _trap("pose 'point_up' hides behind the big head (G163 bug 9): use 'raise' or 'point_out'")
        need = [f"{ch['kind']}_arm_pose_{pose}.png"] + ([f"{ch['kind']}_arm_pose_{pose}_m.png"] if inb else [])
        miss = [n for n in need if not os.path.exists(_S['farm'] + n)]
        if miss: raise RickPackError(f"missing arm pose cards {miss} (build them with cast.pose_arm or pass a tex dir)")
    kw = dict(inb_frames=inb_frames) if getattr(L, '_g623', False) else {}
    if not hang and getattr(L, '_g623', False) and not inb: kw = {}
    land = _S['gest0'](ch, sx, f, pose, inb, settle, anticip, **kw)
    if 'rp' not in ch: return land
    if not hang and not _QUIET[0]: ch['rp']['gests'].append((sx, f, land, pose))
    on = _S['react'] and ch.get('rp_react', True) and react is not False and not _QUIET[0]
    if hang: ch['rp']['returns'][sx].append(f)
    elif on:
        L._lean_rig(ch)   # build the split rig now, before anything keys the head pivot
        ch['rp']['reacts'].append(dict(f0=f - 1, n=max(2, land - f + 1), pose=pose, sx=sx, kind=react_kind))
    return land


def _resolve_reacts(ch):
    """react147 for every recorded pose gesture: one reaction per rise (both arms on the same frames = one), held until that arm
    returns to hang (623: the next phrase), else held to the cut"""
    RX, L = _S['RX'], _S['L']; R = sorted(ch['rp']['reacts'], key=lambda r: r['f0']); used = set()
    for i, r in enumerate(R):
        if i in used: continue
        both = [j for j in range(i + 1, len(R)) if abs(R[j]['f0'] - r['f0']) <= 1 and R[j]['sx'] != r['sx']]
        used.update(both)
        kind = r['kind'] or _react_kind(r['pose'], bool(both))
        rets = [g for sx in ([r['sx']] + [R[j]['sx'] for j in both]) for g in ch['rp']['returns'][sx] if g > r['f0']]
        hold = min(rets) if rets else None
        RX.react(L, ch, r['f0'], r['n'], kind, D=0.55, side=r['sx'], hold_to=hold, back=3)
        r['done'] = (kind, hold)


# =============================================================================================== talk / faces
SENT_END = re.compile(r'[.?!;:]["\')]*$')


def _norm_words(words, fps=30, offset=0):
    """[(t, 'w')] or [('w', t0, t1)] seconds -> [(f0, f1, 'w')] frames (+offset). Word end = next onset if not given."""
    W = []
    for w in words:
        if isinstance(w[0], str): W.append((w[1], w[2] if len(w) > 2 else None, w[0]))
        else: W.append((w[0], w[2] if len(w) > 2 else None, w[1]))
    W.sort(key=lambda x: x[0]); out = []
    for i, (t, e, w) in enumerate(W):
        if e is None: e = W[i + 1][0] if i + 1 < len(W) else t + 0.3
        out.append((round(t * fps) + offset, round(e * fps) - 1 + offset, w))
    return out


def talk_ranges(words, fps=30, offset=0, merge=4, max_len=None, commas=()):
    """speech ranges in frames: words merged when the gap <= merge f, NEVER across a sentence end (G163 bug 4); `commas` =
    extra split words (clause ends) used when a line is too long for the onset/end blinks to reach 0.5/s"""
    rs = []
    for a, b, w in _norm_words(words, fps, offset):
        end = bool(SENT_END.search(w)) or w in commas
        if rs and a - rs[-1][1] <= merge and not rs[-1][2]: rs[-1] = [rs[-1][0], b, end]
        else: rs.append([a, b, end])
    return [(a, b) for a, b, _ in rs]


MAX_BLINK_GAP = 90   # f: a talking face with no closure for over 3 s gets its line split at clause commas (G151 holds 10-35 f)


def say(ch, words, offset=0, talk_faces=None, closeup=True, fps=30):
    """Talk with the plan_face + Composer route (G163 bug 3): one composite per frame = eyes/brows of the held face, mouth of the
    talk level, lids, brow dip. Keeps blink-covered swaps and speaker blinks. words: [(t_sec, 'word'), ...] or
    [('word', t0, t1), ...]; offset: frames added (shot start). Mouths key on the word ONSET (plan_face timing; LF's lipsync
    keys +3 f, G163 bug 6c). Rule 185: mouths only for quoted lines."""
    ch['rp']['say'].append(dict(words=list(words), offset=offset, talk_faces=talk_faces, fps=fps))
    ch['closeup'] = closeup
    return talk_ranges(words, fps, offset)


def face_change(ch, f, face, style='blink'):
    """expression change at f. style 'blink' (mouth leads 1 f, swap hidden under a half/shut/shut/half closure, brows dip),
    'pop' (1 f), 'ramp' (mouth shrinks over 5 in-betweens, G161 R11), None = auto (half under a blink, G151)"""
    ch['rp']['swaps'].append((f, face.split('@')[0], style))


def accent(ch, kind, f_on, f_off):
    """G161 accents on a featured (Composer) face: blush, tears, sweat, tint"""
    ch['rp']['acc'].append((kind, f_on, f_off))


def listen(ch, f0, f1, face='deadpan_tick', toward='R1', darts=None, seed=0):
    """listener (G94/633): held look at the speaker (toward = look level, 'R1' = screen right), eye darts to the lens and back,
    blinks only (face161 patch_finish, half-lid cards drawn for this kind when its eyes parse). No mouth, no body move.
    darts: [(frame, frames)] or None = one ~28 f dart every ~100 f (G94)."""
    import random
    r = random.Random(seed + zlib.crc32(ch['inst'].encode()))
    if darts is None:
        darts, f = [], f0 + r.randint(70, 100)
        while f + 28 < f1: darts.append((f, r.randint(24, 32))); f += r.randint(90, 120)
    _face(ch, f0, f'{face}@{toward}')
    for a, n in darts:
        _face(ch, a, f'{face}@F')
        if a + n <= f1: _face(ch, a + n, f'{face}@{toward}')
    ch['closeup'] = False; ch['rp']['listen'] = (f0, f1)


def _speaker_plan(ch):
    """plan_face over the character's range: swaps from face_change + plain L.face keys, talk ranges from say()"""
    FL = _S['FL']; a, b = ch['rng']; n = b - a + 1; rp = ch['rp']
    keys = sorted(ch['faces'], key=lambda x: x[0])
    angs = set(k[len(k.split('@')[0]):] for _, k in keys) - {'', '@F'}
    if angs: _trap(f"{ch['inst']}: the Composer route draws front faces only; keys with {sorted(angs)} were flattened to @F")
    face0 = keys[0][1].split('@')[0] if keys else (rp['swaps'][0][1] if rp['swaps'] else 'deadpan_tick')
    sw = [(f - a, fc, st) for f, fc, st in rp['swaps']]
    for f, k in keys[1:]:
        if not any(abs(f - a - s[0]) <= 1 for s in sw): sw.append((f - a, k.split('@')[0], 'pop'))
    talk, tfaces = [], None
    for s in rp['say']:
        talk += [(x - a, y - a) for x, y in talk_ranges(s['words'], s['fps'], s['offset'])]
        tfaces = s['talk_faces'] or tfaces
    seed = zlib.crc32(ch['inst'].encode()) & 0xffff
    def plan(tk):
        # plan_face places blinks in talk only at line onsets/ends, and its slot search can bunch them early: try a few seeds
        # and keep the plan with the shortest longest-gap inside the 633 band (deterministic per character)
        best = None
        for k in range(12):
            S_ = FL.plan_face(n, face0, swaps=sorted(sw), seed=seed + 7919 * k, rate=_S['rate'], close_up=ch.get('closeup', True),
                              talk=sorted(tk), talk_faces=tfaces)
            st_ = FL.stats(S_); cl = [a_ for a_, _ in FL.closures(S_)]
            gap = max([cl[0]] + st_['gaps'] + [n - cl[-1]]) if cl else n
            score = (not 0.5 <= st_['per_s'] <= 0.85, gap)
            if best is None or score < best[0]: best = (score, S_)
            if gap <= MAX_BLINK_GAP and 0.5 <= st_['per_s'] <= 0.85: break
        return best[1]
    S = plan(talk); st = FL.stats(S)
    if talk and (st['per_s'] < 0.5 or max(st['gaps'] or [n]) > MAX_BLINK_GAP):
        # long lines starve the onset/end blinks (G163 bug 4: 0.38/s; a 5.5 s line left a 164 f stare): also split at clause commas
        commas = set(w for s in rp['say'] for w in (x[0] if isinstance(x[0], str) else x[1] for x in s['words']) if w.endswith(','))
        talk = []
        for s2 in rp['say']: talk += [(x - a, y - a) for x, y in talk_ranges(s2['words'], s2['fps'], s2['offset'], commas=commas)]
        S = plan(talk); st = FL.stats(S)
    for e in rp['acc']: FL.add_accents(S, [(e[0], e[1] - a, e[2] - a)])
    msg = f"{ch['inst']}: speaker blinks {st['per_s']}/s ({st['closures']} closures in {n} f), Rick 0.5-0.85 (633)"
    print('RICKPACK', msg, 'talk', talk, 'swaps', sw, flush=True)
    if not 0.5 <= st['per_s'] <= 0.85:
        (_trap if n >= 90 else _warn)(msg + ' -- outside the 633 band: split the line into sentences (rp.say per sentence, or end words'
                                            ' with . ? ! ; :) or add commas at clause ends')
    rp['plan'] = S; rp['stats'] = st; rp['talk'] = talk
    return S


def _add_face_plane(ch, fk, path):
    L = _S['L']; c = L.CI[ch['kind']]; _pt, _pb = L.XL.pads(c); HS = L.HS
    o = L.plane(f"{ch['inst']}_d_{fk}", (0, 0, 0), 0.75 * HS, 0.75 * HS * (1024 + _pt + _pb) / 1024,
                L.card_mat(f"{ch['kind']}_h_{fk}", path, emit=L.HEAD_EMIT, base=L.HEAD_BASE), coll=L.chr_coll(ch['shot']))
    o.parent = ch['hp']; o.location = (0, -0.012, 0.2535 * HS + 0.75 * HS * (_pt - _pb) / 2048); ch['F'][fk] = o


def _ensure_faces(chs):
    """find or build the head card of every face key in use (+ half/shut lid drawings for card-route characters), batched"""
    jobs, want = [], []
    for ch in chs:
        kind = ch['kind']; base_ok = kind != 'teacher'
        keys = set(k for _, k in ch['faces'])
        if not ch['rp'].get('comp'):
            for k in list(keys):
                b = k.split('@')[0]; ang = k[len(b):]
                if b.endswith(('_half', '_shut')) or b.startswith(('blink', 'talk')): continue
                keys |= {f'{b}_half{ang}', f'{b}_shut{ang}', f'blink{ang}'}
        for k in sorted(keys):
            if k in ch['F']: continue
            p = find_tex(f'{kind}_h_{k}.png', head_ok_base=False)
            if p: want.append((ch, k, p)); continue
            b = k.split('@')[0]
            if b.endswith(('_half', '_shut')):
                src = b.rsplit('_', 1)[0] + k[len(b):]
                if not any(j['op'] == 'lid' and j['kind'] == kind and j['fk'] == src for j in jobs):
                    jobs.append(dict(op='lid', kind=kind, fk=src, out=SCRATCH + 'tex/'))
            else:
                jobs.append(dict(op='head', kind=kind, fk=k, out=SCRATCH + 'tex/'))
            want.append((ch, k, None))
    _link_results(build(jobs))
    lidless = set()
    for ch, k, p in want:
        p = p or find_tex(f"{ch['kind']}_h_{k}.png", head_ok_base=False)
        if not p:
            b = k.split('@')[0]
            if b.endswith(('_half', '_shut')) or b.startswith('blink'):
                lidless.add((ch['inst'], b.rsplit('_', 1)[0] if not b.startswith('blink') else b)); continue
            p = find_tex(f"{ch['kind']}_h_{k}.png")   # last resort: pre-633 drawing from cc/tex
            if not p: raise RickPackError(f"{ch['inst']} ({ch['kind']}): no card for face {k!r} and faces152 cannot draw it")
            _warn(f"{ch['inst']}: face {k} uses the pre-633 cc/tex drawing")
        _add_face_plane(ch, k, p)
    for ch in chs:   # a held face with neither its own lid cards nor a blink card never blinks: that is a trap (G163 bug 5)
        if ch['rp'].get('comp'): continue
        for _, k in ch['faces']:
            b = k.split('@')[0]; ang = k[len(b):]
            if b.endswith(('_half', '_shut')) or b.startswith('blink'): continue
            if f'{b}_shut{ang}' not in ch['F'] and f'blink{ang}' not in ch['F'] and 'blink' not in ch['F']:
                _trap(f"{ch['inst']} ({ch['kind']}): face {k} has no _shut card and no blink card -> no blinks")
            elif f'{b}_half{ang}' not in ch['F']:
                _warn(f"{ch['inst']} ({ch['kind']}): no half-lid card for {k}; closed-only blinks")


def _finish(ch, blink_every=34):
    if 'rp' not in ch: return _S['fin0'](ch, blink_every)
    ch = _finish_rp(ch, blink_every)
    if ch.get('rp_hide_std_legs'):   # sit/stand: the g155 leg drawings replace the standing legs card
        for o in ch['split']['legs'].values(): _S['L']._revis(o, [])
    return ch


def _finish_rp(ch, blink_every):
    L = _S['L']
    rp = ch['rp']; a, b = ch['rng']
    _resolve_reacts(ch)
    if os.environ.get('RICKPACK_FACE2') == '1': return _finish_face2(ch)   # rule 636: facemotion is the ONE source of lids/swaps/talk
    rp['comp'] = bool(rp['say'] or rp['swaps'] or rp['acc'])
    if rp['comp']:   # Composer route: one full-opacity composite per frame state, keyed as plain faces (blinks are inside it)
        S = _speaker_plan(ch)
        out = SCRATCH + f"comp_{ch['kind']}/"; os.makedirs(out, exist_ok=True)
        states = [dict(face=s['face'], mouth=s['mouth'], eyes=s['eyes'], bdy=s['bdy'], ramp=s['ramp'], acc=s.get('acc') or {}) for s in S]
        keys = build([dict(op='comp', kind=ch['kind'], ang='@F', states=states, out=out)])[0]
        if not keys: raise RickPackError(f"{ch['inst']}: Composer failed for kind {ch['kind']} (faces152 cards missing?)")
        ch['faces'] = []; prev = None
        for f, k in enumerate(keys):
            if k != prev: ch['faces'].append((a + f, k)); prev = k
        for k in set(keys):
            if k not in ch['F']: _add_face_plane(ch, k, f"{out}{ch['kind']}_h_{k}.png")
        rp['cards'] = len(set(keys))
        return L._finish_pre573(ch, blink_every=10 ** 6)   # composites carry their blinks: bypass the LF/FL blink layers
    # card route (listeners, held faces): face swaps keyed as half/shut covers, blinks from facelife161.patch_finish
    _ensure_faces([ch])
    if not ch['faces']: raise RickPackError(f"{ch['inst']}: no face keyed (pass face0 to L.char or call rp.listen)")
    ch = _S['fin0'](ch, blink_every)
    seq = ch.get('face_seq') or []; cl = [f for i, (f, k) in enumerate(seq) if ('_shut' in k or k.startswith('blink')) and not (i and ('_shut' in seq[i - 1][1] or seq[i - 1][1].startswith('blink')))]
    half = sum(1 for _, k in seq if '_half' in k); n = ch['rng'][1] - ch['rng'][0] + 1
    rp['stats'] = dict(closures=len(cl), per_s=round(len(cl) * 30 / n, 2), half_keys=half, at=cl)
    print('RICKPACK', ch['inst'], f"card route: {len(cl)} closures = {rp['stats']['per_s']}/s, {half} half-lid keys, at {cl}", flush=True)
    return ch


def _finish_face2(ch):
    """G174 rule 636 route: face2 cards driven per frame by face2/facemotion.plan (blinks ~0.95/s, blink-swaps, morphs, talk only on
    rp.say lines = spoken lines (635), brow lifts on stressed words). No facelife161 lids, no LF/FL blink layer, no Composer.
    Listeners (rp.listen) get role='listener' (x0.8 blinks) and pupils aimed toward the speaker with P look (G110), except on darts.
    NOT YET: facemotion's head channel (sway/bob) is not keyed (hp carries react/roll keys)."""
    L = _S['L']; rp = ch['rp']; a, b = ch['rng']; kind = ch['kind']
    for d_ in os.environ.get('RICKPACK_FACE2_PATH', '/root/ext/f2/gap-audit/kit/face2').split(':'):
        if d_ and d_ not in sys.path: sys.path.insert(0, d_)
    import facemotion as FM
    f2sig = hashlib.md5(b''.join(open(os.path.join(os.path.dirname(FM.__file__), n_), 'rb').read() for n_ in ('face2.py', 'facemotion.py'))).hexdigest()[:6]   # new face2 code = new cards
    FM._eyes_close = lambda k: k.split('@')[0] not in FM.NO_BLINK          # keys carry an angle suffix here
    beats = sorted(set(list(ch['faces']) + [(f, fc + '@F') for f, fc, _st in rp['swaps']]))
    if not beats: raise RickPackError(f"{ch['inst']}: no face keyed (pass face0 to L.char or call rp.listen)")
    words = []
    for sy in rp['say']:
        for w0, w1, w in _norm_words(sy['words'], sy['fps'], sy['offset']):
            words.append((w0, w1, w.endswith(('!', '?')) or (w.isupper() and len(w) > 1), True))   # stress = !/? or CAPS (INFERRED)
    role = 'listener' if rp.get('listen') else 'featured'
    frames, _head = FM.plan(beats, a, b, words, seed=zlib.crc32(ch['inst'].encode()), role=role)
    uniq, seq = {}, []
    for f, k, P in frames:
        P = dict(P); ang = k[len(k.split('@')[0]):]
        if role == 'listener' and ang not in ('', '@F') and 'look' not in P:   # G110: pupils toward the other character, HEAD FRONT
            P['look'] = (0.03 if ang.startswith('@R') else -0.03, 0.0); k = k.split('@')[0] + '@F'   # front key: turned face2 cards still have faults (FM2)
        sig = f2sig + '|' + k + '|' + json.dumps(P, sort_keys=True)
        if sig not in uniq: uniq[sig] = (k, P, 'f2_' + hashlib.md5(sig.encode()).hexdigest()[:10])
        seq.append((f, uniq[sig][2]))
    jobs = [dict(op='head2', kind=kind, fk=k, P=P, name=nm, out=SCRATCH + 'tex/') for k, P, nm in uniq.values()
            if not os.path.exists(f"{SCRATCH}tex/{kind}_h_{nm}.png")]
    os.makedirs(SCRATCH + 'tex/', exist_ok=True); build(jobs)
    for k, P, nm in uniq.values():
        p = f"{SCRATCH}tex/{kind}_h_{nm}.png"
        if not os.path.exists(p): raise RickPackError(f"{ch['inst']} ({kind}): face2 could not draw {k} {P}")
        if nm not in ch['F']: _add_face_plane(ch, nm, p)
    ch['faces'] = []; prev = None
    for f, nm in seq:
        if nm != prev: ch['faces'].append((f, nm)); prev = nm
    cl = [f for f, k, P in frames if P.get('open_') == 0.0]
    n_cl = len([f for i, f in enumerate(cl) if not i or cl[i - 1] != f - 1])
    rp['stats'] = dict(closures=n_cl, per_s=round(n_cl * 30 / (b - a + 1), 2), cards=len(uniq))
    print('RICKPACK', ch['inst'], f"face2 route ({role}): {n_cl} closures = {rp['stats']['per_s']}/s, {len(uniq)} cards", flush=True)
    return L._finish_pre573(ch, blink_every=10 ** 6)

# =============================================================================================== gestures, hand table, props
def gesture(ch, sx, key, pose, hold_to=None, calm=False, react=None, back=2, prop_ok=False):
    """623 gesture that LANDS on frame `key` (energetic: 3 f rise; calm: 5-6 f), held to `hold_to` (next phrase start), then a
    2 f return to hang. react147 is added automatically unless react=False. Dropped (returns None, RICKPACK WARN) inside a
    prop_show hold unless prop_ok=True (G169 prop-hold rule)."""
    rise = 4 if calm else _S['rise']
    land = _gesture(ch, sx, key - rise, pose, inb=True, inb_frames=rise, react=react, prop_ok=prop_ok)
    if land is not None and hold_to is not None: _gesture(ch, sx, hold_to, 'hang', inb=True, prop_ok=prop_ok)
    return land


def hands():
    """hand table (px from the drawn shoulder) for every cast.POSES card + the kit card sets (air156, act159, int163 lift)"""
    if _S.get('hands') is None:
        p = SCRATCH + 'hands_cast.json'
        if not os.path.exists(p): json.dump(build([dict(op='hands', kind='teacher')])[0], open(p, 'w'))
        H = json.load(open(p))
        for q in (KIT + '/air156/hands156.json', KIT + '/act159/hands159.json', KIT + '/act160/hands160.json', '/root/g163/armtex/hands163.json'):
            if os.path.exists(q): H.update(json.load(open(q)))
        _S['hands'] = H
    return _S['hands']


def _arm_card_at(ch, sx, f):
    s = sorted(ch['A'][sx]['sched']); cur = None
    for g, k in s:
        if g <= f: cur = k
    if cur is None or cur == 'arm' or (isinstance(cur, str) and cur.startswith('arm') and not cur.startswith('arm_pose_')): return 'hang'
    return cur.replace('arm_pose_', '', 1)


def hand_anchor(ch, sx, name='prop', f0=None, f1=None):
    """empty on the hand of arm sx, keyed per frame to the hand of whatever pose card is shown (G163 bug 10: fails loudly when a
    card has no hand-table entry)"""
    L = _S['L']; H = hands(); a, b = ch['rng']; f0 = a if f0 is None else f0; f1 = b if f1 is None else f1
    Q = L.ARM_PX * L.ARM_Q; ZC = (L.ARM_H / 2 - L.ARM_OFF - 40 * L.ARM_PX) * L.ARM_Q
    e = L.empty(f"{ch['inst']}_{name}", (0, 0, 0), ch['A'][sx]['piv'])
    for f in range(f0, f1 + 1):
        c = _arm_card_at(ch, sx, f); base = c[:-2] if c.endswith(('_m', '_o')) else c
        if base not in H: raise RickPackError(f"no hand-table entry for arm card {c!r}: a prop cannot ride it (G163 bug 10)")
        hx, hz = H[base]
        if c.endswith('_m'): hx, hz = (hx + H['hang'][0]) / 2, (hz + H['hang'][1]) / 2
        e.location = (sx * hx * Q + 0.01 * sx, L.POSE_DY - 0.016, ZC + hz * Q + 0.06); e.keyframe_insert('location', frame=f)
    L._const(e); return e


def glint(parent, frames, size=0.16, loc=(0.06, -0.03, 0.06)):
    """air156 glint cards on frames (grow, full, fade)"""
    L = _S['L']; cards = []
    for k in range(3):
        s = size * (1.0, 0.8, 0.55)[k]
        o = L.plane(f'{parent.name}_glint{k}', (0, 0, 0), s, s, L.card_mat(f'glintm{k}', KIT + f'/air156/fx_glint{k}.png', emit=2.0))
        o.parent = parent; o.location = loc; o.visible_shadow = False; cards.append(o)
    for i, k in enumerate([1, 0, 2]): L.vis(cards[k], [(frames[i], frames[i])] if i < len(frames) else [])
    return cards


# =============================================================================================== action recipes (thin; kit scripts cited)
_VP_FALLBACK = dict(gesture=(0, 3, 1), calm=(-2, 8, 0), startle=(0, 2, 2), cheer=(0, 2, 1), prop_show=(0, 0, 0), sit=(-2, 5, 0),
                    stand=(0, 4, 0), airborne=(2, 14, 0), tool_rotary=(0, 0, 0))


def plan_key(cls, word_frame):
    """(key frame, move length, face lead) for a class keyed on the anchor word onset: plan92/verbplan's table (G90-G153);
    a frozen copy is used if verbplan cannot be imported (it is being extended by another thread)"""
    try:
        import verbplan as VP; off, n, lead = VP.T[cls][:3]
    except Exception:
        off, n, lead = _VP_FALLBACK[cls]
    return word_frame + off, n, lead


_plan_key = plan_key


def action(ch, cls, word_frame, **kw):
    """recipe classes: prop_show, sit, stand, airborne, tool_rotary, startle, cheer. word_frame = onset frame of the anchor word
    (verbplan rule per class). Returns an event dict: keys, 'cam' (the 634 class) and 'target' (object for cam_action)."""
    fn = ACTIONS.get(cls)
    if fn is None: raise RickPackError(f'no recipe for action class {cls!r}; have {sorted(ACTIONS)}')
    _QUIET[0] += 1
    try: ev = fn(ch, word_frame, **kw)
    finally: _QUIET[0] -= 1
    ev.setdefault('cls', cls); ev.setdefault('cam', cls); ev.setdefault('word', word_frame)
    print('RICKPACK action', ch['inst'], {k: v for k, v in ev.items() if not hasattr(v, 'name')}, flush=True)
    return ev


def _prop_show(ch, w, sx=1, pose='raise', prepose=True, lift=None, prop=None, do_glint=True, glint_size=0.16, hold_to=None,
               free_ok=()):
    """634/G156 R5: the prop is PRE-POSED beside the head from the cut (Rick #02, G128 59 %); eased push lands on the noun;
    glint +1..+3 f. prepose=False + lift=[cards] = in-shot calm lift on ones landing -2 f before the noun (verbplan 'calm').
    G169 prop-hold rule: from the pose (or lift start) to hold_to (default: the cut) both arms belong to the show: later
    gestures in that window are dropped, and an EARLIER gesture call that falls in it is a trap (call action before gesture).
    free_ok: frames (f0, f1) of earlier gestures Rick really makes while holding the prop (cite the clip)."""
    L = _S['L']; RX = _S['RX']; a, b = ch['rng']
    h0 = a if prepose else plan_key('calm', w)[0] - len(lift or [pose]) + 1; h1 = b if hold_to is None else hold_to
    bad = [g for g in ch['rp']['gests'] if g[2] >= h0 and g[1] <= h1 and not any(x0 <= g[1] <= x1 for x0, x1 in free_ok)]
    if bad: _trap(f"{ch['inst']}: gesture(s) {bad} (sx, start, land, pose) fall inside the prop_show hold f{h0}-{h1}: Rick keeps the "
                  "prop arm held and the free arm still (G169). Drop them, call rp.action('prop_show') before rp.gesture, or pass "
                  "free_ok=[(f0, f1)] where Rick gestures")
    ch['rp']['holds'].append(dict(sx=sx, f0=h0, f1=h1))
    if prepose:
        _S['gest0'](ch, sx, a, pose, False); key = a
    else:
        cards = lift or [pose]; key, _, _ = plan_key('calm', w); s0 = key - len(cards) + 1
        for i, c in enumerate(cards): _S['gest0'](ch, sx, s0 + i, c, False)
        L._lean_rig(ch); RX.react(L, ch, s0, len(cards), 'raise_one', D=0.55, side=sx)
    anc = hand_anchor(ch, sx, 'prop')
    if prop is not None: prop.parent = anc; prop.location = (0, 0, 0)
    g = [w + 1, w + 2, w + 3]
    if do_glint: glint(anc, g, glint_size)
    return dict(key=key, glint=g, target=anc, anchor=anc)


def _sit(ch, w, legdir='/root/g155/legs/sit', stand=False):
    """G155 sit (or stand = the same plan reversed): per-frame leg drawings + hip drop, lands ON the word; 634: eased push runs
    during the 3-6 f move (cam_action 'sit')"""
    L = _S['L']
    if ch['kind'] != 'teacher' and legdir.startswith('/root/g155'): legdir = kind_tex(ch['kind']) + 'legs/sit'   # G172: per-kind cards
    P = json.load(open(f'{legdir}/plan.json'))
    # G172 fix: the G155 plan holds BOTH moves (rise f4-8, sit-down f43-47). The old code took the first hip change (the rise)
    # for sit AND reversed the plan for stand, so both played a rise. Pick the move by direction instead.
    want = (lambda a_, b_: b_ > a_) if stand else (lambda a_, b_: b_ < a_)
    ch_ = [i for i in range(1, len(P)) if want(P[i - 1]['hip'], P[i]['hip'])]
    m0 = ch_[0]
    seg = P[max(0, m0 - 1):m0 + 6]   # the down (or up) move only, 5-6 f on ones
    key = plan_key('stand' if stand else 'sit', w)[0]   # verbplan: sit lands -2 f before the result word
    s0 = key - len(seg) + 1
    ln = L._lean_rig(ch); wh = ch['split']['whole']; sy = L.BSY[L.CI[ch['kind']]['body']]; HW = 0.43; Cc = L.chr_coll(ch['shot']); cards = {}
    a, b = ch['rng']
    for f in range(a, b + 1):
        i = min(len(seg) - 1, max(0, f - s0)); p = seg[i]; c = p['card']
        if c not in cards:
            o = L.plane(f"{ch['inst']}_body_g155_{c:03d}", (0, 0, 0), 0.8, 1.1 * sy * L.HR,
                        L.card_mat(f"g155legs_{ch['kind']}_{c}_{stand}", f'{legdir}/legs_{c:03d}.png', emit=L.TORSO_EMIT, base=L.TORSO_BASE, tint=False), coll=Cc)
            o.parent = wh; o.location = (0, 0.0015, ch['split']['zc']); cards[c] = (o, [])
        cards[c][1].append((f, f)); L.kloc(wh, f, (0, 0, (p['hip'] - 1.45) * HW))
    L._const(wh)
    ch.setdefault('rp_legcards', []).extend(o for o, _ in cards.values())
    for o, R in cards.values(): L.vis(o, R)
    ch['rp_hide_std_legs'] = True
    return dict(start=s0, key=key, target=ch['hp'])


def _airborne(ch, w, travel=(-0.25, -2.35), height=2.05, tex='/root/g156/tex/'):
    """G156 R7 thrown/airborne (w = RESULT word, e.g. 'fired'): lands +2 f after it (verbplan), launch 14 f earlier, rigid flail (arms 'up', legs dangle) 6 f up / 4 f hang / 4 f down,
    lands seated-splay, 1 f squash, hands to the head 3 f, then arms drop. 634: the camera follows the body."""
    L = _S['L']
    if ch['kind'] != 'teacher': tex = kind_tex(ch['kind'])   # G172: per-kind cards
    ln = L._lean_rig(ch); wh = ch['split']['whole']; root = ch['root']; sh = ch['shadow']
    sy = L.BSY[L.CI[ch['kind']]['body']]; CH_ = 1.1 * sy * L.HR; DROP = (1026 - 566) * CH_ / 1050.0
    for key, t in (('Xdangle', f"{ch['kind']}_blegsXdangle"), ('Xsplay', f"{ch['kind']}_blegsXsplay")):
        o = L.plane(f"{ch['inst']}_body_{key}", (0, 0, 0), 0.8, CH_, L.card_mat(t, tex + t + '.png', emit=L.TORSO_EMIT, base=L.TORSO_BASE, tint=False), coll=L.chr_coll(ch['shot']))
        o.parent = wh; o.location = (0, 0.0015, ch['split']['zc']); ch['split']['legs'][key] = o
    LAND = plan_key('airborne', w)[0]; LA = LAND - 14
    ch.setdefault('legsched', []).extend([(LA, 'Xdangle'), (LAND, 'Xsplay')])
    for sx in (-1, 1):
        _S['gest0'](ch, sx, LA, 'up', False); _S['gest0'](ch, sx, LAND, 'hands_head' if os.path.exists(_S['farm'] + f"{ch['kind']}_arm_pose_hands_head.png") else 'up', False)
        _S['gest0'](ch, sx, LAND + 3, 'hang', True)
    _face(ch, LA, 'shock'); _face(ch, LAND, 'ouch'); _face(ch, LAND + 3, 'sad')
    prof = [0.32, 0.58, 0.78, 0.91, 0.98, 1.0, 1.0, 1.01, 1.0, 0.98, 0.88, 0.66, 0.38, 0.08]
    x0, y0, z0 = root.location; a, b = ch['rng']
    for f in range(a, b + 1):
        z = 0.0 if f < LA else (height * prof[f - LA] if f < LAND else -DROP)
        u = min(1.0, max(0.0, (f - LA + 1) / (LAND - LA + 1)))
        L.kloc(root, f, (x0 + travel[0] * u, y0 + travel[1] * u, z0)); L.kloc(wh, f, (0, 0, z))
        L.krot(wh, f, (0, math.radians(-7 if LA <= f < LAND else 0), 0)); L.kscale(wh, f, (1.07, 1, 0.90) if f == LAND else (1, 1, 1))
        s = 1 / (1 + 0.9 * max(0.0, z)); L.kscale(sh, f, (s, s, s))
    for o in (root, wh, sh): L._const(o)
    return dict(start=LA, key=LAND, target=ch['hp'])


def _tool_rotary(ch, w, f0=None, f1=None, tex='/root/g159/tex/', sx=1):
    """G159 rotary tool (brace drill / stir / crank): crank on ones, 9 drawings x 40 deg, the other hand on the knob, head sway
    +-0.05 HW period 18 f with the torso; tool never stops. Returns the crank axis empty (rotate your tool mesh with it).
    634: push 6 f into an ECU of the tool landing ON the result word (cam_action 'tool_rotary')."""
    L = _S['L']; a, b = ch['rng']; f0 = a if f0 is None else f0; f1 = b if f1 is None else f1
    if not os.path.exists(f"{tex}{ch['kind']}_arm_pose_crank0.png") and ch['kind'] != 'teacher': tex = kind_tex(ch['kind'])   # G172
    if not os.path.exists(f"{tex}{ch['kind']}_arm_pose_crank0.png"): _trap(f"no crank cards for {ch['kind']} in {tex} (G159 drew teacher only)")
    for i in range(9): _farm_link(f"{tex}{ch['kind']}_arm_pose_crank{i}.png"); _farm_link(f"{tex}{ch['kind']}_arm_pose_crank{i}_L.png")
    _farm_link(f"{tex}{ch['kind']}_arm_pose_knob.png"); _farm_link(f"{tex}{ch['kind']}_arm_pose_knob_L.png")
    L.FRONT_POSES.add('knob'); _S['gest0'](ch, -sx, f0, 'knob', False)
    for f in range(f0, f1 + 1): _S['gest0'](ch, sx, f, f'crank{(f - f0) % 9}', False)
    ln = L._lean_rig(ch); hp = ch['hp']; h0 = hp.location.copy(); l0 = ln.rotation_euler.copy()
    for f in range(f0, f1 + 1):
        s = math.sin(2 * math.pi * (f - f0 - 1) / 18.0)
        hp.location = (h0.x - 0.022 * s, h0.y, h0.z + 0.004 * math.cos(2 * math.pi * (f - f0) / 9.0)); hp.keyframe_insert('location', frame=f)
        ln.rotation_euler = (l0.x, l0.y + math.radians(1.6 * s), l0.z); ln.keyframe_insert('rotation_euler', frame=f)
    L._const(hp); L._const(ln)
    ax = L.empty(f"{ch['inst']}_crank_axis", (0, 0, 0))
    for f in range(f0, f1 + 1): ax.rotation_euler = (math.radians(-40 * (f - f0)), 0, 0); ax.keyframe_insert('rotation_euler', frame=f)
    L._const(ax)
    return dict(start=f0, key=w, axis=ax, target=hand_anchor(ch, -sx, 'knob') if 'knob' in hands() else ch['hp'])


def _startle(ch, w, hat=None, D=0.40):
    """G150 v4 / rule 624: face 1-2 f ahead, ONE in-between, arms up, freeze (no talk lean), sweat; react147 'lift' on the same
    frames; optional hat (hat3d object) launched ON the word (startle78/hatfx). 634: guidance only (push 60 %)."""
    L = _S['L']; RX = _S['RX']; import motion as MO
    MO.COMBOS['startle_rick'] = dict(status='MEASURED', events=[
        dict(at=0, ch='face', v='startle'), dict(at=1, ch='face', v='shock'),
        dict(at=1, ch='arm', v=['left', 'up', {'inb': True}]), dict(at=1, ch='arm', v=['right', 'up', {'inb': True}]),
        dict(at=2, ch='fx', v=['sweat', 'head', -0.2, 0.33, 0.16, 30])])
    held = sorted(ch['faces'])[-1][1].split('@')[0] if ch['faces'] else 'neutral'
    L.combo(ch, w - 2, 'startle_rick', 1, face=held)
    RX.react(L, ch, w - 1, 2, 'lift', D=0.55)
    if hat is not None:
        import hatfx
        sc = L.sc; sc.frame_set(w - 2); p = ch['hp'].matrix_world.translation
        hatfx.launch(hat, w, p.x, p.z + 0.2535 * L.HS + 0.30 * D, D)
    return dict(start=w - 2, key=w, target=ch['hp'])


def _cheer(ch, w, sx=1):
    """G150 v2 / rule 625: one-arm fist pump held (no return), squeezed grin, head dips 2 f then rises (react 'cheer'), small bobs"""
    L = _S['L']; RX = _S['RX']
    _face(ch, w - 2, 'eager'); _face(ch, w, 'cheesy_grin')
    _S['gest0'](ch, sx, w - 1, 'raise', True)
    RX.react(L, ch, w - 1, 2, 'cheer', D=0.55)
    hp = ch['hp']; z0 = hp.location.z; a, b = ch['rng']
    for i, f in enumerate(range(w + 4, min(b, w + 40), 4)):
        hp.location.z = z0 + (-0.03 if i % 2 == 0 else 0.0) * 0.55; hp.keyframe_insert('location', index=2, frame=f)
    L._const(hp)
    return dict(start=w - 1, key=w, target=ch['hp'])


ACTIONS = dict(prop_show=_prop_show, sit=_sit, stand=lambda ch, w, **k: _sit(ch, w, stand=True, **k), airborne=_airborne,
               tool_rotary=_tool_rotary, startle=_startle, cheer=_cheer)


# =============================================================================================== camera (634 table, G148 shapes)
def shape(name, u):
    """G148: Rick eases every move. ease_in_out (drifts), snap_start (peak at 1/3, long glide out), slow_build (peak at 2/3,
    hard stop: moves that land on a noun)"""
    u = min(1.0, max(0.0, u))
    if name == 'snap_start': v = 1 - u; return 1 - (4 * v ** 3 - 3 * v ** 4)
    if name == 'slow_build': return 4 * u ** 3 - 3 * u ** 4
    if name == 'linear': return u
    return u * u * (3 - 2 * u)


# Camera table = plan92/camplan.CAM (G166_PLANNER_CAMERA.md): per class move type, start/land offsets vs the anchor word (or the
# body key for rel='key'), G148 shape + peak, zoom (image scale change, +0.28 = 1.28x) and pan. Rickpack no longer keeps its own
# RULE634 dict (G165 section 4 #12 / section 7 #5). What camplan leaves to the builder (zoom=None: "solve the end framing") is in
# FRAMING below: the solved ECU spots from the G156/G159/G163 builds.
import camplan as CP
CAM_TABLE = CP.CAM
FRAMING = {
    # prop_show: camplan gives -22/0 push (same frames as G165), shape slow_build peak 0.67, zoom None (G163 #11 solved ECU).
    # g165_shape pins the easing the int165 render used (smoothstep, peak 0.50) so int165 stays identical; delete it to take
    # camplan's measured slow_build/0.67 (Rick #02 f140-164). Max progress difference between the two: see G165 camplan note.
    'prop_show':   dict(dist=0.70, aim=0.80, creep=0.10, g165_shape='ease_in_out'),
    'tool_rotary': dict(dist=0.45, aim=1.0, creep=0.0),      # G159 Rick #22 holes ECU (camplan: zoom None)
}
ALIAS = {'creep': 'sneak'}                                   # G165 name -> camplan name


def _eval(o, f):
    """object location at frame f from its fcurves (no scene evaluation)"""
    v = list(o.location)
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            if fc.data_path == 'location': v[fc.array_index] = fc.evaluate(f)
    return v


def cam_hold(cam, tg, f0, f1, push=0.10, shape_='linear'):
    """634 / G74 holds: slow push-in (+push of the distance) over f0..f1, keyed every frame (constant)"""
    L = _S['L']; c0, t0 = _eval(cam, f0), _eval(tg, f0)
    for f in range(f0, f1 + 1):
        u = shape(shape_, (f - f0) / max(1, f1 - f0)) * push
        L.kloc(cam, f, tuple(c0[i] + (t0[i] - c0[i]) * u for i in range(3))); L.kloc(tg, f, tuple(t0))
    L._const(cam); L._const(tg)


def cam_event(cls, word_frame, key=None, style=None, a=None, words=None):
    """camplan's event for this class, or RickPackError if camplan has no row for it (634: measure Rick first)"""
    c = ALIAS.get(cls, cls)
    if (c, style) not in CP.CAM and c not in CP.CAM and c != 'count_gesture':
        raise RickPackError(f'no 634 camera measurement for class {cls!r} in camplan.CAM: measure it from Rick first (rule 634)')
    return CP.cam_event(c, style, word_frame, word_frame if key is None else key, a or {}, words)


def cam_action(cam, tg, cls, word_frame, target=None, f_end=None, head=None, style=None, key=None, a=None, words=None, **over):
    """Key the 634 camera move for an action class around the key word, from camplan's table (plan92/camplan.CAM, G166).
    target: object (or (x,y,z)) the move lands on; head: optional second object for the end framing mix (prop_show: 80 % prop /
    20 % head -> prop centre-right, face cut at the left edge, G163 bug 11). Billboard cards turn to the camera, so a solved end
    spot (FRAMING dist/aim) is re-solved 3x with the camera there. camplan drift/hold classes get NO move (returns None).
    over: move/start/land/shape/peak/zoom/pan/dist/aim/creep override the table. Keys every frame to f_end (default scene end)."""
    L = _S['L']; ev = cam_event(cls, word_frame, key, style, a, words)
    P = dict(move=ev['type'], src=ev.get('src', ''), shape=ev.get('shape'), peak=ev.get('peak'),
             start=None if ev.get('start_f') is None else ev['start_f'] - word_frame,
             land=None if ev.get('land_f') is None else ev['land_f'] - word_frame, **(ev.get('magnitude') or {}))
    P.update(FRAMING.get(ALIAS.get(cls, cls), {})); P.update(over)
    if P['move'] in ('drift', 'hold'):
        print('RICKPACK cam', cls, P['move'].upper(), '(camplan):', P['src'], flush=True); return None
    if P['start'] is None or P['land'] is None or P['move'] == 'track':
        raise RickPackError(f"camplan {cls!r} {P['move']}: no start/land frames ({P['src'][:90]}); pass start=, land= or key the camera by hand")
    ez = (lambda u: shape(P['g165_shape'], u)) if P.get('g165_shape') else (lambda u: CP.ease(u, P['shape'], P.get('peak')))
    sc = L.sc; f_end = sc.frame_end if f_end is None else f_end
    s0, s1 = word_frame + P['start'], word_frame + P['land']
    c0, t0 = _eval(cam, s0), _eval(tg, s0)
    def wp(o, f):
        if o is None: return None
        if isinstance(o, (tuple, list)): return list(o)
        sc.frame_set(f); return list(o.matrix_world.translation)
    d = [t0[i] - c0[i] for i in range(3)]; dl = math.sqrt(sum(x * x for x in d)) or 1.0; d = [x / dl for x in d]
    if P['move'] == 'follow':   # ride the body (G156 R7), plus camplan's zoom as a dolly along the view line
        ends = {}
        for f in range(s0, f_end + 1):
            p = wp(target, min(f, s1)); ends[f] = p
        p0 = ends[s0]; z = P.get('zoom') or 0.0
        for f in range(s0, f_end + 1):
            u = ez((f - s0) / max(1, s1 - s0)); p = ends[f]
            off = [(p[i] - p0[i]) * (0.55 + 0.45 * u) + d[i] * dl * (1 - 1 / (1 + z)) * u for i in range(3)]
            L.kloc(cam, f, tuple(c0[i] + off[i] for i in range(3))); L.kloc(tg, f, tuple(t0[i] + off[i] - d[i] * dl * (1 - 1 / (1 + z)) * u for i in range(3)))
        L._const(cam); L._const(tg)
        print('RICKPACK cam', cls, f'f{s0}..f{s1} follow', P['shape'], '(camplan)', P['src'][:80], flush=True)
        return dict(start=s0, land=s1)
    if P.get('dist') is not None:   # builder-solved end framing (camplan zoom None)
        c1, t1 = c0, t0
        for it in range(3):
            cam.location = c1; tg.location = t1; sc.frame_set(s1)
            p = wp(target, s1); h = wp(head, s1)
            aim = [p[i] * P['aim'] + h[i] * (1 - P['aim']) for i in range(3)] if h else p
            c1 = [aim[i] - d[i] * P['dist'] for i in range(3)]; t1 = aim
    elif P['move'] in ('push', 'pull') and target is not None:
        if P.get('zoom') is None: raise RickPackError(f'camplan {cls!r}: size not measured ({P["src"][:80]}): pass zoom= or dist=')
        aim = wp(target, s1); c1 = [aim[i] - d[i] * dl / (1 + P['zoom']) for i in range(3)]; t1 = aim
    else:   # camplan's own end pose (push/pull by zoom, truck/pan by pan * frame width)
        try: c1, t1 = CP.end_pose(tuple(c0), tuple(t0), dict(type=P['move'], magnitude=dict(zoom=P.get('zoom'), pan=P.get('pan'))),
                                  getattr(cam.data, 'angle_x', None), getattr(cam.data, 'angle_y', None))
        except ValueError as e: raise RickPackError(f'camplan {cls!r}: {e}')
        c1, t1 = list(c1), list(t1)
    creep = P.get('creep', 0.0)
    for f in range(s0, f_end + 1):
        if f <= s1:
            u = ez((f - s0) / max(1, s1 - s0)); c = [c0[i] + (c1[i] - c0[i]) * u for i in range(3)]; t = [t0[i] + (t1[i] - t0[i]) * u for i in range(3)]
        else:
            k = creep * (f - s1) / max(1, f_end - s1); c = [c1[i] + (t1[i] - c1[i]) * k for i in range(3)]; t = t1
        L.kloc(cam, f, tuple(c)); L.kloc(tg, f, tuple(t))
    L._const(cam); L._const(tg)
    print('RICKPACK cam', cls, f'f{s0}..f{s1}', P.get('g165_shape') or P['shape'], '(camplan)', P['src'][:80], flush=True)
    return dict(start=s0, land=s1, end=(tuple(c1), tuple(t1)))


def render_setup(sc, spp=4, w=540, h=960):
    """G163 bug 13: 4 spp + OIDN, diffuse/glossy bounces 1 (~8 s/frame at 540x960 on 4 cores)"""
    r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.device = 'CPU'; sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 1
    r.use_persistent_data = True; r.resolution_x = w; r.resolution_y = h; sc.view_settings.view_transform = 'Standard'; r.fps = 30
    r.image_settings.file_format = 'PNG'; r.use_motion_blur = False


def render_resume(sc, out, f0=None, f1=None):
    """render frames f0..f1 to out/f_####.png, skipping frames already on disk (resume after an environment restart)"""
    import bpy
    f0 = sc.frame_start if f0 is None else f0; f1 = sc.frame_end if f1 is None else f1; os.makedirs(out, exist_ok=True)
    for f in range(f0, f1 + 1):
        p = f'{out}/f_{f:04d}.png'
        if os.path.exists(p) and os.path.getsize(p) > 1000: continue
        sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)


if __name__ == '__main__' and len(sys.argv) > 3 and sys.argv[1] == 'build':
    _jp, _op = sys.argv[2], sys.argv[3]   # _build_cast resets sys.argv (cast.py parses it)
    jobs = json.load(open(_jp)); res = _run_jobs(jobs)
    json.dump(res, open(_op, 'w'))
    print('RICKPACK built', sum(1 for v in res.values() if v), '/', len(jobs))
