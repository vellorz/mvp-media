#!/usr/bin/env python3
"""release.py: the gate of the playbook. Nothing is voiced, rendered or delivered until it prints GO. One RELEASE.json per video, in the folder you run it from.
  release.py init VIDEO                     start the ledger, before step 1
  release.py init VIDEO LAST_FRAME S01:0-112 S02:113-271 ...      when the frames are known: every scene, both ends included. Keeps documents, voice and the owner's words, drops scenes and reviews; changed frames also drop the plan checks
  release.py doc ID FILE                    a written gate: the file must hold the line  VERDICT: PASS  (ids: place unique evidence shown script plan costumes)
  release.py place NAME SHEET.png S01,S02   one setting: a full-size still of it beside 2-3 Rick frames of the same kind of place, and its scenes. A new sheet cancels its results
  release.py file voice|sample|film PATH    the finished voice / the joined low-cost sample / the joined full-size video. A new file cancels its old results
  release.py blend S01 PATH --builder NAME [--oldrig]  the scene file (--oldrig = built with the Lisbon people, not the videokit). A changed file cancels the scene's checks and both reviews
  release.py run ID [S01|PLACE|sample] -- COMMAND...     run a check (film checks: "sample" = on the sample, nothing = on the film) and keep its output; PASS only by the check's own words and exit code
  release.py look S01|PLACE|sample|film first|second --who NAME --frames 0-112 --verdict PASS|FAIL --proof CROPS.png --why "who wants what, and why each person moves" --rick "the Rick moment it is staged after, or INFERRED: ..." [--idea "the idea of its own", scenes only]
                                            PROOF = the enlarged crops you judged, saved, at least 700 pixels wide. A setting has no frames
  release.py gaps sample|film GAPS.tsv      every fault anybody still sees or found in this file, one a line, tab separated: what and where <TAB> fixed|lesson <TAB> 3 or more words copied from the build step (PLAYBOOK 1-16, 25-27 or ACTING.md) that makes the next video right <TAB> what catches it: a check's id, or 3 or more words from the pages. Nothing there yet = write it on the page first. A sample takes only fixed; lesson = found after the full-size render. Nothing found at all = the line NONE and who looked
  release.py waive ID [S01] --line "the failing line" --who NAME --frames 12-40 --why "..." [--crop PICTURE]      by somebody who looked, never the builder. A line that begins with HARD or FLOATS (limbchecks, moves, floating, floatset) is signed one at a time and only with the picture that was looked at, 700 pixels wide or more
  release.py owner voice|sample|film "their own words" --at 2026-12-24T18:00Z [--fix S03,S07]      only what the owner wrote about THIS file.  --fix = scenes they want changed while approving the rest of the sample
  release.py gate voice|build|sample|render|deliver|post [S01 ...]      GO (exit 0) or REFUSED with every gap (exit 1)"""
import argparse, copy, hashlib, json, os, re, subprocess, sys, time
L, J = 'RELEASE.json', 'RELEASE.d'; DOCS = ['place', 'unique', 'evidence', 'shown', 'script']; PLANDOCS = ['plan', 'costumes']
# id: (words that mean PASS, words that never pass). The exit code must be 0 too, unless the script has none
VOICE = {'pace': (r'^PACE PASS', r'^PACE FAIL'), 'words': (r'', None), 'voicecheck': (r'^PASS', r'^FAIL'), 'narrator': (r'^NARRATORCHECK OK', r'^NARRATORCHECK FAIL')}
PLAN = {'lines': (r'^ACTLINE OK, [1-9]', r'^ACTLINE FAIL'), 'plan_checks': (r'== plan check .*: PASS', r'== plan check .*: (FAIL|NOT RUN)'), 'links': (r'^LINKS OK', r'^LINKS (FAIL(?! \d+$)|NOT)'), 'zooms': (r'^CAMERA OK', r'^CAMERA (FAIL(?! \d+$)|NOT)'), 'view': (r'^VIEW OK', r'^VIEW (FAIL(?! \d+$)|NOT)'), 'camplan': (r'^camplan_check: PASS', r'FAIL$'), 'outfits': (r'^OUTFITS OK', r'^OUTFITS (FAIL(?! \d+$)|NOT)'), 'payoff': (r'^PAYOFFCHECK OK', r'^PAYOFFCHECK FAIL')}
SET = {'floatset': (r'^FLOATING OK', r'^ +FLOATS |^FLOATING NOT'), 'setmatch': (r'^set of ([3-9]|\d\d)', r'^ *FAIL '), 'setlook': (r'^SETLOOK OK', r'^FAIL |^SETLOOK NOT')}
WHOLE = {'facefilm': (r'^FACEFILM OK', r'^FACEFILM (FAIL|NOT)'), 'propbook': (r'^PROPBOOK OK', r'^PROPBOOK (FAIL|NOT)'), 'campreview': (r'^CAMERA OK', r'^CAMERA (FAIL(?! \d+$)|NOT)')}
KIT = {'moves': (r'^MOVES OK', r'^ +HARD |^MOVES NOT'), 'arms': (r'^ARMS OK', r'^ARMS (FAIL(?! \d+$)|NOT)'), 'check': (r'^== ', r'^ +(JUMP|STRETCH|CUT|FACE|THROUGH|ZOOM)\b|FLOATING PROP|BAD IMAGE'), 'armface': (r'^done', r'^ARMFACE'), 'hopcheck': (r'^HOP .* OK [1-9]', r'^HOP .* (FAIL|OK 0)'), 'popcheck': (r'^POPS \S+ 0\b', r'^POPS \S+ [1-9]'), 'socketcheck': (r'^SOCKET .* OK [1-9]', r'^SOCKET .* (FAIL|OK 0)'), 'jump': (r'^JUMP \S+ 0\b', r'^JUMP \S+ [1-9]')}
LIMB = {'floating': (r'^FLOATING OK', r'^ +FLOATS |^FLOATING NOT'), 'limbchecks': (r'^LIMBCHECKS OK', r'^(?!LIMBCHECKS|HARDLIST)[A-Z]+ +FAIL|^ +(HARD|WAIVED WITHOUT A PICTURE) |^(PLANNEEDS|STEPCHECK|SEECHECK|LIMBCHECKS|HARDLIST) +NOT RUN'), 'sceneview': (r'^SCENEVIEW OK', r'^SCENEVIEW (FAIL(?! \d+$)|NOT)'), 'setscan': (r'^SETSCAN OK', r'^(BALL|SHEET|FAR|COPLANAR) (?!PASS).*|^SETSCAN NOT'), 'grain': (r'^GRAINCHECK OK', r'^ +(BARE|COIN|CLOTH) |^GRAINCHECK NOT'), 'szlook': (r'^SZLOOK OK', r'^SZLOOK (FAIL|NOT)')}
FILM = {'hookgate': (r'', r'FAIL'), 'viewcheck': (r'"verdict": "PASS"', r'"verdict": "FAIL'), 'cutrate': (r'', r'FAIL|NOT RUN'), 'rickcam': (r'', r'FAIL'), 'audiogate': (r'^AUDIOGATE PASS', r'^AUDIOGATE FAIL'), 'premium': (r'^PREMIUM PASS', r'^PREMIUM FAIL'), 'castgate': (r'^CASTGATE PASS', r'^CASTGATE FAIL'), 'knockcheck': (r'^(PASS|NO KNOCKS)', r'^FAIL'), 'captions': (r'^CAPCHECK OK', r'^CAPCHECK (FAIL|NOT)'), 'camera': (r'^CAMERA OK', r'^CAMERA (FAIL(?! \d+$)|NOT)'), 'rickpace': (r'^RICKPACE OK', r'^ +FAIL '), 'props': (r'^PROPS OK', r'^PROPS (FAIL(?! \d+$)|NOT)'), 'setfilm': (r'^SETFILM OK', r'^SETFILM (FAIL(?! \d+$)|NOT)')}
ALL = {**VOICE, **PLAN, **SET, **WHOLE, **KIT, **LIMB, **FILM}
now = lambda: time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())
def sha(p):
    if isinstance(p, list): return hashlib.sha256(''.join(sha(x) or 'none' for x in p).encode()).hexdigest() if p else None      # all scene files together
    return hashlib.sha256(open(p, 'rb').read()).hexdigest() if p and os.path.isfile(p) else None
def width(p):
    """pixels across a png or jpg, 0 when it is neither"""
    try: b = open(p, 'rb').read()
    except OSError: return 0
    if b[:8] == b'\x89PNG\r\n\x1a\n': return int.from_bytes(b[16:20], 'big')
    i = 2
    while b[:2] == b'\xff\xd8' and i + 9 < len(b):
        if b[i] != 255: return 0
        if b[i + 1] in (0xC0, 0xC1, 0xC2): return int.from_bytes(b[i + 7:i + 9], 'big')
        i += 2 + int.from_bytes(b[i + 2:i + 4], 'big')
    return 0
def gaps(p, what='film'):
    """faults in the list that the next video would make again"""
    H = os.path.dirname(os.path.abspath(__file__)); flat = lambda t: re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
    T = {x: open(os.path.join(H, x), encoding='utf-8').read() for x in ('PLAYBOOK.md', 'VIEWER.md', 'ACTING.md') if os.path.isfile(os.path.join(H, x))}
    if 'PLAYBOOK.md' not in T: return ['PLAYBOOK.md is not beside release.py, run getkit.sh']
    steps = re.sub(r'^\| (17|18|19|20|21|22|23|24|28|29|30|31|32|33) \|.*$', '', T['PLAYBOOK.md'], flags=re.M)      # what is left says how to make it, not how to check it
    build = flat(steps + ' ' + T.get('ACTING.md', '')); page = flat(' '.join(T.values()))
    said = lambda s, where: len(flat(s).split()) >= 3 and f' {flat(s)} ' in f' {where} '
    rows = [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if l.strip() and l[0] != '#']; bad = []
    if len(rows) == 1 and rows[0][0].strip().upper() == 'NONE': return [] if len(''.join(rows[0][1:]).strip()) > 2 else ['NONE needs who looked']
    if not rows: return ['the list is empty: write NONE and who looked']
    for r in rows:
        r = [x.strip() for x in r] + ['', '', '']; n = f'"{r[0][:70]}"'
        if r[1] not in ('fixed', 'lesson'): bad.append(n + ': fixed or lesson?')
        elif r[1] == 'lesson' and what == 'sample': bad.append(n + ': repair it, a sample goes out with no known fault')
        elif not said(r[2], build): bad.append(n + ': no build or render step (1-16, 25-27) or ACTING.md tells the builder how to do it right, write it there now')
        elif r[3] not in ALL and not said(r[3], page): bad.append(n + ': no check or reviewer question catches it, add it now')
    return bad
def die(m): sys.exit('REFUSED: ' + m)
# Several sessions on several machines write to one ledger at once, and the shared folder shows a new file to the others only after about 10 s. A lock file can't be trusted there: two machines would both get it.
# So every command also leaves what it changed as a file of its own in RELEASE.d, which nobody else ever writes to. RELEASE.json is the sum of them ("merged" = the entries in it). When two write at
# the same moment and one RELEASE.json replaces the other, the next command finds the entry that is missing from it and puts it back. Never delete RELEASE.d.
def steps(a, b, path=()):
    """what turns ledger a into b: [path, how, value]. A record (result, review, document: it has a time or a checksum) is always written whole"""
    out = []
    for k, v in b.items():
        p = [*path, k]
        if k in a and a[k] == v or p == ['merged']: continue
        if isinstance(v, dict) and not ('at' in v or 'sha' in v): out += [[p, 'make', None]] * (k not in a) + steps(a[k] if isinstance(a.get(k), dict) else {}, v, p)
        elif p == ['waivers']: out += [[p, 'add', w] for w in v if w not in a.get(k, [])]
        else: out.append([p, 'set', v])
    return out
def replay(d, S):
    for p, how, v in S:
        if p[0] == 'scenes' and p[1] not in d['scenes']: continue      # a scene of an older plan
        t = d
        for k in p[:-1]: t = t.setdefault(k, {})
        if how == 'add': t.setdefault(p[-1], []).append(v) if v not in t.get(p[-1], []) else None
        elif how == 'make': t.setdefault(p[-1], {})
        else: t[p[-1]] = v
def read(p):
    """a json file on the shared folder; it can be missing or half there for a moment while somebody replaces it"""
    for i in range(8):
        try: return json.load(open(p, encoding='utf-8'))
        except (OSError, ValueError):
            if i == 7: die(f'{p} can\'t be read, try again in a minute')
            time.sleep(2)
def write(p, x):
    t = f'{p}.{os.getpid()}{os.urandom(3).hex()}.tmp'; s = json.dumps(x, indent=1)
    with open(t, 'w', encoding='utf-8') as f: f.write(s); f.flush(); os.fsync(f.fileno())
    os.replace(t, p); return s
def load():
    """RELEASE.json with every entry of RELEASE.d that isn't in it"""
    d = read(L); d.setdefault('places', {}); d.setdefault('sample', dict(results={}, looks={})); born = d.get('born', ''); N = sorted(x for x in (os.listdir(J) if os.path.isdir(J) else []) if x.endswith('.json') and x > born)
    new = [x for x in N if x not in set(d.get('merged', []))]
    for x in [x for x in N if x >= new[0]] if new else []: replay(d, read(os.path.join(J, x)))      # from the first missing one on, in the order they were made
    if new: d['merged'] = N; write(L, d)      # put back what got lost, for everybody who only reads
    d['merged'] = N; return d
stamp = lambda: f'{time.time():.3f}-{os.urandom(4).hex()}.json'
def save(d, was):
    S = steps(was, d)
    if S:
        os.makedirs(J, exist_ok=True); n = stamp(); p = os.path.join(J, n)
        if write(p, S) != open(p, encoding='utf-8').read(): die('the entry could not be written, try again')
        fresh = load(); write(L, fresh)      # with what others wrote meanwhile
def rng(t): m = re.fullmatch(r'(\d+)-(\d+)', t or ''); return (int(m[1]), int(m[2])) if m else die('frames must look like 0-112')
def target(d, cid, scene):
    """what a result belongs to: (record that keeps it, file it was measured on)"""
    if cid in KIT or cid in LIMB:
        s = d['scenes'].get(scene) or die(f'{cid} needs a scene name'); return s, s.get('blend')
    if cid in SET: s = d['places'].get(scene) or die(f'{cid} needs a setting, name it first (release.py place)'); return s, s['sheet']
    if cid in WHOLE: return d, blends(d)
    if cid in PLAN: return d, None
    if cid in FILM and scene == 'sample': return d['sample'], d['files'].get('sample')
    if scene: die(f'{cid} takes no scene, only "sample" for film checks')
    k = 'voice' if cid in VOICE else 'film'; return d, d['files'].get(k)
blends = lambda d: [s.get('blend') for n, s in sorted(d['scenes'].items())] if d['scenes'] and all(s.get('blend') for s in d['scenes'].values()) else None
def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'): print(__doc__); return 0
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == 'init':
        sc = {}
        for x in a[2:]: n, r = x.split(':'); f, l = rng(r); sc[n] = dict(first=f, last=l, results={}, looks={})
        a.append('-1') if len(a) == 1 else None; e = -1
        for n, s in sorted(sc.items(), key=lambda q: q[1]['first']):
            if s['first'] != e + 1 or s['last'] < s['first']: die(f'{n} starts at {s["first"]}, expected {e + 1}')
            e = s['last']
        if e != int(a[1]): die(f'scenes end at {e}, the video at {a[1]}')
        old = load() if os.path.exists(L) else {}
        if old and old['video'] != a[0]: die('this folder belongs to ' + old['video'])
        if old: os.replace(L, L + '.' + time.strftime('%Y%m%d%H%M%S'))
        d = dict(video=a[0], last=e, docs={}, files={}, results={}, scenes=sc, places={}, sample=dict(results={}, looks={}), looks={}, waivers=[], owner={})
        for k in ('docs', 'files', 'owner', 'gaps') + (() if sc and old.get('scenes') else ('places',)): d[k] = old.get(k, {})
        d['results'] = {k: v for k, v in old.get('results', {}).items() if k in VOICE or k in PLAN and not old.get('scenes')}; d['born'] = stamp(); d['merged'] = []; write(L, d); print('ledger ready:', len(sc), 'scenes'); return 0
    if not os.path.exists(L) and not os.path.isdir(J): die('no RELEASE.json here, run init first')
    d = load(); code = 0; was = copy.deepcopy(d)
    if cmd == 'doc':
        if a[0] not in DOCS + PLANDOCS: die('unknown document ' + a[0])
        if not re.search(r'^\W*VERDICT:\W*PASS\b', open(a[1], encoding='utf-8').read(), re.M): die(a[1] + ' has no line VERDICT: PASS')
        d['docs'][a[0]] = dict(file=os.path.abspath(a[1]), sha=sha(a[1]), at=now())
    elif cmd == 'gaps':
        if len(a) != 2 or a[0] not in ('sample', 'film') or not sha(d['files'].get(a[0])) or not sha(a[1]): die('gaps sample|film GAPS.tsv, after release.py file')
        g = gaps(a[1], a[0])
        if g: die(f'{len(g)} known faults without a home:\n  ' + '\n  '.join(g))
        d.setdefault('gaps', {})[a[0]] = dict(file=os.path.abspath(a[1]), sha=sha(a[1]), of=sha(d['files'][a[0]]), at=now())
    elif cmd == 'file':
        if a[0] not in ('voice', 'sample', 'film') or not sha(a[1]): die('file voice|sample|film PATH')
        d['files'][a[0]] = os.path.abspath(a[1])
    elif cmd == 'place':
        if len(a) != 3 or not sha(a[1]) or a[0] in d['scenes'] or a[0] in ('sample', 'film'): die('place NAME SHEET S01,S02')
        o = d['places'].setdefault(a[0], dict(results={}, looks={})); o.update(sheet=os.path.abspath(a[1]), scenes=a[2].split(','))
    elif cmd == 'blend':
        p = argparse.ArgumentParser(); p.add_argument('scene'); p.add_argument('path'); p.add_argument('--builder', required=True); p.add_argument('--oldrig', action='store_true'); o = p.parse_args(a)
        if o.scene not in d['scenes'] or not sha(o.path): die('unknown scene or no such file')
        d['scenes'][o.scene].update(blend=os.path.abspath(o.path), builder=o.builder, oldrig=o.oldrig)
    elif cmd == 'run':
        if '--' not in a: die('run ID [SCENE] -- COMMAND')
        i = a.index('--'); cid, scene, c = a[0], a[1] if i > 1 else None, a[i + 1:]
        if cid not in ALL or not c: die('unknown check ' + cid + '; known: ' + ' '.join(ALL))
        t, f = target(d, cid, scene); before = sha(f)
        if cid not in PLAN and not before: die(f'{cid}: name the file first (release.py file / blend)')
        r = subprocess.run(c, capture_output=True, text=True, errors='replace'); out = r.stdout + r.stderr; yes, no = ALL[cid]
        os.makedirs('logs', exist_ok=True); log = f'logs/{cid}{"_" + scene if scene else ""}.txt'; open(log, 'w').write(f'$ {" ".join(c)}\nfile {f} {before}\nexit {r.returncode}\n{out}')
        good = r.returncode == 0 and bool(re.search(yes, out, re.M)) and not (no and re.search(no, out, re.M)) and 'Traceback' not in out and bool(out.strip() or cid == 'words')
        d = load(); was = copy.deepcopy(d); t, _ = target(d, cid, scene)      # another check may have written meanwhile
        t['results'][cid] = dict(ok=good, sha=before, log=log, log_sha=sha(log), at=now()); print(out[-1500:]); print(cid, scene or '', 'PASS' if good else 'NOT PASSED', log); code = 0 if good else 1
    elif cmd == 'look':
        p = argparse.ArgumentParser(); p.add_argument('scene'); p.add_argument('which', choices=['first', 'second']); p.add_argument('--verdict', choices=['PASS', 'FAIL'], required=True)
        for k in ('who', 'why', 'rick', 'proof'): p.add_argument('--' + k, required=True)
        p.add_argument('--frames'); p.add_argument('--idea', default=''); o = p.parse_args(a); whole = o.scene in ('sample', 'film'); setting = o.scene in d['places']
        s = dict(first=0, last=d['last'], blend=d['files'].get(o.scene), builder=None) if whole else dict(blend=d['places'][o.scene]['sheet']) if setting else d['scenes'].get(o.scene) or die('unknown scene or setting')
        if not sha(s.get('blend')): die('name the file first')
        if not setting and (s['first'], s['last']) != rng(o.frames): die(f'a review covers every frame, {s["first"]}-{s["last"]}')
        if min(len(o.why), len(o.rick)) < 15: die('--why and --rick need a real answer')
        if not whole and not setting and len(o.idea.split()) < 4: die('--idea: which idea of its own does this scene have? None = FAIL')
        if width(o.proof) < 700: die('--proof: a saved picture of the crops you judged, 700 pixels wide or more')
        if o.who == s.get('builder'): die('the builder never reviews their own scene')
        k = d['looks'] if o.scene == 'film' else d['sample']['looks'] if o.scene == 'sample' else (d['places'] if setting else d['scenes'])[o.scene]['looks']
        if any(v['who'] == o.who for w, v in k.items() if w != o.which): die('the two reviews need two different people')
        if any(v.get('proof') == sha(o.proof) for v in k.values() if v['who'] != o.who): die('the two reviews need their own crops')
        k[o.which] = dict(who=o.who, verdict=o.verdict, why=o.why, rick=o.rick, idea=o.idea, proof=sha(o.proof), sha=sha(s['blend']), at=now())
    elif cmd == 'waive':
        p = argparse.ArgumentParser(); p.add_argument('id'); p.add_argument('scene', nargs='?')
        for k in ('line', 'who', 'frames', 'why'): p.add_argument('--' + k, required=True)
        p.add_argument('--crop'); o = p.parse_args(a); rng(o.frames); o.line = o.line.strip(); t, f = target(d, o.id, o.scene) if o.id in ALL else die('unknown check')
        if o.who == t.get('builder') or len(o.why) < 12 or o.id in ('hopcheck', 'plan_checks', 'narrator', 'propbook', 'captions'): die('not by the builder, not without a reason, and never for hopcheck, plan_checks, narrator, propbook or captions')
        if o.id not in t['results'] or not o.line or not any(o.line in l.strip() for l in open(t['results'][o.id]['log'], encoding='utf-8').read().splitlines()[3:] if ALL[o.id][1] and re.search(ALL[o.id][1], l)): die('that is no line of the check output that needs a signature')
        hard = {l.strip() for l in open(t['results'][o.id]['log'], encoding='utf-8') if o.line in l and re.match(r' +(HARD|FLOATS|WAIVED WITHOUT A PICTURE) ', l)} if o.id in ('limbchecks', 'moves', 'floating', 'floatset') else set()
        if hard and (len(hard) > 1 or width(o.crop or '') < 700): die('a HARD or FLOATS line is signed one at a time (--line must fit only that one) and with --crop, the picture you looked at, 700 pixels wide or more')
        d['waivers'].append(dict(id=o.id, scene=o.scene, line=o.line, who=o.who, frames=o.frames, why=o.why, crop=sha(o.crop) if o.crop else None, sha=sha(f), at=now()))
    elif cmd == 'owner':
        p = argparse.ArgumentParser(); p.add_argument('what', choices=['voice', 'sample', 'film']); p.add_argument('words'); p.add_argument('--at', required=True); p.add_argument('--fix', default=''); o = p.parse_args(a)
        fix = [x for x in o.fix.split(',') if x]
        if any(x not in d['scenes'] for x in fix): die('--fix names an unknown scene')
        d['owner'][o.what] = dict(words=o.words, at=o.at, sha=sha(d['files'].get(o.what)), fix=fix, scenes={n: sha(s.get('blend')) for n, s in d['scenes'].items()} if o.what == 'sample' else {})
    elif cmd == 'gate':
        ph, names = a[0], a[1:]; bad = []
        if ph not in ('voice', 'build', 'sample', 'render', 'deliver', 'post'): die('gate voice|build|sample|render|deliver|post')
        def docs(L_):
            for x in L_:
                r = d['docs'].get(x)
                if not r: bad.append(f'{x}: no document')
                elif sha(r['file']) != r['sha']: bad.append(f'{x}: document changed or gone since it passed')
        def res(ids, scene=None):
            for x in ids:
                t, f = target(d, x, scene); r = t['results'].get(x); n = (scene + ' ' if scene else '') + x; cur = sha(f)
                if not r: bad.append(n + ': not run'); continue
                if r['sha'] != cur: bad.append(n + ': file changed since the check'); continue
                if sha(r['log']) != r['log_sha']: bad.append(n + ': output changed or gone'); continue
                if r['ok']: continue
                no = ALL[x][1]; lines = [l.strip() for l in open(r['log'], encoding='utf-8').read().splitlines()[3:] if no and re.search(no, l)]
                W = [w['line'] for w in d['waivers'] if w['id'] == x and w['scene'] == scene and w['sha'] == cur]; left = [l for l in lines if not any(w in l for w in W)]
                if left or not lines: bad.append(f'{n}: not passed' + (f' ({len(left)} lines nobody signed for, first: {left[0][:90]})' if left else ''))
        def looks(k, f, n):
            for w in ('first', 'second'):
                r = k.get(w)
                if not r: bad.append(f'{n}: {w} review missing')
                elif r['verdict'] != 'PASS': bad.append(f'{n}: {w} review says FAIL')
                elif r['sha'] != sha(f): bad.append(f'{n}: file changed since the {w} review')
            if len(k) == 2 and k['first']['who'] == k['second']['who']: bad.append(f'{n}: both reviews are by the same person')
        def known(what):
            g = d.get('gaps', {}).get(what)
            if not g: bad.append(f'{what}: no list of known faults (release.py gaps)')
            elif g['of'] != sha(d['files'].get(what)) or sha(g['file']) != g['sha']: bad.append(f'{what}: the list of known faults is for another file, or was changed')
            else: bad.extend(f'{what} gaps: {x}' for x in gaps(g['file'], what))
        docs(DOCS)
        ev = open(d['docs']['evidence']['file'], encoding='utf-8').read() if 'evidence' in d['docs'] and os.path.isfile(d['docs']['evidence']['file']) else ''
        if ev and not re.search(r'TikTok and Instagram:? not searched in the apps', ev, re.I): bad.append('evidence: say it plainly, "TikTok and Instagram: not searched in the apps", with what the web search showed')
        if ph != 'voice':
            res(VOICE); docs(PLANDOCS); res(PLAN)
            if not d['scenes']: bad.append('no scenes in the ledger: init again with their frames')
            has = {x for q in d['places'].values() for x in q['scenes']}; bad += [f'{n}: belongs to no setting (release.py place)' for n in d['scenes'] if n not in has]
            for n, q in d['places'].items(): res(SET, n); looks(q['looks'], q['sheet'], 'setting ' + n)
        if ph not in ('voice', 'build'):
            for n in names or d['scenes']:
                s = d['scenes'].get(n) or die('unknown scene ' + n)
                if not sha(s.get('blend')): bad.append(n + ': no scene file'); continue
                res(LIMB if s.get('oldrig') else {**KIT, **LIMB}, n); looks(s['looks'], s['blend'], n)
            if ph != 'render' or not names: res(WHOLE)
            ok = d['owner'].get('sample') or {}
            if ph == 'sample' or not ok:      # after the owner's yes the sample has done its work
                if not sha(d['files'].get('sample')): bad.append('sample: no joined sample of the whole video')
                else: known('sample'); res(FILM, 'sample'); looks(d['sample']['looks'], d['files']['sample'], 'sample')
            if ph != 'sample':
                if not ok: bad.append("sample: the owner has not approved it yet")
                elif ok['sha'] != sha(d['files'].get('sample')): bad.append("sample: the owner's yes was for another file")
                bad += [f"{n}: changed since the owner approved the sample, show them again" for n in names or d['scenes'] if ok and n not in ok['fix'] and ok['scenes'].get(n) != sha(d['scenes'][n].get('blend'))]
        if ph in ('sample', 'deliver', 'post') and names: die('a video is judged whole')
        if ph in ('deliver', 'post'):
            if not sha(d['files'].get('film')): bad.append('film: no joined video')
            else: known('film'); res(FILM); looks(d['looks'], d['files']['film'], 'film')
        if ph == 'post' and (d['owner'].get('film') or {}).get('sha') != (sha(d['files'].get('film')) or 'none'): bad.append("film: the owner's yes to this file is missing")
        print('\n'.join(['REFUSED ' + ph] + ['  ' + b for b in bad]) if bad else f'GO {ph} {" ".join(names) or "all"}'); return 1 if bad else 0
    else: die('unknown command, see --help')
    save(d, was)
    if cmd != 'run': print('noted', cmd, *a[:2])
    return code
if __name__ == '__main__': sys.exit(main())
