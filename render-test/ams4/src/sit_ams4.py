# ams4: seated body cards (cast.bodysit, rule 535) for every kind that sits in the shot list
import sys; sys.path.insert(0, '/root/cc/src'); import os; os.chdir('/root/cc/src')
import cast
for n in sys.argv[1:]:
    cast.bodysit(n).save(f'/root/cc/tex/{n}_bodysit.png'); print('bodysit', n)
