"""C16 teen (Rick glassesguy, #13) hair, hand-built from Rick #13 t47.8/t49.5 close-ups (c_round13*.png):
brown cap (153,80,30) over the crown, lower edge ~0.19 HH under the head top, plus 4 hooked spikes on the crown bending to screen-right
(rise ~0.13-0.17 HW), one lighter streak (205,130,62). Our 1024 head space: head circle centre (520,578) r 408 (fit of the brownbob cap).
Replaces the auto trace (ragged edge, black spike, background specks). Output hair_c16.json {rick_id: {"top": [...]}}."""
import json, math, os
CX, CY, R = 520, 578, 400
HAIR, HI = [153, 80, 30], [205, 130, 62]
def P(th, r=R): t = math.radians(th); return [round(CX + r * math.cos(t), 1), round(CY - r * math.sin(t), 1)]
def bez(a, c, b, n=8): return [[round((1-t)**2*a[0]+2*(1-t)*t*c[0]+t*t*b[0], 1), round((1-t)**2*a[1]+2*(1-t)*t*c[1]+t*t*b[1], 1)] for t in [i/n for i in range(n+1)]]
cap = [P(th, R + 10) for th in range(166, 13, -6)]                      # outer: just outside the head outline
cap += bez([906, 470], [760, 285], [520, 300])[1:] + bez([520, 300], [250, 285], [128, 478])[1:]   # inner edge, slight side part dip
spikes = []
for th, h, lean in ((134, 150, 95), (116, 185, 105), (98, 175, 100), (80, 150, 85), (64, 110, 70)):   # thin sickle hooks (Rick #13 close-up)
    b1, b2 = P(th + 4.5, R - 25), P(th - 4.5, R - 25)
    tip = [b1[0] + lean, b1[1] - h]
    left = bez(b1, [b1[0] - 30, b1[1] - h * 1.05], tip, 10)
    right = bez(tip, [b2[0] - 12, b2[1] - h * 0.62], b2, 10)[1:]
    spikes.append({'poly': left + right, 'fill': HAIR, 'ink': 9})
streak = bez(P(150, R - 30), [430, 250], [640, 255]) + bez([640, 268], [430, 266], P(150, R - 46))[1:]
out = {'glassesguy': {'src': 'Rick #13 t47.8/t49.5 (c_round13.png, c_round13s.png): cap + 4 hooked crown spikes; replaces auto trace',
                      'top': spikes + [{'poly': cap, 'fill': HAIR, 'ink': 12}, {'poly': streak, 'fill': HI, 'ink': 0}]}}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hair_c16.json'), 'w'), indent=0)
print('ok', len(cap), [len(s['poly']) for s in spikes])
