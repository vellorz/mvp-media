# owner Dec 4 item 4: no 3D object may pass through another. Flags prop/prop box overlaps (deeper than 3 cm on every axis) and characters
# standing inside a prop, per shot. blender -b X.blend -P propcheck.py
import bpy, json
from mathutils import Vector
sc = bpy.context.scene; SH = json.loads(sc['shots'])
SKIP = ('_floor', '_ceil', '_front', '_back', '_left', '_right', '_sky', 'sky', '_road', '_walk', '_quay', '_ground', '_snow', '_water', 'water', '_sea', '_tile', '_wall', 'V_villa', '_blk', '_fac', '_roof', '_corn', 'N_ware', 'K_side', 'Q_b', 'X_b', 'Q_n', '_ink', 'J', 'CS_', '_slat', 'K_step', 'K_porch', 'K_entab', 'K_pedi', 'N_edge', 'V_rail', 'V_bal', 'B_doorring', 'B_void', 'M_wall', 'M_map', '_pic', '_fr', 'R_curtain', 'H_banner', 'V_arch', 'K_sign', 'G_flag')
def groups():
    G = {}
    for o in bpy.data.objects:
        if o.type != 'MESH' or o.hide_render or o.get('chr') or o.get('device') or any(c.name.startswith('CHR_') for c in o.users_collection): continue
        if any(k in o.name for k in SKIP) or o.name[:1] not in 'PONVKBRGTHCQXM' or o.name[1:2] != '_': continue
        r = o
        while r.parent: r = r.parent
        G.setdefault(r.name, []).append(o)
    return G
def bb(objs):
    ps = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    return Vector((min(p.x for p in ps), min(p.y for p in ps), min(p.z for p in ps))), Vector((max(p.x for p in ps), max(p.y for p in ps), max(p.z for p in ps)))
sc.frame_set(0); G = groups(); B = {k: bb(v) for k, v in G.items()}; bad = []
ALLOW = [('bollard', 'bollcap'), ('flask', 'liq'), ('_dyn', 'dynlabel'), ('bulb', 'lampshade'), ('parasol', 'pole'), ('easel', 'poster'), ('easel_ledge', 'easel_leg'), ('buoypost', 'lifebuoy'), ('candletable', 'candlewax'), ('candlewax', 'flame'), ('candletable', 'flame'), ('drift', 'drift'), ('drift', 'lamp'), ('crate0', 'crate2'), ('bulb', 'lampcage')]
def allowed(a, b): return any((x in a and y in b) or (x in b and y in a) for x, y in ALLOW)
ks = sorted(B)
for i, a in enumerate(ks):
    for b in ks[i + 1:]:
        if a[0] != b[0] or allowed(a, b): continue
        (a0, a1), (b0, b1) = B[a], B[b]; d = [min(a1[j], b1[j]) - max(a0[j], b0[j]) for j in range(3)]
        if min(d) > 0.03:
            va = max(1e-6, (a1 - a0).x * (a1 - a0).y * (a1 - a0).z); vb = max(1e-6, (b1 - b0).x * (b1 - b0).y * (b1 - b0).z)
            fr = d[0] * d[1] * d[2] / min(va, vb)
            if fr > 0.08: bad.append(('PROP', a, b, round(fr, 2), [round(x, 2) for x in d]))
# characters inside props (root footprint, sampled every 6 f of the shot)
for c in bpy.data.collections:
    if not c.name.startswith('CHR_'): continue
    s = c.name[4:]
    if s not in SH: continue
    roots = [o for o in c.objects if o.type == 'EMPTY' and o.parent is None and not o.name.endswith(('_hp', '_SHW'))]
    for f in range(SH[s][0], SH[s][1] + 1, 6):
        sc.frame_set(f)
        for r in roots:
            p = r.matrix_world.translation
            for k, (a0, a1) in B.items():
                if a0.x + 0.08 < p.x < a1.x - 0.08 and a0.y + 0.08 < p.y < a1.y - 0.08 and a0.z < p.z + 0.5 < a1.z and (a1.z - a0.z) > 0.3:
                    bad.append(('CHAR', s, f, r.name, k)); break
seen = set(); out = []
for x in bad:
    key = x[:2] + (x[3],) if x[0] == 'CHAR' else x[:3]
    if key in seen: continue
    seen.add(key); out.append(x)
for x in out: print('PROPCHECK', *x)
print('PROPCHECK_DONE', len(out), 'groups', len(G))
