"""Shared helpers for loading and validating the charter."""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CHARTER = ROOT / "charter"
PAPERS = CHARTER / "papers"
SCENES = ROOT / "animations"

REQUIRED = ["id", "title", "year", "domain", "cluster", "tags", "why_it_matters"]


def load_taxonomy() -> dict:
    return yaml.safe_load((CHARTER / "taxonomy.yaml").read_text())["domains"]


def load_papers() -> list[dict]:
    papers = []
    for f in sorted(PAPERS.rglob("*.yaml")):
        p = yaml.safe_load(f.read_text())
        p["_path"] = f
        papers.append(p)
    return papers


def validate(papers: list[dict], tax: dict) -> list[str]:
    errors: list[str] = []
    ids, numbers = {}, {}
    for p in papers:
        rel = p["_path"].relative_to(ROOT)
        for k in REQUIRED:
            if p.get(k) in (None, ""):
                errors.append(f"{rel}: missing '{k}'")
        pid = p.get("id")
        if pid in ids:
            errors.append(f"{rel}: duplicate id '{pid}' (also {ids[pid]})")
        ids[pid] = rel
        num = p.get("number")
        if num and num in numbers:
            errors.append(f"{rel}: duplicate number '{num}' (also {numbers[num]})")
        numbers[num] = rel
        if p["_path"].stem != pid:
            errors.append(f"{rel}: filename must equal id '{pid}'")
        dom, clu = p.get("domain"), p.get("cluster")
        if dom not in tax:
            errors.append(f"{rel}: unknown domain '{dom}' (add it to charter/taxonomy.yaml)")
        elif clu not in tax[dom]["clusters"]:
            errors.append(f"{rel}: unknown cluster '{clu}' in domain '{dom}'")
        if p["_path"].parent != PAPERS / str(dom) / str(clu):
            errors.append(f"{rel}: file should live in charter/papers/{dom}/{clu}/")
        for field in ("script", "scene", "film"):
            target = p.get(field)
            if target and not (ROOT / target).exists():
                errors.append(f"{rel}: {field} '{target}' does not exist")
    for p in papers:
        for b in p.get("builds_on") or []:
            if b not in ids:
                errors.append(f"{p['_path'].relative_to(ROOT)}: builds_on unknown id '{b}'")
    return errors
