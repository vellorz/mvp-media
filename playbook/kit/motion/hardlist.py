"""hardlist.py OUTDIR : the findings that stop a release, first and alone (Dec 23, after the owner's learning notes).
Why: 7 of the mistakes the owner named had been found by armlayer, setclip and touchcheck on the very scenes, and then drowned among 30 lines about resting arms ("the rest fails mostly on small overlaps").
HARD kinds = faults a viewer sees at once. One hard line = no release. A person who isn't the builder can waive one, but only with "crop": the path of the picture they looked at; a hard waiver without a crop counts as a fault.
Everything else is SOFT: read it, repair what the still shows. Last line: HARDLIST OK / FAIL n / NOT RUN."""
import sys, os, re, json
HARD = {'armlayer': 'FAROVER NEARHID CLIP NOARM', 'armthrough': 'PIERCE START SPLIT OWNFACE ROPE', 'setclip': 'BODY LIMB SUNK FLOAT PROP', 'setpair': 'CROSS', 'groundcheck': 'HOVER NOBASE', 'signcheck': 'SMALL FILL LOW SEAM UPSIDE MIRROR FRAME EYES', 'viewcheck': 'END PLAIN', 'holdturn': 'STIFF ONEHAND SIGHTS STOCK PUSH', 'inkcheck': 'STILL DRY AWAY UP',
        'stepcheck': 'SKIPPED ORDER SHUT TEMPLATE NOHAND', 'touchcheck': 'GRIP PRESS BESIDE', 'seecheck': 'THROUGH NOHAND ARMFACE', 'jumpstep': 'STRETCH', 'partjoin': 'LOOSE AIR', 'armbend': 'INWARD'}
def main(d):
    hard, soft, bare, ran = [], 0, [], 0
    for k, kinds in HARD.items():
        p = os.path.join(d, k + '.txt')
        if not os.path.exists(p): continue
        t = open(p).read().split('\n'); ran += any(re.match(k.upper() + ' ', x) for x in t)
        for x in t:
            m = re.match(r'\s+([A-Z]{2,})\b(.*)', x)
            if not m or m[1] == 'NOTE': continue
            if m[1] == 'WAIVED':
                w = re.match(r'\s*(\{.*\})', m[2]); w = json.loads(w[1]) if w else {'kind': m[2].split()[0] if m[2].split() else '', 'text': m[2].strip()}
                if w.get('kind') in kinds.split() and not w.get('crop'): bare.append((k, json.dumps(w)[:150]))
                continue
            if m[1] in kinds.split() and not (k == 'setclip' and m[1] == 'PROP' and float((re.findall(r'[\d.]+$', x) or [1])[0]) < .08): hard.append((k, x.strip()[:170]))
            else: soft += 1
    L = ['   HARD %-11s %s' % x for x in hard] + ['   WAIVED WITHOUT A PICTURE %-11s %s' % x for x in bare]; n = len(L); st = 'NOT RUN only %d of %d checks finished' % (ran, len(HARD)) if ran < len(HARD) else 'FAIL %d' % n if n else 'OK'
    open(os.path.join(d, 'hard.list'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); print('HARDLIST %s (%d soft lines below that need a look, not a stop)' % (st, soft)); return 1 if st != 'OK' else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1]))
