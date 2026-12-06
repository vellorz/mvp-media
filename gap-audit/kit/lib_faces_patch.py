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
import random, sys, os, zlib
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
            if k.startswith('blink') or k.startswith('talk') or 'blink' not in ch['F']: continue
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
        if len(order) < 2: return L._lipsync_pre575(ch, words, f0, f1)
        ranges = []
        for w, s, e in words:
            fs, fe = int(round((s + 0.1) * 30)), int(round((e + 0.1) * 30))
            if fs < f0 or fs > f1: continue
            if ranges and fs - ranges[-1][1] <= 4: ranges[-1] = (ranges[-1][0], fe)
            else: ranges.append((fs, fe))
        plan = FR.talk_plan(ranges, seed=seed if seed is not None else (zlib.crc32(ch['inst'].encode()) & 0xffff), levels=len(order))
        ch.setdefault('_talkframes', []).extend(plan.keys())
        for f, lv in sorted(plan.items()): L.face(ch, f, order[min(lv, len(order) - 1)])

    L.finish = finish; L.lipsync = lipsync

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
