"""C16 re-measured Rick outfit details for guestM (#23 'tophat') and boyF (#24 'capboy'); owner NO 20:32Z Dec 9 ("costumes lack
direct copying of Rick"). u,v = 0..1 across Rick's torso box (cast.py maps v=0 to the collar line). Measured on full-res frames:
tophat #23 t48.8 torso box x464-727 y1191-1627 (263x436 px): buttons 2x3 at u .32/.68, v .445/.61/.79, r .068 (ours was .033) with a
  white glint; big red rose r .16 at (.76,.13) with dark petal spiral + two green leaves; lapel V meeting at (.43,.33); placket u .43;
  grey chest-pocket welt and two hip-pocket flaps.
capboy #24 t20 (front, sitting): teal (28,168,157) shirt, dark teal V collar points, white buttons on a placket at u .48 (v .10/.32/
  .54/.78, r .04), chest pocket on his left (u .58-.82, v .16-.40) with a flap, white button, a blue + a white pen; no red tag."""
import json, os
K = [40, 26, 30]; GR = [168, 150, 134]
def L(a, b, col=K, w=0.012, ink=False): return {'line': [a, b] if not isinstance(b[0], list) else [a] + b, 'w': w, 'col': col, 'ink': ink}
def dot(u, v, r, fill, ink=6): return {'dot': [u, v], 'r': r, 'fill': fill, 'ink': ink}
def poly(pts, fill, ink=5): return {'poly': pts, 'fill': fill, 'ink': ink}
t = []
t += [{'line': [[0.20, 0.0], [0.43, 0.33]], 'w': 0.012, 'col': K, 'ink': False}, {'line': [[0.80, 0.0], [0.43, 0.33]], 'w': 0.012, 'col': K, 'ink': False}]
t += [{'line': [[0.43, 0.33], [0.43, 1.0]], 'w': 0.012, 'col': K, 'ink': False}]
t += [{'line': [[0.10, 0.215], [0.26, 0.215]], 'w': 0.010, 'col': GR, 'ink': False}]
for u0 in (0.08, 0.80): t += [{'line': [[u0, 0.85], [u0, 0.93], [u0 + 0.14, 0.93], [u0 + 0.14, 0.85]], 'w': 0.009, 'col': GR, 'ink': False}]
t += [{'line': [[0.05, 0.40], [0.05, 0.99]], 'w': 0.008, 'col': GR, 'ink': False}, {'line': [[0.95, 0.40], [0.95, 0.99]], 'w': 0.008, 'col': GR, 'ink': False}]
for v in (0.445, 0.61, 0.79):
    for u in (0.32, 0.68): t += [dot(u, v, 0.068, [26, 22, 26], 6), dot(u - 0.022, v - 0.022, 0.016, [235, 235, 240], 0)]
t += [poly([[0.62, 0.20], [0.50, 0.26], [0.60, 0.31]], [60, 150, 50]), poly([[0.90, 0.20], [1.02, 0.26], [0.92, 0.31]], [60, 150, 50])]
t += [dot(0.76, 0.13, 0.16, [212, 32, 46], 7)]
t += [{'line': [[0.76, 0.13], [0.80, 0.10], [0.79, 0.16], [0.71, 0.15], [0.72, 0.07], [0.82, 0.06], [0.86, 0.14]], 'w': 0.012, 'col': [140, 14, 28], 'ink': False}]
c = []
TE, TD, WH = [28, 168, 157], [14, 92, 96], [236, 240, 238]
c += [{'line': [[0.48, 0.04], [0.48, 1.0]], 'w': 0.012, 'col': [16, 100, 100], 'ink': False}]
c += [poly([[0.26, -0.02], [0.47, 0.0], [0.40, 0.14]], TD, 5), poly([[0.53, 0.0], [0.74, -0.02], [0.60, 0.14]], TD, 5)]
for v in (0.10, 0.32, 0.54, 0.78): c += [dot(0.48, v, 0.04, WH, 5)]
c += [poly([[0.63, 0.07], [0.67, 0.07], [0.67, 0.20], [0.63, 0.20]], [60, 96, 210], 4), poly([[0.71, 0.09], [0.75, 0.09], [0.75, 0.20], [0.71, 0.20]], WH, 4)]
c += [poly([[0.58, 0.16], [0.82, 0.16], [0.82, 0.40], [0.58, 0.40]], [24, 150, 142], 5), {'line': [[0.58, 0.22], [0.82, 0.22]], 'w': 0.010, 'col': [16, 100, 100], 'ink': False}, dot(0.70, 0.25, 0.025, WH, 4)]
d = {'tophat': {'src': '#23 t48.8 re-measure', 'base': [249, 236, 220], 'details': t, 'fhfill': [104, 70, 46], 'cast': {'fh16': 'spiral_handlebar_tycoon', 'coat': [249, 236, 220], 'legs': [30, 24, 28], 'hair': [92, 62, 46], 'fhaircol': [112, 74, 48]}},
     'capboy': {'src': '#24 t20 re-measure', 'base': TE, 'details': c, 'cast': {'coat': TE, 'legs': [30, 24, 28], 'hair': [96, 64, 48]}}}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outfit_hat16.json'); json.dump(d, open(p, 'w')); print('ok')
