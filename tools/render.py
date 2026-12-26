"""Render the Manim scene(s) for a paper id, looked up from the charter.

    python tools/render.py diffusion-policy            # 480p preview
    python tools/render.py diffusion-policy -q h       # 1080p60
    python tools/render.py --all -q m                  # every scene in the charter

Videos land in media/videos/<scene-file>/<quality>/.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys

from charter_lib import ROOT, load_papers


def scene_classes(path) -> list[str]:
    src = path.read_text()
    return re.findall(r"^class (\w+)\((?:ResearchScene|Scene|ThreeDScene|MovingCameraScene)\)", src, re.M)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paper", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("-q", "--quality", default="l", choices=list("lmhpk"))
    ap.add_argument("--preview", "-p", action="store_true", help="open the video when done")
    a = ap.parse_args()

    papers = [p for p in load_papers() if p.get("scene")]
    if not a.all:
        papers = [p for p in papers if p["id"] == a.paper]
        if not papers:
            print(f"No scene registered for '{a.paper}'. Scenes exist for:",
                  ", ".join(p["id"] for p in load_papers() if p.get("scene")))
            return 1
    rc = 0
    for p in papers:
        path = ROOT / p["scene"]
        for cls in scene_classes(path):
            cmd = ["manim", f"-q{a.quality}", "--media_dir", str(ROOT / "media"), str(path), cls]
            if a.preview:
                cmd.insert(1, "-p")
            print("$", " ".join(cmd))
            rc |= subprocess.call(cmd, cwd=ROOT)
    return rc


if __name__ == "__main__":
    sys.exit(main())
