import subprocess
import sys
import tempfile
import unittest
import json
from pathlib import Path

import shotspec as m

ROOT = Path(__file__).resolve().parent
PLAN = m.read(ROOT / "../inputs/plan/shotplan.json")
SHOTS = {s["id"]:s for s in m.compile_plan(PLAN)["shots"]}


class ShotTests(unittest.TestCase):
    def test_paper(self):
        s = SHOTS["S05"]
        beats = s["beats"]
        self.assertEqual([b["verb"] for b in beats], ["pats","pulls","glances","tucks"])
        self.assertEqual(s["props"], [dict(name="paper", holder_inst="monk_1",
                         contact=[[beats[1]["f"], beats[3]["f"]]])])

    def test_turn(self):
        s = SHOTS["S06"]
        keys = s["turnplan"]["monk_1"]["keys"]
        self.assertEqual([a for f,a in keys], [0,90])
        self.assertLessEqual(keys[-1][0], s["f0"]+.3*(s["f1"]-s["f0"]))
        self.assertEqual(s["walks"][0]["dir"], "+X")
        self.assertEqual(s["camera"][0]["cls"], "truck-follow")
        self.assertEqual(len(s["cast"]), 3)

    def test_door(self):
        s = SHOTS["S07"]
        self.assertEqual(len(s["cast"]), 2)
        beats = {b["action_class"]: b for b in s["beats"]}
        self.assertIn("door_open", beats)
        self.assertEqual(beats["lean_out"]["inst"], "shopman_1")
        props = {p["name"]:p["contact"] for p in s["props"]}
        f = beats["knock"]["f"]
        self.assertEqual(props["door"], [[f+i,f+i+4] for i in (0,8,16)])
        self.assertEqual(props["spoon"], [[beats["show_prop"]["f"],s["f1"]]])
        self.assertEqual([c["cls"] for c in s["camera"]], ["push","hold","pan-follow"])

    def test_words(self):
        with self.subTest(case="alignment"):
            files = [tempfile.NamedTemporaryFile(dir=ROOT, delete=False) for _ in range(3)]
            for file in files:
                file.close()
                self.addCleanup(Path(file.name).unlink, missing_ok=True)
            plan, words, out = [Path(file.name) for file in files]
            plan.write_text(json.dumps(PLAN[4:6]))
            data = [dict(word=w,start=t,end=t+.1) for w,t in
                    [("Secret!",1),("pulls",1.5),("Next",2),("door",2.1)]]
            for obj in (data, {"words":data}):
                words.write_text(json.dumps(obj))
                subprocess.run([sys.executable,ROOT/"shotspec.py","--plan",plan,
                                "--words",words,"--out",out], check=True)
                a,b = m.read(out)["shots"]
                self.assertEqual((a["f0"],a["f1"],b["f0"],b["f1"]), (30,60,60,84))
                self.assertEqual(a["beats"][1]["f"],45)
                self.assertEqual(a["timing_source"],"words")

    def test_unknown(self):
        result = m.compile_plan([dict(PLAN[4], action="monk dances, turns left")])
        self.assertIn("dances",str(result["warnings"]))


if __name__ == "__main__":
    unittest.main()

