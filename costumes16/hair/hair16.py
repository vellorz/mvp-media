"""C16 hair on 3/4 (owner 21:49Z pin on the fishwife deadpan@R2: "hair slide off, fix this"). HAIR16=1. apply(cast) wraps cast.head().
cast.head() slides the traced hair pieces (rick_outfit 'top') by TD//2 with the face on a turn. A hair CAP's outline is the skull, so
the slide pushes it past the head outline on the turned side and opens a gap on the other (it "slides off"). Rick's 3/4 heads keep the
hair cap on the skull; only small pieces (bun, parting, fringe ends) drift a little toward the turn. So: hair pieces (fill within 40 of
c['hair'] or brown/black/grey/blond hair hues when c has no 'hair') take a residual slide: the largest piece (cap) 0, smaller pieces
TD//6. Hats in 'top' keep the old TD//2 slide (approved Rick #24 trucker look)."""
import os


def _is_hair(c, fill):
    if not any(c.get(k) for k in ('hat3d', 'hat', 'hatcard', 'hats')): return True   # no hat on this character: every 'top' piece is hair
    h = c.get('hair')
    if h: return sum(abs(a - b) for a, b in zip(fill[:3], h[:3])) < 60
    return True


def apply(cast, force=False):
    if getattr(cast, '_HAIR16', False): return
    if not force and os.environ.get('HAIR16') != '1': return
    orig = cast.head; X = cast.X

    import json as _j
    _ovp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hair_c16.json')
    OV = _j.load(open(_ovp)) if os.path.exists(_ovp) else {}

    def head(name, fk):
        c = cast.C[name]; of = X.rick_outfit(c); rc = X.rick_char(c)
        ov = OV.get(c.get('rick') or '')
        if ov and of is not None and not ov.get('_on'):   # hand-built Rick hair replaces the auto trace (teen #13 ragged trace)
            so, sr = of.get('top'), (rc or {}).get('top')
            of['top'] = ov['top']; ov['_on'] = 1
            if rc is not None: rc['top'] = []
            try: return head(name, fk)
            finally:
                ov['_on'] = 0
                if so is None: of.pop('top', None)
                else: of['top'] = so
                if rc is not None: rc['top'] = sr if sr is not None else []
        top = [(p, 'poly') for p in ((of or {}).get('top') or [])] + [(p, 'pts') for p in ((rc or {}).get('top') or [])]
        if not top or c.get('hatcard'): return orig(name, fk)
        # C16 full-cast audit (teen / glassesguy): the auto trace keeps background specks (lavender wall, near-white) as 'top'
        # pieces. On a hatless head every 'top' piece is hair, and hair is never bluish (B > G) or near-white: drop those.
        junk = [] if not _is_hair(c, (0, 0, 0)) or any(c.get(k) for k in ('hat3d', 'hat', 'hats')) else \
            [p for p, k in top if isinstance(p.get('fill'), list) and (p['fill'][2] - max(p['fill'][:2]) > 15 or min(p['fill'][:3]) > 200)
             and not (c.get('hair') and sum(abs(a - b) for a, b in zip(p['fill'][:3], c['hair'][:3])) < 100)]   # keep grey/white hair (grandma)
        if junk:   # v3 (23:55Z): only SMALL pieces are specks; a big cream/grey/white piece is a hat crown or grey hair (guestM top hat)
            _ar = lambda P: abs(sum(P[i][0] * P[i - 1][1] - P[i - 1][0] * P[i][1] for i in range(len(P)))) / 2
            _pp = lambda p: p.get('poly') or p.get('pts') or []
            big = max(_ar(_pp(p)) for p, k in top)
            junk = [p for p in junk if _ar(_pp(p)) < 0.04 * big]
        if junk:
            lists = [L for L in ((of or {}).get('top'), (rc or {}).get('top')) if L]
            saved_l = [(L, list(L)) for L in lists]
            for L in lists: L[:] = [p for p in L if not any(p is j for j in junk)]
            try: return head(name, fk)
            finally:
                for L, S in saved_l: L[:] = S
        ex = c['faces'][fk][3] if fk in c['faces'] and len(c['faces'][fk]) > 3 else ''
        TD = X.turn_dx(c, ex)
        if not TD: return orig(name, fk)
        hair = [(p, k) for p, k in top if p.get('fill') and (p['fill'] == 'K' or _is_hair(c, p['fill']))]
        if not hair: return orig(name, fk)
        area = lambda P: abs(sum(P[i][0] * P[i - 1][1] - P[i - 1][0] * P[i][1] for i in range(len(P)))) / 2
        cap = max(hair, key=lambda pk: area(pk[0][pk[1]]))[0]
        saved = [(p, k, p[k]) for p, k in hair]
        try:
            for p, k in hair:
                keep = 0 if p is cap else TD // 6
                d = keep - TD // 2
                p[k] = [(q[0] + d, q[1]) for q in p[k]]
            return orig(name, fk)
        finally:
            for p, k, P in saved: p[k] = P
    cast.head = head; cast._HAIR16 = True
