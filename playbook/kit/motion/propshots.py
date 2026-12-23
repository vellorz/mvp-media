"""propshots.py (track M, fix 13, mock run Dec 19 2026). Every character action with a prop, and every close-up/insert of a hero prop
being used, must map to a MEASURED Rick example of the same kind of shot (owner fix 13). Reference list: rick_propshots.json
(42 Rick frames from the Dec 16 staging census: 29 hand-on-prop, classes operate_machine 8, tool_stroke 5, push_pull_carry 5,
hand_over_paper 4, hold_present 4, phone_write_desk 1; framing full 15 / medium 9 / close 4 / wide 1) plus any ref of the form
"#NN fNNN" or "NN@SS.Ss" that the shot plan cites with a measured note.
Shot plan input (JSON list or CSV): shot, action (text; empty = no prop action), prop, framing (wide/full/medium/close/insert),
rick_ref, rick_class (one of the classes). Checks:
  MAP      every row with an action or framing=insert has a rick_ref that exists in rick_propshots.json or matches #NN fNNN / NN@S.Ss
  CLASS    rick_class equals the class of the cited reference (when the ref is in the list)
  SHARE    >= 60 % of character shots show a task verb with a prop in hand (BUILD_ORDER v9 step 6, Rick 69 %)
  INSERT   close/insert prop shots <= Rick's share x 2 (close 4/42 = 10 %; 2 f inserts after a crash zoom, #23 f1641-1642)
  python3 propshots.py shotplan.json|csv [--chars-only]
"""
import json, sys, re, csv, os
REF = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rick_propshots.json')))
BYREF = {r['ref']: r for r in REF['rick']}
FREE = re.compile(r'^(#\d{2} f\d{2,5}(-\d+)?|\d{2}@\d+(\.\d)?s|\d{2}/f_\d{3})$')
def load(p):
    if p.endswith('.json'):
        d = json.load(open(p)); return d['shots'] if isinstance(d, dict) else d
    return list(csv.DictReader(open(p)))
if __name__ == '__main__':
    rows = load(sys.argv[1]); bad = []
    act = [r for r in rows if (r.get('action') or '').strip() or (r.get('framing') or '').lower() == 'insert']
    for r in act:
        ref = (r.get('rick_ref') or '').strip()
        if not ref or not (ref in BYREF or FREE.match(ref)): bad.append('MAP %s: action "%s" has no measured Rick ref (%r)' % (r['shot'], r.get('action'), ref)); continue
        if ref in BYREF and r.get('rick_class') and BYREF[ref]['class'] != r['rick_class']:
            bad.append('CLASS %s: cites %s (%s) for a %s shot' % (r['shot'], ref, BYREF[ref]['class'], r['rick_class']))
    chars = [r for r in rows if (r.get('chars') or r.get('cast') or '1') not in ('0', '', 'none')]
    share = sum(1 for r in chars if (r.get('action') or '').strip()) / max(1, len(chars))
    ins = sum(1 for r in rows if (r.get('framing') or '').lower() in ('close', 'insert') and (r.get('prop') or '').strip()) / max(1, len(rows))
    if share < .60: bad.append('SHARE task-with-prop shots %.0f %% < 60 %% (Rick 69 %%)' % (100 * share))
    if ins > .20: bad.append('INSERT prop close-ups %.0f %% of shots > 20 %% (Rick close 10 %%)' % (100 * ins))
    for b in bad: print('FAIL', b)
    print('PROPSHOTS', 'OK' if not bad else 'FAIL', '%d action shots, task share %.0f %%, prop close-ups %.0f %%' % (len(act), 100 * share, 100 * ins))
    sys.exit(1 if bad else 0)
