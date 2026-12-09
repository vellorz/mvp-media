"""C16 body build per pilot kind, from the Rick source frame's torso width / head width (owner NO 20:32Z Dec 9 "bodies off").
cast.py WK: short = slim ~0.57 HW, tall = average ~0.65, round = stocky ~0.90. By-eye reads of each kind's Rick source (n=1 frame each, INFERRED):
fishwife #06 cateye slim (round -> short); organbuilder #03 railman average (round -> tall); grandma #06 greyglasses average (round -> tall);
postman = Rick police #13, torso ~0.9 HW (short -> round). The build must set the same 'body' in cast.json (it also moves the rig pivots, lib.GEO)."""
BODY16 = {'fishwife': 'short', 'organbuilder': 'tall', 'grandma': 'tall', 'postman': 'round'}
def apply(cast):
    for k, b in BODY16.items():
        if k in cast.C: cast.C[k]['body'] = b
