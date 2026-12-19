"""au_match.py - one-to-one onset matching within a tolerance (s); greedy by smallest |dt|."""
import numpy as np
def match(A, B, tol=2/30):
    pairs = sorted((abs(a-b), i, j) for i, a in enumerate(A) for j, b in enumerate(B) if abs(a-b) <= tol + 1e-9)
    ua, ub, m = set(), set(), []
    for d, i, j in pairs:
        if i in ua or j in ub: continue
        ua.add(i); ub.add(j); m.append((i, j))
    return m
def prf(ref, det, tol=2/30):
    m = match(ref, det, tol); tp = len(m); P = tp/len(det) if det else (1.0 if not ref else 0.0); R = tp/len(ref) if ref else (1.0 if not det else 0.0)
    F = 2*P*R/(P+R) if P+R else 0.0; return dict(n_ref=len(ref), n_det=len(det), tp=tp, P=round(P, 3), R=round(R, 3), F=round(F, 3)), m
