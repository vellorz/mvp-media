"""C16 choirman (Rick oldrail, #03) hair, hand-built (owner 05:20Z Dec 8: middle man's haircut "completely off").
Rick #03 t16.6 (3/4) shows the hair under the bowler: dark grey (74,72,78) with a lighter sheen toward the crown (118,114,122),
covering the side/back of the head from the brim down to ~0.45 HH, its lower edge JAGGED (short bristle zigzag). Front view (#03 t15.8)
shows none (the bowler covers it). Hatless here: a short dark cap whose forehead hairline sits ~0.20 HH under the head top and whose
sides drop to ~0.45 HH with Rick's jagged lower edge. Replaces the auto trace (grey cap + dark side patch = bowler brim + hair mixed).
Updates hair_c16.json in place (keeps glassesguy)."""
import json, math, os
CX, CY, R = 520, 578, 400
HAIR, HI = [74, 72, 78], [118, 114, 122]
def P(th, r=R): t = math.radians(th); return [round(CX + r * math.cos(t), 1), round(CY - r * math.sin(t), 1)]
def bez(a, c, b, n=8): return [[round((1-t)**2*a[0]+2*(1-t)*t*c[0]+t*t*b[0], 1), round((1-t)**2*a[1]+2*(1-t)*t*c[1]+t*t*b[1], 1)] for t in [i/n for i in range(n+1)]]
outer = [P(th, R + 10) for th in range(196, -17, -6)]          # just outside the outline, from left ear level over the top to right ear level
def jag(a, b, n, amp):   # Rick's bristle edge: alternating short points
    out = []
    for i in range(1, n):
        t = i / n; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
        out.append([round(x + (amp * 0.5 if i % 2 else 0), 1), round(y + (amp if i % 2 else -amp * 0.2), 1)])
    return out
rs, ls = P(-16, R - 6), P(196, R - 6)                          # side ends at ~0.45 HH under the top
rin, lin = [850, 430], [190, 430]                               # where the sides meet the hairline
cap = outer + jag(rs, rin, 7, 22) + [rin] + bez(rin, [520, 225], lin)[1:] + jag(lin, ls, 7, 22)
sheen = bez(P(140, R - 22), [520, 190], P(40, R - 22)) + bez(P(46, R - 48), [520, 222], P(134, R - 48))[1:]
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hair_c16.json')
d = json.load(open(p)) if os.path.exists(p) else {}
d['oldrail'] = {'src': 'Rick #03 t16.6 (3/4 hair under the bowler), t15.8 front: dark grey short cap, jagged sides; replaces auto trace',
                'top': [{'poly': cap, 'fill': HAIR, 'ink': 12}, {'poly': sheen, 'fill': HI, 'ink': 0}]}
json.dump(d, open(p, 'w'), indent=0); print('ok', list(d))
