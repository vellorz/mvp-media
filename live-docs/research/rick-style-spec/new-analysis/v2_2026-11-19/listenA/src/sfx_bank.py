import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import engine
import numpy as np, soundfile as sf
from earshot import api, audio, vocab
from sfx_classes import CLASSES, PROMPTS, bank_class
D = '/root/work/v2/listenA'
SR = 48000
sounds = json.load(open(f'{D}/sfx_list.json'))['sounds']
PH = [(c, p) for c in CLASSES for p in PROMPTS[c]]

def classify(E):
    z = engine.clap_scores(E, [p for _, p in PH])
    out = []
    for row in z:
        sc = {c: max(zz for (cc, _), zz in zip(PH, row) if cc == c) for c in CLASSES}
        best = max(sc, key=sc.get)
        out.append((best, sc))
    return out

beds = ['/root/known/tempo/kt00_bf_bed.wav'] + [f'/root/known/tempo/kt0{i}.wav' for i in range(1, 9)]
bedx = [audio.load(b, mono=True) for b in beds]
rng = np.random.default_rng(11)
def rms(a): return float(np.sqrt(np.mean(a ** 2)) + 1e-12)
def pk50(a):
    n = int(0.05 * SR); return max(rms(a[k:k + n]) for k in range(0, max(1, len(a) - n + 1), n // 4))

rows = []
clean_items, mix_items = [], []
for i, s in enumerate(sounds):
    sid = s['id']; truth = bank_class(sid)
    f = f'{D}/bank/{sid.replace("/", "__")}.wav'
    if not os.path.exists(f):
        r = api.sfx_render(sid, f, seed=1)
        m = r['meta']
    else:
        m = json.load(open(f + '.json'))
    json.dump({k: m[k] for k in ('onset_s', 'peak_s', 'end_s', 'dur_s')}, open(f + '.json', 'w'))
    y = audio.load(f, mono=True)
    a = max(0.0, m['onset_s'] - 0.005); b = min(len(y) / SR, max(m['end_s'], a + 0.05))
    clean_items.append((f, a, b))
    # under music: random bed, random place, effect loudest 50 ms = bed RMS over the window + 8 dB
    bi = i % len(beds); bx = bedx[bi]
    seg = y[int(a * SR):int(b * SR)]
    L = len(seg); W0 = int(0.05 * SR); win = max(L, int(0.3 * SR)) + 2 * W0
    st = int(rng.uniform(1.0, len(bx) / SR - win / SR - 1.0) * SR)
    bed = bx[st:st + win].copy()
    g = rms(bed) * 10 ** (8 / 20) / pk50(seg)
    mix = bed.copy(); mix[W0:W0 + L] += seg * g
    mix = mix / max(1.0, np.abs(mix).max() / 0.98)
    mf = f'{D}/bank_mix/{sid.replace("/", "__")}.wav'
    sf.write(mf, mix, SR, subtype='PCM_24')
    mix_items.append((mf, 0.0, len(mix) / SR))
    rows.append(dict(id=sid, category=s['category'], truth=truth, trim=[round(a, 4), round(b, 4)], bed=os.path.basename(beds[bi]),
                     bed_start_s=round(st / SR, 3)))
print('rendered', len(rows), flush=True)
Ec = vocab._norm(vocab.embed_spans(clean_items))
Em = vocab._norm(vocab.embed_spans(mix_items))
for r, (pc, sc), (pm, sm) in zip(rows, classify(Ec), classify(Em)):
    r.update(pred_clean=pc, z_clean={k: round(v, 2) for k, v in sc.items()}, pred_mix=pm, z_mix={k: round(v, 2) for k, v in sm.items()})
json.dump(rows, open(f'{D}/sfx_bank_raw.json', 'w'), indent=1)

def acc(rows, key, groups):
    g = {c: gi for gi, grp in enumerate(groups) for c in grp}
    ok = [g[r['truth']] == g[r[key]] for r in rows if r['truth']]
    return sum(ok) / len(ok), sum(ok), len(ok)

def merge_path(rows, key):
    groups = [[c] for c in CLASSES]
    path = []
    while True:
        a = acc(rows, key, groups); path.append(dict(groups=[list(x) for x in groups], acc=round(a[0], 4), right=a[1], n=a[2]))
        if a[0] >= 0.99 or len(groups) == 1: break
        gi = {c: i for i, grp in enumerate(groups) for c in grp}
        C = np.zeros((len(groups), len(groups)))
        for r in rows:
            if r['truth']: C[gi[r['truth']], gi[r[key]]] += 1
        S = C + C.T; np.fill_diagonal(S, -1)
        i, j = np.unravel_index(np.argmax(S), S.shape)
        groups = [grp for k, grp in enumerate(groups) if k not in (i, j)] + [groups[i] + groups[j]]
    return path

out = {}
for key in ('pred_clean', 'pred_mix'):
    conf = {}
    for r in rows:
        conf.setdefault(r['truth'], {}).setdefault(r[key], 0); conf[r['truth']][r[key]] += 1
    out[key] = dict(confusion=conf, merge_path=merge_path(rows, key))
# joint: the scheme must pass on clean AND mixed: greedy merge on the union of both sets
both = [dict(truth=r['truth'], p=r['pred_clean']) for r in rows] + [dict(truth=r['truth'], p=r['pred_mix']) for r in rows]
out['joint'] = dict(merge_path=merge_path(both, 'p'))
json.dump(out, open(f'{D}/sfx_bank_score.json', 'w'), indent=1)
for k, v in out.items():
    print(k)
    for p in v['merge_path']: print('  ', p['acc'], p['right'], p['n'], [g for g in p['groups'] if len(g) > 1])
