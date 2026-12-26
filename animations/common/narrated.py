"""Scenes that follow a script's narration, one beat per spoken paragraph.

    class S1(NarratedScene):
        section = 1
        def construct(self):
            with self.beat(0):                       # paragraph 0 of script section 1
                self.play(Create(path))
                self.until("goes right")             # wait for those words
                self.play(Create(other))
            # leaving the block waits for the paragraph to finish

Durations come from timing.json (written by tools/narrate.py). Audio is added
if the clips exist. Each scene also records when every beat really started, so
tools/build_film.py can write matching subtitles.
"""
import inspect
import json
from contextlib import contextmanager
from pathlib import Path

from manim import DL, UL, UR, FadeIn, Scene, Tex, logger

from .style import BLUE, DIM, DOMAIN_COLORS, INK

ROOT = Path(__file__).resolve().parents[2]
GAP = 0.35  # breath between paragraphs, seconds


def T(text, size=32, color=INK, **kw):
    """LaTeX text. Same font as the equations."""
    return Tex(text, font_size=size, color=color, **kw)


class NarratedScene(Scene):
    paper_id = ""
    domain = "embodied-ai"
    section = 0
    heading = ""

    def setup(self):
        here = Path(inspect.getfile(type(self))).resolve().parent
        self._paras = json.loads((here / "timing.json").read_text(encoding="utf-8"))[str(self.section)]
        self._log = []
        if self.heading:
            head = T(self.heading, 30, DOMAIN_COLORS.get(self.domain, BLUE)).to_corner(UL, buff=0.35)
            tag = T(f"{self.section}", 24, DIM).to_corner(UR, buff=0.35)
            self.add(head, tag)

    @property
    def now(self):
        return self.renderer.time

    @contextmanager
    def beat(self, i):
        para = self._paras[i]
        self._start, self._para = self.now, para
        self._log.append({"start": self.now, "seconds": para["seconds"], "text": para["text"]})
        wav = ROOT / "media" / "narration" / self.paper_id / f"s{self.section:02d}_p{i:02d}.wav"
        if wav.exists():
            self.add_sound(str(wav))
        yield
        left = self._start + para["seconds"] + GAP - self.now
        if left > 1 / 60:
            self.wait(left)
        elif left < -0.05:
            logger.warning(f"section {self.section} beat {i}: visuals run {-left:.1f}s past the narration")

    def until(self, phrase, lead=0.25):
        """Wait until `phrase` is about to be spoken (estimated from its position in the text)."""
        text = self._para["text"]
        pos = text.find(phrase)
        if pos < 0:
            raise ValueError(f"'{phrase}' is not in: {text}")
        left = self._start + self._para["seconds"] * pos / len(text) - lead - self.now
        if left > 1 / 60:
            self.wait(left)

    def tear_down(self):
        out = ROOT / "media" / "beats" / self.paper_id
        out.mkdir(parents=True, exist_ok=True)
        (out / f"s{self.section:02d}.json").write_text(
            json.dumps({"length": self.now, "beats": self._log}, ensure_ascii=False), encoding="utf-8")
        super().tear_down()
