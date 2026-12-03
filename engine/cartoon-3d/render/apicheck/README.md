# apicheck: frame checks on Claude API credit (not the claude.ai weekly limit)
Builders call this instead of in-session visual-verifier passes. Judges sampled frames of the finished 2K master (or style stills) against rules 473, 476, 477, 479, flat-2D-vs-rich-world contrast, plus the stills-judgeable lookcheck rows 9/11/13/14/16/17/18/20/28 (`lookcheck_rows.json`; row 12 = R479; rows 1-8,10,15,19,21,23-27 stay measured by lookcheck.py).

    export ANTHROPIC_API_KEY=...        # from the cloud env variable; never in chat or the repo
    pip install anthropic pillow
    python3 apicheck.py --video master.mp4 --n 24 --out verify/apicheck --rules lookcheck_rows.json --label lyon-r1
    python3 apicheck.py --frames STILLS_DIR --out ... --dry-run      # cost estimate, no key
    python3 spend_summary.py                                          # total vs the $100 credit (expires 2026-12-18)

Defaults: claude-opus-5-5 (override --model claude-sonnet-5-5 / claude-haiku-5-5 for cheaper bulk), Batch API (50% off, results in minutes), prompt caching on the rules block, effort low, frames downscaled to 1280 px. `--sync` skips batch. Every call appends tokens + USD to SPEND_LOG.jsonl (override APICHECK_SPEND_LOG). Output: REPORT.md (per-rule PASS/FAIL, fail frames + evidence, OVERALL for blocking rules) and results.json. Add rules with more `--rules extra.json` files: {"rules":[{"id","blocking","text"}]}.
Caveat: a model verdict on stills is a verifier read, not a measurement; lookcheck.py measured rows still run. Rules 476/477 are judged per frame only; castcount/scalecheck probes stay authoritative once coded.
