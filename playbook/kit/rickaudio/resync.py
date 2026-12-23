"""resync: move our planned SFX contacts onto the real contact frames that track B's built blends report.
usage: resync.py OUR_contacts.json B_contacts.json [B_contacts2.json ...] OUT.json [--win 12]
B entries (mockrun-assembly *.contacts.json): {shot, char, hand, prop, grab, release, kind}. For each shot B reports, every
event of ours in that shot snaps to the nearest B frame (grab, and release for kinds that sound on release) of a compatible
kind within +-win frames. Events with no match are kept and listed as UNMATCHED (check them by eye: S2 needs +-1 f).
Knocks: each B knock becomes its own event (bank_key knock_single, hero, ~+2 dB vs VO; owner Dec 21)."""
import sys, json
COMPAT = {'knock': {'knock'}, 'door': {'knock', 'push', 'open'}, 'grab': {'hold', 'grab', 'pick'}, 'contact': {'pat', 'touch', 'push'},
          'put_down': {'hold', 'put_down', 'place'}, 'impact': {'impact', 'hit', 'bump'}, 'press': {'press', 'push'},
          'paper': {'hold', 'grab'}, 'drop': {'release', 'drop'}, 'release': {'hold', 'grab'}}
ON_RELEASE = {'put_down', 'drop', 'release'}
def main():
    a = sys.argv[1:]; win = 12
    if '--win' in a: i = a.index('--win'); win = int(a[i + 1]); a = a[:i] + a[i + 2:]
    ours = json.load(open(a[0])); ours = ours['events'] if isinstance(ours, dict) else ours
    B = [c for p in a[1:-1] for c in json.load(open(p))]; out = a[-1]
    shots = {c['shot'] for c in B}; knocks = [c for c in B if c.get('kind') == 'knock']
    res, um, moved = [], [], 0
    for e in ours:
        e = dict(e)
        if e.get('shot') not in shots: res.append(e); continue
        if e.get('what') == 'knock' and knocks: continue          # replaced by B's knocks below
        kk = COMPAT.get(e['kind'], {e['kind']})
        cand = [(c['release'] if e['kind'] in ON_RELEASE and 'release' in c else c.get('grab', c.get('f0'))) for c in B
                if c['shot'] == e['shot'] and c.get('kind') in kk]
        cand = [f for f in cand if f is not None and abs(f - e['f']) <= win]
        if cand:
            f = min(cand, key=lambda f: abs(f - e['f'])); moved += f != e['f']; e['f_plan'] = e['f']; e['f'] = int(f)
        else: um.append((e['shot'], e['f'], e['kind'], e.get('what', '')))
        res.append(e)
    prev = {e['f']: e for e in ours if e.get('what') == 'knock'}
    for c in sorted(knocks, key=lambda c: c['grab']):
        tmpl = next(iter(prev.values()), {})
        res.append(dict(f=int(c['grab']), kind='door', what='knock', surface='wood', char=tmpl.get('char', c['char']), pan=tmpl.get('pan', 0.0),
                        shot=c['shot'], hero=True, bank_key='knock_single', vo_margin_db=-6.0, boost_db=8.0,
                        gain_db=prev.get(int(c['grab']), {}).get('gain_db', -2.0)))
    res.sort(key=lambda e: e['f']); json.dump(res, open(out, 'w'), indent=1)
    print(f'{len(res)} events, {moved} moved, {len(knocks)} knocks from B, {len(um)} UNMATCHED in B shots: {um}')
if __name__ == '__main__': main()
