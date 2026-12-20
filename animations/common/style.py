"""Shared 'research notebook' look for all paper scenes.

3b1b-inspired dark canvas, but rawer: a faint grid, monospace annotations,
a running paper tag in the corner, and helpers for hand-noted callouts.
No LaTeX required: everything uses Text/MarkupText, so scenes render on a
bare sandbox. Use MathTex only if you have LaTeX installed.
"""
from manim import (
    DOWN, LEFT, RIGHT, UL, UP, UR, BLACK, Create, FadeIn, FadeOut, NumberPlane,
    Scene, SurroundingRectangle, Text, VGroup, Write, config,
)

BG = "#0e1116"
INK = "#e6e6e6"
DIM = "#6b7280"
BLUE = "#58c4dd"      # 3b1b blue
YELLOW = "#ffd166"
TEAL = "#2ec4b6"
RED = "#ef476f"
GREEN = "#83c167"
PURPLE = "#b392f0"
MONO = "Monospace"

DOMAIN_COLORS = {"embodied-ai": BLUE, "robot-rl": YELLOW, "tinyml": TEAL}

config.background_color = BG


def note(text: str, size: int = 22, color: str = DIM) -> Text:
    """Small monospace margin note, like a scribble in a lab notebook."""
    return Text(text, font=MONO, font_size=size, color=color)


class ResearchScene(Scene):
    paper_id: str = ""
    paper_title: str = ""
    paper_year: int = 0
    domain: str = "embodied-ai"
    show_grid: bool = True

    def setup(self):
        if self.show_grid:
            grid = NumberPlane(
                background_line_style={"stroke_color": "#1f2937", "stroke_width": 1,
                                       "stroke_opacity": 0.6},
                axis_config={"stroke_opacity": 0},
            )
            self.add(grid)
        tag = note(f"[{self.paper_id} · {self.paper_year}]", size=18).to_corner(UR, buff=0.25)
        self.add(tag)

    def title_card(self, subtitle: str = ""):
        accent = DOMAIN_COLORS.get(self.domain, BLUE)
        title = Text(self.paper_title, font_size=40, color=INK)
        parts = [title]
        if subtitle:
            parts.append(note(subtitle, size=24, color=accent))
        g = VGroup(*parts).arrange(DOWN, buff=0.3)
        box = SurroundingRectangle(g, color=accent, buff=0.35, corner_radius=0.08)
        self.play(Write(title), Create(box), run_time=1.5)
        if subtitle:
            self.play(FadeIn(parts[1], shift=UP * 0.2))
        self.wait(0.8)
        self.play(FadeOut(VGroup(g, box)))

    def caption(self, text: str, color: str = INK):
        """Bottom caption that replaces the previous one."""
        c = Text(text, font_size=26, color=color).to_edge(DOWN, buff=0.4)
        old = getattr(self, "_caption", None)
        if old is not None:
            self.play(FadeOut(old), FadeIn(c), run_time=0.5)
        else:
            self.play(FadeIn(c), run_time=0.5)
        self._caption = c
        return c
