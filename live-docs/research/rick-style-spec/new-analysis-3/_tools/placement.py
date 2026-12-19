#!/usr/bin/env python3
"""placement.py OUTDIR [CONSENSUS.json] - join placement against the narration (definitions v4 s3, joins track).

For every verified join (new-analysis-2/<id>/joins.verified.csv) two independent placements are computed:
  P1 = verified start + consensus dissolve length (CONSENSUS.json from consensus.py; verified length if absent)
  P2 = first measurer's own join log (merged.json 'joins': first_blend_frame, len_f, type), matched within +-3 f;
       a verified join missing from the log = 'cannot measure' (counts as disagreement).
Word timing W1 = transcript word starts (transcripts/txt/<id>.words.tsv, YouTube json3 word times).
Timing check W2 = the same nearest word's start re-timed from the separated vocal stem (/root/work/out/<id>/stems/vocals.wav,
       librosa onset_detect, backtrack, hop 256 @ 22.05 kHz): the vocal onset nearest the transcript time within +-4 f
       (none within 4 f = cannot measure).
Fields per join (frames 1-based; frame n shows time (n-1)/30 s; a word starting at w s sits at frame w*30+1):
  off_start  = join start frame - nearest word-start frame (signed; + = join after the word start)
  off_mid    = join middle frame (start + (len-1)/2; cut: start) - nearest word-start frame
  cat_start / cat_mid: S = nearest word start within +-3 f is a sentence's first word; C = ... first word after , ; : or dash;
       W = ... any other word (mid-sentence); P = no word start within +-3 f and no word sounding (estimated word end =
       min(next start, start + 0.45 s), as pacing.py); I = inside a word; X = outside the narration.
  sent_third = third (1/2/3) of the sentence span [first word start, next sentence start) holding the anchor
  vid_third  = third of the video holding the join middle
  section    = pacing.py sections (hook 0-3 s, 3-15 s, body, payoff = last sentence, outro)
  sent_type  = end punctuation of the sentence holding the join middle (. ? !)
  shot_out_f / shot_in_f = length of the outgoing / incoming shot (join middles as boundaries, like pacing.py)
  cam_out / cam_in = camera moving (median speed >= 0.05 %W/f, v3.1 threshold, speed as camstats.py) over frames
       start-7..start-2 / end+2..end+7, clipped to the shot; by tracker A (camA.csv) and tracker B (camB.csv)
  bridge     = from the first measurer's 'bridge' note: 'match' (type match dissolve), 'none' (note starts with 'none'),
       'loose' (any other note); 'n/a' if the join is not in the log.
"""
import sys, os, csv, json, re
import numpy as np

R = '/mnt/project-files/modern-vista-social/research/rick-style-spec/'
N2 = R + 'new-analysis-2/'
VIDS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
FPS = 30.0
WIN = 3


def words(vid):
    rows = [l.rstrip('\n').split('\t') for l in open(R + 'transcripts/txt/%s.words.tsv' % vid) if l.strip()]
    rows = [(float(r[0]), r[1]) for r in rows if len(r) >= 2 and re.match(r'^[0-9.]+$', r[0])]
    out = []
    sid = 0; new_s = True; after_comma = False
    for i, (s, w) in enumerate(rows):
        e = min(rows[i + 1][0], s + 0.45) if i + 1 < len(rows) else s + 0.45
        out.append(dict(w=w, s=s, e=e, f=s * FPS + 1, sid=sid, first=new_s, after_comma=(after_comma and not new_s)))
        endS = bool(re.search(r'[.!?]["\')\]]*$', w))
        after_comma = bool(re.search(r'[,;:—-]["\')\]]*$', w))
        new_s = endS
        if endS: sid += 1
    sents = {}
    for x in out:
        sents.setdefault(x['sid'], []).append(x)
    S = []
    for k in sorted(sents):
        ws = sents[k]
        S.append(dict(sid=k, s=ws[0]['s'], last=ws[-1]['w'], end_e=ws[-1]['e']))
    for i, x in enumerate(S):
        x['next_s'] = S[i + 1]['s'] if i + 1 < len(S) else x['end_e']
        m = re.search(r'([.!?])["\')\]]*$', x['last']); x['type'] = m.group(1) if m else 'none'
    return out, S


def vocal_onsets(vid):
    import librosa
    y, sr = librosa.load('/root/work/out/%s/stems/vocals.wav' % vid, sr=22050, mono=True)
    on = librosa.onset.onset_detect(y=y, sr=sr, hop_length=256, backtrack=True, units='time')
    return np.array(on) * FPS + 1


def cam(vid, which):
    rows = list(csv.DictReader(open(N2 + vid + '/cam%s.csv' % which)))
    fr = np.array([int(float(r['frame'])) for r in rows])
    tx, ty, sc = [np.array([float(r[k]) for r in rows]) for k in ('tx', 'ty', 'scale')]
    def med3(x):
        y = x.copy(); y[1:-1] = np.median(np.stack([x[:-2], x[1:-1], x[2:]]), 0); return y
    sp = np.sqrt(med3(tx) ** 2 + med3(ty) ** 2 + (50 * (med3(sc) - 1)) ** 2)
    return dict(zip(fr.tolist(), sp.tolist()))


def moving(sp, a, b):
    v = [sp[f] for f in range(a, b + 1) if f in sp]
    return None if not v else bool(np.median(v) >= 0.05)


def classify(fr, W, S, last_e):
    t = (fr - 1) / FPS
    if t < W[0]['s'] - WIN / FPS or t > last_e + WIN / FPS:
        return 'X', None, None
    d = [(abs(x['f'] - fr), i) for i, x in enumerate(W)]
    dmin, i = min(d)
    if dmin <= WIN:
        x = W[i]; cat = 'S' if x['first'] else ('C' if x['after_comma'] else 'W')
    else:
        inside = any(x['s'] <= t < x['e'] for x in W)
        cat = 'I' if inside else 'P'
    sent = [s for s in S if s['s'] - WIN / FPS <= t < s['next_s'] - WIN / FPS] or [S[-1] if t >= S[-1]['s'] else S[0]]
    s = sent[0]
    u = (t - s['s']) / max(s['next_s'] - s['s'], 1e-6)
    third = 1 if u < 1 / 3 else (2 if u < 2 / 3 else 3)
    return cat, third, s


def nearest(fr, arr):
    k = int(np.argmin(np.abs(arr - fr))); return float(fr - arr[k])


def place(vid, joins, W, S, N, sec, camA, camB, von, mids_all):
    wf = np.array([x['f'] for x in W])
    last_e = W[-1]['e']
    out = []
    for k, j in enumerate(joins):
        s, L = j['start'], j['len']
        e = s + max(L, 1) - 1
        mid = s + (L - 1) / 2 if L > 0 else s
        cs, th_s, _ = classify(s, W, S, last_e)
        cm, th_m, sent = classify(mid, W, S, last_e)
        tmid = (mid - 1) / FPS
        section = next((name for name, (a, b) in sec.items() if a <= tmid < b), 'outro')
        i = mids_all.index(j['mid0'])
        prev_b = mids_all[i - 1] if i > 0 else 0.0
        next_b = mids_all[i + 1] if i + 1 < len(mids_all) else float(N)
        lo, hi = int(prev_b) + 1, int(next_b)
        oa, ob = max(lo, s - 7), max(lo, s - 2)
        ia, ib = min(e + 2, hi), min(e + 7, hi)
        ki = int(np.argmin(np.abs(wf - s)))
        if von is not None:   # the SAME word's start re-timed from the vocal stem: nearest onset within +-4 f of the transcript time
            dv = np.abs(von - wf[ki]); w2 = float(von[np.argmin(dv)]) if dv.min() <= 4 else None
        else:
            w2 = None
        out.append(dict(start=s, len=L, type=j['type'], kind=j['kind'], mid=mid,
                        off_start=round(s - wf[ki], 2), off_mid=round(mid - wf[np.argmin(np.abs(wf - mid))], 2),
                        off_start_vocal_onset=None if w2 is None else round(s - w2, 2), nearest_word=W[ki]['w'],
                        cat_start=cs, cat_mid=cm, sent_third_start=th_s, sent_third_mid=th_m,
                        sent_type=sent['type'] if sent else None, vid_third=1 + min(2, int(3 * (mid - 1) / N)), section=section,
                        shot_out_f=round(j['mid0'] - prev_b, 1), shot_in_f=round(next_b - j['mid0'], 1),
                        camA_out=moving(camA, oa, ob), camA_in=moving(camA, ia, ib), camB_out=moving(camB, oa, ob), camB_in=moving(camB, ia, ib)))
    return out


def kind_of(t):
    t = t.lower()
    if 'push' in t: return 'push-through'
    if 'iris' in t or 'wipe' in t: return 'iris/wipe'
    if 'cut' in t: return 'cut'
    if 'match' in t: return 'match dissolve'
    if 'dissolve' in t: return 'dissolve'
    return 'other'


def main(outdir, cons_path=None):
    cons = json.load(open(cons_path)) if cons_path and os.path.exists(cons_path) else {}
    res = {}
    for vid in VIDS:
        W, S = words(vid)
        pj = json.load(open(N2 + vid + '/pacing.json'))
        N = pj['frames']; sec = {k: v['window_s'] for k, v in pj['sections'].items()}
        rows = list(csv.DictReader(open(N2 + vid + '/joins.verified.csv')))
        V = []
        for i, r in enumerate(rows):
            s, L = int(r['start_frame']), int(r['len_f'])
            c = cons.get(vid, {}).get(str(i + 1))
            if c and c.get('consensus_len') is not None and 'dissolve' in r['type'].lower():
                L = int(c['consensus_len'])
            V.append(dict(idx=i + 1, start=s, len=L, type=r['type'], kind=kind_of(r['type'])))
        M = json.load(open(N2 + vid + '/merged.json'))['joins']
        A = [dict(start=int(j['first_blend_frame']), len=int(j['len_f']), type=j['type'], kind=kind_of(j['type']), bridge=j.get('bridge')) for j in M]
        for X in (V, A):
            for j in X:
                j['mid0'] = j['start'] - 1 + j['len'] / 2.0   # pacing.py shot boundary (0-based)
        camA, camB = cam(vid, 'A'), cam(vid, 'B')
        try:
            von = vocal_onsets(vid)
        except Exception as ex:
            print('vocal onsets failed', vid, ex); von = None
        P1 = place(vid, V, W, S, N, sec, camA, camB, von, [j['mid0'] for j in V])
        P2 = place(vid, A, W, S, N, sec, camA, camB, von, [j['mid0'] for j in A])
        for j, p in zip(V, P1):
            p['idx'] = j['idx']
            m = [(abs(a['start'] - j['start']), q, a) for q, a in zip(P2, A) if abs(a['start'] - j['start']) <= 3]
            if m:
                _, q, a = min(m, key=lambda x: x[0])
                p['P2'] = {k: q[k] for k in ('start', 'len', 'kind', 'off_start', 'off_mid', 'cat_start', 'cat_mid', 'sent_third_start', 'sent_third_mid', 'vid_third', 'section')}
                b = a.get('bridge') or ''
                p['bridge'] = 'match' if 'match' in a['type'].lower() else ('none' if b.strip().lower().startswith('none') else 'loose')
                p['bridge_note'] = b
            else:
                p['P2'] = None; p['bridge'] = 'n/a'
        res[vid] = dict(frames=N, words=len(W), sentences=len(S), vocal_onsets=(0 if von is None else len(von)), joins=P1)
        print(vid, len(P1), 'joins', sum(1 for p in P1 if p['P2']), 'matched to first-measurer log', flush=True)
    os.makedirs(outdir, exist_ok=True)
    json.dump(res, open(os.path.join(outdir, 'placement_raw.json'), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
