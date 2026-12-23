"""travelcheck.py - does the camera travel like Rick's, in the finished or preview film? (Q, Dec 23)

usage: python -I travelcheck.py FILM [--plan PLAN.json] [--json MOTION.json]      reads the JOINED FILM (a 270-pixel-wide preview is enough)
With --plan every join planned as "travel" must be found in the film. MOTION.json is a saved result of camtravel.py (skips the measuring).
Last line: TRAVEL OK | TRAVEL FAIL n | TRAVEL NOT RUN why. Exit code 0 only for OK. Limits: limits_travel.json."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)


def deep(t): return t["n"] >= 12 and not .7 < t["zoom"] < 1.4
def sideways(t): return .77 < t["zoom"] < 1.3 and abs(t["dx"]) > .5


def main(a):
    val = lambda k: a[a.index(k) + 1] if k in a else None; L = json.load(open(os.path.join(H, "limits_travel.json"))); film = a[0]; bad = []
    if val("--json"): d = json.load(open(val("--json"))); T, J, sec = d["travels"], d["joins"], d["seconds"]
    else:
        import camtravel
        if not os.path.exists(film): print("TRAVEL NOT RUN no film " + film); return 2
        M, fps = camtravel.motion(film)
        if len(M) < 30: print("TRAVEL NOT RUN film unreadable or shorter than a second"); return 2
        J, T = camtravel.events(M); sec = (len(M) + 1) / fps
    m = sec / 60; end = round(sec * 30); D = [t for t in T if deep(t)]; S = [t for t in T if sideways(t)]; med = L["median"]
    say = lambda s, f=None: bad.append("TRAVEL FAIL " + s + ("" if f is None else " (frames %d-%d)" % f))
    print("%d travels, %.1f a minute (Rick %.1f, lowest %.1f); %d of them go in or out, %.1f a minute (Rick %.1f, lowest %.1f); %d only sideways; %d plain cuts" % (len(T), len(T) / m, med["travels_per_min"], L["travels_per_min_min"], len(D), len(D) / m, med["depth_travels_per_min"], L["depth_travels_per_min_min"], len(S), len(J)))
    for t in T: print("   f%d-%d %s size x%.2f, moves %.2f widths, fastest %.0f %% a frame" % (t["f0"], t["f1"], "deep" if deep(t) else "sideways" if sideways(t) else "small", t["zoom"], t["shift"], t["peak"] * 100))
    if sec >= 40:
        if len(T) / m < L["travels_per_min_min"]: say("too few travels: %.1f a minute" % (len(T) / m))
        if len(D) / m < L["depth_travels_per_min_min"]: say("too few travels that go in or out: %.1f a minute" % (len(D) / m))
        if len(T) >= 4 and len(S) / len(T) > L["sideways_share_max"]: say("%.0f %% of the travels only swing sideways, Rick %.0f %% at most" % (100 * len(S) / len(T), 100 * L["sideways_share_max"]))
        if len(J) / m > L["plain_cuts_per_min_max"]: say("%.1f plain cuts a minute" % (len(J) / m))
    e = [0] + [x for t in T for x in (t["f0"], t["f1"])] + [end]
    for x, y in zip(e[::2], e[1::2]):
        if (y - x) / 30 > L["longest_without_travel_s_max"]: say("%.0f seconds without a travel" % ((y - x) / 30), (x, y))
    for t in T:
        if t["peak"] > L["peak_max"]: say("travel too fast, %.0f %% of the picture a frame" % (100 * t["peak"]), (t["f0"], t["f1"]))
        if t["n"] > L["frames_max"]: say("travel of %d frames is too long" % t["n"], (t["f0"], t["f1"]))
    if val("--plan"):
        P = json.load(open(val("--plan")))
        for j in P["joins"]:
            if j["link"] == "travel" and not any(t["f0"] - 6 <= j["f"] <= t["f1"] + 6 for t in T): say("planned travel isn't in the film", (j["f"] - 15, j["f"] + 15))
            if any(abs(c[0] - j["f"]) <= 3 for c in J) and j["link"] == "travel": say("a plain cut where a travel is planned", (j["f"] - 3, j["f"] + 3))
    print("\n".join(bad + ["TRAVEL FAIL %d" % len(bad) if bad else "TRAVEL OK"])); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("TRAVEL NOT RUN no input"); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
