# bl_lipflap.py (track C, owner Dec 21 07:10Z): THE QUOTED CHARACTER SAYS IT. When the narration quotes or reports what a character
# said, that character's mouth flaps through the words with Rick's timing (lipplan.schedule) and his face keeps its expression:
# the visible face drawing <ch>_d_<key> is swapped for <ch>_d_<key>+t<M> (talkmouths.py card <kind>_h_<key>+t<M>@F.png, same eyes and
# brows, talk mouth M) and, on stressed words, <ch>_d_<key>+browup+t<M> (brows lift on the word, Rick R3).
#   blender -b X.blend -P bl_lipflap.py -- OUT.blend     env QUOTES=quotes.json (lipplan.py output), TALKDIR (talkmouths cards), SHOTS
# QUOTES lines name the character by its role ("monk"): every root <S>_<role>... in a shot that overlaps the line is driven, if his
# face is visible. Frames are scene frames (lipplan --offset maps VO time to the timeline).
# Run FIRST among the face passes (before bl_facealive, which leaves '+' drawings alone, and before bl_turnsync, which turns
# <key>+t<M> like any key: run turncards.py on the talk cards so the @QR/@PR twins exist). Then checks/lipflap.py must PASS.
import bpy, sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lipplan
E = os.environ.get
O = bpy.data.objects; sc = bpy.context.scene
TALK = E('TALKDIR', '')


def _kins(fc, f, v):
    kp = fc.keyframe_points.insert(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v)
    kp.interpolation = 'CONSTANT'


def hfc(o, make=False):
    ad = o.animation_data
    if make:
        if not ad: ad = o.animation_data_create()
        if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
        return ad.action.fcurves.find('hide_render') or ad.action.fcurves.new('hide_render')
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None


def hid(o, f):
    fc = hfc(o); return fc.evaluate(f) > .5 if fc else o.hide_render


def setvis(o, f, show):
    for tw in ('', '_SHW'):
        oo = O.get(o.name + tw)
        if oo: _kins(hfc(oo, True), f, 0.0 if show else 1.0)


def img_path(o):
    for s in o.material_slots:
        m = s.material
        if m and m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image: return bpy.path.abspath(n.image.filepath) or n.image.name
    return ''


def twin(src, name, path):
    if name in O: return O[name]
    if not os.path.exists(path): return None
    im = bpy.data.images.load(path, check_existing=True)
    made = None
    for tw in ('', '_SHW'):
        so = O.get(src.name + tw)
        if not so: continue
        no = so.copy(); no.name = name + tw; no.animation_data_clear(); no.hide_render = True
        for c in so.users_collection: c.objects.link(no)
        for sl in no.material_slots:
            if not sl.material: continue
            mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
            for n in mt.node_tree.nodes:
                if n.type == 'TEX_IMAGE': n.image = im
        if tw == '': made = no
    return made


def run():
    Q = json.load(open(E('QUOTES')))
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc.get('shots', {'ALL': [sc.frame_start, sc.frame_end]}))
    only = set(filter(None, E('SHOTS', '').split(',')))
    log = {}; missing = set(); total = 0
    for li, line in enumerate(Q['lines']):
        plan = lipplan.schedule(line, seed=li)
        for S, (a, b) in sorted(shots.items()):
            if only and S not in only: continue
            if b < min(plan) or a > max(plan): continue
            roots = sorted(o.name for o in O if o.type == 'EMPTY' and any(x.name.startswith(o.name + '_d_') for x in O)
                           and (S == 'ALL' or o.name.startswith(S + '_')) and line['ch'].lower() in o.name.lower())
            for ch in roots:
                faces = [o for o in O if re.match(re.escape(ch) + r'_d_[^~+]+$', o.name) and o.type == 'MESH' and not o.name.endswith('_SHW')]
                fr = [f for f in sorted(plan) if a <= f <= b]
                vis = {f: next((o for o in faces if not hid(o, f)), None) for f in range(min(fr) - 1, max(fr) + 2)}
                used = {}
                for f in fr:
                    o = vis[f]
                    if o is None or ('@' in o.name and not o.name.endswith('@F')): continue
                    m = plan[f]; up = m.endswith('+b'); m = m[0]
                    kind = os.path.basename(img_path(o)).split('_h_')[0]
                    key = o.name[len(ch) + 3:].split('@')[0]
                    k2 = key + ('+browup' if up else '') + '+t' + m
                    tw = twin(o, '%s_d_%s' % (ch, k2), os.path.join(TALK, '%s_h_%s@F.png' % (kind, k2)))
                    if tw is None and up:
                        k2 = key + '+t' + m
                        tw = twin(o, '%s_d_%s' % (ch, k2), os.path.join(TALK, '%s_h_%s@F.png' % (kind, k2)))
                    if tw is None: missing.add('%s_h_%s@F.png' % (kind, k2)); continue
                    used[f] = (o, tw)
                tws = {tw for _, tw in used.values()}
                for t in tws: setvis(t, min(fr) - 1, False); setvis(t, a - 1, False)   # no backward extrapolation
                for f in range(min(fr), max(fr) + 2):
                    if f in used:
                        o, tw = used[f]; setvis(o, f, False)
                        for t in tws: setvis(t, f, t is tw)
                    else:
                        for t in tws: setvis(t, f, False)
                        if vis.get(f) is not None and (f - 1) in used: setvis(vis[f], f, True)
                log.setdefault(ch, []).append([min(plan), max(plan), line.get('text', '')])
                total += len(used)
                print('LIPFLAP %s %s "%s" frames %d of %d' % (S, ch, line['text'], len(used), len(fr)))
    sc['lipflap'] = json.dumps(log)
    for m in sorted(missing): print('LIPFLAP MISSING card', m)
    print('LIPFLAP done, frames', total, 'missing cards', len(missing))


run()
if '--' in sys.argv:
    OUT = sys.argv[sys.argv.index('--') + 1]
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('LIPFLAP_OK', OUT)
