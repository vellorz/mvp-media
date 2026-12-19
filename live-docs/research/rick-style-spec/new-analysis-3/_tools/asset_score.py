#!/usr/bin/env python3
"""asset_score.py - shared agreement rules for asset physics, v4 s6 and v3 s8 (tolerances fixed in the definitions files).
cmp(field, a, b, total_len) -> True/False ; None = not comparable under that accounting (v3: one side missing -> one-sided)."""
import re, math
def norm_ease(e):
    if e is None: return None
    s = str(e).lower()
    if s.startswith('[uncertain]') or s.strip() == '': return 'n/a'
    for k in ('ease-in-out', 'ease-out', 'ease-in', 'linear', 'snap', 'n/a'):
        if s.startswith(k): return k
    if 'accelerat' in s or 'ballistic' in s: return 'ease-in'
    if 'sine' in s or 'float' in s or 'damped' in s: return 'ease-in-out'
    return 'other'
def norm_cls(c):
    if c is None: return None
    s = re.sub(r'\s*[\(:].*', '', str(c).lower()).strip()
    return 'other' if s.startswith('other') else s
def rel15(a, b): return abs(a-b) <= 0.15*max(abs(a), abs(b), 1e-9)
def num(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None
def compare(a, b, ver, length=None):
    """a, b: dicts with start_f,end_f,easing,class,travel_px,rot_deg_per_f,bounces,blur,loop_f,g_Hps2,overshoot,on_twos.
    returns {field: True/False/None}"""
    R = {}
    L = length if length is not None else ((a.get('end_f') or 0) - (a.get('start_f') or 0) + 1)
    t = 3 if ver == 'v4' else (1 if L <= 10 else 2)
    for f in ('start_f', 'end_f'):
        x, y = num(a.get(f)), num(b.get(f))
        R[f] = None if (x is None and y is None) else (False if (x is None or y is None) else abs(x-y) <= t)
    ea, eb = norm_ease(a.get('easing')), norm_ease(b.get('easing'))
    R['easing'] = None if (ea is None and eb is None) else (ea == eb if (ea and eb) else False)
    if ver == 'v3':
        ca, cb = norm_cls(a.get('class')), norm_cls(b.get('class'))
        R['class'] = None if (ca is None and cb is None) else (ca == cb if (ca and cb) else False)
        for f in ('overshoot', 'on_twos'):
            x, y = a.get(f), b.get(f)
            R[f] = None if (x is None and y is None) else (False if (x is None or y is None) else bool(x) == bool(y))
    for f in ('bounces',):
        x, y = num(a.get(f)), num(b.get(f))
        R[f] = None if (x is None and y is None) else (False if (x is None or y is None) else int(x) == int(y))
    x, y = a.get('blur'), b.get('blur')
    R['blur'] = None if (x is None and y is None) else (False if (x is None or y is None) else bool(x) == bool(y))
    for f, fn in (('rot_deg_per_f', rel15), ('travel_px', rel15), ('g_Hps2', rel15), ('loop_f', lambda p, q: abs(p-q) <= 1)):
        x, y = num(a.get(f)), num(b.get(f))
        if ver == 'v3' and f in ('travel_px', 'g_Hps2'): continue   # not v3 s8 fields
        if x is None and y is None: R[f] = None          # both: not present / cannot measure -> agree-by-absence, not counted
        elif x is None or y is None: R[f] = False if ver == 'v4' else None   # v3: one-sided (listed, not counted)
        else: R[f] = bool(fn(abs(x) if f == 'rot_deg_per_f' else x, abs(y) if f == 'rot_deg_per_f' else y))
    return R
