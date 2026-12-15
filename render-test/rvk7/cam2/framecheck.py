# framecheck.py (camera thread, Dec 14 2026; gap AY.16): Rick framing check for clipgate.
# Rick (head-blob probe cam2/headx.py, newest five #21-25): two-shot heads at .32/.64 W (pair midpoint ~.48), biggest head x
# p10/50/90 .24/.48/.76, heads within 10 % of a side edge on only 6-7 % of frames. Codex T095 saw pilot S11/S12 heads at 15/73/91 % W.
# Use inside clipgate:   from framecheck import framing;  framing(sc, O, shots, chars_of, fail, E)   (call per run, after the shot loop)
# or standalone:         blender -b X.blend -P framecheck.py -- OUT.json [SHOT ...]
# Faults (clipgate format via fail()): FRAME_PAIR = median midpoint of the two nearest in-view heads outside PAIR_LO..PAIR_HI W
# (on shots where a pair is in view on >= PAIR_MIN of sampled frames); FRAME_EDGE = principal (nearest in-view) head centre outside
# EDGE_LO..EDGE_HI W on more than EDGE_MAX of its in-view frames. Env: PAIR_LO .42, PAIR_HI .54, PAIR_MIN .3, EDGE_LO .05,
# EDGE_HI .95, EDGE_MAX .25, FSTEP 4, SKIPEND 6 (frames ignored at each shot end for entries/exits).
import bpy, json, re
from bpy_extras.object_utils import world_to_camera_view as w2c

def framing(sc, O, shots, chars_of, fail, E, only=None):
    LO, HI, PMIN = float(E('PAIR_LO', .42)), float(E('PAIR_HI', .54)), float(E('PAIR_MIN', .3))
    ELO, EHI, EMAX = float(E('EDGE_LO', .05)), float(E('EDGE_HI', .95)), float(E('EDGE_MAX', .25))
    FSTEP, SKIP = int(E('FSTEP', 4)), int(E('SKIPEND', 6)); report = {}
    for S, (a, b) in sorted(shots.items(), key=lambda x: x[1][0]):
        if only and S not in only: continue
        cam = O.get('cam_' + S); ch = chars_of(S)
        if not cam or not ch: continue
        hp = [(c, O[c + '_hp']) for c in ch]; mids, solo, edge, nprin, nfr = [], [], 0, 0, 0
        for f in range(int(a) + SKIP, int(b) - SKIP + 1, FSTEP):
            sc.frame_set(f); nfr += 1; vis = []
            for c, h in hp:
                obj = O.get(c)
                if obj is not None and obj.hide_render: continue
                v = w2c(sc, cam, h.matrix_world.translation)
                if v.z > 0 and 0 <= v.x <= 1 and 0 <= v.y <= 1: vis.append((v.z, v.x, c))
            if not vis: continue
            vis.sort(); nprin += 1
            if not (ELO <= vis[0][1] <= EHI): edge += 1
            if len(vis) >= 2 and abs(vis[0][1] - vis[1][1]) <= 0.5: mids.append((vis[0][1] + vis[1][1]) / 2)
            elif len(vis) >= 2: solo.append(vis[0][1])   # v2: lead + far figure (spread > .5 W) is not a two-shot
        r = dict(frames=nfr, pair_frames=len(mids), edge_frac=round(edge / max(nprin, 1), 2))
        if solo and len(solo) >= PMIN * max(nfr, 1):
            solo.sort(); m = solo[len(solo) // 2]; r['lead_wide'] = round(m, 3)
            if not (0.25 <= m <= 0.75): print('FRAMECHECK_WARN FRAME_LEAD', S, round(m, 3), 'lead head with a far figure (Rick pair slots .32/.64); warn only')
        if mids and len(mids) >= PMIN * max(nfr, 1):
            mids.sort(); m = mids[len(mids) // 2]; r['pair_mid'] = round(m, 3)
            if not (LO <= m <= HI): fail('FRAME_PAIR', S, int(a), 'pair', m, 'two-shot midpoint %.2f W (Rick ~.48, band %.2f-%.2f)' % (m, LO, HI))
        if nprin and edge / nprin > EMAX: fail('FRAME_EDGE', S, int(a), 'principal', edge / nprin, 'principal head outside %.2f-%.2f W on %d %% of frames' % (ELO, EHI, 100 * edge / nprin))
        report[S] = r
    return report

if __name__ == '__main__' and '--' in __import__('sys').argv:
    import sys, os
    A = sys.argv[sys.argv.index('--') + 1:]; OUT = A[0] if A else '/tmp/framecheck.json'; ONLY = A[1:]
    sc = bpy.context.scene; O = bpy.data.objects; E = os.environ.get
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in sc['shots'].items()}
    def chars_of(S):
        c = bpy.data.collections.get('CHR_' + S)
        if c: return sorted({o.name for o in c.all_objects if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O})
        return sorted({o.name for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O})
    fails = []
    def fail(kind, S, f, who, val, msg=''): fails.append(dict(kind=kind, shot=S, frame=f, who=who, val=round(val, 3), msg=msg))
    rep = framing(sc, O, shots, chars_of, fail, E, ONLY or None)
    json.dump(dict(fails=fails, shots=rep), open(OUT, 'w'), indent=1)
    for S, r in rep.items(): print('FRAMECHECK', S, r)
    for x in fails: print('FRAMECHECK_FAIL', x['kind'], x['shot'], x['val'], x['msg'])
