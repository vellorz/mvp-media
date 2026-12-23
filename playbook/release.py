#!/usr/bin/env python3
"""release.py: the gate of the playbook. Nothing is voiced, rendered or delivered until it prints GO. One RELEASE.json per video, in the folder you run it from.
  release.py init VIDEO                     start the ledger, before step 1
  release.py init VIDEO LAST_FRAME S01:0-112 S02:113-271 ...      when the frames are known: every scene, both ends included. Keeps documents, voice and the owner's words, drops scenes and reviews; changed frames also drop the plan checks
  release.py doc ID FILE                    a written gate: the file must hold the line  VERDICT: PASS  (ids: place unique evidence shown script plan)
  release.py file voice|film PATH           the finished voice / the joined video. A new file cancels its old results
  release.py blend S01 PATH --builder NAME [--oldrig]  the scene file (--oldrig = built with the Lisbon people, not the videokit). A changed file cancels the scene's checks and both reviews
  release.py run ID [S01] -- COMMAND...     run a check and keep its output; PASS only by the check's own words and exit code
  release.py look S01|film first|second --who NAME --frames 0-112 --verdict PASS|FAIL --why "who wants what, and why each person moves" --rick "the Rick moment it is staged after, or INFERRED: ..."
  release.py waive ID [S01] --line "the failing line" --who NAME --frames 12-40 --why "..."      by somebody who looked, never the builder
  release.py owner voice|film|unseen "their own words" --at 2026-12-24T18:00Z      only what the owner wrote about THIS file. unseen = they waive the TikTok/Instagram search
  release.py gate voice|render|deliver|post [S01 ...]      GO (exit 0) or REFUSED with every gap (exit 1)"""
import argparse, hashlib, json, os, re, subprocess, sys, time
L = 'RELEASE.json'; DOCS = ['place', 'unique', 'evidence', 'shown', 'script']
# id: (words that mean PASS, words that never pass). The exit code must be 0 too, unless the script has none
VOICE = {'pace': (r'^PACE PASS', r'^PACE FAIL'), 'words': (r'', None), 'voicecheck': (r'^PASS', r'^FAIL')}
PLAN = {'lines': (r'^ACTLINE OK, [1-9]', r'^ACTLINE FAIL'), 'plan_checks': (r'== plan check .*: PASS', r'== plan check .*: (FAIL|NOT RUN)')}
KIT = {'check': (r'^== ', r'^ +(JUMP|STRETCH|CUT|FACE|THROUGH|ZOOM)\b|FLOATING PROP|BAD IMAGE'), 'armface': (r'^done', r'^ARMFACE'), 'hopcheck': (r'^HOP .* OK [1-9]', r'^HOP .* (FAIL|OK 0)'), 'popcheck': (r'^POPS \S+ 0\b', r'^POPS \S+ [1-9]'), 'socketcheck': (r'^SOCKET .* OK [1-9]', r'^SOCKET .* (FAIL|OK 0)')}
LIMB = {'limbchecks': (r'^LIMBCHECKS OK', r'^(?!LIMBCHECKS)[A-Z]+ +FAIL|^(PLANNEEDS|STEPCHECK|SEECHECK|LIMBCHECKS) +NOT RUN')}
FILM = {'hookgate': (r'', r'FAIL'), 'viewcheck': (r'"verdict": "PASS"', r'"verdict": "FAIL'), 'cutrate': (r'', r'FAIL|NOT RUN'), 'rickcam': (r'', r'FAIL'), 'audiogate': (r'^AUDIOGATE PASS', r'^AUDIOGATE FAIL'), 'premium': (r'^PREMIUM PASS', r'^PREMIUM FAIL'), 'castgate': (r'^CASTGATE PASS', r'^CASTGATE FAIL'), 'knockcheck': (r'^(PASS|NO KNOCKS)', r'^FAIL')}
ALL = {**VOICE, **PLAN, **KIT, **LIMB, **FILM}
now = lambda: time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest() if p and os.path.isfile(p) else None
def die(m): sys.exit('REFUSED: ' + m)
def rng(t): m = re.fullmatch(r'(\d+)-(\d+)', t or ''); return (int(m[1]), int(m[2])) if m else die('frames must look like 0-112')
def target(d, cid, scene):
    """what a result belongs to: (record that keeps it, file it was measured on)"""
    if cid in KIT or cid in LIMB:
        s = d['scenes'].get(scene) or die(f'{cid} needs a scene name'); return s, s.get('blend')
    if cid in PLAN: return d, None
    k = 'voice' if cid in VOICE else 'film'; return d, d['files'].get(k)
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
        old = json.load(open(L)) if os.path.exists(L) else {}
        if old and old['video'] != a[0]: die('this folder belongs to ' + old['video'])
        if old: os.replace(L, L + '.' + time.strftime('%Y%m%d%H%M%S'))
        d = dict(video=a[0], last=e, docs={}, files={}, results={}, scenes=sc, looks={}, waivers=[], owner={})
        for k in ('docs', 'files', 'owner'): d[k] = old.get(k, {})
        d['results'] = {k: v for k, v in old.get('results', {}).items() if k in VOICE or k in PLAN and not old.get('scenes')}; json.dump(d, open(L, 'w'), indent=1); print('ledger ready:', len(sc), 'scenes'); return 0
    if not os.path.exists(L): die('no RELEASE.json here, run init first')
    d = json.load(open(L)); code = 0
    if cmd == 'doc':
        if a[0] not in DOCS + ['plan']: die('unknown document ' + a[0])
        if not re.search(r'^\W*VERDICT:\W*PASS\b', open(a[1], encoding='utf-8').read(), re.M): die(a[1] + ' has no line VERDICT: PASS')
        d['docs'][a[0]] = dict(file=os.path.abspath(a[1]), sha=sha(a[1]), at=now())
    elif cmd == 'file':
        if a[0] not in ('voice', 'film') or not sha(a[1]): die('file voice|film PATH')
        d['files'][a[0]] = os.path.abspath(a[1])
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
        d = json.load(open(L)); t, _ = target(d, cid, scene)      # another check may have written meanwhile
        t['results'][cid] = dict(ok=good, sha=before, log=log, log_sha=sha(log), at=now()); print(out[-1500:]); print(cid, scene or '', 'PASS' if good else 'NOT PASSED', log); code = 0 if good else 1
    elif cmd == 'look':
        p = argparse.ArgumentParser(); p.add_argument('scene'); p.add_argument('which', choices=['first', 'second']); p.add_argument('--verdict', choices=['PASS', 'FAIL'], required=True)
        for k in ('who', 'frames', 'why', 'rick'): p.add_argument('--' + k, required=True)
        o = p.parse_args(a); s = dict(first=0, last=d['last'], blend=d['files'].get('film'), builder=None) if o.scene == 'film' else d['scenes'].get(o.scene) or die('unknown scene')
        if not sha(s.get('blend')): die('name the file first')
        if (s['first'], s['last']) != rng(o.frames): die(f'a review covers every frame, {s["first"]}-{s["last"]}')
        if min(len(o.why), len(o.rick)) < 15: die('--why and --rick need a real answer')
        if o.who == s.get('builder'): die('the builder never reviews their own scene')
        k = d['looks'] if o.scene == 'film' else d['scenes'][o.scene]['looks']
        if any(v['who'] == o.who for w, v in k.items() if w != o.which): die('the two reviews need two different people')
        k[o.which] = dict(who=o.who, verdict=o.verdict, why=o.why, rick=o.rick, sha=sha(s['blend']), at=now())
    elif cmd == 'waive':
        p = argparse.ArgumentParser(); p.add_argument('id'); p.add_argument('scene', nargs='?')
        for k in ('line', 'who', 'frames', 'why'): p.add_argument('--' + k, required=True)
        o = p.parse_args(a); rng(o.frames); t, f = target(d, o.id, o.scene) if o.id in ALL else die('unknown check')
        if o.who == t.get('builder') or len(o.why) < 12 or o.id in ('hopcheck', 'plan_checks'): die('not by the builder, not without a reason, and never for hopcheck or plan_checks')
        if o.id not in t['results'] or o.line not in open(t['results'][o.id]['log'], encoding='utf-8').read(): die('that line is not in the check output')
        d['waivers'].append(dict(id=o.id, scene=o.scene, line=o.line, who=o.who, frames=o.frames, why=o.why, sha=sha(f), at=now()))
    elif cmd == 'owner':
        p = argparse.ArgumentParser(); p.add_argument('what', choices=['voice', 'film', 'unseen']); p.add_argument('words'); p.add_argument('--at', required=True); o = p.parse_args(a)
        d['owner'][o.what] = dict(words=o.words, at=o.at, sha=sha(d['files'].get(o.what)))
    elif cmd == 'gate':
        ph, names = a[0], a[1:]; bad = []
        if ph not in ('voice', 'render', 'deliver', 'post'): die('gate voice|render|deliver|post')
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
        docs(DOCS)
        ev = ''.join(open(d['docs'][x]['file'], encoding='utf-8').read() for x in ('unique', 'evidence') if x in d['docs'] and os.path.isfile(d['docs'][x]['file']))
        if re.search(r'(TikTok|Instagram)[^\n]*NOT RUN|NOT RUN[^\n]*(TikTok|Instagram)', ev, re.I) and 'unseen' not in d['owner']: bad.append("evidence: TikTok or Instagram NOT RUN, and the owner has not waived it for this video")
        if ph != 'voice':
            res(VOICE); docs(['plan']); res(PLAN)
            if not d['scenes']: bad.append('no scenes in the ledger: init again with their frames')
            for n in names or d['scenes']:
                s = d['scenes'].get(n) or die('unknown scene ' + n)
                if not sha(s.get('blend')): bad.append(n + ': no scene file'); continue
                res(LIMB if s.get('oldrig') else {**KIT, **LIMB}, n); looks(s['looks'], s['blend'], n)
        if ph in ('deliver', 'post'):
            if names: die('a video is delivered whole')
            if not sha(d['files'].get('film')): bad.append('film: no joined video')
            else: res(FILM); looks(d['looks'], d['files']['film'], 'film')
        if ph == 'post' and (d['owner'].get('film') or {}).get('sha') != (sha(d['files'].get('film')) or 'none'): bad.append("film: the owner's yes to this file is missing")
        print('\n'.join(['REFUSED ' + ph] + ['  ' + b for b in bad]) if bad else f'GO {ph} {" ".join(names) or "all"}'); return 1 if bad else 0
    else: die('unknown command, see --help')
    json.dump(d, open(L + '.tmp', 'w'), indent=1); os.replace(L + '.tmp', L)
    if cmd != 'run': print('noted', cmd, *a[:2])
    return code
if __name__ == '__main__': sys.exit(main())
