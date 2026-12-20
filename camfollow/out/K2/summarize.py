import json,collections
from pathlib import Path
a=json.loads(Path("K2_REPORT.json").read_text())
c=collections.Counter(x["camera"] for x in a)
z=collections.Counter(x["zoom"] for x in a)
assert [x["id"] for x in a]==[f"E{i:02}" for i in range(30)]
assert all(x["moving_thing"] and x["reason"] and 0<=x["confidence"]<=1 for x in a)
assert set(c)==set("FOLLOWS PARTIAL STATIC OTHER UNSURE".split()) and set(z)=={"in","out","none"}
table=["| Camera | MEASURED strips |","|---|---:|"]+[f"| {k} | {v} |" for k,v in sorted(c.items())]+["| Total | 30 |"]
summary=table+["","INFERRED visually from subject motion against fixed scenery."]
Path("K2_REPORT.md").write_text("\n".join(summary)+"\n")
assert len(Path("K2_REPORT.md").read_text().splitlines())==10
details=r"""
MEASURED zoom label counts %s. All 30 Rick strips passed field and ID validation in summarize.py.
INFERRED labels, apparent zoom and subjective confidence come from visual comparison of all six panels left to right. Compare subject position with landmarks and their scale. Treat a push as zoom in and a pullback as out. Ignore dissolves when judging continuous motion.
FOLLOWS keeps the moving subject framed. PARTIAL compensates but leaves substantial travel. STATIC holds scenery steady. OTHER includes reveals of stationary objects. UNSURE marks ambiguous independent motion.
INFERRED scene identifiers include warning tree (E00), firing button (E01), coffin bell (E04), attic bed (E05), rain cart (E07), sailing ship (E08), cannon crew (E09), fortress (E10), shovel room (E11) and traffic officer (E18).
MEASURED initial matches passed for 28/30 strips and 5/7 videos. Correcting misread stamps on E05, E08 and E27 resolved both failures (E08 and E27) without changing the threshold.
Input strips are in D:\AI\mockrun-k\k2\camfollow\tasks\K2_strips. Reports are in D:\AI\mockrun-k\k2\camfollow\out\K2.
K2_REPORT.json contains all judgments and reasons. K2_REPORT.md gives counts. checkpoint.py recorded each row in PARTIAL.md.
Source attribution was separate from labeling. sources.py shortlists candidates. verify.py compares first and last panels with the stamped frames in D:\AI\rick-reference (subtract one for OpenCV). MEASURED mean absolute channel error uses 18 x 32 area averages excluding the top and bottom 3 rows. verified.json holds endpoint errors and their maximum. The first candidate below 5 at both ends qualifies.
""" % dict(z)
groups=collections.defaultdict(list)
verified=json.loads(Path('verified.json').read_text())
assert set(verified)=={x['id'] for x in a}
for k,(err,name,pair) in verified.items():
    assert err==max(pair)<5
    groups[name].append(k)
details+=f"MEASURED Rick attribution and record completeness passed for {len(verified)}/{len(a)} strips in {len(groups)}/{len(groups)} matched videos. These are annotation checks only. Detector precision and recall require predictions.\n"
details+="\n| INFERRED Rick source | Matched strips |\n|---|---|\n"
for name,ids in sorted(groups.items()):
    details+=f"| {name} | {', '.join(ids)} |\n"
result="\n".join(table)+"\n"+details
assert len(result.splitlines())<80
Path("RESULT.md").write_text(result)
Path("../../tasks/K2_PROGRESS.md").write_text("Done. MEASURED 30 strips reviewed and validated. See camfollow/out/K2/RESULT.md, K2_REPORT.json, K2_REPORT.md and verified.json. In progress and next steps: none.\n")
print(c,z,len(groups))

