"""Turn a paper script's narration into audio, one clip per paragraph.

    python tools/narrate.py diffusion-policy

Reads the `>` lines of the paper's script and writes
  media/narration/<id>/sNN_pNN.wav        audio (git-ignored)
  animations/<...>/<id>/timing.json       text and duration of every paragraph

Scenes read timing.json, so they stay in sync and render even without audio.
Only paragraphs whose text or voice changed are generated again.

Voice: Kokoro, an open model that runs locally on the CPU. See docs/RENDERING.md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path

from charter_lib import ROOT, load_papers

SAY = {  # spelled for the voice only; subtitles keep the script's text
    "DDIM": "D D I M", "DDPM": "D D P M", "PPO": "P P O", "RTX 3080": "R T X thirty eighty",
    "log pi": "log pie", "Pi-zero": "Pie zero", "TRPO": "T R P O", "DDPG": "D D P G", "KL": "K L", "CQL": "C Q L",
    "IQL": "I Q L", "LSTM": "L S T M", "SAC": "sack", "DAgger": "dagger", "ANYmal": "animal", "GPUs": "G P Us",
    "GPU": "G P U", "GPT": "G P T", "RMA": "R M A", "A1.": "A one.", "ACER": "acer",
    "OpenVLA": "Open V L A", "SmolVLA": "small V L A", "PaLM": "palm", "PaLI": "pally", "GR00T": "groot",
    "LoRA": "lora", "FiLM": "film", "UR5": "U R five", "NVIDIA": "en vidia", "CLIPort": "clip port",
}


def read_script(path: Path) -> dict[int, list[str]]:
    sections: dict[int, list[str]] = {}
    current, block = None, []

    def flush():
        if current is not None and block:
            sections.setdefault(current, []).append(" ".join(block))
        block.clear()

    for line in path.read_text(encoding="utf-8").splitlines():
        head = re.match(r"## (\d+)\. ", line)
        if line.startswith("## "):
            flush()
            current = int(head[1]) if head else None
        elif line.startswith(">") and line[1:].strip():
            block.append(line[1:].strip())
        else:
            flush()
    flush()
    return sections


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("paper")
    ap.add_argument("--voice", default="af_heart")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--model-dir", default=os.environ.get("KOKORO_DIR", str(ROOT / "media" / "kokoro")))
    a = ap.parse_args()

    paper = next(p for p in load_papers() if p["id"] == a.paper)
    out = ROOT / "media" / "narration" / a.paper
    out.mkdir(parents=True, exist_ok=True)
    timing_path = ROOT / "animations" / paper["domain"] / paper["cluster"] / a.paper / "timing.json"
    old = json.loads(timing_path.read_text(encoding="utf-8")) if timing_path.exists() else {}

    voice, timing = None, {}
    for sec, paras in read_script(ROOT / paper["script"]).items():
        timing[str(sec)] = []
        for i, text in enumerate(paras):
            wav = out / f"s{sec:02d}_p{i:02d}.wav"
            key = hashlib.sha256(f"{text}|{a.voice}|{a.speed}|{SAY}".encode()).hexdigest()[:12]
            prev = (old.get(str(sec), []) + [{}] * (i + 1))[i]
            if prev.get("key") == key and wav.exists():
                timing[str(sec)].append(prev)
                continue
            if voice is None:
                from kokoro_onnx import Kokoro
                voice = Kokoro(f"{a.model_dir}/kokoro-v1.0.onnx", f"{a.model_dir}/voices-v1.0.bin")
            import soundfile
            spoken = text
            for k, v in SAY.items():
                spoken = re.sub(rf"(?<!\w){re.escape(k)}(?!\w)", v, spoken)
            samples, rate = voice.create(spoken, voice=a.voice, speed=a.speed, lang="en-us")
            soundfile.write(wav, samples, rate)
            timing[str(sec)].append({"text": text, "seconds": round(len(samples) / rate, 3), "key": key})
            print(f"{wav.name}  {len(samples) / rate:5.1f}s", flush=True)
    timing_path.write_text(json.dumps(timing, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    total = sum(p["seconds"] for s in timing.values() for p in s)
    print(f"{total / 60:.1f} min of narration -> {timing_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
