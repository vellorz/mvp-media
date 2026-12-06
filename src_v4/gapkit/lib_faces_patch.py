"""Rules 573-577 for the lib.py rig (render-test/rvk3/src_v4/lib.py family). Import AFTER lib:
    import lib as L, lib_faces_patch as LF; LF.apply(L)
Replaces:
  - lib.finish blink metronome (every 34 f, 2 f pop) -> faces_rick.blink_plan per held face (573), half-lid frames use a
    '<face>_half' or 'blink_half' key when the character has one, else they are skipped (the closed frames still play);
  - the forced blink that capped holds at ~1.3 s (577);
  - lib.lipsync 3-shape x 3 f cycle -> faces_rick.talk_plan on ones (575). TALK_ORDER lists the character's mouth keys from
    smallest to widest; level 0 = rest.
Swap styles (574) are a scene-code choice: LF.swap(ch, f, new_face, seed) keys a blink-cover, an in-between or a pop.
Original functions are kept as L._finish_pre573 / L._lipsync_pre575."""
import random, sys, os, zlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faces_rick as FR

TALK_ORDER = ('talkD', 'talkC', 'talkB', 'talkA')   # rest/closed first; override per cast if the drawings differ
CLOSEUP_W = 0.15   # head width share of frame that counts as a close-up (half-lid frames on)

def apply(L):
    if getattr(L, '_faces573', False): return
    L._finish_pre573 = L.finish; L._lipsync_pre575 = L.lipsync; L._faces573 = True

    def finish(ch, blink_every=34):
        # call the old finish with blinks disabled (huge interval), then add irregular blinks to the sequence it built
        a, b = ch['rng']
        seq = sorted(ch['faces'], key=lambda x: x[0])
        talk_frames = set(ch.get('_talkframes', ()))
        out = []
        ded = {}
        for f, k in seq:
            if f <= b: ded[max(a, f)] = k
        if a not in ded: ded[a] = seq[0][1] if seq else list(ch['F'])[0]
        keys = sorted(ded.items())
        for i, (f, k) in enumerate(keys):
            nx = keys[i + 1][0] if i + 1 < len(keys) else b + 1
            out.append((f, k))
            if k.startswith('blink') or k.startswith('talk') or re.match(r'.*_t\d(@.*)?$', k) or 'blink' not in ch['F']: continue
            seed = (zlib.crc32(ch['inst'].encode()) + f * 31) & 0xffff
            close = ch.get('closeup', False)
            for bf, st in FR.blink_plan(f + 2, nx - 3, seed=seed, close=close):
                if bf in talk_frames: continue
                bk = 'blink' + (k[k.index('@'):] if '@' in k else '')
                if bk not in ch['F']: bk = 'blink'
                if st == 'closed': out.append((bf, bk))
                elif st == 'half':
                    hk = k + '_half' if k + '_half' in ch['F'] else ('blink_half' if 'blink_half' in ch['F'] else None)
                    if hk: out.append((bf, hk))
                    else: out.append((bf, k))
                else: out.append((bf, k))
        out.sort(key=lambda x: x[0])
        ch['faces'] = out
        # the old finish chain (faces -> visibility, arms, alive ...) runs on this list with its own blinks switched off
        return L._finish_pre573(ch, blink_every=10 ** 6)

    def lipsync(ch, words, f0, f1, shapes=None, rest=None, seed=None):
        order = [k for k in (shapes or TALK_ORDER) if k in ch['F']]
        if rest: order = [rest] + [k for k in order if k != rest]
        if len(order) < 2:
            # no talk drawings on this character: lib.face() would fall back to its FIRST face (e.g. angry_teeth) on every
            # mouth key. Keep the held face instead and say so (cloud test Dec 6: teacher has no talkA-D).
            print('LIPSYNC_SKIP', ch['inst'], ch['kind'], 'has no talk faces'); return
        ranges = []
        for w, s, e in words:
            fs, fe = int(round((s + 0.1) * 30)), int(round((e + 0.1) * 30))
            if fs < f0 or fs > f1: continue
            if ranges and fs - ranges[-1][1] <= 4: ranges[-1] = (ranges[-1][0], fe)
            else: ranges.append((fs, fe))
        plan = FR.talk_plan(ranges, seed=seed if seed is not None else (zlib.crc32(ch['inst'].encode()) & 0xffff), levels=len(order))
        ch.setdefault('_talkframes', []).extend(plan.keys())
        for f, lv in sorted(plan.items()): L.face(ch, f, order[min(lv, len(order) - 1)])

    # talk mouths that keep the expression (kit/talkfaces.py): register every <kind>_h_<E>_t<l>[@ang].png found in the
    # texture folder as a face of that kind, so char() builds its card.
    import glob, re
    tx = getattr(L, 'TX', '/root/cc/tex/')
    for kind, c in L.CI.items():
        for pth in glob.glob(f'{tx}{kind}_h_*_t[1-9]*.png'):
            nk = os.path.basename(pth)[len(kind) + 3:-4]
            m = re.match(r'^(.*)_t(\d)(@.*)?$', nk)
            if not m: continue
            src = m.group(1) + (m.group(3) or '')
            if src in c['faces'] and nk not in c['faces']: c['faces'][nk] = c['faces'][src]

    def _held(ch, f):
        """expression shown just before f (not a talk or blink frame) -> (base, angle suffix)"""
        best = None
        for g, k in ch['faces']:
            if g > f: continue
            b = k.split('@')[0]
            if b.startswith('talk') or b.startswith('blink') or re.match(r'.*_t\d$', b): continue
            if best is None or g >= best[0]: best = (g, k)
        if best is None: return None, ''
        k = best[1]; return k.split('@')[0], (k[k.index('@'):] if '@' in k else '')

    _plain_lipsync = lipsync
    def lipsync2(ch, words, f0, f1, shapes=None, rest=None, seed=None):
        if shapes is not None: return _plain_lipsync(ch, words, f0, f1, shapes=shapes, rest=rest, seed=seed)
        # Dec 6 (Reykjavik S07): the held face can change during a line (smug > laugh > smug_grin). Group the words by the
        # expression held at each word's start, so every group talks with its own expression's mouths.
        groups = []
        for w in words:
            fs = int(round((w[1] + 0.1) * 30))
            if fs < f0 or fs > f1: continue
            h = _held(ch, fs)
            if groups and groups[-1][0] == h: groups[-1][1].append(w)
            else: groups.append((h, [w]))
        for i, ((base, ang), ws) in enumerate(groups):
            own = [base + ang] + [f'{base}_t{l}{ang}' for l in range(1, 10) if f'{base}_t{l}{ang}' in ch['F']] if base else []
            sd = None if seed is None else seed + i
            if len(own) >= 3:   # rule 575: eyes and brows stay still, only the mouth opens
                _plain_lipsync(ch, ws, f0, f1, shapes=own, rest=own[0], seed=sd)
            else:
                _plain_lipsync(ch, ws, f0, f1, seed=sd)

    L.finish = finish; L.lipsync = lipsync2

def swap(ch, f, new, seed=0, inbetween=None):
    """Rule 574: key an expression change at f in one of Rick's three styles."""
    import lib as L
    st = FR.swap_style(seed)
    if st == 'blink' and 'blink' in ch['F']:
        L.face(ch, f - 1, 'blink'); L.face(ch, f + 1, new)
    elif st == 'inbetween' and inbetween and inbetween in ch['F']:
        L.face(ch, f, inbetween); L.face(ch, f + 1, new)
    else:
        L.face(ch, f, new)
    return st

def swap_all(ch, seed=0, inbetween=None, gap=6):
    """Rule 574 over a character's existing face changes (call after faces()/lipsync, before finish): each change from one
    expression to another becomes a blink-cover, an in-between frame or a pop, about a third each. inbetween: optional
    {(old, new): bridge_face} or {new: bridge_face}; without a bridge face an in-between falls back to a pop.
    Changes closer than `gap` frames to another key are left alone."""
    import lib as L
    fx = sorted(ch['faces'], key=lambda x: x[0]); out = []
    plain = lambda k: not (k.startswith('talk') or k.startswith('blink') or re.match(r'.*_t\d(@.*)?$', k))
    keys = [(f, k) for f, k in fx if plain(k)]
    for i in range(1, len(keys)):
        (pf, pk), (f, k) = keys[i - 1], keys[i]
        if pk.split('@')[0] == k.split('@')[0] or f - pf < gap: continue
        if any(0 < abs(g - f) < gap for g, kk in fx if (g, kk) != (f, k)): continue
        st = FR.swap_style(seed * 131 + f)
        ang = k[k.index('@'):] if '@' in k else ''
        if st == 'blink':
            bk = 'blink' + ang if 'blink' + ang in ch['F'] else 'blink'
            if bk in ch['F']: out += [(f - 1, bk), (f, bk)]; ch['faces'] = [x for x in ch['faces'] if x != (f, k)] + [(f + 1, k)]
        elif st == 'inbetween' and inbetween:
            br = inbetween.get((pk.split('@')[0], k.split('@')[0])) or inbetween.get(k.split('@')[0])
            if br and br + ang in ch['F']: out.append((f, br + ang)); ch['faces'] = [x for x in ch['faces'] if x != (f, k)] + [(f + 1, k)]
    ch['faces'] += out
    return len(out)
