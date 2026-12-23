"""camera plan of the Beethoven film. ORBIT = degrees the lens stands off the wall's straight view (plus = from the right)"""
from camplan import table
ORBIT = dict(p01a=10, p01b=16, p02a=14, p02b=-20, p03=-20, p04a=-12, p04b=-16, p05=-8, p06a=5, p07=-24, p08=-14, p09a=-14, p09b=-14, p10a=-14, p10b=0, p11a=14, p11b=0, p12=-14, p13=14, p14a=-18, p15=-12, p16a=12, p16b=-12, p17a=-12, p17b=-14, p18a=10, p18b=-12, p19=-14, p20=-10)
EXTRA = {}
JOINS = [
    ('p01a', 'p01b', 'mid', 'mid', 12, 0), ('p01b', 'p02a', 'in', 'out', 13, (1.0, .4)), ('p02a', 'p02b', 'in', 'out', 14, (1.0, .5)), ('p02b', 'p03', 'mid', 'mid', 11, 0),
    ('p03', 'p04a', 'out', 'in', 14, .9), ('p04a', 'p04b', 'in', 'out', 11, .8), ('p04b', 'p05', 'in', 'out', 13, (.8, .6)), ('p05', 'p06a', 'in', 'out', 14, (1.0, .35)),
    ('p06a', 'p06b', 'mid', 'mid', 12, 0), ('p06b', 'p07', 'in', 'out', 12, (1.0, .4)), ('p07', 'p08', 'in', 'out', 11, (.7, .6)), ('p08', 'p09a', 'mid', 'mid', 11, 0), ('p09a', 'p09b', 'mid', 'mid', 11, 0),
    ('p09b', 'p10a', 'up', 'up', 10, .8), ('p10a', 'p10b', 'out', 'in', 12, (.6, 1.0)), ('p10b', 'p11a', 'down', 'up', 11, .9), ('p11a', 'p11b', 'out', 'in', 13, (.5, 1.0)), ('p11b', 'p11c', 'right', 'left', 9, .6),
    ('p11c', 'p12', 'mid', 'mid', 12, 0), ('p12', 'p13', 'in', 'out', 11, (.7, .6)), ('p13', 'p14a', '', 'out', 13, (0, .6)), ('p14a', 'p14b', 'out', 'in', 13, (.7, .9)), ('p14b', 'p15', 'out', 'in', 13, (.45, 1.0)),
    ('p15', 'p16a', 'in', 'out', 13, (1.0, .5)), ('p16a', 'p16b', 'out', 'in', 12, (.6, .9)), ('p16b', 'p17a', 'in', 'out', 11, (.7, .6)), ('p17a', 'p17b', 'out', 'in', 13, (.6, 1.0)), ('p17b', 'p18a', 'mid', 'mid', 12, 0),
    ('p18a', 'p18b', 'mid', 'mid', 11, 0), ('p18b', 'p19', 'up', 'up', 12, .9), ('p19', 'p20', 'in', 'out', 11, (1.0, .3))]
CAMS = table(ORBIT, EXTRA, JOINS)
