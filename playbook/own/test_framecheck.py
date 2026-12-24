"""test_framecheck.py: framecheck.py against a stand-in for the API, nothing is sent. Last line FRAMECHECKTEST OK
--live: one real question with 5 drawn pictures (a few cents, needs MVP_CLAUDE_KEY); the 4th picture has two heads, so the last line must be FRAMECHECK FAIL"""
import json, os, sys, tempfile, types, contextlib, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import framecheck as F
from PIL import Image
NS = types.SimpleNamespace; d = tempfile.mkdtemp(); os.chdir(d); os.mkdir('fr'); [Image.new('RGB', (1080, 1920)).save(f'fr/f{f:05d}.jpg') for f in range(60)]
if '--live' in sys.argv:
    from PIL import ImageDraw
    for f in range(5):
        im = Image.new('RGB', (1080, 1920), (120, 160, 210)); g = ImageDraw.Draw(im); g.rectangle((0, 1500, 1080, 1920), fill=(110, 90, 60)); x = 400 + 20 * f
        g.ellipse((x, 900, x + 260, 1300), fill=(150, 60, 50), outline=(0, 0, 0), width=10); [g.line((x + q, 1290, x + q, 1600), fill=(0, 0, 0), width=16) for q in (90, 170)]
        for hx in (x, x + 330) if f == 3 else (x,): g.ellipse((hx, 620, hx + 280, 900), fill=(250, 250, 250), outline=(0, 0, 0), width=10); [g.ellipse((hx + e, 730, hx + e + 24, 754), fill=(0, 0, 0)) for e in (80, 170)]
        im.save(f'fr/f{f:05d}.jpg')
    json.dump({'a': [0, 5]}, open('p.json', 'w')); json.dump([['He', 0, .1], ['walks.', .1, .2]], open('w.json', 'w'))
    try: sys.exit(F.main(['fr', 'p.json', 'w.json', 'out', '--every', '1']))
    except F.NotRun as e: print('FRAMECHECK NOT RUN', e); sys.exit(2)
json.dump({'a': [0, 40], 'b': [40, 60]}, open('p.json', 'w')); json.dump([['hello', 0, .5], ['there', 1.4, 1.9]], open('w.json', 'w')); seen = []
class Batches:
    def __init__(s, script): s.script = script; s.n = 0
    def create(s, requests): s.n += 1; s.r = requests; seen.extend(requests); return NS(id='b', processing_status='ended')
    def results(s, i):
        for r in s.r:
            stop, faults = s.script(s.n, r['custom_id'])
            yield NS(custom_id=r['custom_id'], result=NS(type='succeeded', message=NS(stop_reason=stop, content=[NS(type='thinking', thinking=''), NS(type='text', text=json.dumps({'faults': faults}))], usage=NS(input_tokens=9000, output_tokens=500, cache_read_input_tokens=0, cache_creation_input_tokens=0))))
def go(script, *more):
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        try: r = F.main(['fr', 'p.json', 'w.json', 'out', '--every', '4', *more], NS(messages=NS(batches=Batches(script))))
        except F.NotRun as e: r = 'NOT ' + str(e)
    return r, b.getvalue()
x = dict(first=8, last=99, sure=True, question='5', what='the hand\tgoes through the door'); ok = []
r, t = go(lambda n, k: ('end_turn', [])); ok.append(not r and t.endswith('FRAMECHECK OK\n'))
r, t = go(lambda n, k: ('end_turn', [x] if k == 'a_0' else [])); ok.append(r is True and 'FRAMECHECK FAIL 1' in t and open('out/faults.tsv').read() == 'a\t8\t28\tsure\t5\tthe hand goes through the door\n')
r, t = go(lambda n, k: ('schema_enforcement_failed' if n == 1 and k == 'b_0' else 'end_turn', [])); ok.append(not r)      # asked a second time
r, t = go(lambda n, k: ('refusal' if k == 'b_0' else 'end_turn', [])); ok.append(str(r).startswith('NOT 1 rows not judged') and 'b 40-59' in str(r))
ok.append(str(go(None, '--max-usd', '.001')[0]).startswith('NOT would cost')); ok.append(go(None, '--parts', 'zz')[0] == 'NOT no such scene zz'); os.remove('fr/f00004.jpg'); ok.append(go(None)[0] == 'NOT 1 frames missing, first 4')
fr = [F.rows(0, 40, 4), F.rows(40, 60, 4), F.rows(0, 2, 4)]; ok.append(fr[0][0][-1] == fr[0][1][0] and fr[0][-1][-1] == 39 and fr[1][-1][-1] == 59 and fr[2] == [[0, 1]])
ok.append('Count the hands' in F.rules() and 'reference/' not in F.rules()); ok.append('hello' in seen[0]['params']['messages'][0]['content'][0]['text'] and F.spoken([{'word': 'x', 'start': 0, 'end': 1}], 0, 5) == 'x')
print(ok); print('FRAMECHECKTEST OK' if all(ok) else 'FRAMECHECKTEST FAIL'); sys.exit(not all(ok))
