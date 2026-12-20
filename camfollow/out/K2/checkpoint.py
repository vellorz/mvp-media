from pathlib import Path
import json,sys,collections
p=Path("K2_REPORT.json")
data=json.loads(p.read_text()) if p.exists() else []
classes="FOLLOWS PARTIAL STATIC OTHER UNSURE".split()
for i,line in enumerate(sys.stdin.read().strip().splitlines(),int(sys.argv[1])):
    code,thing,why=line.split("|")
    name=f"E{i:02}"
    assert len(data)==i
    row=dict(id=name,moving_thing=thing,camera=classes["FPSOU".index(code[0])],zoom=dict(i="in",o="out",n="none")[code[1]],confidence=int(code[2:])/100,reason=why)
    data.append(row)
    p.write_text(json.dumps(data,indent=2))
    with open("PARTIAL.md","a") as f:
        print(f"INFERRED from subject vs scenery in ../../tasks/K2_strips/{name}.jpg -> {p}: {thing}, {row['camera']}, {row['zoom']}, {row['confidence']}. {why}",file=f)
    Path("../../tasks/K2_PROGRESS.md").write_text(f"MEASURED done through {name} in camfollow/out/K2/K2_REPORT.json and PARTIAL.md (visual review of tasks/K2_strips).\n"+(f"In progress. Next E{i+1:02}.\n" if i<29 else "Next verify and finalize RESULT.md.\n"))
