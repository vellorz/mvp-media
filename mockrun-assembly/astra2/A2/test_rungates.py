import json
import shutil
from pathlib import Path
import subprocess
import sys
import uuid
import unittest

import rungates as r


class Runner(unittest.TestCase):
    def setUp(self):
        self.root = Path.cwd() / uuid.uuid4().hex
        self.root.mkdir()
        self.addCleanup(shutil.rmtree, self.root)
        self.blend = self.root / "test shot.blend"
        self.blend.touch()
        self.contacts = self.root / "input data.json"
        self.contacts.write_text("{}")

    def invoke(self, only, *args, code=0):
        p = subprocess.run([sys.executable, r.__file__, self.blend, "--shot", "S06",
                            "--out", self.root, "--gatedir", self.root, "--only", only,
                            *args], capture_output=True, text=True)
        self.assertEqual(p.returncode, code, p.stderr)
        report = json.loads((self.root / "gates_S06.json").read_text())
        self.assertEqual(set(report), {"shot", "blend", "started", "mode", "overall", "gates"})
        md = (self.root / "gates_S06.md").read_text()
        self.assertIn("Overall: " + report["overall"], md)
        for row in report["gates"]:
            self.assertEqual(set(row), {"name", "owner", "verdict", "rc", "secs", "summary", "log"})
            self.assertIn("| " + row["name"] + " |", md)
        return report

    def test_verdicts(self):
        for verdict, source in [
            ("PASS", "print('PASS | fine')"),
            ("FAIL", "print('FAIL'); sys.exit(1)"),
            ("ERROR", "sys.exit(1)"),
            ("WARN", "print('WARN', file=sys.stderr)"),
            ("ERROR", "import time; time.sleep(5)")]:
            with self.subTest(source=source):
                (self.root / "handprop.py").write_text(
                    "import sys\nassert sys.argv[1].endswith('input data.json')\n" + source)
                report = self.invoke("handprop,camfollow_check", "--contacts", self.contacts,
                                     "--timeout", "0.5" if "sleep" in source else "5",
                                     code=int(verdict != "PASS"))
                row, skip = report["gates"]
                self.assertEqual(row["verdict"], verdict)
                self.assertEqual(skip["verdict"], "SKIPPED")
                self.assertIn("camplan", skip["summary"])
                self.assertIn("[stderr]", (self.root / row["log"]).read_text())
                if "sleep" in source:
                    self.assertIn("Timeout", row["summary"])
                    self.assertIsNone(row["rc"])

    def test_dependencies(self):
        self.assertEqual([g.name for g in r.selected("bodymotion,walkphase", None)],
                         ["motionprobe", "walkphase", "bodymotion"])
        self.assertEqual(self.invoke("camfollow_check", code=1)["overall"], "SKIPPED")

    def test_commands(self):
        gates = {g.name: g for g in r.GATES}
        values = dict(shot="S06", result="out", camplan="camera plan.json")
        def build(name, blender=None):
            return r.command(gates[name], "script", "a.blend", blender, values)
        self.assertEqual(build("blcollide", "blender"),
                         ["blender", "-b", "a.blend", "--factory-startup", "--python-exit-code",
                          "2", "-P", "script", "--", "--contacts", "--shots", "S06", "--out", "out"])
        self.assertEqual(build("motionprobe"), [sys.executable, "-c", r.WRAPPER,
                                                "a.blend", "script", "out", "SHOTS=S06"])
        compile(r.WRAPPER, "wrapper", "exec")
        self.assertEqual(build("camfollow_check"), [sys.executable, "script", "a.blend", "camera plan.json", "out"])
        self.assertEqual(build("camfollow_check", "pc")[-3:], ["--", "camera plan.json", "out"])

    def test_native_formats(self):
        for output, expected in [('{"PASS": false}', "FAIL"), ("CONTACTS_OK 42 frames", "PASS"),
                                 ("SHOULDERGAP FAIL 1/2", "FAIL"),
                                 ("IDLECHECK FAIL\nREPEATCHECK OK", "FAIL"),
                                 ("WALKPHASE OK 0/0 walks pass", "PASS")]:
            self.assertEqual(r.classify(output, 0)[0], expected)
