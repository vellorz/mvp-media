"""S250 kflockcheck.py: run Codex T165 kfcheck on keyframes.py KFLOCK output (or any frame vs its Blender plate).
usage: python3 sets-kit/kflockcheck.py LOCKROOT [--vs-plate GEN_FRAME.png]
 - LOCKROOT/lock_<shot>_<a>_<b>/key_A.png -> key_B.png with mask_A/B alpha (dilated 3 px) as explicit character masks:
   a locked-camera pair must show NO set change (set/colour/flicker flags = a set fault to fix before generation).
 - --vs-plate: compare a generated frame against that clip's plate.png (route A) with mask_A|mask_B: flags = AI background drift.
Writes kfcheck.json per clip dir; exit 1 if any pair is flagged."""
import sys, json, tempfile, shutil, os
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kfcheck
def mask_png(src, dst, size):
    a = Image.open(src).split()[-1].point(lambda v: 255 if v > 8 else 0).filter(ImageFilter.MaxFilter(7))
    Image.merge("RGB", (a, a, a)).resize(size).save(dst)
def run(clip, gen=None):
    t = Path(tempfile.mkdtemp()); (t / "mask").mkdir()
    A = clip / "key_A.png"; B = Path(gen) if gen else clip / "key_B.png"; P = clip / "plate.png"
    first = P if gen else A
    size = Image.open(first).size
    Image.open(first).convert("RGB").save(t / "a.png"); Image.open(B).convert("RGB").resize(size).save(t / "b.png")
    for n, m in (("a.png", "mask_A.png"), ("b.png", "mask_B.png")): mask_png(clip / m, t / "mask" / n, size)
    if gen:   # union of both key masks on both sides: the generated character may sit anywhere between them
        ma = np.array(Image.open(t / "mask" / "a.png")); mb = np.array(Image.open(t / "mask" / "b.png")); u = np.maximum(ma, mb)
        Image.fromarray(u).save(t / "mask" / "a.png"); Image.fromarray(u).save(t / "mask" / "b.png")
    r = kfcheck.check(t, dict(shot=clip.name, frame=0, file="a.png", next="b.png")); shutil.rmtree(t)
    return r
if __name__ == "__main__":
    root = Path(sys.argv[1]); gen = sys.argv[sys.argv.index("--vs-plate") + 1] if "--vs-plate" in sys.argv else None
    clips = [root] if (root / "key_A.png").exists() else sorted(p for p in root.rglob("lock_*") if (p / "key_A.png").exists())
    bad = 0
    for c in clips:
        r = run(c, gen); bad += bool(r["flags"]); (c / "kfcheck.json").write_text(json.dumps(r, indent=1))
        print(c.name, "set%%%.2f dLab %s thin %s flags %s" % (r["changed_pct"], [round(x, 1) for x in r["delta_lab"]], r["thin_pct"], ",".join(r["flags"]) or "-"))
    sys.exit(1 if bad else 0)
