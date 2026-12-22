"""mkqueue.py VIDEO [part ...] : write the render chunks of a video into farm/queue.json (about 28 frames each); with parts: only refresh those"""
import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import run
F = '/mnt/project-files/mock-run-2026-12-22/farm/'; V = sys.argv[1]; Q = json.load(open(F + 'queue.json')) if os.path.exists(F + 'queue.json') else dict(chunks=[]); keep = [c for c in Q['chunks'] if not c['id'].startswith(V + '_')]; C = []
for n, (a, b, _) in run.places.PARTS.items():
    k = max(1, round((b - a) / 28)); e = [a + round((b - a) * i / k) for i in range(k + 1)]; C += [dict(id=f'{V}_{n}_{x}', blend=f'blends/{V}/{n}.blend', out=V, frames=list(range(x, y))) for x, y in zip(e, e[1:])]
Q['chunks'] = keep + C; json.dump(Q, open(F + 'queue.json', 'w')); print(len(C), 'chunks', sum(len(c['frames']) for c in C), 'frames'); sys.stdout.flush(); os._exit(0)
