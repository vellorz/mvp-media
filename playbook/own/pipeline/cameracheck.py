"""cameracheck.py - the one camera verdict: fast zooms, how much the camera moves, and how it travels, against Rick.

usage: python -I cameracheck.py plan PLAN.json            before building; the PLAN.json of linkcheck.py, plus the zooms inside each scene:
                                                          {"id": "3", "f0": 180, "f1": 300, "place": "kitchen", "zooms": [[196, "his face"], [251, "the key"]]}
       python -I cameracheck.py film FILM [PLAN.json]     sample or finished film; runs camgate.py (35 Rick videos) and travelcheck.py (7 Rick videos)
       python -I cameracheck.py preview FILM [PLAN.json]  the small moving previews of all scenes joined, before any render: does the camera follow the action, any blurred swing; travels and zooms are only noted
A fast zoom changes the picture's size by 2.5 % or more a frame. Every travel is one too (Rick's middle travel is x2.8 in 27 frames), and so is every
through: join. Rick, 35 videos: 4 to 34 a minute, middle 17, nine in ten under 27; 7 of them measured in the cloud at 1080 wide: 16 to 40, middle 26.
The count depends on the picture size, so a larger film is measured on a 1080-wide copy and a smaller one is refused.
Plan 17 to 20 a minute. The same file of his busiest video reads 34 to 40, depending on the machine. A film fails over 40, and with PLAN.json already over 27: then it has zooms that nobody planned (our own limit).
Last line: CAMERA OK | CAMERA FAIL n | CAMERA NOT RUN why. Exit code 0 only for OK."""
import json, os, re, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); LOW, HIGH = 17, 20; BUSIEST, LOOSE = 40, 27


def find(*names):
    up = os.path.dirname(os.path.dirname(H))
    for n in names:
        for base in (up, os.path.join(up, "kit")):
            if os.path.isfile(os.path.join(base, n)): return os.path.join(base, n)


def plan(p):
    try: P = json.load(open(p)); S = P["scenes"]; J = P["joins"]; sec = P.get("seconds") or S[-1]["f1"] / 30
    except Exception as e: print("CAMERA NOT RUN plan can't be read: %r" % e); return 2
    bad = []; own = 0
    for s in S:
        if "zooms" not in s: bad.append("CAMERA FAIL scene %s: no \"zooms\" written, [] when it has none (frames %d-%d)" % (s["id"], s["f0"], s["f1"])); continue
        for z in s["zooms"]:
            own += 1
            if len(z) < 2 or not str(z[1]).strip(): bad.append("CAMERA FAIL scene %s: a zoom without what it lands on (frame %s)" % (s["id"], z[0] if z else "?"))
            elif not s["f0"] <= z[0] < s["f1"]: bad.append("CAMERA FAIL scene %s: zoom outside the scene (frame %s)" % (s["id"], z[0]))
    tr = sum(j["link"] == "travel" or j["link"].startswith("through") for j in J) + sum(len(s.get("travels", [])) for s in S); n = own + tr
    lo, hi = int(LOW * sec / 60), -int(-HIGH * sec // 60)
    print("%d fast zooms planned: %d travels and joins through something, %d inside scenes = %.1f a minute (Rick's middle 17; plan %d to %d for %.0f seconds)" % (n, tr, own, n / sec * 60, lo, hi, sec))
    if n > hi: bad.append("CAMERA FAIL too many fast zooms: %d, at most %d; keep the travels, make the zooms inside scenes slow pushes" % (n, hi))
    if n < lo and sec >= 40: bad.append("CAMERA FAIL too few fast zooms: %d, at least %d" % (n, lo))
    print("\n".join(bad + ["CAMERA FAIL %d" % len(bad) if bad else "CAMERA OK"])); return bool(bad)


def film(f, p=None, small=False):
    cg, tc = find("camfollow/camgate.py"), find("gapkit/camera/travelcheck.py")
    if not cg or not tc: print("CAMERA NOT RUN camgate.py or travelcheck.py is missing, run getkit.sh"); return 2
    if not os.path.isfile(f): print("CAMERA NOT RUN no film " + f); return 2
    import cv2
    w = int(cv2.VideoCapture(f).get(3))
    if w < 1080 and not small: print("CAMERA NOT RUN the film is %d wide, give the 1080-wide file or larger" % w); return 2
    tmp = None
    if w > 1080:
        tmp = tempfile.TemporaryDirectory(); s = os.path.join(tmp.name, "film_1080.mp4")
        if subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f, "-an", "-vf", "scale=1080:-2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", s]).returncode: print("CAMERA NOT RUN no 1080-wide copy could be made"); return 2
        f = s
    go = lambda *c: subprocess.Popen([sys.executable, "-I", *c], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    a, b = go(cg, "check", f), go(tc, f, *(["--plan", p] if p else [])); A, B = a.communicate()[0], b.communicate()[0]; print(A + B); bad = []
    z = re.search(r"crash_zooms/min\s+([\d.]+)", A)
    if not z or a.returncode not in (0, 1): print("CAMERA NOT RUN camgate.py gave no numbers"); return 2
    if b.returncode not in (0, 1) or not re.search(r"^TRAVEL (OK|FAIL)", B, re.M): print("CAMERA NOT RUN travelcheck.py gave no verdict"); return 2
    n = float(z[1])
    if small: print("note: the zoom count is only right on the 1080-wide film")
    elif n > BUSIEST: bad.append("CAMERA FAIL restless: %.1f fast zooms a minute, Rick's busiest video has 34 to 40" % n)
    elif n > LOOSE and p: bad.append("CAMERA FAIL %.1f fast zooms a minute, planned were %d to %d: slow down the small zooms inside scenes" % (n, LOW, HIGH))
    elif n > LOOSE: print("note: %.1f fast zooms a minute, busier than nine in ten of Rick's 35 videos" % n)
    for k in re.findall(r"^\s+(\S+).*\sFAIL", A, re.M):
        if k == "blurred_swings" or small and k == "crash_zooms/min": continue
        if k == "follow_share": bad.append("CAMERA FAIL the camera follows too few of the moving actions, Rick 4 in 10 at least: pan or push with each one"); continue
        if k != "crash_zooms/min" or n < LOW: bad.append("CAMERA FAIL %s outside all 35 Rick videos" % k)
    q = re.search(r"follow_share\s+([\d.]+)", A)      # a small copy reads up to .07 off, so the preview needs a margin (our own .5)
    if small and q and .3375 <= float(q[1]) < .5: bad.append("CAMERA FAIL the camera follows %s of the moving actions, the preview needs .5 (Rick's middle .7, lowest .38)" % q[1])
    s = re.search(r"^\s+blurred_swings\s+(\d+)", A, re.M)
    if not s: print("CAMERA NOT RUN no answer about blurred swings"); return 2
    bad += ["CAMERA FAIL " + l for l in re.findall(r"^\s+(f\d+-\d+ \(.*blurred sideways swing.*)$", A, re.M)]
    T = ["CAMERA" + l[6:] for l in B.splitlines() if re.match(r"TRAVEL FAIL (?!\d+$)", l)]
    if small: print("\n".join("note (too small to be sure, look again in the 1080-wide film): " + l[12:] for l in T))      # 2 of 7 Rick films fail here at 270 wide
    else: bad += T
    print("\n".join(bad + ["CAMERA FAIL %d" % len(bad) if bad else "CAMERA OK"])); return bool(bad)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("plan", "film", "preview"): print(__doc__); print("CAMERA NOT RUN no input"); sys.exit(2)
    sys.exit(plan(a[1]) if a[0] == "plan" else film(a[1], a[2] if len(a) > 2 else None, a[0] == "preview"))
