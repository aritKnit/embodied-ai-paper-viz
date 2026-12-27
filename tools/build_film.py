"""Render every section of a paper's film and join them into one video.

    python tools/build_film.py diffusion-policy            # 480p, quick check
    python tools/build_film.py diffusion-policy -q h       # 1080p
    python tools/build_film.py diffusion-policy -s 4 6     # only some sections
    python tools/build_film.py diffusion-policy -s 4 --join   # redo section 4 of a finished film

Output: media/films/<number>-<id>-<height>p.mp4 and a matching .srt file.
The number (E01, R01, ...) is the paper's place in the viewing order, from its YAML.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from charter_lib import ROOT, load_papers

QUALITY = {"d": ("854,480", 5), "l": ("854,480", 15), "m": ("1280,720", 30), "h": ("1920,1080", 30)}


def stamp(t: float) -> str:
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def subtitles(paper_id: str, names: list[str], offsets: list[float]) -> str:
    out, n = [], 1
    for name, off in zip(names, offsets):
        log = json.loads((ROOT / "media" / "beats" / paper_id / f"{name.lower()}.json").read_text(encoding="utf-8"))
        for beat in log["beats"]:
            parts = re.findall(r"[^.?!]+[.?!]+(?:\s|$)|[^.?!]+$", beat["text"])
            total, t = sum(map(len, parts)), off + beat["start"]
            for p in parts:
                d = beat["seconds"] * len(p) / total
                out.append(f"{n}\n{stamp(t)} --> {stamp(t + d)}\n{p.strip()}\n")
                n, t = n + 1, t + d
    return "\n".join(out)


def seconds(path) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]))


def has_audio(path) -> bool:
    """False when the film is rendered without running tools/narrate.py first."""
    return bool(subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(path)]).strip())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paper")
    ap.add_argument("-q", "--quality", default="l", choices=list(QUALITY))
    ap.add_argument("-s", "--sections", nargs="*", type=int)
    ap.add_argument("--join", action="store_true", help="with -s: join them with the sections rendered earlier")
    ap.add_argument("-j", "--jobs", type=int, default=4)
    a = ap.parse_args()

    paper = next(p for p in load_papers() if p["id"] == a.paper)
    film = ROOT / "animations" / paper["domain"] / paper["cluster"] / a.paper / "film.py"
    names = re.findall(r"^class (S\d+)\(", film.read_text(encoding="utf-8"), re.M)
    if a.sections and not a.join:
        names = [n for n in names if int(n[1:]) in a.sections]
    size, fps = QUALITY[a.quality]
    work = ROOT / "media" / "sections" / f"{a.paper}-{a.quality}"
    work.mkdir(parents=True, exist_ok=True)

    def render(name: str):
        media = work / name   # one folder each, so parallel renders cannot collide
        old = list(media.rglob(f"{name}.mp4"))
        if a.join and a.sections and int(name[1:]) not in a.sections and old:
            return max(old, key=lambda p: p.stat().st_mtime)
        cmd = [sys.executable, "-m", "manim", "render", "-r", size, "--fps", str(fps), "--media_dir", str(media),
               "--progress_bar", "none", "-o", f"{name}.mp4", str(film), name]
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        (work / f"{name}.log").write_text(r.stdout + r.stderr, encoding="utf-8")
        ok = r.returncode == 0
        print(f"{name} {'ok' if ok else 'FAILED, see ' + str(work / (name + '.log'))}", flush=True)
        return max(media.rglob(f"{name}.mp4"), key=lambda p: p.stat().st_mtime) if ok else None

    with ThreadPoolExecutor(a.jobs) as pool:
        clips = list(pool.map(render, names))
    if None in clips:
        return 1
    if a.sections and not a.join:
        print(*clips, sep="\n")
        return 0

    out = ROOT / "media" / "films"
    out.mkdir(parents=True, exist_ok=True)
    name = "-".join(filter(None, (paper.get("number"), a.paper)))
    target = out / f"{name}-{size.split(',')[1]}p.mp4"
    offsets, t = [], 0.0
    for c in clips:
        offsets.append(t)
        t += seconds(c)
    srt = target.with_suffix(".srt")
    srt.write_text(subtitles(a.paper, names, offsets), encoding="utf-8")

    # The clips share one encoder and one size, so their video is joined without encoding it again.
    # Each clip's audio is padded to the length of its file, so sync cannot drift.
    joined = work / "clips.txt"
    joined.write_text("".join(f"file '{c}'\n" for c in clips), encoding="utf-8")
    cmd, graph = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(joined)], ""
    for i, c in enumerate(clips, 1):
        cmd += ["-i", str(c)]
        source = f"[{i}:a]aresample=48000,apad" if has_audio(c) else "anullsrc=r=48000:cl=stereo"
        graph += f"{source},atrim=0:{seconds(c):.3f},aformat=channel_layouts=stereo[a{i}];"
    n = len(clips)
    graph += "".join(f"[a{i}]" for i in range(1, n + 1)) + f"concat=n={n}:v=0:a=1[a]"
    cmd += ["-i", str(srt), "-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-map", f"{n + 1}:s",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-c:s", "mov_text", "-movflags", "+faststart", str(target)]
    subprocess.run(cmd, check=True)
    print(f"{target.relative_to(ROOT)}  {t / 60:.1f} min")
    return 0


if __name__ == "__main__":
    sys.exit(main())
