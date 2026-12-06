"""Rule 583 (PA1, owner approved 2026-12-06 18:39Z): point / wave / present / reach / throw arms extend to 0.90-1.05x the relaxed
arm length (Rick max 1.09x, Antigravity T011); never past 1.10x. Before: our POSE3 targets topped out at 0.78x of L0 measured from
the real (slid) root, because targets were drawn from the torso-edge shoulder while the root slides toward the neck and drops.

apply(L, k=0.97): wraps L.apose. An EXTENDED key = hand outward of the shoulder edge (hx <= -0.15 * q) and above the waist
(hz >= -0.20 * q), q = arm length / adult arm, or any call with reach=<x>. Its target is pushed along the root->hand direction until
root->hand = k * L0, measured from the root this key slides to (same _u_for_hand the rig uses). Close-in keys (akimbo, belly, chin,
clap, cross, hanging) are untouched; a key already longer than 1.10 L0 is pulled in to 1.10. The soft C curve stays (ARC min bow).
Opt-out per call: reach=False."""
import math
HX_OUT, HZ_MIN, K, KMAX = -0.15, -0.20, 0.97, 1.10
def apply(L, k=K):
    if getattr(L, "_reach583", False): return
    orig = L.apose
    def apose(ch, sx, f, hx, hz, *a, reach=None, **kw):
        L0 = ch.get("arm3_L0", L.ARM3_L0); q = L0 / 0.469
        ext = reach not in (None, False) or (reach is None and hx <= HX_OUT * q and hz >= HZ_MIN * q)
        if reach is not False:
            root = kw.get("root", a[4] if len(a) > 4 else None)
            u, dz = L._u_for_hand(ch, hx, hz, sx) if root is None else (root, L.ROOT_DZ * (1 - root))
            shx = L.GEO["tall"][1]; A = ch["A"][sx]
            x0 = A.get("x0", A["piv"].location.x)
            # shoulder-edge frame (inward +): root sits (shx - |x0|*u) inward of the edge... use the same maths as _arm3_bake
            ex = sx * shx; rx = x0 * u
            vx = (ex - sx * hx) - rx; vz = hz - dz          # root -> hand, in character-root space (z from the rest root height)
            c = math.hypot(vx, vz)
            want = (reach if isinstance(reach, (int, float)) and reach is not True else k) * L0 if ext else min(c, KMAX * L0)
            if c > 1e-6 and (ext or c > KMAX * L0):
                s = want / c; Hx = rx + vx * s; Hz = dz + vz * s
                hx = (ex - Hx) * sx; hz = Hz
                ch.setdefault("reachlog", []).append((f, sx, round(c / L0, 2), round(want / L0, 2)))
        return orig(ch, sx, f, hx, hz, *a, **kw)
    L.apose = apose; L._reach583 = True
