"""C16 hand-built side hair for the 3D-hat kinds (owner NO 20:32Z Dec 9: "bodies, costumes and hair off").
tophat (#23 t48.8 close-up): dark brown curly tufts (69,47,37) both sides from just under the brim to ~0.40 HH, sitting ON the outline
  (mostly outside), 3 points + a curl at the bottom; replaces the 4-point rectangles of the auto trace.
capboy (#24 t20/t21): dark brown bob (64,42,36) both sides from under the cap to ~eye level (left lower than right), ~0.06 HW outside the
  outline; replaces the auto trace (cap pieces + one brown flap). Read by hat3d_rick.strip (HANDHAIR) for these rick ids only."""
import json, math, os
CX, CY, R = 520, 578, 404
def P(th, r): t = math.radians(th); return [round(CX + r * math.cos(t), 1), round(CY - r * math.sin(t), 1)]
def side(a0, a1, out, inn, pts=0, amp=0, step=3):
    sgn = 1 if a1 > a0 else -1
    A = list(range(a0, a1 + sgn, sgn * step)); n = len(A)
    outer = []
    for i, a in enumerate(A):
        bump = amp * (1 if pts and (i * pts * 2 // max(1, n - 1)) % 2 else 0)
        outer.append(P(a, R + out * math.sin(math.pi * min(1, (i + 1) / n * 1.15)) + bump))
    inner = [P(a, R - inn) for a in A[::-1]]
    return outer + inner
H23, H24 = [92, 62, 46], [96, 64, 48]
d = {}
d['tophat'] = {'src': 'Rick #23 t48.8 close-up: curly brown tufts under the brim', 'top': [
    {'poly': side(158, 198, 44, 26, pts=3, amp=16), 'fill': H23, 'ink': 9},
    {'poly': side(22, -18, 44, 26, pts=3, amp=16), 'fill': H23, 'ink': 9}]}
d['capboy'] = {'src': 'Rick #24 t20/t21: brown bob both sides under the cap', 'top': [
    {'poly': side(148, 206, 72, 30, pts=2, amp=12), 'fill': H24, 'ink': 9},
    {'poly': side(32, -14, 58, 26, pts=2, amp=12), 'fill': H24, 'ink': 9}]}
d['railman'] = {'src': 'Rick #03 t55.5: brown hair both sides under the striped cap', 'top': [
    {'poly': side(150, 200, 50, 28, pts=2, amp=10), 'fill': [110, 76, 52], 'ink': 9},
    {'poly': side(30, -20, 50, 28, pts=2, amp=10), 'fill': [110, 76, 52], 'ink': 9}]}
p = '/home/user/r31/costumes16/hats/hair_hat16.json'
json.dump(d, open(p, 'w')); print('ok', p)
