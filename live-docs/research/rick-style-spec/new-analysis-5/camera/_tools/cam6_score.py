#!/usr/bin/env python3
"""cam6_score.py OUT.json TOOL CLIPDIR... - score a solver on the v6 known-answer clips (PREREG_camera_v6.md marks).
Expects CLIPDIR/truth.json, CLIPDIR/labels.npz (keys f<frame>), CLIPDIR/<TOOL>.json"""
import sys, json, numpy as np
sys.path.insert(0, '/root/work/tools6'); from cam6_lib import ease_class
outp, tool, clips = sys.argv[1], sys.argv[2], sys.argv[3:]
rows = []; focal = []
for cd in clips:
    T = json.load(open(cd + '/truth.json')); lab = np.load(cd + '/labels.npz'); R = json.load(open(cd + '/%s.json' % tool))
    byw = {(r['a'], r['b']): r for r in R}
    if R and 'focal_W' in R[0]: focal.append(dict(clip=cd.rstrip('/').split('/')[-1], true_W=T['F']/1080, est_W=R[0]['focal_W'], src=R[0].get('focal_src'), n=R[0].get('focal_n'), within15=bool(abs(R[0]['focal_W']/(T['F']/1080) - 1) <= 0.15)))
    for m in T['moves']:
        r = byw.get((m['start_f'], m['end_f'])); ok = r is not None and r.get('status') == 'ok'
        e = dict(clip=cd.rstrip('/').split('/')[-1], type=m['type'], a=m['start_f'], b=m['end_f'], length=m['length_f'], whip=bool(m['whip']), cut=m['cut'] is not None,
                 char_cover=m['cover']['char'], status=r.get('status') if r else 'missing')
        def chk(name, val, cond):
            e[name] = bool(cond) if ok else False; e[name + '_val'] = val
        tl = m['layers']
        fields_here = ['scale', 'roll', 'pan', 'tilt'] + [L + f for L in ('far', 'char', 'near') for f in ('.dx', '.dy', '.scale')] + ['ease']
        if not ok:
            for k in fields_here: e[k] = False
            if m['far_path'] >= 0.3: e['parallax'] = False
            if m['rank_scored']: e['ranking'] = False
            rows.append(e); continue
        chk('scale', [r['scale_ratio'], m['scale_ratio']], abs(r['scale_ratio']/m['scale_ratio'] - 1) <= 0.05)
        chk('roll', [r['roll'], m['roll']], abs(r['roll'] - m['roll']) <= 0.5)
        chk('pan', [r['pan'], m['pan']], abs(r['pan'] - m['pan']) <= 5)
        chk('tilt', [r['tilt'], m['tilt']], abs(r['tilt'] - m['tilt']) <= 5)
        for L in ('far', 'char', 'near'):
            g, t = r['layers'][L], tl[L]
            chk(L + '.dx', [g['dx'], t['dx']], abs(g['dx'] - t['dx']) <= 5); chk(L + '.dy', [g['dy'], t['dy']], abs(g['dy'] - t['dy']) <= 5)
            chk(L + '.scale', [g['scale'], t['scale']], abs(g['scale']/t['scale'] - 1) <= 0.05)
        tc = ease_class(m['far_profile']); chk('ease', [r.get('ease'), tc], r.get('ease') == tc)
        if m['far_path'] >= 0.3:
            ps = r.get('parallax_screen'); chk('parallax', [ps, m['parallax_screen']], ps is not None and abs(ps/m['parallax_screen'] - 1) <= 0.10)
        if m['rank_scored']:
            lm = lab['f%d' % (m['start_f'] - 1)]; good = True; det = {}
            for L, want in (('far', 1), ('char', 2), ('near', 3)):
                mem = r['members'][L]; mem = mem['pts'] if isinstance(mem, dict) else mem
                vals = [int(lm[min(int(y/4), lm.shape[0]-1), min(int(x/4), lm.shape[1]-1)]) for x, y in mem]
                vals = [v for v in vals if v in (1, 2, 3)]
                maj = max(set(vals), key=vals.count) if vals else None; det[L] = maj
                if maj != want and m['cover'][L] >= 0.03: good = False
            chk('ranking', det, good)
        rows.append(e)
MARK = {'scale', 'roll', 'pan', 'tilt', 'ranking', 'parallax'}
fields = ['scale', 'roll', 'pan', 'tilt', 'ranking', 'parallax'] + [L + f for L in ('far', 'char', 'near') for f in ('.dx', '.dy', '.scale')] + ['ease']
def rate(rs, f):
    v = [r[f] for r in rs if f in r]; return (len(v), int(sum(v)), round(100*sum(v)/len(v), 1) if v else None)
summ = {}
for f in fields:
    n, k, rt = rate(rows, f)
    summ[f] = dict(n=n, ok=k, rate=rt, mark=90, mark_source='definitions v6 section 7' if f in MARK else 'added (PREREG_camera_v6)', passed=bool(rt is not None and rt >= 90))
groups = {}
for name, sel in (('length<=150', lambda r: r['length'] <= 150), ('length>150', lambda r: r['length'] > 150), ('whip', lambda r: r['whip']), ('no whip', lambda r: not r['whip']),
                  ('cut', lambda r: r['cut']), ('no cut', lambda r: not r['cut'])):
    rs = [r for r in rows if sel(r)]; groups[name] = {f: rate(rs, f) for f in fields}
bytype = {t: {f: rate([r for r in rows if r['type'] == t], f) for f in fields} for t in sorted(set(r['type'] for r in rows))}
byclip = {c: {f: rate([r for r in rows if r['clip'] == c], f) for f in fields} for c in sorted(set(r['clip'] for r in rows))}
json.dump(dict(tool=tool, n_moves=len(rows), summary=summ, focal=focal, by_group=groups, by_type=bytype, by_clip=byclip, rows=rows), open(outp, 'w'), indent=1)
print(tool, len(rows), 'focal', [(f['clip'], round(f['true_W'], 3), f['est_W'], f['n']) for f in focal])
for f, s in summ.items(): print('  %-12s n=%3d ok=%3d rate=%5s pass=%s' % (f, s['n'], s['ok'], s['rate'], s['passed']))
