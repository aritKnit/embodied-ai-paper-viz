"""Print narration word count and estimated runtime for every script."""
from __future__ import annotations

from charter_lib import ROOT

WPM = 140


def narration_words(text: str) -> int:
    return sum(len(line[1:].split()) for line in text.splitlines() if line.startswith(">"))


def main() -> None:
    for path in sorted((ROOT / "scripts").glob("*/**/*.md")):
        words = narration_words(path.read_text())
        scenes = path.read_text().count("**On screen:**")
        print(f"{path.stem:<24} {scenes:>2} scenes  {words:>5} words  ~{words / WPM:.1f} min")


if __name__ == "__main__":
    main()
