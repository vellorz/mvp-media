"""G172 per-kind action cards. The G155/G156/G159/G160 generators drew the TEACHER only, so rickpack trapped on every other kind.
Usage (system python3, PIL):  python3 kindcards.py KIND OUTDIR
Writes into OUTDIR exactly the files the teacher kits have, renamed for KIND:
  KIND_blegsXdangle/Xsplay (G156 airborne legs), KIND_arm_pose_mlift0-7 (G156 hand lift), KIND_arm_pose_crank0-8/knob + creep legs (G159),
  KIND_blegsX* sneak/sit legs + catch arms (G160), hands*.json, and OUTDIR/legs/sit|fall (G155 per-frame sit legs, KIND leg colour).
Geometry is shared: every body kind has the same hem row (cast.HEMY 545 for kid/tall/short/round) and Blender scales the card by BSY,
so only names and leg colour change. The source generators are run unchanged except for the kind name (text substitution)."""
import os, sys, re, runpy, tempfile, shutil
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENS = ['air156/gen_legs156.py', 'air156/gen_arms156.py', 'act159/gen159.py', 'act160/gen160.py']
def run(kind, out):
    out = out if out.endswith('/') else out + '/'; os.makedirs(out, exist_ok=True)
    sys.path.insert(0, '/root/cc/src'); import cast as CA
    if kind not in CA.C: raise SystemExit(f'unknown kind {kind}')
    tmp = tempfile.mkdtemp(prefix='k172_')
    try:
        for g in GENS:
            src = open(os.path.join(KIT, g)).read()
            src = src.replace("'teacher'", repr(kind)).replace('"teacher"', repr(kind)).replace('teacher_', kind + '_')
            p = os.path.join(tmp, os.path.basename(g)); open(p, 'w').write(src)
            argv0 = sys.argv; sys.argv = [p, out]; cwd = os.getcwd(); gd = os.path.dirname(os.path.join(KIT, g)); os.chdir(gd); sys.path.insert(0, gd)
            try: runpy.run_path(p, run_name='__main__')
            except SystemExit: pass
            finally: sys.argv = argv0; os.chdir(cwd); sys.path.remove(gd)
        # G155 sit/fall legs: same rows, KIND leg colour (teacher's LEGC (78,68,80) = cast.dk(teacher legs, 0.8))
        legc = CA.dk(tuple(CA.C[kind].get('legs', (40, 36, 40))), 0.8)
        src = open(os.path.join(KIT, 'sit155/gen155.py')).read()
        src = re.sub(r'LEGC=\([0-9, ]+\)', 'LEGC=' + repr(tuple(legc[:3]) + (255,)), src)
        p = os.path.join(tmp, 'gen155.py'); open(p, 'w').write(src)
        argv0 = sys.argv; sys.argv = [p, out + 'legs']
        try: runpy.run_path(p, run_name='__main__')
        finally: sys.argv = argv0
    finally: shutil.rmtree(tmp, ignore_errors=True)
    bad = [f for f in os.listdir(out) if f.startswith('teacher_')] if kind != 'teacher' else []
    if bad: raise SystemExit(f'teacher cards leaked: {bad[:5]}')
    return out
if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2]); print('KINDCARDS OK', sys.argv[1])
