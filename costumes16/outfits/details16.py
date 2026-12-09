"""C16 details16 (DETAIL16=1): extra torso details + tie / bowtie templates from details_c16.json, merged into expressions.RICKOF
at DATA level (before any renderer), so cast.body, fabric16, shade16 and the view16 3/4 remap all see plain poly/line/dot details.
details_c16.json entry: {"src", "conf": TRACED|INFERRED, "drop": [detail indices to remove], "add": [details or templates],
"insert_after": kept-list index to insert at (else appended), "new": true + "base" for a new outfit id}. Templates (expanded here):
  {"stripes": {"clip": poly, "slope": dv/du, "spacing": dv, "w": w, "col": rgb, "v0": first v, "v1": last v}}  diagonal tie stripes,
      each line clipped to the convex tie blade
  {"bow": {"c": [u, v], "hw": half width (u), "hh": half height (v), "col": rgb, "knot": rgb, "ink": px}}  bowtie: two rounded lobes
      + a knot (Rick #19 23.8)
  {"strap": {"pts": [[u, v], ...], "w": u width, "col": rgb (default Rick ink 38,22,30)}}  crossbody / neck strap: a plain dark
      line drawn over the garment (Rick #19 t22 camera strap); u,v data, so view16 remaps it on 3/4 like any line
  {"tie": {"x": u centre, "top": v, "knot_h", "knot_w", "w_top", "w_bot", "tip": v, "col", "ink"}}  knot trapezoid + blade
Dec 7 2026 costume thread, audit/C16_GAP_RANK.md items 3 + 5."""
import json, os, copy

HERE = os.path.dirname(os.path.abspath(__file__))
JS = os.path.join(HERE, 'details_c16.json')


def _clip(p0, p1, poly):
    """clip segment p0-p1 to convex poly (Cyrus-Beck); returns [a, b] or None"""
    t0, t1 = 0.0, 1.0; dx, dy = p1[0] - p0[0], p1[1] - p0[1]; n = len(poly)
    cx = sum(q[0] for q in poly) / n; cy = sum(q[1] for q in poly) / n
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]; ex, ey = b[0] - a[0], b[1] - a[1]; nx, ny = -ey, ex
        if (cx - a[0]) * nx + (cy - a[1]) * ny < 0: nx, ny = -nx, -ny          # inward normal
        num = (p0[0] - a[0]) * nx + (p0[1] - a[1]) * ny; den = dx * nx + dy * ny
        if abs(den) < 1e-12:
            if num < 0: return None
            continue
        t = -num / den
        if den > 0: t0 = max(t0, t)
        else: t1 = min(t1, t)
        if t0 > t1: return None
    return [[p0[0] + dx * t0, p0[1] + dy * t0], [p0[0] + dx * t1, p0[1] + dy * t1]]


def _stripes(s):
    out = []; poly = s['clip']; us = [q[0] for q in poly]; u0, u1 = min(us) - 0.05, max(us) + 0.05; um = (u0 + u1) / 2
    v = s['v0']
    while v <= s['v1'] + 1e-9:
        seg = _clip([u0, v + s['slope'] * (u0 - um)], [u1, v + s['slope'] * (u1 - um)], poly)
        if seg: out.append({'line': seg, 'w': s.get('w', 0.012), 'col': list(s['col']), 'ink': False})
        v += s['spacing']
    return out


def _bow(b):
    (cu, cv), hw, hh = b['c'], b['hw'], b['hh']; ink = b.get('ink', 4); col = list(b['col'])
    out = []
    for sg in (-1, 1):
        k = 0.30 * hw   # knot half width
        lobe = [[cu + sg * k, cv - 0.45 * hh], [cu + sg * 0.55 * hw, cv - hh], [cu + sg * 0.92 * hw, cv - 0.9 * hh],
                [cu + sg * hw, cv], [cu + sg * 0.92 * hw, cv + 0.9 * hh], [cu + sg * 0.55 * hw, cv + hh], [cu + sg * k, cv + 0.45 * hh]]
        if sg < 0: lobe = lobe[::-1]
        out.append({'poly': lobe, 'fill': col, 'ink': ink, 'smooth': True})
    k = 0.30 * hw
    out.append({'poly': [[cu - k, cv - 0.55 * hh], [cu + k, cv - 0.55 * hh], [cu + k, cv + 0.55 * hh], [cu - k, cv + 0.55 * hh]],
                'fill': list(b.get('knot', col)), 'ink': ink, 'smooth': True})
    return out


def _tie(t):
    x, top = t['x'], t['top']; kh, kw = t['knot_h'], t['knot_w']; wt, wb, tip = t['w_top'], t['w_bot'], t['tip']
    col = list(t['col']); ink = t.get('ink', 4); vb = tip - 0.06
    knot = [[x - kw / 2, top], [x + kw / 2, top], [x + kw * 0.38, top + kh], [x - kw * 0.38, top + kh]]
    blade = [[x - wt / 2, top + kh + 0.01], [x + wt / 2, top + kh + 0.01], [x + wb / 2, vb], [x, tip], [x - wb / 2, vb]]
    return [{'poly': blade, 'fill': col, 'ink': ink, 'smooth': False}, {'poly': knot, 'fill': col, 'ink': ink, 'smooth': False}], blade


def expand_list(dets):
    out = []
    for d in dets:
        if 'stripes' in d: out += _stripes(d['stripes'])
        elif 'bow' in d: out += _bow(d['bow'])
        elif 'strap' in d:
            st = d['strap']; out.append({'line': st['pts'], 'w': st.get('w', 0.022), 'col': list(st.get('col', (38, 22, 30))), 'ink': False})
        elif 'tie' in d:
            parts, blade = _tie(d['tie']); out += parts
            st = d['tie'].get('stripes')
            if st: out += _stripes(dict(st, clip=blade))
        else: out.append(d)
    return out


def merged(ro, js=JS):
    """return a copy of rick_outfits dict `ro` with details_c16.json applied"""
    ro = copy.deepcopy(ro); D = json.load(open(js))
    for k, e in D.items():
        if k.startswith('_'): continue
        if e.get('new'):
            ro[k] = {'src': e['src'], 'base': e['base'], 'details': [], 'c16': e.get('c16', {})}
        if k not in ro: continue
        o = ro[k]; dets = [d for i, d in enumerate(o.get('details', [])) if i not in set(e.get('drop', []))]
        add = expand_list(e.get('add', [])); ia = e.get('insert_after')   # index in the kept list (after drops)
        o['details'] = dets + add if ia is None else dets[:ia + 1] + add + dets[ia + 1:]
        o['detail16'] = e.get('conf', 'TRACED') + ': ' + e['src']
    return ro


def apply(X, force=False):
    """X = expressions module. Patches X.RICKOF (loads it if still None)."""
    if not force and os.environ.get('DETAIL16') != '1': return False
    if X.RICKOF is None: X.RICKOF = json.load(open('/root/cc/src/rick_outfits.json'))
    X.RICKOF = merged(X.RICKOF); return True
