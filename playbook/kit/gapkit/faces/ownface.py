"""ownface.py - does the main character have a face of their own? (Q, Dec 23)

    python3.11 -I ownface.py FOLDER_OF_BLENDS          (all scenes of ONE film, videokit people: cards named <who>_d_<face>~<view>)

ADVICE, NOT A GATE: it prints NOTE lines and ends OK. It never asks for fewer or longer faces; how long a face may stay is facehold.py's job (owner's point 7).
Rick's lead comes back to one family of faces 40 to 97 % of the time (by eye) and leaves it on the story's big words; ours had no home face.
The number of faces is only printed: ours counts every card name, Rick's 2 to 9 was counted by eye in coarse groups, so the two can't be compared.
Talking mouths and blinks count as the face they sit on. A lead = anyone with at least 15 % of all the frames in which a face is seen.
Last line OWNFACE OK / OWNFACE NOT RUN why."""
import sys, os, re, glob, json, collections
L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'limits_faces.json'))); FAM = {f: k for k, v in L['families'].items() for f in v}


def end(msg, code): print(msg); sys.stdout.flush(); os._exit(code)


def read(folder):
    import bpy
    C = collections.defaultdict(list); total = 0
    for p in sorted(glob.glob(os.path.join(folder, '*.blend'))):
        bpy.ops.wm.open_mainfile(filepath=p); s = bpy.context.scene; total += s.frame_end - s.frame_start + 1
        for o in bpy.data.objects:
            m = re.match(r'(.+?)_d_(.+)~', o.name)
            if not m or m[2].split('+')[0] == 'back': continue
            fc = [f for f in o.animation_data.action.fcurves if f.data_path == 'hide_render'] if o.animation_data and o.animation_data.action else []
            on = [f for f in range(s.frame_start, s.frame_end + 1) if (fc[0].evaluate(f) if fc else o.hide_render) < .5]
            C[m[1]] += [(f, m[2]) for f in on]
    return C


def judge(C):
    """C = {who: [(frame, card name)]}; returns lines and faults"""
    out, bad = [], []; every = sum(map(len, C.values()))
    for who, R in sorted(C.items(), key=lambda t: -len(t[1])):
        if len(R) < L['lead_min_share'] * every: continue
        R.sort(); last = 'neutral'; F = collections.Counter(); N = collections.Counter()
        for f, n in R:
            n = n.split('+')[0]
            if n.startswith('talk_'): n = last         # a talking mouth keeps the mood it was in
            last = n; F[FAM.get(n, n)] += 1; N[n] += 1
        t = len(R); fam, k = F.most_common(1)[0]; few = sum(1 for v in N.values() if v >= 6); a, b = R[0][0], R[-1][0]
        out.append(f'{who}: {t} frames, {few} different faces, most often {fam} {100 * k / t:.0f} %  ' + ' '.join(f'{x} {100 * v / t:.0f}' for x, v in F.most_common()))
        if k / t < L['lead_family_min']: bad.append(f'{who}: no face of their own, commonest family {fam} only {100 * k / t:.0f} % (Rick 40-97, limit {100 * L["lead_family_min"]:.0f}) (frames {a}-{b})')
    return out, bad


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else ''
    if not glob.glob(os.path.join(d, '*.blend')): end('OWNFACE NOT RUN no blends in the folder', 2)
    try: C = read(os.path.abspath(d))
    except Exception as e: end(f'OWNFACE NOT RUN {type(e).__name__} {e}', 2)
    if not C: end('OWNFACE NOT RUN no videokit faces found', 2)
    out, bad = judge(C); print('\n'.join(out))
    if not out: end('OWNFACE NOT RUN nobody has enough frames to be a lead', 2)
    for b in bad: print('NOTE', b)
    end('OWNFACE OK', 0)
