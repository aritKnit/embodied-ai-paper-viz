"""RT-2 (Brohan et al., CoRL 2023) -- https://arxiv.org/abs/2307.15818

Story beat: a robot action is just another sentence. Take the 7-DoF end-effector
delta + gripper, discretize each dimension into 256 bins, write the integers as
text tokens, and fine-tune a web-scale VLM to "say" them. Co-fine-tuning on web
data alongside robot data keeps the semantic knowledge, which shows up as
emergent skills ("move banana near the sum of two plus one").

Render (from repo root):
    python tools/render.py rt-2            # or:
    manim -pql animations/embodied-ai/vla-foundation-models/rt-2/scene.py RT2Scene
"""
import pathlib
import sys

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut, GrowArrow, LaggedStart,
    Line, ReplacementTransform, RoundedRectangle, Square, Text, Transform, VGroup,
    Write, Indicate, Circle, Dot, ArcBetweenPoints, MoveAlongPath,
)

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]))
from animations.common.style import (  # noqa: E402
    BLUE, DIM, GREEN, INK, PURPLE, RED, TEAL, YELLOW, MONO, ResearchScene, note,
)

# The example target string given in the RT-2 paper (Sec. 3.2). The paper's
# action order is: terminate Δpos_x Δpos_y Δpos_z Δrot_x Δrot_y Δrot_z gripper;
# its example string stops after Δrot_z, so we show exactly those 7 tokens.
TOKENS = [1, 128, 91, 241, 5, 101, 127]
DIMS = ["term", "Δx", "Δy", "Δz", "Δrot_x", "Δrot_y", "Δrot_z"]
NBINS = 256


def to_cont(tok: int) -> float:
    """Inverse of the uniform binning on [-1, 1] (for display)."""
    return tok / (NBINS - 1) * 2 - 1


def box(label: str, w: float, h: float, color, size=26) -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, color=color,
                         fill_opacity=0.12, stroke_width=2.5)
    t = Text(label, font_size=size, color=INK).move_to(r)
    return VGroup(r, t)


class RT2Scene(ResearchScene):
    paper_id = "rt-2"
    paper_title = "RT-2"
    paper_year = 2023
    domain = "embodied-ai"

    def construct(self):
        self.title_card("robot actions are just another language")
        self.vlm_answers_text()
        self.discretize()
        self.cofinetune()
        self.emergent()

    # 1 ---------------------------------------------------------------------
    def vlm_answers_text(self):
        self.caption("A vision-language model answers questions about images ...")
        img = box("image", 2.0, 1.6, BLUE).shift(LEFT * 4.6 + UP * 0.6)
        prompt = note('"What is on the table?"', 22, INK).next_to(img, DOWN, buff=0.3)
        vlm = box("VLM", 2.6, 1.8, PURPLE).shift(UP * 0.4)
        ans = note('"an apple and a banana"', 22, GREEN).next_to(vlm, RIGHT, buff=1.0)
        a1 = Arrow(img.get_right(), vlm.get_left(), buff=0.15, color=DIM)
        a2 = Arrow(vlm.get_right(), ans.get_left(), buff=0.15, color=DIM)
        ans_anchor = ans.get_left()
        self.play(FadeIn(img), Write(prompt))
        vlm_sub = note("PaLI-X / PaLM-E", 18, PURPLE).next_to(vlm, DOWN, buff=0.2)
        self.play(GrowArrow(a1), FadeIn(vlm), FadeIn(vlm_sub))
        self.play(GrowArrow(a2), Write(ans))
        self.wait(0.6)

        self.caption("... so ask it what the robot should DO, and let it answer in numbers.", YELLOW)
        prompt2 = note('"What should the robot do\nto pick up the apple?"', 20, INK).move_to(prompt)
        ans2 = Text(" ".join(map(str, TOKENS)), font=MONO, font_size=26, color=YELLOW)\
            .move_to(ans_anchor, aligned_edge=LEFT)
        self.play(Transform(prompt, prompt2))
        self.play(Indicate(vlm, color=PURPLE))
        self.play(ReplacementTransform(ans, ans2))
        self.wait(1)
        self.ans = ans2
        self.play(FadeOut(VGroup(img, prompt, vlm, vlm_sub, a1, a2)),
                  self.ans.animate.move_to(UP * 2.6))

    # 2 ---------------------------------------------------------------------
    def discretize(self):
        self.caption("Where do those numbers come from?  Start from a continuous action.")
        cols = VGroup()
        for name, tok in zip(DIMS, TOKENS):
            v = 1.0 if name == "term" else to_cont(tok)
            col = VGroup(note(name, 20, DIM),
                         Text(("+0.00" if abs(v) < 0.005 else f"{v:+.2f}") if name != "term" else "flag", font=MONO,
                              font_size=24, color=BLUE)).arrange(DOWN, buff=0.15)
            cols.add(col)
        cols.arrange(RIGHT, buff=0.45).shift(UP * 0.9)
        self.play(FadeOut(self.ans), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in cols],
                                                 lag_ratio=0.1))

        # zoom into Δz: a [-1, 1] line chopped into 256 bins
        self.caption("Each dimension is chopped into 256 uniform bins.", YELLOW)
        line = Line(LEFT * 5, RIGHT * 5, color=INK).shift(DOWN * 1.2)
        ticks = VGroup(*[Line(UP * 0.08, DOWN * 0.08, stroke_width=1, color=DIM)
                         .move_to(line.point_from_proportion(i / 64)) for i in range(65)])
        ends = VGroup(note("-1", 20).next_to(line, DOWN, buff=0.2).align_to(line, LEFT),
                      note("+1", 20).next_to(line, DOWN, buff=0.2).align_to(line, RIGHT))
        zoom_note = note("Δz   (showing every 4th bin edge)", 18).next_to(line, UP, buff=0.35)
        self.play(Indicate(cols[3], color=YELLOW))
        self.play(Create(line), FadeIn(ticks), FadeIn(ends), FadeIn(zoom_note))

        vz = to_cont(TOKENS[3])
        p = (vz + 1) / 2
        dot = Dot(line.point_from_proportion(0.5), color=BLUE, radius=0.09)
        self.play(FadeIn(dot))
        self.play(dot.animate.move_to(line.point_from_proportion(p)), run_time=1)
        bin_lbl = Text(f"bin {TOKENS[3]}", font=MONO, font_size=26, color=YELLOW)\
            .next_to(dot, DOWN, buff=0.45)
        self.play(dot.animate.set_color(YELLOW), Write(bin_lbl))
        self.wait(0.6)

        # every column snaps to its integer token
        self.caption("Every value becomes an integer; the integers become text tokens.", YELLOW)
        new_cols = VGroup()
        for c, tok in zip(cols, TOKENS):
            t = Text(str(tok), font=MONO, font_size=30, color=YELLOW).move_to(c[1])
            new_cols.add(t)
        self.play(*[Transform(c[1], t) for c, t in zip(cols, new_cols)])
        string = Text('"' + " ".join(map(str, TOKENS)) + '"', font=MONO, font_size=34,
                      color=YELLOW).shift(DOWN * 0.1 + UP * 0.9)
        self.play(FadeOut(VGroup(line, ticks, ends, zoom_note, dot, bin_lbl)),
                  *[FadeOut(c[0]) for c in cols])
        self.play(ReplacementTransform(VGroup(*[c[1] for c in cols]), string))
        gap = note("(paper's example; the gripper token follows the same way)", 16, DIM)\
            .next_to(string, UP, buff=0.3)
        self.play(FadeIn(gap))
        vocab = note("PaLI-X: integers ≤ 1000 already have tokens\n"
                     "PaLM-E: overwrite the 256 least-frequent tokens", 20, DIM)\
            .next_to(string, DOWN, buff=0.6)
        self.play(FadeIn(vocab))
        self.wait(1.2)
        self.play(FadeOut(VGroup(string, vocab, gap)))

    # 3 ---------------------------------------------------------------------
    def cofinetune(self):
        self.caption("Co-fine-tune: robot trajectories mixed with web VQA in every batch.", PURPLE)
        cards = VGroup()
        kinds = ["web", "robot", "web", "web", "robot", "web", "robot", "web"]
        for k in kinds:
            c = Square(0.9, color=BLUE if k == "web" else YELLOW, fill_opacity=0.25)
            t = note("Q&A" if k == "web" else "act", 16, INK).move_to(c)
            cards.add(VGroup(c, t))
        cards.arrange(RIGHT, buff=0.2).shift(UP * 0.8)
        legend = VGroup(note("■ web data (keeps semantics)", 20, BLUE),
                        note("■ robot data (learns actions)", 20, YELLOW))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(cards, DOWN, buff=0.6)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.08))
        self.play(FadeIn(legend))
        self.wait(1)
        self.play(FadeOut(VGroup(cards, legend)))

    # 4 ---------------------------------------------------------------------
    def emergent(self):
        self.caption('Emergent: "move banana near the sum of two plus one"', GREEN)
        table = Line(LEFT * 5, RIGHT * 5, color=DIM).shift(DOWN * 1.0)
        nums = VGroup()
        for i, n in enumerate(["1", "2", "3", "4"]):
            c = Square(1.0, color=INK, stroke_width=2).move_to(RIGHT * (i * 2.2 - 2.0) + DOWN * 0.4)
            nums.add(VGroup(c, Text(n, font_size=40, color=INK).move_to(c)))
        banana = VGroup(Circle(0.22, color=YELLOW, fill_opacity=0.9),
                        note("banana", 16, YELLOW)).arrange(DOWN, buff=0.08)\
            .move_to(LEFT * 4.6 + UP * 1.6)
        self.play(Create(table), FadeIn(nums), FadeIn(banana))
        thought = note("2 + 1 = 3  (web knowledge)", 22, PURPLE).to_edge(UP, buff=0.9)
        self.play(Write(thought))
        target = nums[2][0].get_center()
        path = ArcBetweenPoints(banana.get_center(), target + UP * 0.95, angle=-1.2)
        self.play(MoveAlongPath(banana, path), run_time=1.6)
        self.play(nums[2][0].animate.set_color(GREEN))
        self.caption("Robot data taught the 'how'. The web taught the 'what'.", GREEN)
        self.wait(1)
        footer = note("Brohan et al., CoRL 2023 · arXiv:2307.15818", 16)\
            .to_corner(UP + LEFT, buff=0.5)
        self.play(FadeIn(footer))
        self.wait(1)
