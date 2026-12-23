"""kitrig.py (Dec 23): lets the checks read the people of the videokit (rig.py: NAME_root, NAME_lean, NAME_hp, NAME_btop_y.., NAME_arm+1, NAME_leg+1, NAME_foot+1, NAME_hand+1).
Import, do not run: rigread.py, insertcheck.py and twohandcheck.py call adopt(). In the open copy only (a check never saves) every such person gets the names of the Lisbon rig:
  root -> SHOT_NAME (+ an empty _whole)    arm+1 / arm-1 -> _n31 / _n3-1    h+1 -> _h31    hand+1 -> _h31_hand    leg+1, foot+1 -> _actleg+1, _actfoot+1    SHb, SHh -> .._SHW (shadow bodies the camera never sees)
Both rigs count sides alike: 1 = screen right on a front view, and yaw > 0 (screen right) hides arm 1. The kit has no armpit marker: _ap is put where the arm tube starts.
SHOT is the first shot of the scene property "shots", or else the file name up to the first _ (p02.blend -> p02), as one shot over all frames. Contacts, tables and grips may use the short name (e1)."""
import bpy, os, re, json
ALIAS = {}      # e1 -> p02_e1
def kit_people(): O = bpy.data.objects; return [o.name[:-5] for o in O if o.type == 'EMPTY' and o.name.endswith('_root') and all(O.get(o.name[:-5] + x) for x in ('_lean', '_hp', '_arm+1', '_arm-1', '_h+1', '_h-1'))]
def kit_steps(sc):
    """the kit writes gate_steps as a short list [{"kind": "key"|"drop", "key", "who", "steps": {name: frame}}]; in the open copy it becomes the table stepcheck.py and propfly.py read"""
    t = sc.get('gate_steps'); L = json.loads(t) if isinstance(t, str) else None
    if not isinstance(L, list): return
    A, F = [], []
    for x in L:
        k, s = '^%s$' % re.escape(x['key']), x['steps']
        if x['kind'] == 'key': hole = '^key(hole|slot)$'; A.append(dict(shot='', action='turn the key', f0=s['in_lock'] - 12, f1=s['out'] + 4, steps=[
            dict(do='near', obj=k, at=hole, dist=.12, what='key in the lock'), dict(do='turn', obj=k, min=60, at_all=hole, all_dist=.12, what='it turns'),
            dict(do='move', obj='^bolt$', min=.02, within=14, what='the bolt reacts'), dict(do='away', obj=k, at=hole, dist=.12, what='key out again')]))
        if x['kind'] == 'drop': F.append(dict(shot='', prop=k, what='falling ' + x['key'].lower(), kind='drop', ends='rest', f0=s['slides_off'] - 4, f1=s['lies_still'])); A.append(dict(shot='', action='the keys fall', f0=s['slides_off'] - 2, f1=s['lands'] + 2, steps=[dict(do='move', obj=k, min=.4, what='they fall to the floor')]))
    sc['gate_steps'] = json.dumps(dict(actions=A, flights=F, carried=['^GATE$']))
def adopt():
    """rename the kit's people, once; returns {short name: full name}"""
    sc, O = bpy.context.scene, bpy.data.objects; P = kit_people()
    kit_steps(sc)
    for o in O:      # swaying grass and smoke are worked out again on every frame (0.3 s each) and no check looks at them: off in the open copy
        for m in list(o.modifiers):
            if m.type == 'NODES' and m.node_group and re.match('rk_sway|FX_', m.node_group.name): o.modifiers.remove(m)
    if not P and not sc.get('shots') and not any(o.name.endswith('_whole') for o in O): sc['shots'] = json.dumps({re.sub(r'[^A-Za-z0-9]', '', os.path.basename(bpy.data.filepath).split('.')[0].split('_')[0]) or 'S': [sc.frame_start, sc.frame_end + 1]})      # a view without people is still one shot
    if not P: ALIAS.update(json.loads(sc.get('kit_people', '{}'))); return ALIAS
    if not sc.get('shots'): sc['shots'] = json.dumps({re.sub(r'[^A-Za-z0-9]', '', os.path.basename(bpy.data.filepath).split('.')[0].split('_')[0]) or 'S': [sc.frame_start, sc.frame_end + 1]})
    s = sc['shots']; S = next(iter(json.loads(s) if isinstance(s, str) else dict(s)))
    def empty(name, parent, at=None):
        e = O.new(name, None); sc.collection.objects.link(e); e.parent = parent
        if at is not None: e.location = at
        return e
    PART = [(r'arm([+-])1$', 'n3'), (r'h([+-])1$', 'h3'), (r'hand([+-])1$', 'hand'), (r'leg([+-])1$', '_actleg'), (r'foot([+-])1$', '_actfoot')]
    for n in P:
        new = S + '_' + n.replace('_', ''); ALIAS[n] = new; mine = [o for o in O if o.name.startswith(n + '_') and not any(len(q) > len(n) and o.name.startswith(q + '_') for q in P)]
        for o in mine:
            k = o.name[len(n) + 1:]; m = next(((t, q) for p, t in PART for q in [re.match(p, k)] if q), None)
            if m: sd = '-1' if m[1][1] == '-' else '1'; k = m[0][1:] + m[1][1] + '1' if m[0][0] == '_' else 'h3%s_hand' % sd if m[0] == 'hand' else m[0] + sd
            o.name = new if k == 'root' else new + '_' + k + ('_SHW' if k in ('SHb', 'SHh') else '')
        root, lean = O[new], O[new + '_lean']; empty(new + '_whole', root); root['chr'] = new; root['kind'] = root.get('kind') or n
        for sd in ('1', '-1'):      # the armpit, in the body's space; it changes a little with the view, so take it where the arm is mostly drawn
            x = O['%s_n3%s' % (new, sd)]; a = empty('%s_ap%s' % (new, sd), None)
            act = x.data.animation_data and x.data.animation_data.action
            for i in range(3):
                f = act and act.fcurves.find('splines[0].points[0].co', index=i)
                if f:      # the tube is keyed in world space: the marker follows its first point key by key
                    g = (a.animation_data or a.animation_data_create()); g.action = g.action or bpy.data.actions.new(a.name); h = g.action.fcurves.new('location', index=i); h.keyframe_points.add(len(f.keyframe_points)); co = [0.] * (2 * len(f.keyframe_points)); f.keyframe_points.foreach_get('co', co); h.keyframe_points.foreach_set('co', co); h.update()
                else: a.location[i] = x.data.splines[0].points[0].co[i]
    sc['kit_people'] = json.dumps(ALIAS); return ALIAS
def full(e):
    """contacts and tables written with the kit's short names"""
    if not ALIAS: return e
    if isinstance(e, list): return [full(x) for x in e]
    return {k: ALIAS.get(v, v) if k in ('char', 'who') and isinstance(v, str) else v for k, v in e.items()} if isinstance(e, dict) else e
