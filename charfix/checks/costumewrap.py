"""costumewrap.py - the costume must carry on round the body (draft check Q28: bakers blank white from the side).
On the torso turn cards <kind>_btop_y+NNN (15 deg steps, 0..180 both ways) two things fail:
  BLANK  a view shows one plain colour with no drawn detail or pattern
  JUMP   the main colour of a height row on one view is nowhere in that row on the next view (a belt that appears on the
         side, a jacket that changes colour)
usage: python3 checks/costumewrap.py BODYDIR [kind,kind]   exit 1 on any FAIL"""
import os, sys, glob, re
import numpy as np, cv2


def rows(f, n=24):
    a = cv2.imread(f, cv2.IMREAD_UNCHANGED); al = a[..., 3] > 200
    ys, xs = np.nonzero(al); y0, y1 = ys.min(), ys.max()
    inn = cv2.erode(al.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (45, 45))) > 0
    lab = cv2.cvtColor((a[..., :3] / 255).astype(np.float32), cv2.COLOR_BGR2LAB)
    ink = lab[..., 0] < 22
    out = []
    for i in range(n):
        ya, yb = int(y0 + (y1 - y0) * i / n), int(y0 + (y1 - y0) * (i + 1) / n)
        m = inn[ya:yb] & ~ink[ya:yb]
        out.append(lab[ya:yb][m] if m.sum() > 300 else None)
    d = (cv2.morphologyEx(a[..., :3], cv2.MORPH_GRADIENT, np.ones((5, 5), np.uint8)).max(2) > 26) & inn
    return out, float(d.sum() / max(1, inn.sum()))


def main():
    d = sys.argv[1]
    ks = sys.argv[2].split(',') if len(sys.argv) > 2 else sorted({os.path.basename(p)[:-15] for p in glob.glob(os.path.join(d, '*_btop_y+000.png'))})
    bad = 0
    for k in ks:
        v = {int(re.search(r'_y([+-]\d+)', p)[1]): rows(p) for p in glob.glob(os.path.join(d, f'{k}_btop_y*.png'))}
        if not v: continue
        yy = sorted(v); why = [f'BLANK {y:+d}' for y in yy if v[y][1] < 0.012]
        for a, b in list(zip(yy, yy[1:])) + [(yy[-1], yy[0])]:
            for p, q in ((a, b), (b, a)):
                n = 0
                for r, s in zip(v[p][0], v[q][0]):
                    if r is None or s is None: continue
                    c = np.median(r, 0); w = np.array([0.8, 1, 1])                 # shading may differ, hue may not
                    if (np.linalg.norm((r - c) * w, axis=1) < 12).mean() < 0.6: continue
                    n += (np.linalg.norm((s - c) * w, axis=1) < 16).mean() < 0.03
                if n: why.append(f'JUMP {p:+d}>{q:+d} ({n} rows)')
        print(('FAIL' if why else 'PASS'), k, '; '.join(why[:5])); bad += bool(why)
    print("costumewrap:", len(ks), 'costumes,', bad, 'FAIL'); sys.exit(bad > 0)


if __name__ == '__main__': main()
