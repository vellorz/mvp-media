"""safekeys.py - faces that do not survive a turn or were drawn wrong get a clean face of the same mood under their name, so a
build that asks for them never shows a broken card. (Colour-flushed rage breaks on heads with glasses or a radial flush.)
usage: python3 safekeys.py FACEDIR kind=head[,kind=head]"""
import os, sys, glob, shutil

GLASSES = ('archivist', 'fishwife', 'grandma', 'teen')
def table(head):
    t = {}
    if head not in ('teacher', 'womanS', 'boyL', 'soldier'): t['rage_red'] = ('angry_teeth', 'angry')
    if head in GLASSES + ('kidS',): t['rage'] = ('angry_teeth', 'angry')
    if head in GLASSES: t.update(cheesy_grin=('grin', 'smile'), cool_shades=('smug', 'smile'))
    return t


def main():
    d = sys.argv[1]
    for it in sys.argv[2].split(','):
        k, _, h = it.partition('='); n = 0
        for bad, alts in table(h or k).items():
            for p in glob.glob(os.path.join(d, f'{k}_h_{bad}*@*.png')):
                rest = os.path.basename(p)[len(f'{k}_h_{bad}'):]
                if rest[0] not in '+@': continue
                src = next((q for a in alts for q in (os.path.join(d, f'{k}_h_{a}{rest}'),) if os.path.exists(q)), None)
                if src: shutil.copy(src, p); n += 1
                else: print('no clean face for', os.path.basename(p))
        if n: print('SAFE', k, n, flush=True)


if __name__ == '__main__': main()
