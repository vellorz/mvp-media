from pathlib import Path
import sys, ctypes, json, os, shutil, subprocess, runpy
out=Path(__file__).resolve().parent
root=out.parents[1]
if '--' in sys.argv:
    script,*args=sys.argv[sys.argv.index('--')+1:]
    sys.argv=[script,*args]
    try:
        runpy.run_path(script)
    except SystemExit as exc:
        if Path(script).name!='camfollow_check.py' or exc.code not in (0,1):
            raise
else:
    exe=Path('D:/AI/MVP-render/blender-4.2.23-windows-x64/blender.exe')
    temp=Path('D:/AI/mockrun-q/scratch/K1/temp')
    temp.mkdir(exist_ok=True)
    env=dict(os.environ,TEMP=str(temp),TMP=str(temp),BLENDER_USER_RESOURCES=str(temp),PYTHONDONTWRITEBYTECODE='1')
    def launch(label,script,*args):
        m=(ctypes.c_ulonglong*8)()
        m[0]=64
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(m): raise OSError()
        ram=m[2]/2**30
        disk=shutil.disk_usage('D:/').free/2**30
        eligible=ram>=6 and disk>=200
        record=dict(label=label,ram_GiB=ram,disk_GiB=disk,eligible=eligible)
        print(record,flush=True)
        with (out/'resources.jsonl').open('a') as log: print(json.dumps(record),file=log)
        if not eligible: sys.exit(3)
        with (out/(label+'.log')).open('w') as log:
            return subprocess.run([exe,'-b','--factory-startup','--disable-autoexec','-t','2','--python-exit-code','1','-P',__file__,'--',script,*args],env=env,stdout=log,stderr=subprocess.STDOUT).returncode
    bench=out/'bench'
    for mode in ('before','after'):
        if launch(mode,root/'test/test_scene.py',bench,mode): sys.exit(1)
        if launch(mode+'_check',root/'camfollow_check.py',bench/(mode+'.blend'),bench/'camplan.json',bench/(mode+'.json')): sys.exit(1)
    for name,src in [('original',out/'baseline'),('fixed',root)]:
        status=launch(name,root/'test/test_cases.py',out/name,src)
    sys.exit(status)
