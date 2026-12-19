#!/usr/bin/env python3
"""char_agree.py - agreement accounting (v3 and v4) and the clone sheet for the characters track.

Comparisons
  1. A vs A2 on the script-selected frames (frame1), every item with a measurement.
  2. A frame1 vs A frame2 (same method, second selected frame of the same shot) - stability.
  3. at the first measurer's measure_frame (comparable frame): A vs first measurer (merged.json),
     A vs second measurer (measurerB_motion.json), A2 vs first, A2 vs second, first vs second.
  4. B (blind crops) vs A, if measurerB_characters.json exists.
Tolerances: PREREGISTRATION.md (v3 as motion_agree.py; v4 strict line used for status, literal printed).
"""
import json, sys, os, math
import numpy as np
from collections import defaultdict, Counter

sys.path.insert(0, '/root/work/tools4')
import chartools as ct

SCR = '/root/work/scratch_characters/'
OUT = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/characters/'
FIELDS = ['H_px', 'head_aspect', 'torso_h_H', 'torso_w_H', 'leg_len_H', 'total_h_H', 'arm_thick_px', 'leg_thick_px', 'hand_pct_H',
          'foot_pct_H', 'eye_size_pct_H', 'eye_spacing_pct_H', 'eye_shape', 'outline_lit_px', 'outline_shaded_px', 'arm_class', 'leg_class']
RATIO = ['torso_h_H', 'torso_w_H', 'leg_len_H', 'total_h_H']
PCT = ['hand_pct_H', 'foot_pct_H', 'eye_size_pct_H', 'eye_spacing_pct_H']
CLS = ['arm_class', 'leg_class', 'eye_shape']


def tol(f, a, b, Href, mode):
    """mode: v3, v4 (strict, used for status), v4lit (literal)"""
    if f == 'H_px':
        return abs(a - b) <= (max(2, 0.03 * max(a, b)) if mode == 'v3' else 0.10 * max(a, b))
    if f == 'head_aspect':
        return abs(a - b) <= (0.08 if mode == 'v3' else max(0.08, 0.10 * max(a, b)))
    if f in RATIO:
        return abs(a - b) <= (0.08 if mode == 'v3' else max(0.08, 0.10 * max(a, b)))
    if f in ('arm_thick_px', 'leg_thick_px'):
        if mode == 'v3':
            return abs(a - b) <= 1.5
        if mode == 'v4lit':
            return abs(a - b) <= max(0.10 * max(a, b), 0.08 * Href)
        return abs(a - b) <= max(1.5, 0.10 * max(a, b))
    if f in PCT:
        if mode == 'v3':
            return abs(a - b) <= 3.0
        if mode == 'v4lit':
            return abs(a - b) <= max(8.0, 0.10 * max(a, b))
        return abs(a - b) <= max(3.0, 0.10 * max(a, b))
    if f in ('outline_lit_px', 'outline_shaded_px'):
        return abs(a - b) <= (1.5 if mode == 'v3' else max(1.5, 0.25 * max(a, b)))
    if f in CLS:
        return a == b
    raise KeyError(f)


def classes(r):
    r = dict(r)
    for k in ('arm', 'leg'):
        c = [x for x in (r.get(k + '_class_frame') or []) if x]
        r[k + '_class'] = None if not c else ('jointed 2-segment' if 'jointed 2-segment' in c else ('curved noodle' if 'curved noodle' in c else 'rigid card'))
    return r


def from_first(c):
    return dict(H_px=c.get('H_px') or None, head_aspect=c.get('head_aspect'), torso_h_H=c.get('torso_h_H'), torso_w_H=c.get('torso_w_H'),
                leg_len_H=c.get('leg_len_H'), total_h_H=c.get('total_h_H'), arm_thick_px=c.get('arm_thick_px'), hand_pct_H=c.get('hand_pct_H'),
                foot_pct_H=c.get('foot_pct_H'), eye_size_pct_H=c.get('eye_size_pct_H'), eye_spacing_pct_H=c.get('eye_spacing_pct_H'),
                outline_lit_px=c.get('outline_px'), outline_shaded_px=c.get('outline_px_shaded'),
                arm_class=c.get('arm_class'), leg_class=c.get('leg_class'))


class Acc:
    def __init__(self):
        self.d = defaultdict(lambda: dict(n=0, v3=0, v4=0, v4lit=0, one_sided=0, both_null=0, miss=[]))

    def add(self, f, a, b, Href, ident):
        s = self.d[f]
        if a is None and b is None:
            s['both_null'] += 1; return
        s['n'] += 1
        if a is None or b is None:
            s['one_sided'] += 1; s['miss'].append((ident, a, b)); return
        ok = {m: tol(f, a, b, Href, m) for m in ('v3', 'v4', 'v4lit')}
        for m in ok:
            s[m] += int(bool(ok[m]))
        if not ok['v4']:
            s['miss'].append((ident, a, b))

    def table(self):
        out = {}
        for f in FIELDS:
            if f not in self.d:
                continue
            s = self.d[f]
            n = s['n']
            out[f] = dict(n=n, agree_v3=s['v3'], agree_v4=s['v4'], rate_v3=round(100 * s['v3'] / n, 1) if n else None,
                          rate_v4=round(100 * s['v4'] / n, 1) if n else None, rate_v4_literal=round(100 * s['v4lit'] / n, 1) if n else None,
                          one_sided=s['one_sided'], both_null=s['both_null'], misses=s['miss'][:40])
        tot = [sum(self.d[f][k] for f in self.d) for k in ('n', 'v3', 'v4')]
        out['_all'] = dict(n=tot[0], agree_v3=tot[1], agree_v4=tot[2], rate_v3=round(100 * tot[1] / tot[0], 1) if tot[0] else None,
                           rate_v4=round(100 * tot[2] / tot[0], 1) if tot[0] else None)
        return out


def status(rate, n):
    if rate is None:
        return 'n/a'
    if rate >= 99 and n >= 20:
        return 'rule'
    if rate >= 75:
        return 'guidance'
    return 'uncertain'


def main():
    M = json.load(open(SCR + 'measure_AA2.json'))
    MF = json.load(open(SCR + 'measure_mf.json')) if os.path.exists(SCR + 'measure_mf.json') else []
    first, second = {}, {}
    for v in ct.VIDS:
        d = json.load(open(ct.NA2 + v + '/merged.json'))
        for i, c in enumerate(d['characters']):
            first[(v, i)] = c
        b = json.load(open(ct.NA2 + v + '/measurerB_motion.json'))
        for c in b['characters']:
            second[(v, c['id'])] = c
    known = {m: json.load(open(SCR + 'known_%s.json' % m))['summary'] for m in ('A', 'A2')}
    res = {}
    # 1 + 2
    AvA2, A12 = Acc(), Acc()
    AvA2_dist = Acc()
    AvA2_conf = Acc()
    seen = set()
    for r in M:
        if not r['frames']:
            continue
        f1 = r['frames'][0]
        a, a2 = classes(f1['A']), classes(f1['A2'])
        if a.get('status') != 'ok' and a2.get('status') != 'ok':
            continue
        Href = np.mean([x for x in (a.get('H_px'), a2.get('H_px')) if x]) if (a.get('H_px') or a2.get('H_px')) else 100
        key = (r['video'], f1['frame'], tuple(f1['box']))
        for f in FIELDS:
            AvA2.add(f, a.get(f), a2.get(f), Href, '%s#%d f%d' % (r['video'][:2], r['id'], f1['frame']))
            if key not in seen:
                AvA2_dist.add(f, a.get(f), a2.get(f), Href, '%s#%d f%d' % (r['video'][:2], r['id'], f1['frame']))
                if a.get('eye_spacing_pct_H') is not None or a2.get('eye_spacing_pct_H') is not None:
                    AvA2_conf.add(f, a.get(f), a2.get(f), Href, '%s#%d f%d' % (r['video'][:2], r['id'], f1['frame']))
        seen.add(key)
        if len(r['frames']) > 1:
            b_ = classes(r['frames'][1]['A'])
            for f in FIELDS:
                if f == 'H_px':
                    continue  # head size changes with the camera between frames
                A12.add(f, a.get(f), b_.get(f), Href, '%s#%d' % (r['video'][:2], r['id']))
    res['A_vs_A2_selected_frames_all_items'] = AvA2.table()
    res['A_vs_A2_selected_frames_distinct_heads'] = AvA2_dist.table()
    res['A_vs_A2_selected_distinct_heads_confirmed_by_eyes'] = AvA2_conf.table()
    res['A_frame1_vs_A_frame2'] = A12.table()
    # 3 at measure_frame
    accs = {k: Acc() for k in ('A_vs_first', 'A_vs_second', 'A2_vs_first', 'A2_vs_second', 'first_vs_second', 'A_vs_A2_at_measure_frame',
                               'A_vs_first_identity_ok', 'A_vs_second_identity_ok', 'first_vs_second_same_items')}
    for r in MF:
        key = (r['video'], r['id'])
        F = from_first(first[key]) if key in first else None
        S2 = from_first(second[key]) if key in second else None
        ident = '%s#%d f%s' % (r['video'][:2], r['id'], r.get('measure_frame'))
        if r.get('status') == 'ok':
            a, a2 = classes(r['A']), classes(r['A2'])
            for f in FIELDS:
                Href = a.get('H_px') or (F or {}).get('H_px') or 100
                if F is not None and f in F:
                    accs['A_vs_first'].add(f, a.get(f), F.get(f), Href, ident)
                    accs['A2_vs_first'].add(f, a2.get(f), F.get(f), Href, ident)
                    if r.get('identity_ok'):
                        accs['A_vs_first_identity_ok'].add(f, a.get(f), F.get(f), Href, ident)
                if S2 is not None and f in S2:
                    accs['A_vs_second'].add(f, a.get(f), S2.get(f), Href, ident)
                    accs['A2_vs_second'].add(f, a2.get(f), S2.get(f), Href, ident)
                    if r.get('identity_ok'):
                        accs['A_vs_second_identity_ok'].add(f, a.get(f), S2.get(f), Href, ident)
                    if F is not None and f in F:
                        accs['first_vs_second_same_items'].add(f, F.get(f), S2.get(f), Href, ident)
                accs['A_vs_A2_at_measure_frame'].add(f, a.get(f), a2.get(f), Href, ident)
        else:
            # item the pixel tools could not take at the measure frame: counts as one-sided where a measurer has a value
            for f in FIELDS:
                if F is not None and f in F:
                    accs['A_vs_first'].add(f, None, F.get(f), 100, ident + ' (' + r.get('status', '') + ')')
                if S2 is not None and f in S2:
                    accs['A_vs_second'].add(f, None, S2.get(f), 100, ident + ' (' + r.get('status', '') + ')')
        if F is not None and S2 is not None:
            for f in FIELDS:
                if f in F and f in S2:
                    Href = F.get('H_px') or S2.get('H_px') or 100
                    accs['first_vs_second'].add(f, F.get(f), S2.get(f), Href, ident)
    for k, a in accs.items():
        res[k] = a.table()
    # 4 Method B
    if os.path.exists(SCR + 'measurerB_characters.json'):
        res.update(method_b(M))
    res['known_answer'] = {m: {f: dict(rate=s['rate'], n=s['n'], gate=s['gate_pass'], med_err=s['med_err'], p90_abs_err=s['p90_abs_err'])
                               for f, s in known[m].items()} for m in known}
    json.dump(res, open(SCR + 'agreement_characters.json', 'w'), indent=1, default=float)
    sheet = clone_sheet(M, known, res)
    json.dump(sheet, open(SCR + 'clone_sheet.json', 'w'), indent=1, default=float)
    return res, sheet


def b_fields(b):
    try:
        Hh = b['fill_right_x'] - b['fill_left_x']
    except Exception:
        return {}
    if not Hh or Hh <= 0:
        return {}
    g = lambda k: b.get(k)
    o = dict(H_px=Hh, head_aspect=(g('fill_bottom_y') - g('fill_top_y')) / Hh if g('fill_bottom_y') and g('fill_top_y') else None)
    o['torso_h_H'] = (g('torso_bottom_y') - g('fill_bottom_y')) / Hh if g('torso_bottom_y') and g('fill_bottom_y') else None
    o['torso_w_H'] = (g('torso_right_x') - g('torso_left_x')) / Hh if g('torso_right_x') and g('torso_left_x') else None
    o['leg_len_H'] = (g('sole_y') - g('torso_bottom_y')) / Hh if g('sole_y') and g('torso_bottom_y') else None
    o['total_h_H'] = (g('sole_y') - g('fill_top_y')) / Hh if g('sole_y') and g('fill_top_y') else None
    o['arm_thick_px'] = g('arm_thick_px'); o['leg_thick_px'] = g('leg_thick_px')
    o['hand_pct_H'] = 100 * g('hand_w_px') / Hh if g('hand_w_px') else None
    o['foot_pct_H'] = 100 * g('foot_w_px') / Hh if g('foot_w_px') else None
    o['eye_size_pct_H'] = 100 * g('eye_h_px') / Hh if g('eye_h_px') else None
    o['eye_spacing_pct_H'] = 100 * abs(g('eye_right_cx') - g('eye_left_cx')) / Hh if g('eye_right_cx') and g('eye_left_cx') else None
    ol = [x for x in (g('outline_left_px'), g('outline_right_px')) if x is not None]
    o['outline_lit_px'] = min(ol) if len(ol) == 2 else None
    o['outline_shaded_px'] = max(ol) if len(ol) == 2 else None
    o['eye_shape'] = g('eye_shape'); o['arm_class'] = g('arm_class'); o['leg_class'] = g('leg_class')
    if o['arm_class'] == 'hidden':
        o['arm_class'] = None
    if o['leg_class'] == 'hidden':
        o['leg_class'] = None
    return o


def method_b(M):
    B = json.load(open(SCR + 'measurerB_characters.json'))['items']
    bi = {(x['item_key'], int(x['frame'])): x for x in B}
    accA, accA2 = Acc(), Acc()
    for r in M:
        for fr in r['frames']:
            k = ('%s#%d' % (r['video'], r['id']), fr['frame'])
            if k not in bi:
                continue
            bf = b_fields(bi[k])
            a, a2 = classes(fr['A']), classes(fr['A2'])
            for f in FIELDS:
                Href = a.get('H_px') or bf.get('H_px') or 100
                accA.add(f, a.get(f), bf.get(f), Href, '%s f%d' % k)
                accA2.add(f, a2.get(f), bf.get(f), Href, '%s f%d' % k)
    return {'A_vs_B': accA.table(), 'A2_vs_B': accA2.table()}


def hexc(rgb):
    return '#%02x%02x%02x' % tuple(int(v) for v in rgb)


def clone_sheet(M, known, res):
    rows = []
    seen = set()
    for r in M:
        if not r['frames']:
            continue
        f1 = r['frames'][0]
        key = (r['video'], f1['frame'], tuple(f1['box']))
        if key in seen:
            continue
        seen.add(key)
        a, a2 = classes(f1['A']), classes(f1['A2'])
        if a.get('status') != 'ok':
            continue
        rows.append(dict(video=r['video'], item=r['id'], frame=f1['frame'], sel=r['status'], A=a, A2=a2))
    ag = res['A_vs_A2_selected_frames_distinct_heads']
    sheet = dict(n_distinct_heads=len(rows), fields={}, per_video={}, notes=[])
    numf = [f for f in FIELDS if f not in CLS]
    for f in FIELDS:
        gateA = known['A'][f]['gate_pass']; gateA2 = known['A2'][f]['gate_pass']
        src = 'A' if gateA else ('A2' if gateA2 else 'A (failed known-answer gate)')
        m = 'A' if src.startswith('A ') or src == 'A' else 'A2'
        vals = [x[m].get(f) for x in rows if x[m].get(f) is not None]
        if f == 'H_px':
            vals = [100.0 * v / 1080 for v in vals]
        e = dict(source=src, known_answer_rate_A=known['A'][f]['rate'], known_answer_rate_A2=known['A2'][f]['rate'], n=len(vals))
        if f in CLS:
            e['counts'] = dict(Counter(vals))
        elif vals:
            e.update(median=round(float(np.median(vals)), 3), p10=round(float(np.percentile(vals, 10)), 3), p90=round(float(np.percentile(vals, 90)), 3))
        t = ag.get(f, {})
        e['agreement_A_vs_A2_v4'] = t.get('rate_v4'); e['agreement_A_vs_A2_v3'] = t.get('rate_v3'); e['agreement_n'] = t.get('n')
        st = status(t.get('rate_v4'), t.get('n') or 0)
        if not (gateA or gateA2):
            st = 'uncertain (no method passed the known-answer gate)'
        e['status'] = st
        if f == 'H_px':
            e['unit'] = 'head fill width in % of frame width'
        sheet['fields'][f] = e
    # head size by shot type (selection status = proxy for framing) and by H bins
    hs = defaultdict(list)
    for x in rows:
        hs[x['sel']].append(100.0 * x['A']['H_px'] / 1080)
    sheet['head_width_pctW_by_framing'] = {k: dict(n=len(v), median=round(float(np.median(v)), 2), p10=round(float(np.percentile(v, 10)), 2),
                                                   p90=round(float(np.percentile(v, 90)), 2)) for k, v in hs.items()}
    # per video medians
    for v in ct.VIDS:
        rv = [x for x in rows if x['video'] == v]
        pv = {}
        for f in numf:
            vals = [x['A'].get(f) for x in rv if x['A'].get(f) is not None]
            if f == 'H_px':
                vals = [100.0 * q / 1080 for q in vals]
            pv[f] = dict(n=len(vals), median=round(float(np.median(vals)), 3) if vals else None)
        for f in CLS:
            pv[f] = dict(Counter(x['A'].get(f) for x in rv if x['A'].get(f)))
        sheet['per_video'][v] = pv
    # colours
    heads = [x['A'].get('head_color') for x in rows if x['A'].get('head_color')]
    outl = [x['A'].get('outline_color') for x in rows if x['A'].get('outline_color')]
    tors = [x['A'].get('torso_color') for x in rows if x['A'].get('torso_color')]
    sheet['colours'] = dict(head_median=hexc(np.median(heads, 0)) if heads else None,
                            head_p10_luma=round(float(np.percentile([0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2] for c in heads], 10)), 1) if heads else None,
                            head_all=[hexc(c) for c in heads], outline_median=hexc(np.median(outl, 0)) if outl else None,
                            outline_all=[hexc(c) for c in outl], torso_all=[hexc(c) for c in tors], n_head=len(heads), n_torso=len(tors))
    # eye row
    er = [x['A'].get('eye_row_pct_head') for x in rows if x['A'].get('eye_row_pct_head') is not None]
    if er:
        sheet['eye_centre_above_chin_pct_head_height'] = dict(n=len(er), median=round(float(np.median(er)), 1), p10=round(float(np.percentile(er, 10)), 1),
                                                              p90=round(float(np.percentile(er, 90)), 1))
    return sheet


if __name__ == '__main__':
    res, sheet = main()
    for k in res:
        if k == 'known_answer':
            continue
        print('==', k, res[k].get('_all'))
        for f in FIELDS:
            if f in res[k]:
                t = res[k][f]
                print('   %-18s n %3d v3 %5s v4 %5s v4lit %5s one-sided %d' % (f, t['n'], t['rate_v3'], t['rate_v4'], t['rate_v4_literal'], t['one_sided']))
