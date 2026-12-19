import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import route2_instr as R
D = '/root/work/v2/listenA'
meta = json.load(open(f'{D}/known_items/items2.json'))
raw1 = json.load(open(f'{D}/known_instruments_raw.json'))
items = {n: dict(dir=f'{D}/sep_known/{n}', truth=m['truth'], extra=None) for n, m in meta.items()}
for n in [k for k in raw1 if k.startswith('kt')]:
    tr = dict(raw1[n]['truth'])
    if n == 'kt00_bf_bed': tr['piano'] = False
    items[n] = dict(dir=f'{D}/sep_known/{n}', truth=tr, extra=raw1[n]['extra'])
def any_truth(tr, qs):
    v = [tr[q] for q in qs]
    return True if any(x is True for x in v) else (False if all(x is False for x in v) else None)
def gtruth(tr, extra):
    g = dict(drums_any=any_truth(tr, ['kick', 'snare', 'hat']), bass_any=tr['bass'],
             struck_any=any_truth(tr, ['pluck', 'mallet', 'piano', 'eguitar']),
             sustained_any=any_truth(tr, ['pad', 'lead', 'strings', 'brass', 'flute', 'choir']))
    g['melodic_any'] = True if (g['struck_any'] or g['sustained_any'] or extra == 'mallet_or_lead') else (
        False if g['struck_any'] is False and g['sustained_any'] is False else None)
    return g
raw = {}
for n, it in items.items():
    raw[n] = dict(truth=it['truth'], gtruth=gtruth(it['truth'], it['extra']), extra=it['extra'], **R.analyse(it['dir']))
    print(n, flush=True)
json.dump(raw, open(f'{D}/route2_instr_raw.json', 'w'), indent=1)
score = {}
for q in R.QS + R.GROUPS:
    n = ok = 0; fails = []
    for name, d in raw.items():
        t = d['gtruth'][q] if q in R.GROUPS else d['truth'][q]
        get = (lambda s: d['spans'][s]['groups'][q]) if q in R.GROUPS else (lambda s: d['spans'][s]['q'][q]['yes'])
        if t is not None:
            n += 1; good = all(get(s) == t for s in d['spans']); ok += good
            if not good: fails.append(name)
        if d['extra'] == 'mallet_or_lead' and q in ('mallet', 'lead'):
            n += 1; good = all(d['spans'][s]['q']['mallet']['yes'] or d['spans'][s]['q']['lead']['yes'] for s in d['spans'])
            ok += good
            if not good: fails.append(name + '(or-check)')
    npos = sum(1 for d in raw.values() if (d['gtruth'][q] if q in R.GROUPS else d['truth'][q]) is True)
    score[q] = dict(right=ok, n_checks=n, n_pos=npos, validated=(ok == n and npos > 0), fails=fails)
    print(q, ok, n, npos, fails[:10])
json.dump(score, open(f'{D}/route2_instr_score.json', 'w'), indent=1)
