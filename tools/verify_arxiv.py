"""Check every paper's arXiv id against the arXiv API: the title must match.

Needs internet access to export.arxiv.org (runs in CI on every push).
Exit code 1 if any title does not match closely enough.
"""
from __future__ import annotations

import difflib
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

from charter_lib import load_papers

API = "https://export.arxiv.org/api/query?max_results=100&id_list="
NS = {"a": "http://www.w3.org/2005/Atom"}


def norm(s: str) -> str:
    s = s.lower().replace("π", "pi")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def main() -> int:
    papers = [p for p in load_papers() if p.get("arxiv")]
    ids = [str(p["arxiv"]) for p in papers]
    found: dict[str, str] = {}
    for i in range(0, len(ids), 40):
        chunk = ids[i:i + 40]
        with urllib.request.urlopen(API + ",".join(chunk), timeout=60) as r:
            root = ET.fromstring(r.read())
        for e in root.findall("a:entry", NS):
            aid = e.find("a:id", NS).text.rsplit("/", 1)[-1]
            aid = re.sub(r"v\d+$", "", aid)
            found[aid] = " ".join(e.find("a:title", NS).text.split())
        time.sleep(3)
    bad = 0
    for p in papers:
        aid = str(p["arxiv"])
        got = found.get(aid)
        if not got:
            print(f"MISSING  {p['id']:<32} {aid}")
            bad += 1
            continue
        ratio = difflib.SequenceMatcher(None, norm(p["title"]), norm(got)).ratio()
        ok = ratio > 0.6 or norm(got) in norm(p["title"]) or norm(p["title"]) in norm(got)
        tag = "ok      " if ok else "MISMATCH"
        bad += 0 if ok else 1
        print(f"{tag} {p['id']:<32} {aid}  {ratio:.2f}  arXiv: {got}")
    print(f"\n{len(papers) - bad}/{len(papers)} arXiv ids verified")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
