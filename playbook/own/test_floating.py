"""test_floating.py - floating.py must pass a street where everything stands and name every planted gap. usage: bpyenv/bin/python test_floating.py       last line FLOATINGTEST OK | FAIL n"""
import os, subprocess, sys, tempfile
import bpy
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); bad = 0


def box(n, at, size, parent=None):
    x, y, z = (s / 2 for s in size); V = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    m = bpy.data.meshes.new(n); m.from_pydata(V, [], F); o = bpy.data.objects.new(n, m); o.location = at; o.parent = parent; bpy.context.scene.collection.objects.link(o); return o


def street(room=False, tree=0., crown=0., coat=0., lids=0., fartree=0., hook=0., boards=.02, hidden=False, cloud=True, fish=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.frame_start, s.frame_end = 1, 30; s.render.resolution_x, s.render.resolution_y = 1080, 1920
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(c); s.camera = c; c.location = (0, -6, 1.6); c.rotation_euler = (Vector((0, 4, 1.4)) - c.location).to_track_quat('-Z', 'Y').to_euler()
    box('paving', (0, 40 if not room else 1, -.05), (60, 100, .1) if not room else (6, 8, .1)); box('wall', (0, 4, 1.5), (4, .2, 3)); box('wall_boards', (0, 3.89 - boards, 1.5), (3.8, .02, 2.8))
    box('trunk', (1.4, 2, 1 + tree), (.2, .2, 2)); box('crown', (1.4, 2, 2.5 + tree + crown), (1.2, 1.2, 1)); box('hook', (-1, 3.84 - boards - hook, 1.8), (.05, .08, .05)); box('coat', (-1, 3.76 - boards - coat - hook, 1.5), (.4, .08, .7))
    box('crate', (-.6, 1, .2), (.4, .4, .4)); box('crate.001', (-.6, 1, .6 + lids), (.4, .4, .4)); room or box('hill_tree', (-.5, 60, 4 + fartree), (2, 2, 8))
    if hidden: box('back_sign', (0, 6, 1), (.5, .1, .5))                     # behind the wall, in the air
    if cloud: box('cloud', (0, 60, 30), (8, 3, 2))
    if fish: box('fish', (.3, 0, 1.2), (.3, .05, .1))
    f = os.path.join(D, 'x.blend'); bpy.ops.wm.save_as_mainfile(filepath=f, check_existing=False); return f


def t(what, want, *a, **k):
    global bad; r = subprocess.run([sys.executable, os.path.join(HERE, 'floating.py'), street(**k), *a], capture_output=True, text=True); L = [l.split()[1].rstrip(':') for l in r.stdout.splitlines() if l.startswith('  FLOATS')]; last = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:]
    ok = sorted(L) == sorted(want) and (r.returncode == 0) == (not want) and last == ('FLOATING FAIL %d' % len(want) if want else 'FLOATING OK'); bad += not ok; print('ok  ' if ok else 'WRONG', what, '' if ok else (L, last))


with tempfile.TemporaryDirectory() as D:
    t('a street where everything stands passes, boards 20 mm before their wall and a cloud included', [])
    t('the same street as a scene', [], '--scene')
    t('a tree 5 cm over the ground, crown on it, is one line', ['crown'], tree=.05)
    t('a crown 20 cm over its trunk', ['crown'], crown=.2)
    t('a coat 3 cm before its hook', ['coat'], coat=.03)
    t('a coat on a hook that itself is 6 cm off the wall: they only hold on to each other', ['coat'], hook=.06)
    t('a crate 34 mm over the one below', ['crate.001'], lids=.034)
    t('a tree 66 m away, 2 cm up: nobody can see it', [], fartree=.02)
    t('the same tree 80 cm up', ['hill_tree'], fartree=.8)
    t('a sign hanging behind the wall counts in a setting', ['back_sign'], hidden=True)
    t('... and not in a scene that never shows it', [], '--scene', hidden=True)
    t('a room without any land passes', [], room=True)
    t('a coat off its hook in that room', ['coat'], room=True, coat=.03)
    t('a fish in the air', ['fish'], '--scene', fish=True)
    t('a fish left out on request still has to be signed', ['fish'], '--air', 'fish', 'it swims, the water is not modelled', fish=True)
print('FLOATINGTEST FAIL %d' % bad if bad else 'FLOATINGTEST OK'); sys.stdout.flush(); os._exit(bool(bad))
