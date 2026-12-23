#!/usr/bin/env python3
"""kitscenes.py PB : can the model scenes of the kit be built on this machine? (Dec 23: p90d needed portrait.png, which no fresh install made, and the kit still said READY)
1. Every picture that a scene or set file of videokit and videokit_b asks for with pic('NAME') lies in cards/pics. poster_NAME belongs to a video, not to the kit: only noted.
2. The four test scenes p90a to p90d are really built, one after the other (about a minute; skipped while no file of videokit has changed since they were built).
Last line KITSCENES OK or FAIL n."""
import glob, hashlib, os, re, subprocess, sys
PB = os.path.abspath(sys.argv[1]); V = PB + '/videokit'; PICS = V + '/cards/pics/'; P = PB + '/bpyenv/bin/python'; bad = []
for k in ('videokit', 'videokit_b'):
    for f in sorted(glob.glob(f'{PB}/{k}/*.py') + glob.glob(f'{PB}/{k}/scenes/*.py')):
        for n in sorted(set(re.findall(r"\bpic\([^'()]*'(\w+)'(?! if False)|\bpics/(\w+)\.png", open(f, encoding='utf-8').read()))):
            n = n[0] or n[1]
            if os.path.exists(PICS + n + '.png'): continue
            if n.startswith('poster_'): print(f'   NOTE {k}/{os.path.basename(f)} shows {n}.png: put the poster of your own video there')
            elif os.path.basename(f) not in ('mkcards_b.py', 'mkpics.py'): bad.append(f'{k}/{os.path.basename(f)} needs cards/pics/{n}.png')
h = hashlib.sha1(b''.join(open(f, 'rb').read() for f in sorted(glob.glob(V + '/*.py') + glob.glob(V + '/scenes/*.py')))).hexdigest(); stamp = V + '/out/.model_scenes_built'
if not (os.path.exists(stamp) and open(stamp).read() == h):
    for n in ('p90a', 'p90b', 'p90c', 'p90d'):
        b = f'{V}/out/{n}/{n}.blend'; os.path.exists(b) and os.remove(b)
        r = subprocess.run([P, 'run.py', n, 'save'], cwd=V, capture_output=True, text=True, errors='replace'); t = r.stdout + r.stderr
        miss = sorted(set(re.findall(r"[\w./-]+\.(?:png|jpg|ttf|woff|json)(?=' (?:not found|doesn)|', No such|\" does not|': No)", t)))
        if not os.path.exists(b) or 'Traceback' in t: bad.append(f'{n} can\'t be built: ' + (', '.join(miss) or (t.strip().splitlines() or ['no output'])[-1][:200]))
for x in bad: print('KITSCENES FAIL', x)
if not bad: os.makedirs(V + '/out', exist_ok=True); open(stamp, 'w').write(h)
print('KITSCENES', f'FAIL {len(bad)}' if bad else 'OK'); sys.exit(bool(bad))
