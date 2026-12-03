#!/usr/bin/env python3
"""Sum SPEND_LOG.jsonl: total USD, by label, against the $100 credit (expires 2026-12-18)."""
import json, sys, collections, os
p = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "SPEND_LOG.jsonl")
t, by = 0.0, collections.Counter()
for l in open(p):
    r = json.loads(l); t += r["usd"]; by[r["label"]] += r["usd"]
print(f"total ${t:.2f} of $100 credit (${100-t:.2f} left)")
for k, v in by.most_common(): print(f"  ${v:.2f}  {k}")
