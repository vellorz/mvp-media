#!/usr/bin/env python3
"""apicheck.py - frame checks on the Claude API (not the claude.ai weekly limit).

Samples frames from a video (or takes a folder of jpg/png), sends each with the rule
text to Claude, writes REPORT.md (PASS/FAIL per rule, frames named) + results.json and
appends every call's token use and dollar cost to SPEND_LOG.jsonl.

  python3 apicheck.py --video master.mp4 --n 24 --out out/ [--rules extra.json]
  python3 apicheck.py --frames DIR --out out/ --dry-run     # no key needed: cost estimate
  python3 apicheck.py ... --sync                            # no batch (fast, 2x price)

Needs MVP_CLAUDE_KEY (or ANTHROPIC_API_KEY). Batch API (50% off) + prompt caching on the rules block.
"""
import argparse, base64, glob, io, json, os, subprocess, sys, tempfile, time, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MODEL = "claude-opus-5-5"
# $ per 1M tokens (input, output, cache read, cache write 5m = 1.25x input); batch = 50% off
PRICES = {"claude-opus-5-5": (4.0, 20.0, 0.20), "claude-sonnet-5-5": (2.0, 10.0, 0.10),
          "claude-haiku-5-5": (0.10, 0.50, 0.01), "claude-fable-5-2": (8.0, 40.0, 0.20)}
EDGE = 1280  # longest image edge sent (1440x2560 masters are downscaled)

def load_rules(extra):
    rules = json.load(open(os.path.join(HERE, "rules.json")))["rules"]
    for p in extra or []:
        rules += json.load(open(p))["rules"]
    return rules

def sample_video(video, n, d):
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", video]).decode())
    paths = []
    for i in range(n):
        t = dur * (i + 0.5) / n
        p = os.path.join(d, f"t{t:07.2f}.jpg")
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", video,
                               "-frames:v", "1", "-q:v", "2", p])
        paths.append(p)
    return paths

def img_b64(path):
    from PIL import Image
    im = Image.open(path).convert("RGB")
    im.thumbnail((EDGE, EDGE))
    b = io.BytesIO(); im.save(b, "JPEG", quality=88)
    return base64.standard_b64encode(b.getvalue()).decode()

def system_block(rules):
    txt = ("You are a strict visual verifier for a cartoon video: flat 2D ink-outlined character cards in a "
           "3D world. For ONE frame, judge each rule below from the image only. Verdicts: PASS, FAIL, or NA "
           "(not judgeable from this frame). Be conservative: FAIL only on clear visible evidence, and give "
           "one short sentence of evidence (what/where) per rule.\n\n" +
           "\n\n".join(f"[{r['id']}] {r['text']}" for r in rules))
    return [{"type": "text", "text": txt, "cache_control": {"type": "ephemeral"}}]

def schema(rules):
    return {"type": "object", "additionalProperties": False, "required": ["rows"], "properties": {"rows": {
        "type": "array", "items": {"type": "object", "additionalProperties": False,
        "required": ["id", "verdict", "evidence"], "properties": {
            "id": {"type": "string", "enum": [r["id"] for r in rules]},
            "verdict": {"type": "string", "enum": ["PASS", "FAIL", "NA"]},
            "evidence": {"type": "string"}}}}}}

def params(model, rules, path):
    return {"model": model, "max_tokens": 1500,
            "system": system_block(rules),
            "output_config": {"effort": "low", "format": {"type": "json_schema", "schema": schema(rules)}},
            "messages": [{"role": "user", "content": [
                {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": img_b64(path)}},
                {"type": "text", "text": "Judge every rule for this frame."}]}]}

def cost(model, u, batch):
    pi, po, pc = PRICES.get(model, PRICES[DEFAULT_MODEL])
    f = 0.5 if batch else 1.0
    inp = getattr(u, "input_tokens", 0) or 0; out = getattr(u, "output_tokens", 0) or 0
    cr = getattr(u, "cache_read_input_tokens", 0) or 0; cw = getattr(u, "cache_creation_input_tokens", 0) or 0
    return f * (inp * pi + out * po + cr * pc + cw * pi * 1.25) / 1e6

def log_spend(path, rec):
    with open(path, "a") as f:
        f.write(json.dumps(rec) + "\n")

CAST_TEXT = ("These are %d frames sampled across one cartoon video (contact sheet, left-to-right, top-to-bottom). "
    "Rule 476 cast variety, cross-frame: count the DISTINCT character designs (hair/hat, coat colour, build) that appear. "
    "FAIL if the same 2-3 designs account for more than 35%% of all character appearances (one design appearing in more than "
    "35%% of character-bearing frames) or the cast is clearly the same few clones repeated. PASS if the cast is varied. "
    "NA if fewer than 4 frames show characters. Give one short sentence of evidence, including your distinct-design count.")

def cast_pass(client, model, frames, cols=6):
    """One sync call on a contact sheet of every sampled frame (cross-frame rule 476 cap)."""
    from PIL import Image
    ims = [Image.open(p).convert("RGB") for p in frames]
    tw = 320; th = int(tw * ims[0].height / ims[0].width)
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    b = io.BytesIO(); sheet.save(b, "JPEG", quality=88)
    sch = {"type": "object", "additionalProperties": False, "required": ["verdict", "evidence"], "properties": {
        "verdict": {"type": "string", "enum": ["PASS", "FAIL", "NA"]}, "evidence": {"type": "string"}}}
    m = client.messages.create(model=model, max_tokens=600,
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": sch}},
        messages=[{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": base64.standard_b64encode(b.getvalue()).decode()}},
            {"type": "text", "text": CAST_TEXT % len(frames)}]}])
    c = cost(model, m.usage, False)
    log_spend(os.path.join(HERE, "SPEND_LOG.jsonl"), {"ts": datetime.datetime.utcnow().isoformat() + "Z", "label": "cast-pass",
        "model": model, "batch": False, "frame": "contactsheet", "in": m.usage.input_tokens, "out": m.usage.output_tokens, "usd": round(c, 5)})
    try: return json.loads(m.content[0].text), c
    except Exception: return None, c

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video"); ap.add_argument("--frames"); ap.add_argument("--n", type=int, default=24)
    ap.add_argument("--out", required=True); ap.add_argument("--rules", action="append")
    ap.add_argument("--model", default=DEFAULT_MODEL); ap.add_argument("--sync", action="store_true")
    ap.add_argument("--no-cast", action="store_true"); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--label", default="")
    ap.add_argument("--spend-log", default=os.environ.get("APICHECK_SPEND_LOG", os.path.join(HERE, "SPEND_LOG.jsonl")))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rules = load_rules(a.rules)
    tmp = tempfile.mkdtemp()
    if a.video: frames = sample_video(a.video, a.n, tmp)
    elif a.frames: frames = sorted(glob.glob(os.path.join(a.frames, "*.jpg")) + glob.glob(os.path.join(a.frames, "*.png")))
    else: sys.exit("give --video or --frames")
    print(f"{len(frames)} frames, {len(rules)} rules, model {a.model}, {'sync' if a.sync else 'batch'}")
    reqs = {f"f{i:03d}": params(a.model, rules, p) for i, p in enumerate(frames)}
    names = {k: os.path.basename(p) for k, p in zip(reqs, frames)}
    if a.dry_run:
        est_in = len(frames) * 1700  # ~1.3k image + prompt, rough
        pi, po, _ = PRICES[a.model]
        est = (est_in * pi + len(frames) * 400 * po) / 1e6 * (1 if a.sync else 0.5)
        print(f"DRY RUN: ~${est:.2f} estimated (upper bound, caching lowers it). Nothing sent.")
        return
    import anthropic
    key = os.environ.get("MVP_CLAUDE_KEY") or os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("No key: set MVP_CLAUDE_KEY (preferred) or ANTHROPIC_API_KEY")
    # explicit base_url so a session-set ANTHROPIC_BASE_URL cannot redirect calls
    client = anthropic.Anthropic(api_key=key, base_url="https://api.anthropic.com")
    results = {}
    if a.sync:
        for k, p in reqs.items():
            m = client.messages.create(**p)
            results[k] = (m.content[0].text if m.content else "", m.usage)
    else:
        from anthropic.types.messages.batch_create_params import Request
        b = client.messages.batches.create(requests=[Request(custom_id=k, params=p) for k, p in reqs.items()])
        print("batch", b.id)
        while b.processing_status != "ended":
            time.sleep(20); b = client.messages.batches.retrieve(b.id)
        for r in client.messages.batches.results(b.id):
            if r.result.type == "succeeded":
                m = r.result.message
                results[r.custom_id] = (m.content[0].text if m.content else "", m.usage)
            else:
                results[r.custom_id] = ("ERR " + r.result.type, None)
    per, total = {}, 0.0
    cast = None
    if not a.no_cast:
        cast, ctot = cast_pass(client, a.model, frames)
        total += ctot
    for k, (txt, u) in results.items():
        try: rows = json.loads(txt)["rows"]
        except Exception: rows = []
        per[names[k]] = rows
        if u is not None:
            c = cost(a.model, u, not a.sync); total += c
            log_spend(a.spend_log, {"ts": datetime.datetime.utcnow().isoformat() + "Z", "label": a.label or a.video or a.frames,
                "model": a.model, "batch": not a.sync, "frame": names[k], "in": u.input_tokens, "out": u.output_tokens,
                "cache_read": getattr(u, "cache_read_input_tokens", 0), "cache_write": getattr(u, "cache_creation_input_tokens", 0), "usd": round(c, 5)})
    json.dump(per, open(os.path.join(a.out, "results.json"), "w"), indent=1)
    lines = [f"# apicheck report ({len(frames)} frames, {a.model})", f"Spend this run: ${total:.3f} (log: {a.spend_log})", "",
             "| rule | verdict | fail frames | evidence |", "|---|---|---|---|"]
    overall = True
    for r in rules:
        fails = [(f, x["evidence"]) for f, rows in per.items() for x in rows if x["id"] == r["id"] and x["verdict"] == "FAIL"]
        judged = sum(1 for rows in per.values() for x in rows if x["id"] == r["id"] and x["verdict"] != "NA")
        v = "FAIL" if fails else ("PASS" if judged else "NA")
        if fails and r.get("blocking"): overall = False
        ev = "; ".join(f"{f}: {e}" for f, e in fails[:3])
        lines.append(f"| {r['id']} | {v} | {len(fails)}/{judged} | {ev} |")
    if cast:
        fails = cast.get("verdict") == "FAIL"
        if fails: overall = False
        lines.append(f"| R476-CAST | {cast.get('verdict')} | whole-video | {cast.get('evidence','')} |")
    unparsed = [f for f, rows in per.items() if not rows]
    if unparsed: lines += ["", f"UNPARSED/ERRORED frames (re-run): {', '.join(unparsed)}"]
    lines += ["", f"OVERALL (blocking rules): {'PASS' if overall and not unparsed else 'FAIL'}"]
    open(os.path.join(a.out, "REPORT.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
