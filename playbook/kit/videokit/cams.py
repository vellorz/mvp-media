"""camera plan of the balloon film. ORBIT = degrees the lens stands off the straight view (plus = from the right); the eclipse parts keep 0, sun and moon are lined up with the lens there"""
from camplan import table
ORBIT = dict(p01=8, p02=-14, p03a=14, p03b=14, p04a=-14, p05a=16, p06a=-14, p07a=12, p07c=10, p08a=-8, p08b=12, p09=-14, p10b=10, p13=14, p14a=-16, p14b=8, p14c=14, p15=-10)
EXTRA = {}
JOINS = [
    ('p01', 'p02', 'out', 'in', 14, 1.0), ('p02', 'p03a', 'up', 'up', 12, .9), ('p03a', 'p03b', 'in', 'out', 9, .3), ('p03b', 'p04a', 'in+right', 'out+left', 13, (.9, .5)), ('p04a', 'p04b', 'in', 'out', 13, (1.0, .3)), ('p04b', 'p05a', 'in', 'out', 14, 1.0),
    ('p05a', 'p06a', 'in+right', 'out+left', 14, (.75, .8)), ('p06a', 'p07a', 'mid', 'mid', 12, 0), ('p07a', 'p07b', 'up', 'up', 12, .9), ('p07b', 'p07c', 'in', 'out', 11, .8), ('p07c', 'p08a', 'out', 'in', 14, 1.0), ('p08a', 'p08b', 'down', 'up', 11, .8),
    ('p08b', 'p09', 'mid', 'mid', 12, 0), ('p09', 'p10a', 'out', 'in', 12, .95), ('p10a', 'p10b', 'out+right', 'in+left', 11, (.6, .8)), ('p10b', 'p10c', 'out', 'in', 12, (.9, .55)), ('p10c', 'p11a', 'mid', 'mid', 11, (0, 0, .57)), ('p11a', 'p11b', 'in', '', 10, .9), ('p11b', 'p11c', '', 'in', 10, .8),
    ('p11c', 'p12a', 'out', 'in', 13, (1.0, .75)), ('p12a', 'p12b', 'mid', 'mid', 11, 0), ('p12b', 'p13', 'up', 'up', 11, .8), ('p13', 'p14a', 'in', 'out', 13, (1.0, .6)), ('p14a', 'p14b', 'in', 'out', 14, 1.0), ('p14b', 'p14c', 'out', 'in', 14, 1.0), ('p14c', 'p15', 'in+left', 'out+right', 13, (.9, .35))]
CAMS = table(ORBIT, EXTRA, JOINS)
