# usage: python3 run.py LOG TIMEOUT blender args...
import subprocess, sys, time, resource
log, to = sys.argv[1], int(sys.argv[2])
t = time.time()
with open(log, "w") as f:
    p = subprocess.Popen(sys.argv[3:], stdout=f, stderr=subprocess.STDOUT)
    try: rc = p.wait(timeout=to)
    except subprocess.TimeoutExpired: p.kill(); p.wait(); rc = "TIMEOUT"
    ru = resource.getrusage(resource.RUSAGE_CHILDREN)
    f.write(f"\nRUN rc={rc} wall={time.time()-t:.1f}s peakRSS={ru.ru_maxrss/1024/1024:.2f}GB\n")
