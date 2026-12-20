"""setcheck: build-time set gates for track S builders (street.py, gate.py).
fix_coplanar(collection): runs coplanar.py --fix (push the smaller of two coplanar overlapping objects 4 mm out of the
shared plane) until no pair is left (max 4 rounds); raises if any remain. Owner Dec 20: the black band on the shop sign
was coplanar geometry; no set ships with it."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def _run(collection, fix):
    import bpy; bpy.context.view_layer.update()
    g = {'__name__': 'coplanar_run'}
    old = sys.argv
    sys.argv = ['blender', '--'] + (['--collection', collection] if collection else []) + ['--nosave'] + (['--fix'] if fix else [])
    try:
        exec(open(os.path.join(HERE, 'coplanar.py')).read(), g)
    finally:
        sys.argv = old
    return g.get('RESULT', 0)

def fix_coplanar(collection):
    n = _run(collection, True)
    for _ in range(3):
        if n == 0: break
        n = _run(collection, True)
    left = _run(collection, False)
    left += _run(None, False)   # scene-wide too, as R's mandatory pre-render gate runs it
    print('SETCHECK coplanar', collection, 'left', left, flush=True)
    if left: raise RuntimeError(f'coplanar pairs left in {collection}: {left}')
    return left
