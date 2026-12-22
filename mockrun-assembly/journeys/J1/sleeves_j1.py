"""sleeves_j1.py: the shared sleeves.py (character track) with a finer outline for the close views of J1.  bpyrun.py -- X.blend sleeves_j1.py OUT.blend      env SLV = path of sleeves.py
The shared file is read and extended here, not changed: if its text moves on, the asserts below stop the build.
The sleeve that slipped over the spoon hand (S02) was cut on Dec 22, 21:48Z: the hand looked missing."""
import os
SLV = os.environ.get('SLV', '/home/user/sleeves/sleeves.py'); src = open(SLV).read()
def sub(a, b):
    global src
    assert src.count(a) == 1, (src.count(a), a); src = src.replace(a, b)
# finer outline: at 1440 the shared drawing shows corners (22 steps along the sleeve, 8-sided patch, 9-point shoulder)
sub("N, NB = 22, 24", "N, NB = 56, 48"); sub("np.linspace(0, math.pi, 9)", "np.linspace(0, math.pi, 25)"); sub("tuple(range(i, i + 9)), slot)); i += 9", "tuple(range(i, i + 25)), slot)); i += 25")
sub("np.linspace(0, 2 * math.pi, 8, False)", "np.linspace(0, 2 * math.pi, 28, False)"); sub("tuple(range(i, i + 8)), slot)); i += 8", "tuple(range(i, i + 28)), slot)); i += 28")
exec(compile(src, SLV, 'exec'))
