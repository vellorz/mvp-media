"""s22_act.py (version 2): every person in today's queue moves in his own way, whole body (owner: nobody frozen, no shared moves).
Written on _lean's delta channels, so the idle sway and all other keys stay.   bpyrun.py -- X.blend s22_act.py OUT.blend"""
import bpy, sys, math
out = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene; a, b = sc.frame_start, sc.frame_end
def e(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def pulse(f, f0, up, hold, dn): return e((f - f0) / up) * (1 - e((f - f0 - up - hold) / dn))
S, C = math.sin, math.cos; P = 2 * math.pi
ACT = {   # f -> (x, z, tilt deg)
 1: lambda f: (.012 * S(P * f / 46), .035 * pulse(f, 1596, 6, 22, 8) + .035 * pulse(f, 1650, 6, 26, 8), 4 * pulse(f, 1596, 6, 22, 8) + 5 * pulse(f, 1650, 6, 26, 8)),                 # up on the toes to see the tray, twice
 2: lambda f: (.02 * S(P * f / 58 + 1), -.008 + .008 * C(P * f / 29), 2.2 * S(P * f / 58 + 1)),                                                                                    # rocks from foot to foot
 3: lambda f: (.008 * S(P * f / 40), -.012 * abs(S(P * f / 11)) * pulse(f, 1590, 4, 30, 6), -7 * pulse(f, 1590, 4, 30, 6) + 1.5 * S(P * f / 11) * pulse(f, 1590, 4, 30, 6)),          # laughs, thrown back
 4: lambda f: (.015 * S(P * f / 52 + 2), .02 * pulse(f, 1634, 5, 14, 8), 5 * pulse(f, 1604, 6, 12, 8) - 6 * pulse(f, 1634, 5, 20, 8)),                                                # nods to the story, then sees the tram
 5: lambda f: (.006 * S(P * f / 61), -.01 * pulse(f, 1610, 8, 40, 8), 3 * pulse(f, 1610, 8, 40, 8)),                                                                               # bent over the phone
 6: lambda f: (.022 * S(P * f / 70), 0, 2.4 * S(P * f / 70)),
 7: lambda f: (.0, .03 * abs(S(P * f / 24)) * pulse(f, 1626, 3, 40, 5), 2 * S(P * f / 24)),                                                                                          # hops with cold feet
 8: lambda f: (-.012 * pulse(f, 1640, 8, 40, 8), .015 * S(P * f / 66), -5 * pulse(f, 1640, 8, 40, 8)),                                                                                # leans back to look up at the houses
 9: lambda f: (.014 * S(P * f / 33), 0, 4 * S(P * f / 33 + .5)),                                                                                                                      # chats with her hips
 10: lambda f: (.02 * pulse(f, 1615, 10, 25, 10), 0, 6 * pulse(f, 1615, 10, 25, 10)),                                                                                               # leans out of the line to count the people
 11: lambda f: (.01 * S(P * f / 50 + 3), .008 * S(P * f / 25), -2.5 * S(P * f / 50 + 3)),
 12: lambda f: (.018 * S(P * f / 44 + 2), 0, 3 * S(P * f / 44 + 2))}
n = 0
for i in range(2, 13, 2): O['S22_crowd_%d' % i].location.y -= .15       # whole shoes on the street, not on the side of the curb (y 1.51)
for i, fn in ACT.items():
    o = O.get('S22_crowd_%d_lean' % i)
    if not o: print('NO', i); continue
    for f in range(a, b + 1, 2):
        x, z, t = fn(f); o.delta_location = (x, 0, z); o.delta_rotation_euler = (0, math.radians(t), 0); o.keyframe_insert('delta_location', frame=f); o.keyframe_insert('delta_rotation_euler', frame=f); n += 1
bpy.ops.wm.save_as_mainfile(filepath=out); print('S22ACT_OK', n)
