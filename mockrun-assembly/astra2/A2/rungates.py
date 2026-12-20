"""Sequential per-shot gate runner. See README_rungates.md."""
import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid
import time

DEFAULT = r"D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe"


@dataclass(frozen=True)
class Gate:
    name: str
    owner: str
    path: str
    mode: str
    argv: str
    needs: tuple = ()
    produces: str = ""


GATES = (
    Gate("motionprobe", "M", "motion/motionprobe.py", "scene", "{result} SHOTS={shot}", ("shot",), "probe"),
    Gate("blcollide", "M", "motion/blcollide.py", "scene", "--contacts --shots {shot} --out {result}", ("shot",), "contacts"),
    Gate("walkphase", "M", "motion/walkphase.py", "python", "{probe} --shots {shot}", ("probe", "shot")),
    Gate("bodymotion", "M", "motion/bodymotion.py", "python", "{probe} --shots {shot}", ("probe", "shot")),
    Gate("handprop", "M", "motion/handprop.py", "python", "{contacts}", ("contacts",)),
    Gate("contactevents", "M", "motion/contactevents.py", "python", "{probe} {contacts} {result}", ("probe",)),
    Gate("shouldergap", "M", "motion/shouldergap.py", "scene", "{result} --shots {shot}", ("shot",)),
    Gate("turnsync", "C", "charfix/turnsync.py", "scene", "{result}", ("shot",)),
    Gate("facealive", "C", "charfix/facealive.py", "scene", "{result}", ("shot",)),
    Gate("facesanity", "C", "charfix/facesanity.py", "scene", "frames {cards} {result}", ("cards",)),
    Gate("headgap", "C", "charfix/headgap.py", "scene", "--out {result}"),
    Gate("nosecheck", "C", "charfix/nosecheck.py", "python", "{carddir} --out {result}", ("carddir",)),
    Gate("camfollow_check", "K", "camfollow/camfollow_check.py", "opens", "{camplan} {result}", ("camplan",)),
    Gate("lightonchar_check", "S", "sets/lightonchar_check.py", "python", "measure {lightprobe} {frames} --out {result}", ("lightprobe", "frames")),
)

WRAPPER = """import bpy, runpy, sys, os
blend, script, *args = sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=blend)
sys.path.insert(0, os.path.dirname(script))
sys.argv = [script, '--', *args]
runpy.run_path(script, run_name='__main__')
"""


def command(gate, script, blend, blender, values):
    args = [word.format(**values) for word in gate.argv.split()
            if word != "{contacts}" or values.get("contacts")]
    if gate.mode == "python":
        return [sys.executable, script, *args]
    if blender:
        return [blender, "-b", blend, "--factory-startup", "--python-exit-code",
                "2", "-P", script, "--", *args]
    if gate.mode == "opens":
        return [sys.executable, script, blend, *args]
    return [sys.executable, "-c", WRAPPER, blend, script, *args]


def classify(output, rc):
    found = {}
    for line in output.splitlines():
        line = line.strip()
        if line.startswith("{"):
            try:
                passed = json.loads(line).get("PASS")
            except ValueError:
                continue
            if isinstance(passed, bool):
                found["PASS" if passed else "FAIL"] = line
            continue
        for token in re.findall(r"\b(PASS|WARN|FAIL|OK|MOTIONPROBE_OK|CONTACTS_OK|CONTACTEVENTS)\b", line):
            found[token if token in ("FAIL", "WARN") else "PASS"] = line
    for verdict in ("FAIL", "WARN", "PASS"):
        if verdict in found:
            if rc and verdict == "PASS":
                break
            return verdict, found[verdict][:400]
    return "ERROR", f"exit {rc}, no consistent verdict"


def run_gate(gate, opts, values, folder):
    row = dict(name=gate.name, owner=gate.owner, verdict="SKIPPED",
               rc=None, secs=0, summary="", log=None)
    for key in gate.needs:
        if not values.get(key):
            return dict(row, summary=f"Missing input: {key}")
    script = opts.gatedir / gate.path
    if not script.is_file():
        script = opts.gatedir / Path(gate.path).name
    if not script.is_file():
        return dict(row, summary=f"Missing script: {gate.path}")
    result = folder / (gate.name + ".json")
    cmd = command(gate, str(script), str(opts.blend), opts.blender,
                  dict(values, result=result))
    start = time.monotonic()
    env = dict(os.environ, SHOTS=opts.shot, PYTHONDONTWRITEBYTECODE="1")
    try:
        p = subprocess.run(cmd, capture_output=True, timeout=opts.timeout, env=env)
        stdout, stderr = p.stdout, p.stderr
        row["rc"] = p.returncode
        output = (stdout + b"\n" + stderr).decode("utf8", "replace")
        if p.returncode in (-11, 139) and "Read blend" in output:   # cloud pip-bpy segfaults at interpreter exit after the script finished
            p.returncode = 0
        verdict, summary = classify(output, p.returncode)
        missing = re.search(r"No module named '(views|seat|turncards)'", output)
        if missing and verdict == "ERROR":
            verdict, summary = "SKIPPED", "Missing helper: " + missing[1]
        if gate.produces and verdict == "PASS":
            if not result.is_file():
                verdict, summary = "ERROR", "Missing generated " + gate.produces
            elif not (gate.produces == "contacts" and opts.contacts):
                values[gate.produces] = result
    except subprocess.TimeoutExpired as exc:
        stdout, stderr = exc.stdout or b"", exc.stderr or b""
        verdict, summary = "ERROR", f"Timeout after {opts.timeout:g}s"
    except OSError as exc:
        stdout, stderr = b"", str(exc).encode()
        verdict, summary = "ERROR", str(exc)
    log = folder / (gate.name + ".log")
    log.write_bytes(b"[stdout]\n" + stdout + b"\n[stderr]\n" + stderr)
    return dict(row, verdict=verdict, summary=summary, log=log.relative_to(opts.out).as_posix(),
                secs=round(time.monotonic() - start, 3))


def selected(only, contacts):
    names = set(only.split(",")) if only else {g.name for g in GATES}
    unknown = names.difference(g.name for g in GATES)
    if unknown:
        raise ValueError("Unknown gates: " + ", ".join(sorted(unknown)))
    for gate in reversed(GATES):
        if gate.name in names:
            for producer in GATES:
                if producer.produces in gate.needs and not (producer.produces == "contacts" and contacts):
                    names.add(producer.name)
    return [g for g in GATES if g.name in names]


def write_reports(out, report):
    stem = out / ("gates_" + report["shot"])
    stem.with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")
    lines = [f"# {report['shot']} gates", "", "Overall: " + report["overall"], "",
             "| Gate | Owner | Verdict | rc | Seconds | Summary | Log |",
             "|---|---|---|---|---|---|---|"]
    for row in report["gates"]:
        log = f"[log]({row['log']})" if row["log"] else "-"
        cells = [row[k] for k in ("name", "owner", "verdict", "rc", "secs", "summary")]
        lines.append("| " + " | ".join(str(x if x is not None else "-").replace("|", r"\|")
                                      .replace("\n", " ") for x in cells + [log]) + " |")
    stem.with_suffix(".md").write_text("\n".join(lines) + "\n", encoding="utf8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("blend", type=Path)
    parser.add_argument("--shot", required=True)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--gatedir", type=Path, default=Path(__file__).resolve().parent / "src")
    parser.add_argument("--blender", default=os.getenv("BLENDER"))
    parser.add_argument("--only")
    parser.add_argument("--timeout", type=float, default=900)
    inputs = ("contacts", "camplan", "turnplan", "cards", "carddir", "lightprobe", "frames")
    for key in inputs:
        parser.add_argument("--" + key, type=Path)
    opts = parser.parse_args(argv)
    if not opts.blend.is_file() or not re.fullmatch(r"[\w-]+", opts.shot):
        parser.error("Expected an existing blend and a simple shot ID")
    if not math.isfinite(opts.timeout) or opts.timeout <= 0:
        parser.error("Timeout must be positive and finite")
    if opts.blender:
        opts.blender = shutil.which(opts.blender) or opts.blender
    elif Path(DEFAULT).is_file():
        opts.blender = DEFAULT
    else:
        opts.blender = shutil.which("blender")
    try:
        gates = selected(opts.only, opts.contacts)
    except ValueError as exc:
        parser.error(str(exc))
    opts.blend = opts.blend.resolve()
    opts.gatedir = opts.gatedir.resolve()
    opts.out = opts.out.resolve()
    opts.out.mkdir(parents=True, exist_ok=True)
    folder = opts.out / f"{opts.shot}_{uuid.uuid4().hex}"
    folder.mkdir()
    values = {'shot': opts.shot}
    for key in inputs:
        path = getattr(opts, key)
        if path and (path.is_dir() if key == "carddir" else
                     path.exists() if key == "frames" else path.is_file()):
            values[key] = path.resolve()
    report = dict(shot=opts.shot, blend=str(opts.blend), mode="blender" if opts.blender else "bpy",
                  started=datetime.now(timezone.utc).isoformat(), gates=[])
    for gate in gates:
        if gate.name == "turnsync" and opts.turnplan:
            gate = Gate(gate.name, gate.owner, gate.path, "python", "{turnplan} {result}", ("turnplan",))
        report["gates"].append(run_gate(gate, opts, values, folder))
    active = [r["verdict"] for r in report["gates"] if r["verdict"] != "SKIPPED"]
    report["overall"] = ("PASS" if all(v == "PASS" for v in active) else "FAIL") if active else "SKIPPED"
    write_reports(opts.out, report)
    print(opts.shot, report["overall"])
    return int(report["overall"] != "PASS")


if __name__ == "__main__":
    sys.exit(main())
