"""Run with bpy: python -I -B test/test_cases.py OUTDIR [source_dir]. No render."""
import json, sys, runpy, traceback
from pathlib import Path
import bpy
from mathutils import Matrix
root = Path(__file__).resolve().parents[1]
args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
out = Path(args[0]).resolve()
src = Path(args[1]).resolve() if len(args)>1 else root
sys.path.insert(0,str(src))
import camfollow as cf
out.mkdir(exist_ok=True, parents=True)
results = {}

def run(case):
    sys.argv = ['test_scene.py', str(out), 'before']
    runpy.run_path(str(src/'test/test_scene.py'))
    scene = bpy.context.scene
    objects = bpy.data.objects
    cam = objects['cam_K1']
    plan = json.loads((out/'camplan.json').read_text())
    a,b = plan['shots']
    scene.frame_set(1)
    if case == 'parent':
        rig = bpy.data.objects.new('rig',None)
        scene.collection.objects.link(rig)
        rig.rotation_euler.z = 0.8
        scene.frame_set(1)
        cam.parent = rig
        # Bake inverse rotation into local transforms so parent space is nontrivial.
        for f in (1,120):
            scene.frame_set(f)
            cam.matrix_basis = Matrix.Rotation(-0.8,4,'Z') @ cam.matrix_basis
            cam.keyframe_insert('location',frame=f)
            cam.keyframe_insert('rotation_euler',frame=f)
    elif case in ('QUATERNION','ZXY'):
        cam.rotation_mode = case
        cam.rotation_euler.x = 1.466
        if case == 'QUATERNION':
            cam.rotation_quaternion = Matrix.Rotation(1.466,4,'X').to_quaternion()
            cam.keyframe_insert('rotation_quaternion',frame=1)
    elif case == 'dolly':
        for f,y in ((1,-7),(120,-5.6)):
            cam.location.y = y
            cam.keyframe_insert('location',frame=f)
            cam.data.lens = -30*y/7
            cam.data.keyframe_insert('lens',frame=f)
        def lenses():
            values=[]
            for f in range(1,121):
                scene.frame_set(f)
                values.append(cam.data.lens)
            return values
        baseline = lenses()
    elif case == 'overrun':
        a['follow'][0]['f1'] = 145
    elif case == 'two':
        a['f1'] = 240
        plan['shots'] = [a]
        scene.timeline_markers.remove(scene.timeline_markers['K2'])
        a['follow'] += b['follow']
        obj = objects['parcel']
        for f in range(130,191):
            scene.frame_set(f)
            obj.location.x = 2.6 - 4.5*min(1,max(0,(f-140)/40))
            obj.keyframe_insert('location',index=0,frame=f)
    elif case == 'armature':
        rig = bpy.data.objects.new('skeleton',bpy.data.armatures.new('bones'))
        scene.collection.objects.link(rig)
        objects['walker'].parent = rig
        a['follow'][0]['subject'] = rig.name
    elif case == 'whip':
        b['whip_in'] = {'frames':5,'dir':1,'deg':35}
    elif case == 'shift':
        cam.data.shift_x,cam.data.shift_y = 0.06,-0.08   # 0.13 put the walker outside the frame at f20 before any follow (a framing fault, not a follow fault)
    elif case == 'portrait':
        scene.render.resolution_x,scene.render.resolution_y = 1440,2560
    cf.apply_plan(plan)
    planfile, report = out/(case+'.plan.json'), out/(case+'.json')
    planfile.write_text(json.dumps(plan))
    sys.argv = ['camfollow_check.py',str(planfile),str(report)]
    try:
        runpy.run_path(str(src/'camfollow_check.py'))
    except SystemExit as error:
        if error.code not in (0,1): raise
    result=json.loads(report.read_text())
    if case == 'dolly':
        result['max_lens_error']=max(abs(x-y) for x,y in zip(baseline,lenses()))
        result['PASS'] &= result['max_lens_error']<1e-4
    return result

for case in ('parent','QUATERNION','ZXY','dolly','overrun','two','armature','whip','shift','portrait'):
    try:
        results[case]=run(case)
    except Exception:
        results[case]=dict(PASS=False,error=traceback.format_exc())
    (out/'cases.json').write_text(json.dumps(results,indent=2))
if not all(r['PASS'] for r in results.values()):
    raise RuntimeError('See cases.json')
