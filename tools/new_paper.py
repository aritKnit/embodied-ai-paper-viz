"""Scaffold a new paper entry (and optionally a Manim scene).

Example:
    python tools/new_paper.py --id rdt-1b --title "RDT-1B: ..." --year 2024 \
        --domain embodied-ai --cluster vla-foundation-models --arxiv 2410.07864 --scene

New domains or clusters must be added to charter/taxonomy.yaml first.
"""
from __future__ import annotations

import argparse
import sys

import yaml

from charter_lib import PAPERS, ROOT, SCENES, load_taxonomy

SCENE_TEMPLATE = '''"""{title} ({year})  -- {url}"""
from manim import *

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]))
from animations.common.style import *  # noqa: E402,F403


class {cls}(ResearchScene):
    paper_id = "{id}"
    paper_title = "{short}"
    paper_year = {year}

    def construct(self):
        self.title_card()
        # TODO: {viz}
        self.wait(1)
'''


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--year", required=True, type=int)
    ap.add_argument("--domain", required=True)
    ap.add_argument("--cluster", required=True)
    ap.add_argument("--arxiv")
    ap.add_argument("--venue", default="arXiv")
    ap.add_argument("--authors", default="")
    ap.add_argument("--tags", default="", help="comma separated")
    ap.add_argument("--builds-on", default="", help="comma separated ids")
    ap.add_argument("--why", default="TODO")
    ap.add_argument("--viz", default="TODO")
    ap.add_argument("--scene", action="store_true", help="also create a Manim scene stub")
    a = ap.parse_args()

    tax = load_taxonomy()
    if a.domain not in tax or a.cluster not in tax[a.domain]["clusters"]:
        print(f"Unknown {a.domain}/{a.cluster}; add it to charter/taxonomy.yaml first.")
        return 1
    out = PAPERS / a.domain / a.cluster / f"{a.id}.yaml"
    if out.exists():
        print(f"{out} already exists")
        return 1
    url = f"https://arxiv.org/abs/{a.arxiv}" if a.arxiv else None
    scene_rel = None
    if a.scene:
        sdir = SCENES / a.domain / a.cluster / a.id
        sdir.mkdir(parents=True, exist_ok=True)
        cls = "".join(w.capitalize() for w in a.id.replace("_", "-").split("-")) + "Scene"
        (sdir / "scene.py").write_text(SCENE_TEMPLATE.format(
            title=a.title, year=a.year, url=url or "", cls=cls, id=a.id,
            short=a.title.split(":")[0], viz=a.viz))
        scene_rel = str((sdir / "scene.py").relative_to(ROOT))
    entry = {
        "id": a.id, "title": a.title, "year": a.year, "venue": a.venue, "authors": a.authors,
        "arxiv": a.arxiv, "url": url, "domain": a.domain, "cluster": a.cluster,
        "tags": [t for t in a.tags.split(",") if t],
        "builds_on": [t for t in a.builds_on.split(",") if t],
        "why_it_matters": a.why, "viz_idea": a.viz, "scene": scene_rel,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(yaml.safe_dump(entry, sort_keys=False, allow_unicode=True, width=100))
    print("Created", out.relative_to(ROOT), "and", scene_rel or "(no scene)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
