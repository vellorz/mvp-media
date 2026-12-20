from work import *
c.imwrite('peek.jpg',np.hstack([c.resize(c.imread(str(p)),(150,267)) for p in sorted(Path('frames').glob('01*'))[::4]]))
