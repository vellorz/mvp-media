"""whip.py: K's camfollow.whip on split blends: the camera of the neighbour shot lives in another blend, so a throwaway camera stands in.
  python bpyrun.py -- X.blend whip.py OUT.blend SHOT"""
import bpy, sys, os; sys.path.insert(0, '/home/user/w/nomqq7/camfollow'); import camfollow
a = sys.argv[sys.argv.index('--') + 1:]; S = a[1]
JOIN = {'S23': (1697, -1), 'S24': (1799, 1), 'S25': (1876, -1)}; NEXT = {'S22': 'S23', 'S23': 'S24', 'S24': 'S25'}
def dummy():
    c = bpy.data.objects.new('cam_tmp', bpy.data.cameras.new('cam_tmp')); bpy.context.scene.collection.objects.link(c); return c
def rm(c): bpy.data.objects.remove(c)
if S in JOIN: d = dummy(); camfollow.whip(d, JOIN[S][0], 'cam_' + S, JOIN[S][1], 5, 35.0); rm(d)
if S in NEXT: d = dummy(); f, dr = JOIN[NEXT[S]]; camfollow.whip('cam_' + S, f, d, dr, 5, 35.0); rm(d)
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('WHIP_OK', S)
