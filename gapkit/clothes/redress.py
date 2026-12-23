"""redress.py - gives people in a finished scene file new outfits without touching their motion. (Q, Dec 23)

usage: python3.11 -I redress.py IN.blend OUT.blend CARDS_DIR OLD=NEW [OLD=NEW ...]     OLD, NEW = names of the body cards (soldier=siege)
       python3.11 -I redress.py IN.blend --list                                         which outfits are in the file
The new cards must be drawn on the same blank (tailor.py), otherwise head and legs no longer fit. A person drawn twice in OLD changes twice."""
import glob, os, re, sys


def main(a):
    import bpy
    bpy.ops.wm.open_mainfile(filepath=a[0]); R = re.compile(r"(?:cards__)?(.+?)_btop_y([+-]\d+)"); have = {}
    for i in bpy.data.images:
        m = R.search(os.path.basename(i.filepath) or i.name) or R.search(i.name)
        if m: have.setdefault(m[1].split("__")[-1].removeprefix("hem_"), []).append((i, m[2]))
    print("outfits in the file:", ", ".join("%s (%d views)" % (k, len(v)) for k, v in sorted(have.items())))
    if a[1] == "--list": return 0
    n = 0
    for p in a[3:]:
        old, new = p.split("=")
        if old not in have: print("REDRESS FAIL no outfit " + old); return 1
        for i, v in have[old]:
            f = os.path.join(a[2], "%s_btop_y%s.png" % (new, v))
            if not os.path.exists(f): print("REDRESS FAIL missing " + f); return 1
            j = bpy.data.images.load(f); assert tuple(j.size) == tuple(i.size) or abs(j.size[0] / j.size[1] - i.size[0] / i.size[1]) < .01, (f, "other shape", tuple(j.size), tuple(i.size)); j.colorspace_settings.name = i.colorspace_settings.name; j.alpha_mode = i.alpha_mode; j.pack(); i.user_remap(j); n += 1
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a[1]), compress=True); print("REDRESS OK %d pictures changed" % n); return 0


if __name__ == "__main__":
    r = main(sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__) or 2; sys.stdout.flush(); os._exit(r)
