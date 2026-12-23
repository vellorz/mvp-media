"""finalcam.py - the last camera step for a finished scene of the Lisbon video: slows the small zooms that count as fast (track K, Dec 22).
The big ones (gate slam, laugh, burnt tarts, lock) stay. Works on the camera keys only; run it LAST, before the shadow and embed steps.
S17 includes S18 (one camera, the move between them).
J2 = S07-S09, after shots/j2cam.py.
usage: python -I finalcam.py IN.blend OUT.blend S05 S11 ...      prints the fast zooms before and after"""
import os, sys
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import camzoom, travel

RANGE = {"J2": (527, 749), "S04": (347, 401), "S05": (401, 467), "S11": (888, 931), "S12": (931, 1002), "S14": (1078, 1121), "S17": (1211, 1357), "S23": (1697, 1799), "S24": (1799, 1876)}
CALM = {"J2": [(555, 578, 3), (596, 614, 3), (680, 734, 3.5)], "S04": [(349, 385, 5)], "S05": [(410, 438, 4)], "S11": [(888, 930, 4)], "S12": [(942, 994, 4)], "S14": [(1096, 1119, 4)], "S17": [(1228, 1262, 4), (1290, 1334, 6)],
        "S23": [(1716, 1780, 8)], "S24": [(1818, 1846, 4), (1846, 1875, 5)]}


def apply(shots):
    for s in shots:
        for c in CALM[s]: print("CALM", s, travel.calm(*c))


if __name__ == "__main__":
    a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); show = lambda t, s: print(t, s, camzoom.events(camzoom.curve(*RANGE[s]), RANGE[s][0]))
    for s in a[2:]: show("BEFORE", s)
    apply(a[2:])
    for s in a[2:]: show("AFTER", s)
    bpy.ops.wm.save_as_mainfile(filepath=a[1])
