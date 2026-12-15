"""S204: route Poly Haven ph() props through the Rick-matched asset library (asset-lib/api/alib.py, branch ajqd7l).
ALIB=1 turns it on; ALIBDIR = asset-lib dir (default ../asset-lib, else /home/user/alibwt/asset-lib).
Same id, base on loc z, rot about Z, uniform scale. Unknown ids or any failure fall back to the raw scan (returns False)."""
import os, sys
_A = None; _OFF = False
def _lib():
    global _A, _OFF
    if _A is not None or _OFF: return _A
    if os.environ.get("ALIB", "0") != "1": _OFF = True; return None
    here = os.path.dirname(os.path.abspath(__file__))
    for d in (os.environ.get("ALIBDIR", ""), os.path.join(here, "..", "asset-lib"), "/home/user/alibwt/asset-lib"):
        if d and os.path.exists(os.path.join(d, "api", "alib.py")):
            os.environ.setdefault("ALIB_ROOT", d); sys.path.insert(0, os.path.join(d, "api"))
            import alib; _A = alib; return _A
    print("ALIBHOOK no asset-lib found"); _OFF = True; return None
KEEP_RAW = {"lifebuoy", "hanging_industrial_lamp", "caged_hanging_light", "fir_sapling"}   # callers use the returned objects
def place(name, loc, rz=0.0, s=1.0):
    if name in KEEP_RAW: return False
    only = [x for x in os.environ.get("ALIBONLY", "").split(",") if x]   # S233: route only these ids (others stay raw)
    if only and name not in only: return False
    a = _lib()
    if a is None or name not in a.catalog()["assets"]: return False
    try:
        var = os.environ.get("ALIBVAR_" + name, "")   # S233 per-prop variant, e.g. ALIBVAR_ArmChair_01=rick_recolor_teal
        kw = {"variant": var} if var else {}
        a.place(name, loc=tuple(loc), rot=rz, scale=s, name="ph_" + name, **kw); print("ALIBHOOK", name, var); return True
    except Exception as ex:
        print("ALIBHOOK fallback", name, ex); return False
