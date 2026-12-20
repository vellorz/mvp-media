"""camwhoosh: whoosh events for whip joins in track K's camera_plan.json.
Rick: whooshes are his most frequent side-channel SFX class (A1 proxy, 12 videos) and T122 lists 'Whoosh / transition' events;
ours had none. One whoosh per whip join, onset LEAD frames before the join so the swish peaks on it.
usage: camwhoosh.py camera_plan.json OUT.json [--lead 4]"""
import sys, json
def main():
    a = sys.argv[1:]; lead = int(a[a.index('--lead') + 1]) if '--lead' in a else 4
    P = json.load(open(a[0])); ev = []
    for s in P['shots']:
        if s.get('join_in') == 'whip':
            ev.append(dict(f=max(0, int(s['f0']) - lead), kind='whoosh', what='whip', surface='', char='camera', pan=0.0, shot=s['shot']))
    json.dump(dict(fps=30, events=ev), open(a[1], 'w'), indent=1); print(f'{len(ev)} whip whooshes')
if __name__ == '__main__': main()
