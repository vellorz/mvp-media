"""C16 pattern pass (Dec 7 2026): switch library roles to the fabric16 u-space kinds. Run after build_lib_*.py.
insurer21 (#21 t34) and bowlerexpert23 (#23 t35): 'rib' -> 'pinstripe' at Rick's measured spacing / lighter line colour.
hawaiian08 (#08 t20): the flower/leaf detail dots -> one 'floral' base finish (Rick's print has no ink)."""
import json
def ed(f, fn):
    d = json.load(open(f)); fn(d); json.dump(d, open(f, 'w'), indent=1)
def a(d):
    e = d['insurer21']; e['finish']['add'] = [x for x in e['finish']['add'] if x.get('pattern') != 'rib']
    e['finish']['add'].insert(0, {'pattern': 'pinstripe', 'region': 'base', 'sp': 0.04, 'r': 0.005, 'col': [76, 92, 141]})
def b(d):
    e = d['bowlerexpert23']; e['finish']['add'] = [x for x in e['finish']['add'] if x.get('pattern') != 'rib']
    e['finish']['add'].insert(0, {'pattern': 'pinstripe', 'region': 'base', 'sp': 0.024, 'r': 0.006, 'col': [129, 72, 94]})
    e = d['hawaiian08']; e['details'] = [x for x in e['details'] if 'dot' not in x]
    e['finish'] = {'vgrad': e.get('finish', {}).get('vgrad', 4), 'add': [{'pattern': 'floral', 'region': 'base', 'sp': 0.34, 'size': 0.30, 'seed': 8}]}
def w(d):
    # wife10: Rick #10 t56 waist is a straight full-width band (~.03 W thick) at .31 of neck->hem, not a V seam
    e = d['wife10']
    for x in e['details']:
        if 'line' in x and len(x['line']) == 3: x['line'] = [[0.0, 0.32], [1.0, 0.32]]; x['w'] = 0.03
ed('lib_21_24.json', a); ed('lib_23_old.json', b); ed('lib_23_old.json', w); print('patched')
