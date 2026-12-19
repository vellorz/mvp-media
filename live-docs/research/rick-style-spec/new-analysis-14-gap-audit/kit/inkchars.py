"""Rule 592 (owner approved 2026-12-06): characters keep their ink, sets/props/vehicles get none (Rick's newest five).
Call apply() right after lib.ink() in a build script, or let kit/rickify.py (RK_NOPROPINK default 1) do it on a built blend.
Removes (not just hides) every lib.ink hull ('<name>_ink' with GN modifier 'hull') whose source object is not a character part."""
import bpy
def _is_char(o):
    while o is not None:
        if o.get("chr") or any(c.name.upper().startswith("CAST") for c in o.users_collection): return True
        o = o.parent
    return False
def apply(remove=True):
    n = 0
    for o in list(bpy.data.objects):
        if not (o.name.endswith("_ink") and any(m.name == "hull" for m in o.modifiers)): continue
        if _is_char(o.parent): continue
        if remove: bpy.data.objects.remove(o, do_unlink=True)
        else: o.hide_render = True
        n += 1
    print("INKCHARS removed" if remove else "INKCHARS hidden", n, "set/prop hulls (rule 592)")
    return n
def gate():
    left = [o.name for o in bpy.data.objects if o.name.endswith("_ink") and any(m.name == "hull" for m in o.modifiers)
            and not o.hide_render and not _is_char(o.parent)]
    print("INKCHARS_GATE", "PASS" if not left else "FAIL", len(left), left[:5]); return not left
