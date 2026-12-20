"""Run with CHARFIX pointing to the directory containing views.py."""
import json
import os
from pathlib import Path
import subprocess
import sys
from contextlib import nullcontext
from tempfile import TemporaryDirectory
import unittest

import cv2
import numpy as np
from PIL import Image

ROOT = Path(os.environ.get("CHARFIX", Path(__file__).resolve().parents[1]))
sys.path[:0] = [str(ROOT), str(ROOT / "checks")]
import views
import seat
import turnsync
import armsx_check

cv2.setNumThreads(1)
cv2.ocl.setUseOpenCL(False)


def fixture_dir(name):
    if "TRACK_FIXTURES" in os.environ:
        folder = Path(os.environ["TRACK_FIXTURES"]) / name
        folder.mkdir(exist_ok=True)
        return nullcontext(folder)
    return TemporaryDirectory()


class TrackC(unittest.TestCase):
    def test_yaw(self):
        for yaw in range(-180, 181):
            with self.subTest(yaw=yaw):
                self.assertEqual(views.view_code(views.body_step(yaw)), views.view_code(yaw))

    def test_plans(self):
        for kind, allowed in zip("ABCD", [(1,), (3,), (4,), (5, 6)]):
            with self.subTest(kind=kind):
                plan = views.plan([(0, 0), (10, 120)], 0, 12, kind)
                ids = [(f, s["body_yaw"]) for f, s in plan.items()]
                self.assertEqual(ids[-1][1], 120)
                changes = [f for f, y in ids[1:] if y != ids[f-1][1]]
                span = changes[-1] - changes[0] + 1
                self.assertIn(span, allowed)
                self.assertEqual(turnsync.turn_lengths(ids), [(changes[0], changes[-1], span)])

    def verdict(self, pairs, expected, reason=None):
        report = turnsync.judge({"x": dict(enumerate(pairs))})
        self.assertEqual(report["verdict"], expected, report)
        if reason:
            self.assertIn(reason, report["chars"]["x"]["first"][0][1])

    def test_mismatch(self):
        self.verdict([(["F"], ["QR"])], "FAIL", "body F head QR")

    def test_two(self):
        self.verdict([(["F", "F"], ["F"])], "FAIL", "two torso")

    def test_snap(self):
        # Q (Dec 20): a 1 f snap is allowed until Q14 settles Rick's snaps; a 2 f half-turn fails
        self.verdict([([v], [v]) for v in ("F", "F", "B", "B")], "PASS")

    def test_two(self):
        self.verdict([([v], [v], [v]) for v in ("F", "F", "QR", "B", "B", "B")], "FAIL", "2 f")

    def test_four(self):
        self.verdict([([v], [v], [str(i)]) for i, v in
                      enumerate(("F", "QR", "PR", "PR", "B"))], "PASS")

    def cli(self, check, expected, *args):
        proc = subprocess.run([sys.executable, "-I", "-B", ROOT / "checks" / check, *args],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, int(expected == "FAIL"), proc.stderr)
        self.assertIn(expected, proc.stdout)
        return proc.stdout

    def disc(self, bump):
        a = np.zeros((1024, 1024, 4), np.uint8)
        skin = (251, 244, 241, 255)
        cv2.ellipse(a, (512, 544), (402, 387), 0, 0, 360, skin, -1)
        if bump:
            cv2.circle(a, (914, 570), 25, skin, -1)
        with fixture_dir(self._testMethodName) as d:
            Image.fromarray(a).save(Path(d) / "toy_h_neutral@QR.png")
            plain = np.zeros((1024, 1024, 4), np.uint8); cv2.ellipse(plain, (512, 544), (402, 387), 0, 0, 360, skin, -1)
            Image.fromarray(plain).save(Path(d) / "toy_h_back.png")            # baselines are required since C-A2 review
            Image.fromarray(plain).save(Path(d) / "toy_h_neutral@F.png")
            out = Path(d) / "rep.json"
            self.cli("nosecheck.py", "FAIL" if bump else "PASS", d, "--out", out)
            rep = json.loads(out.read_text())
            self.assertEqual(rep["cards"], 2)   # the @F baseline is a card too
            if bump:
                self.assertIn("nose bump", rep["fails"][0]["why"][0])

    def test_bump(self):
        self.disc(True)

    def test_plain(self):
        self.disc(False)

    def arms(self, count=2, ring=False):
        torso = np.zeros((400, 500, 4), np.uint8)
        cloth = (140, 180, 220, 255)
        torso[20:380, 30:470] = cloth
        a = np.zeros_like(torso)
        ink = (50, 28, 42, 255)
        for x in (120, 380):
            cv2.fillConvexPoly(a, np.int32([[x, 180], [x, 220], [250, 200]]), ink)
            cv2.line(a, (x, 200), (250, 200), ink, 14)
            cv2.line(a, (x, 100), (x, 220), ink, 22)
        for x in (120, 380)[:count]:
            cv2.circle(a, (x, 185), 36, ink, -1)
        if ring:
            cv2.circle(a, (120, 185), 26, cloth, 4)
        return armsx_check.check_one(torso, a, {"arms_dz": 0.012})

    def test_solid(self):
        self.assertEqual(self.arms(), [])

    def test_ring(self):
        self.assertIn("non-ink", str(self.arms(ring=True)))

    def test_one(self):
        self.assertIn("visible mittens 1", str(self.arms(1)))

    def sheet(self, gap, expected):
        with fixture_dir(self._testMethodName) as d:
            path = Path(d) / "sheet.json"
            path.write_text(json.dumps({"tiles": [{"gap_hw": gap}]}))
            self.cli("headgap.py", expected, "--sheet", path)

    def test_float(self):
        self.sheet(0.05, "FAIL")

    def test_seated(self):
        self.sheet(-0.078, "PASS")

    def test_seat_signs(self):
        row = seat.head_paste_row(125, 2, 1, 544)
        z = seat.head_card_centre_z(0, 2, 1, 544)
        self.assertAlmostEqual((125 - row - (544 + 387)/2) / 402, -0.078)
        self.assertAlmostEqual((z - (544 + 387 - 512) - 1850) / 804, -0.078)


if __name__ == "__main__":
    unittest.main(verbosity=2)
