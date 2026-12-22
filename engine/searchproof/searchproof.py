#!/usr/bin/env python3
"""searchproof.py: collect search-demand, trend and competitor numbers for video ideas.

Usage:  python3 searchproof.py ideas.json OUTDIR [--only ID]
Needs:  pip install yt-dlp ; hosts suggestqueries.google.com, wikimedia.org,
        trends.google.com, www.youtube.com

ideas.json: [{"id":"C","title":"...",
  "seeds":["william the conqueror"],          # what people would type: suggestions are read for these
  "wiki":["William the Conqueror"],           # exact English Wikipedia titles
  "hook":["guards set fire coronation"],      # phrases for the ACT: competitor search
  "act_words":[["coronation","crowned"],["fire","burn"]]}]  # every group needs a hit = possible repeat

It collects and flags. It never gives the PASS: a person or Claude opens each flagged
video and writes the verdict (see SEARCH_EVIDENCE_GATE.md). A source that could not be
read is written NOT RUN with the reason, never as zero.
"""
import argparse, concurrent.futures as cf, datetime as dt, json, os, re, subprocess, sys, threading, time
import urllib.error, urllib.parse as up, urllib.request as ur
import xml.etree.ElementTree as ET

UA = {"User-Agent": "Mozilla/5.0 (compatible; searchproof/1.0)"}
SHORT_MAX = 90          # seconds, same limit as the story uniqueness gate
PER_PHRASE = 30


def get(url):
    with ur.urlopen(ur.Request(url, headers=UA), timeout=20) as r:
        return r.read()


WIKI_LOCK = threading.Lock()


def get_slow(url):
    """Wikimedia answers 429 to parallel calls: one at a time, and back off."""
    with WIKI_LOCK:
        for wait in (0.5, 3, 6):
            time.sleep(wait)
            try:
                return get(url)
            except urllib.error.HTTPError as e:
                if e.code != 429:
                    raise
        raise RuntimeError("Wikimedia still answers 429; run again later")


def attempt(fn, *a):
    try:
        return {"status": "OK", "data": fn(*a)}
    except Exception as e:
        return {"status": "NOT RUN", "why": f"{type(e).__name__}: {str(e)[:160]}"}


def suggest(seed, where):
    q = {"client": "firefox", "hl": "en", "gl": "us", "q": seed}
    if where == "youtube":
        q["ds"] = "yt"
    raw = get("https://suggestqueries.google.com/complete/search?" + up.urlencode(q))
    return json.loads(raw.decode("utf-8", "replace"))[1]


def wiki(title):
    end = dt.date.today() - dt.timedelta(days=2)
    start = end - dt.timedelta(days=400)
    url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/"
           f"all-access/user/{up.quote(title.replace(' ', '_'), safe='')}/daily/"
           f"{start:%Y%m%d}/{end:%Y%m%d}")
    v = [(i["timestamp"][:8], i["views"]) for i in json.loads(get_slow(url))["items"]]
    n = [x[1] for x in v]
    avg = lambda s: round(sum(s) / len(s)) if s else None
    last, before = avg(n[-30:]), avg(n[-120:-30])
    year = avg(n[-395:-365]) if len(n) >= 395 else None
    peak = max(v[-90:], key=lambda x: x[1])
    return {"days": len(n), "per_day_last30": last, "per_day_90_before": before,
            "change_pct": round(100 * (last / before - 1)) if before else None,
            "same_30_days_last_year": year,
            "vs_last_year_pct": round(100 * (last / year - 1)) if year else None,
            "peak_90d": {"date": peak[0], "views": peak[1]}}


def daily_trends():
    ns = {"ht": "https://trends.google.com/trending/rss"}
    root = ET.fromstring(get("https://trends.google.com/trending/rss?geo=US"))
    return [{"term": i.findtext("title"), "traffic": i.findtext("ht:approx_traffic", None, ns),
             "date": i.findtext("pubDate"),
             "news": [n.findtext("ht:news_item_title", None, ns)
                      for n in i.findall("ht:news_item", ns)][:2]}
            for i in root.iter("item")]


SP_SHORTS = "EgIQCQ%3D%3D"      # YouTube's own search filter: type = Shorts
SP_UNDER_4 = "EgIYAQ%3D%3D"     # YouTube's own search filter: under 4 minutes


def yt(phrase, sp=None):
    target = (f"https://www.youtube.com/results?search_query={up.quote_plus(phrase)}&sp={sp}"
              if sp else f"ytsearch{PER_PHRASE}:{phrase}")
    p = subprocess.run([sys.executable, "-m", "yt_dlp", target, "--playlist-end", str(PER_PHRASE),
                        "--flat-playlist", "-J", "--no-warnings"],
                       capture_output=True, text=True, timeout=90)
    if p.returncode:
        raise RuntimeError(p.stderr.strip()[-160:] or "yt-dlp failed")
    return [{"title": e.get("title") or "", "channel": e.get("channel") or "", "url": e.get("url"),
             "seconds": e.get("duration"), "views": e.get("view_count")}
            for e in json.loads(p.stdout).get("entries", []) if e]


def flag(v, groups):
    t = v["title"].lower()
    v["short"] = "/shorts/" in (v["url"] or "") or bool(v["seconds"] and v["seconds"] <= SHORT_MAX)
    v["names_act"] = bool(groups) and all(any(w.lower() in t for w in g) for g in groups)
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ideas"); ap.add_argument("outdir"); ap.add_argument("--only")
    a = ap.parse_args()
    ideas = [i for i in json.load(open(a.ideas)) if not a.only or i["id"] == a.only]
    os.makedirs(a.outdir, exist_ok=True)
    with cf.ThreadPoolExecutor(6) as ex:
        tr = ex.submit(attempt, daily_trends)
        jobs = {}
        for i in ideas:
            for s in i["seeds"]:
                for w in ("youtube", "google"):
                    jobs[i["id"], "suggest_" + w, s] = ex.submit(attempt, suggest, s, w)
                jobs[i["id"], "yt_demand", s] = ex.submit(attempt, yt, s)
            for t in i["wiki"]:
                jobs[i["id"], "wiki", t] = ex.submit(attempt, wiki, t)
            for h in i["hook"]:
                for name, sp in (("all", None), ("shorts", SP_SHORTS), ("under 4 min", SP_UNDER_4)):
                    jobs[i["id"], "yt_competitors", f"{h} [{name}]"] = ex.submit(attempt, yt, h, sp)
    trends = tr.result()
    json.dump(trends, open(f"{a.outdir}/daily_trends.json", "w"), indent=1, ensure_ascii=False)
    for i in ideas:
        res = {"id": i["id"], "title": i["title"], "run_utc": dt.datetime.now(dt.timezone.utc).isoformat()[:16]}
        for (iid, kind, key), f in jobs.items():
            if iid == i["id"]:
                res.setdefault(kind, {})[key] = f.result()
        seen = {}
        for r in res.get("yt_competitors", {}).values():
            for v in r.get("data", []):
                seen.setdefault(v["url"], flag(v, i.get("act_words", [])))
        hits = sorted((v for v in seen.values() if v["names_act"]), key=lambda v: -(v["views"] or 0))
        words = [w for w in re.findall(r"\w+", " ".join(i["seeds"]).lower()) if len(w) > 3]
        if trends["status"] == "OK":
            res["in_daily_trends"] = [t for t in trends["data"]
                                      if any(w in (t["term"] or "").lower() for w in words)]
        res["to_open"] = hits
        res["all_shorts_seen"] = sorted((v for v in seen.values() if v["short"]), key=lambda v: -(v["views"] or 0))
        json.dump(res, open(f"{a.outdir}/{i['id']}.json", "w"), indent=1, ensure_ascii=False)

        print(f"\n## {i['id']} {i['title']}")
        for kind in ("suggest_youtube", "suggest_google", "wiki"):
            for k, r in res.get(kind, {}).items():
                print(f"{kind} [{k}]: {json.dumps(r.get('data', r), ensure_ascii=False)}")
        for k, r in res.get("yt_demand", {}).items():
            if r["status"] == "OK":
                top = sorted((v["views"] or 0 for v in r["data"]), reverse=True)
                print(f"yt_demand [{k}]: {len(top)} videos, top 5 views {top[:5]}, median {top[len(top)//2] if top else None}")
            else:
                print(f"yt_demand [{k}]: {r}")
        bad = [k for k, r in res.get("yt_competitors", {}).items() if r["status"] != "OK"]
        print(f"competitors: {len(seen)} different videos seen, {len(res['all_shorts_seen'])} short; "
              f"{len(hits)} name the act" + (f"; NOT RUN: {bad}" if bad else ""))
        for v in hits[:12]:
            print(f"  OPEN {'SHORT' if v['short'] else 'long '} {v['views']} views {v['seconds']}s | {v['title']} | {v['channel']} | {v['url']}")


if __name__ == "__main__":
    main()
