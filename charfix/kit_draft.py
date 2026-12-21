"""kit_draft.py - quick kits for the rest of the Lisbon cast (lead's 25-shot draft, Dec 21 19:43Z).

Library heads/bodies under new kind names, in the kit layout (bodycards/<kind>_*.png, face2cards/<kind>_h_<key>@V.png):
faces = rvk3 library F/legacy cards overlaid with the fixed views19 Q/P/B turns (no noses); bodies = bodycards16c limbs
overlaid with the fixed views19 torso/legs + btop_y turns. Bakers get a new baker's jacket (newchar.baker_body +
bodyturn). Crowd = rule 713: ONE copied outfit (guestW teal cardigan), faces varied.

Usage: python3 kit_draft.py LIB_FACE2 LIB_BODY16C OUTDIR
"""
import os, sys, glob, shutil, json, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
V19F, V19B = os.path.join(HERE, 'views19', 'face2cards'), os.path.join(HERE, 'views19', 'bodycards')

# kind -> (head kind, body kind)   INFERRED casting for the draft; roles in CAST below
KINDS = {
    'mum': ('womanS', 'womanS'), 'dad': ('teacher', 'organbuilder'), 'gran': ('grandma', 'grandma'),
    'kid1': ('girl', 'girl'), 'kid2': ('kidS', 'kidS'),
    'customer': ('guestW', 'guestW'),
    'extra1': ('fishwife', 'fishwife'), 'extra2': ('organbuilder', 'sailor'), 'extra3': ('teacher', 'choirman'),
    'crowd1': ('teen', 'guestW'), 'crowd2': ('singerW', 'guestW'), 'crowd3': ('girlF', 'guestW'),
    'crowd4': ('womanS', 'guestW'), 'crowd5': ('archivist', 'guestW'), 'crowd6': ('organbuilder', 'guestW'),
}
BAKERS = ['baker1', 'baker2', 'baker3']
CAST = {'S06': {'extra_1': 'extra1', 'extra_2': 'extra2'}, 'S12': {'extra_1': 'extra1', 'extra_2': 'extra2', 'extra_3': 'extra3'},
        'S16': {'family_1': 'mum', 'family_2': 'dad', 'family_3': 'gran', 'family_4': 'kid1', 'family_5': 'kid2'},
        'S19': {'baker_1': 'baker1', 'baker_2': 'baker2'}, 'S20': {'baker_1': 'baker1', 'baker_2': 'baker2', 'baker_3': 'baker3'},
        'S23': {'baker_1': 'baker1'}, 'S24': {'baker_1': 'baker1', 'baker_2': 'baker2', 'customer_1': 'customer'},
        'S17': {f'crowd_{i}': f'crowd{(i - 1) % 6 + 1}' for i in range(1, 11)},
        'S22': {f'crowd_{i}': f'crowd{(i - 1) % 6 + 1}' for i in range(1, 13)}}


def copy_as(srcs, base, kind, out, pre):
    n = 0
    for d in srcs:                                   # later dirs override earlier ones
        for p in glob.glob(os.path.join(d, f'{base}{pre}*.png')):
            b = os.path.basename(p)[len(base):]
            shutil.copyfile(p, os.path.join(out, kind + b)); n += 1
    return n


def main():
    lf, lb, out = sys.argv[1:4]
    fo, bo = os.path.join(out, 'face2cards'), os.path.join(out, 'bodycards')
    for d in (fo, bo): shutil.rmtree(d, ignore_errors=True); os.makedirs(d)      # the kit is always built whole, no stale cards
    log = {}
    for k, (h, b) in KINDS.items():
        nf = copy_as([lf, V19F], h, k, fo, '_h_')
        nb = copy_as([lb, V19B], b, k, bo, '_')
        log[k] = dict(head=h, body=b, faces=nf, body_cards=nb)
        print(k, log[k], flush=True)
    # bakers: library heads + new jacket (newchar) + 15 deg torso turns (bodyturn) + library limbs
    tmpf, tmpb = os.path.join(out, '_nc_f'), os.path.join(out, '_nc_b')
    base = os.path.join(out, '_nc_base'); os.makedirs(base, exist_ok=True)      # library limbs + the fixed views19 torsos (no hip tabs)
    for src in (lb, V19B):
        for p in glob.glob(os.path.join(src, '*.png')): shutil.copyfile(p, os.path.join(base, os.path.basename(p)))
    subprocess.run([sys.executable, os.path.join(HERE, 'newchar.py'), lf, base, tmpf, tmpb, ','.join(BAKERS)], check=True)
    sys.path.insert(0, HERE); import newchar
    for k in BAKERS:
        h = newchar.SPECS[k]['head']
        nf = copy_as([lf, V19F], h, k, fo, '_h_')
        for p in glob.glob(os.path.join(tmpb, f'{k}_*.png')): shutil.copyfile(p, os.path.join(bo, os.path.basename(p)))
        log[k] = dict(head=h, body='baker jacket', faces=nf)
    subprocess.run([sys.executable, os.path.join(HERE, 'bodyturn.py'), bo, bo, ','.join(BAKERS)], check=True)
    # one costume all the way round (Q28: the old turns left the side and back of the jacket blank)
    subprocess.run([sys.executable, os.path.join(HERE, 'wrapcostume.py'), bo, ','.join(k + '=baker' for k in BAKERS)], check=True)
    shutil.rmtree(base, ignore_errors=True); shutil.rmtree(tmpf, ignore_errors=True); shutil.rmtree(tmpb, ignore_errors=True)
    json.dump(dict(kinds=log, cast=CAST), open(os.path.join(out, 'kit_draft.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
