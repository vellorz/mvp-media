import subprocess
import sys
import tempfile
import unittest
import json
from pathlib import Path

import shotspec as m

ROOT = Path(__file__).resolve().parent
PLAN = m.read(ROOT / "inputs/shotplan.json")
CAM = m.read(ROOT / "inputs/camera_plan.json")
RESULT = m.compile_plan(PLAN, m.read(ROOT / "inputs/take2_final.words.json"),
                        camplan=CAM, contacts=m.read(ROOT / "inputs/contacts_take2.json"))
SHOTS = {s["id"]:s for s in RESULT["shots"]}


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
        self.assertEqual(keys, [[467,0],[485,0],[494,90],[527,90]])
        self.assertEqual(s["walks"][0]["f0"], 494)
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
                                "--no-lock-plan","--words",words,"--out",out], check=True)
                a,b = m.read(out)["shots"]
                self.assertEqual((a["f0"],a["f1"],b["f0"],b["f1"]), (30,60,60,84))
                self.assertEqual(a["beats"][1]["f"],45)
                self.assertEqual(a["timing_source"],"words")

    def test_locked(self):
        self.assertEqual(len(SHOTS), 25)
        for row in PLAN:
            shot = SHOTS[row["id"]]
            self.assertEqual((shot["f0"], shot["f1"]), (row["f0"], row["f1"]))
            self.assertEqual(shot["timing_source"], "plan+words")
            for b in shot["beats"]:
                self.assertTrue(row["f0"] <= b["f"] < row["f1"])

    def test_opener(self):
        opens = [b for b in SHOTS["S07"]["beats"] if b["action_class"] == "door_open"]
        self.assertEqual(opens, [dict(inst="shopman_1", verb="opens", prop="door",
                                     action_class="door_open", f=564)])

    def test_rick(self):
        self.assertIsNone(SHOTS["S06"]["rick_ref"])
        self.assertEqual(SHOTS["S06"]["rick_class"], "walk_follow")
        self.assertIn(dict(shot="S06", rick_ref_missing=True), RESULT["warnings"])

    def test_track_turns(self):
        turns = m.track_turns(SHOTS)
        self.assertEqual(turns["monk_1"]["keys"],
                         [[401,0],[467,0],[485,0],[494,90],[527,90],[528,45],[583,45]])
        self.assertEqual(turns["shopman_1"]["keys"], [[564,-30],[583,-30]])

    def test_contacts(self):
        rows = m.hand_contacts(SHOTS)
        self.assertEqual([r["kind"] for r in rows],
                         ["pat","pat","grip","tuck","knock","knock","knock","door_open"])
        for r in rows:
            shot = SHOTS[r["shot"]]
            self.assertTrue(shot["f0"] <= r["f0"] < r["f1"] <= shot["f1"])
        self.assertEqual([(r["shot"],r["f0"],r["f1"]) for r in rows if r["kind"]=="knock"],
                         [("S07", f, f+4) for f in (530,538,546)])

    def test_subjects(self):
        self.assertEqual(m.camera_subjects(CAM, []), {"S05":{"recipe":"PROP_recipe"},
                         "S06":{"monk":"monk_1"}, "S07":{"shop_door":"shop_doorL"}})

    def test_unknown(self):
        result = m.compile_plan([dict(PLAN[4], action="monk dances, turns left")])
        self.assertIn("dances",str(result["warnings"]))


if __name__ == "__main__":
    unittest.main()

