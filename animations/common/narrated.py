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
import os
import re
from contextlib import contextmanager
from pathlib import Path

from manim import DL, UL, UR, FadeIn, Scene, SingleStringMathTex, Tex, Text, logger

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
            tag = T(self.label(), 24, DIM).to_corner(UR, buff=0.35)
            self.add(head, tag)
        self._chrome = list(self.mobjects)

    def label(self):
        """Film number from the paper's YAML, then the section: "E01 / 3"."""
        yaml = next((ROOT / "charter" / "papers").rglob(f"{self.paper_id}.yaml"), None)
        found = re.search(r"^number: *(\S+)", yaml.read_text(encoding="utf-8"), re.M) if yaml else None
        return f"{found[1]} / {self.section}" if found else f"{self.section}"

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
        if os.environ.get("CHECK_LAYOUT"):
            self.check_layout(i)

    def check_layout(self, i):
        """Save a still of the finished beat, and warn about text that overlaps or leaves the frame."""
        out = ROOT / "media" / "stills" / self.paper_id
        out.mkdir(parents=True, exist_ok=True)
        self.renderer.update_frame(self)
        self.renderer.camera.get_image().convert("RGB").save(out / f"s{self.section:02d}_p{i:02d}.jpg")
        found = []

        def walk(m):
            if isinstance(m, (SingleStringMathTex, Text)):
                glyph = next((c for c in m.family_members_with_points()), m)
                if glyph.get_fill_opacity() > .3 and m.width > .02:
                    name = getattr(m, "tex_string", None) or getattr(m, "text", "")
                    found.append((name[:40], m.get_left()[0], m.get_right()[0], m.get_bottom()[1], m.get_top()[1]))
                return
            for c in m.submobjects:
                walk(c)
        for m in self.mobjects:
            walk(m)
        where = f"section {self.section} beat {i}"
        for n, l, r, b, t in found:
            if l < -7.05 or r > 7.05 or b < -3.95 or t > 3.95:
                logger.warning(f"{where}: off screen: {n}")
        for a in range(len(found)):
            for c in range(a):
                n1, l1, r1, b1, t1 = found[a]
                n2, l2, r2, b2, t2 = found[c]
                w, h = min(r1, r2) - max(l1, l2), min(t1, t2) - max(b1, b2)
                if w > .06 and h > .06:
                    logger.warning(f"{where}: overlap: {n1} | {n2}")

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
