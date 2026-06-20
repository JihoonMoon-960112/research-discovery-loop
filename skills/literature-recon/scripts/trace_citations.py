#!/usr/bin/env python3
"""Trace citation graph for seed papers via Semantic Scholar Graph API (free, no key).

Usage:
    python3 trace_citations.py DOI:10.1038/nature11233 arXiv:1706.03762 ...
    python3 trace_citations.py --limit 30 PMID:23000000

Output: JSON to stdout — for each seed, its metadata + references (past) + citations (future),
each with citationCount so downstream agents can rank seminal vs frontier.
No API key required; be polite with rate limits (sleeps between calls).
"""
import sys, json, time, urllib.request, urllib.parse

BASE = "https://api.semanticscholar.org/graph/v1/paper"
PAPER_FIELDS = "title,year,citationCount,authors,externalIds,venue"
EDGE_FIELDS = "title,year,citationCount,authors,externalIds"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "literature-recon/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if attempt == 2:
                return {"_error": str(e), "_url": url}
            time.sleep(2 * (attempt + 1))
    return {"_error": "unreachable"}


def trace(seed, limit):
    meta = get(f"{BASE}/{urllib.parse.quote(seed, safe=':')}?fields={PAPER_FIELDS}")
    refs = get(f"{BASE}/{urllib.parse.quote(seed, safe=':')}/references?fields={EDGE_FIELDS}&limit={limit}")
    time.sleep(1)
    cites = get(f"{BASE}/{urllib.parse.quote(seed, safe=':')}/citations?fields={EDGE_FIELDS}&limit={limit}")
    time.sleep(1)
    return {
        "seed": seed,
        "paper": meta,
        "references": refs.get("data", refs) if isinstance(refs, dict) else refs,
        "citations": cites.get("data", cites) if isinstance(cites, dict) else cites,
    }


def main(argv):
    limit = 30
    seeds = []
    i = 0
    while i < len(argv):
        if argv[i] == "--limit":
            limit = int(argv[i + 1]); i += 2
        else:
            seeds.append(argv[i]); i += 1
    if not seeds:
        print(__doc__); sys.exit(1)
    out = [trace(s, limit) for s in seeds]
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
