"""G95 group planner (Rick: one shared state, head-only life out of phase, staggered reactions, one breakaway).
group_plan(members, state, f_react=None, breakaway=None, f0=0, f1=60, seed=0)
  members  : list of names, ordered by distance from the cause (nearest reacts first, G78)
  state    : 'laugh' | 'watch' | 'listen' | 'startle'
  f_react  : frame of the shared reaction word (startle/turn): member i reacts at f_react + sum of 2-5 f staggers
  breakaway: (member, frame of the beat word) -> that member acts at word-3..0 f, others keep the state
Returns {member: [(frame, channel, value)]}; channels face | head_bob (dz in HW) | head_turn | act."""
import random
FACE = {'laugh': 'laugh', 'watch': 'neutral', 'listen': 'neutral', 'startle': 'shock'}
def group_plan(members, state, f_react=None, breakaway=None, f0=0, f1=60, seed=0):
    r = random.Random(seed); out = {}
    t = f_react
    for i, m in enumerate(members):
        ev = []
        if state == 'startle' and f_react is not None:
            if i: t += r.randint(3, 4)            # G78 stagger 3-4 f
            ev += [(t - 1, 'face', 'shock'), (t, 'act', 'startle_pose')]
        else:
            ev.append((f0, 'face', FACE[state]))
        if state == 'laugh':                       # G95: head-only bobs, period 4-6 f, own phase; some members barely move
            amp = 0.0 if i % 3 == 2 else 0.04
            f = f0 + r.randint(0, 5)
            while f < f1 and amp:
                ev += [(f, 'head_bob', amp), (f + r.randint(2, 3), 'head_bob', 0.0)]; f += r.randint(4, 6)
        if state == 'watch':                       # catalog #08: small head turns, bodies still
            f = f0 + r.randint(6, 20)
            while f < f1: ev.append((f, 'head_turn', r.choice([-15, 0, 15]))); f += r.randint(18, 40)
        if breakaway and breakaway[0] == m:
            fb = breakaway[1] - r.randint(0, 3); ev = [e for e in ev if e[0] < fb] + [(fb, 'act', 'breakaway'), (fb, 'face', 'notice')]
        out[m] = sorted(ev)
    return out
if __name__ == '__main__':
    g = group_plan(['red', 'teal', 'cap', 'bowler'], 'laugh', breakaway=('bowler', round(59.97 * 30) - round(58.5 * 30)), f0=0, f1=45)
    for m, ev in g.items():
        bobs = [e[0] for e in ev if e[1] == 'head_bob' and e[2] > 0]; per = [b - a for a, b in zip(bobs, bobs[1:])]
        print(m, 'bob periods', per[:6], 'breakaway', [e for e in ev if e[1] == 'act'])
    s = group_plan(['a', 'b', 'c'], 'startle', f_react=30, seed=2)
    print('startle', {m: [e[0] for e in ev if e[1] == 'act'] for m, ev in s.items()}, '(G78 stagger 3-4 f)')
