#!/usr/bin/env python3
"""Verify references in a report against Crossref / Europe PMC (existence + metadata + retraction).

Layer 1-3 of the CiteAudit-style gate (existence, metadata match, retraction).
Layer 4 (claim grounding) needs an LLM reading the passage — done by the agent, not here.

Usage:
    python3 verify_references.py refs.csv
    # refs.csv columns: id,title   (id = DOI / 'PMID:123' / 'arXiv:2401.0001')
    # or pass DOIs/PMIDs directly:
    python3 verify_references.py 10.1038/nature11233 PMID:23000000

Output: per-reference status — VERIFIED / TITLE_MISMATCH / NOT_FOUND / RETRACTED (JSON to stdout).
Fabricated citations (NOT_FOUND) and RETRACTED must be removed from the report before finalizing.
No API key. Free: Crossref REST + Europe PMC REST.
"""
import sys, csv, json, time, re, subprocess, urllib.parse, difflib

UA = "reference-verifier/1.0 (mailto:research@example.org)"


def get(url):
    """Fetch JSON via curl (uses system cert store — avoids macOS Python SSL cert failures
    that would otherwise mark real papers as NOT_FOUND, i.e. false fabrication flags).
    Captures HTTP status so a genuine 404 (fabricated DOI) is distinguished from a
    transport failure (network down) — the two must not be conflated."""
    try:
        out = subprocess.run(
            ["curl", "-sS", "--max-time", "30", "-w", "\n%{http_code}",
             "-H", f"User-Agent: {UA}", url],
            capture_output=True, text=True, timeout=40,
        )
        if out.returncode != 0:
            return {"_error": out.stderr.strip() or f"curl rc={out.returncode}"}
        body, _, code = out.stdout.rpartition("\n")
        code = code.strip()
        if code == "404":
            return {"_http": 404}
        if code and code not in ("200", "201"):
            return {"_error": f"HTTP {code}"}
        return json.loads(body)
    except FileNotFoundError:
        return {"_error": "curl not found — install curl"}
    except json.JSONDecodeError:
        return {"_error": "non-JSON response body"}
    except Exception as e:
        return {"_error": str(e)}


def norm(s):
    return re.sub(r"\s+", " ", (s or "").lower().strip())


def title_sim(a, b):
    return round(difflib.SequenceMatcher(None, norm(a), norm(b)).ratio(), 2)


def check_crossref(doi, claimed_title):
    d = get(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}")
    if d.get("_http") == 404:
        return {"found": False}
    if "_error" in d:
        return {"_error": d["_error"]}
    if d.get("status") != "ok":
        return {"found": False}
    m = d["message"]
    title = (m.get("title") or [""])[0]
    retracted = any(
        "retract" in (u.get("type", "") + u.get("label", "")).lower()
        for u in m.get("update-to", [])
    ) or "retraction" in norm(" ".join(m.get("subtype", []) if isinstance(m.get("subtype"), list) else [m.get("subtype", "")]))
    return {
        "found": True, "title": title, "year": (m.get("issued", {}).get("date-parts", [[None]])[0][0]),
        "retracted": retracted,
        "title_sim": title_sim(claimed_title, title) if claimed_title else None,
    }


def check_epmc(pmid, claimed_title):
    d = get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:{pmid}%20AND%20SRC:MED&format=json&resultType=core")
    if "_error" in d or "_http" in d:
        return {"_error": d.get("_error", f"HTTP {d.get('_http')}")}
    res = d.get("resultList", {}).get("result", [])
    if not res:
        return {"found": False}
    m = res[0]
    title = m.get("title", "")
    # Europe PMC flags retractions in commentCorrectionList / pubTypeList
    pubtypes = norm(json.dumps(m.get("pubTypeList", {})))
    retracted = "retracted" in pubtypes or "retraction" in pubtypes
    return {
        "found": True, "title": title, "year": m.get("pubYear"),
        "retracted": retracted,
        "title_sim": title_sim(claimed_title, title) if claimed_title else None,
    }


def verify(ref_id, claimed_title=""):
    ref_id = ref_id.strip()
    if ref_id.upper().startswith("PMID:"):
        info = check_epmc(ref_id.split(":", 1)[1], claimed_title)
    elif ref_id.lower().startswith("arxiv:"):
        return {"id": ref_id, "status": "MANUAL_ARXIV", "note": "arXiv id — verify via arxiv.org/abs/"}
    else:
        info = check_crossref(re.sub(r"^doi:", "", ref_id, flags=re.I), claimed_title)
    if "_error" in info:
        return {"id": ref_id, "status": "CHECK_ERROR", "note": f"network/API error — re-run, do NOT treat as fabricated ({info['_error'][:80]})"}
    if not info.get("found"):
        return {"id": ref_id, "status": "NOT_FOUND", "note": "fabricated or wrong identifier — REMOVE"}
    if info.get("retracted"):
        return {"id": ref_id, "status": "RETRACTED", "title": info.get("title"), "note": "do not cite — REMOVE"}
    sim = info.get("title_sim")
    if claimed_title and sim is not None and sim < 0.6:
        return {"id": ref_id, "status": "TITLE_MISMATCH", "claimed": claimed_title,
                "actual": info.get("title"), "title_sim": sim, "note": "id resolves but title differs — check"}
    return {"id": ref_id, "status": "VERIFIED", "title": info.get("title"), "year": info.get("year"), "title_sim": sim}


def main(argv):
    rows = []
    if len(argv) == 1 and argv[0].endswith(".csv"):
        with open(argv[0]) as f:
            for r in csv.DictReader(f):
                rows.append((r.get("id") or r.get("doi_or_id") or "", r.get("title", "")))
    else:
        rows = [(a, "") for a in argv]
    out = []
    for rid, title in rows:
        if rid:
            out.append(verify(rid, title)); time.sleep(0.3)
    summary = {}
    for r in out:
        summary[r["status"]] = summary.get(r["status"], 0) + 1
    print(json.dumps({"summary": summary, "results": out}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    main(sys.argv[1:])
