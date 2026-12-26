"""Diffusion Policy (Chi et al., RSS 2023) -- https://arxiv.org/abs/2303.04137

Story beat: demonstrations are multimodal (go left OR right around an obstacle).
Regressing the mean action averages the modes and drives straight into the
obstacle. Diffusion samples from the distribution instead: noisy action
sequences are iteratively denoised, and each lands in ONE valid mode.

Render (from repo root):
    manim -pql animations/embodied-ai/imitation-learning/diffusion-policy/scene.py DiffusionPolicyScene
"""
import pathlib
import sys

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP, Circle, Create, Dot, FadeIn, FadeOut, LaggedStart,
    Rectangle, Text, Transform, VGroup, VMobject, Write, ORIGIN,
)

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]))
from animations.common.style import (  # noqa: E402
    BLUE, DIM, GREEN, INK, PURPLE, RED, YELLOW, ResearchScene, note,
)

H = 16                       # action horizon (waypoints per sequence)
START = np.array([0.0, -2.4, 0])
GOAL = np.array([0.0, 2.2, 0])


def mode_path(side: float, wobble: float = 0.0, rng=None) -> np.ndarray:
    """A demo trajectory that bends around the obstacle on `side` (-1 left, +1 right)."""
    t = np.linspace(0, 1, H)
    x = side * 2.0 * np.sin(np.pi * t)
    if rng is not None:
        x = x + rng.normal(0, wobble, H) * np.sin(np.pi * t)
    y = START[1] + (GOAL[1] - START[1]) * t
    return np.stack([x, y, np.zeros(H)], axis=1)


def polyline(pts: np.ndarray, color, width=3, opacity=1.0) -> VMobject:
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.set_points_smoothly(pts)
    return m


class DiffusionPolicyScene(ResearchScene):
    paper_id = "diffusion-policy"
    paper_title = "Diffusion Policy"
    paper_year = 2023
    domain = "embodied-ai"

    def construct(self):
        rng = np.random.default_rng(7)
        self.title_card("actions as denoising, not regression")

        # --- the world -------------------------------------------------------
        obstacle = Rectangle(width=1.6, height=1.2, color=DIM, fill_opacity=0.25)
        start = Dot(START, color=INK, radius=0.1)
        goal = Circle(radius=0.18, color=GREEN).move_to(GOAL)
        labels = VGroup(note("start", 18).next_to(start, DOWN, buff=0.15),
                        note("goal", 18, GREEN).next_to(goal, UP, buff=0.1),
                        note("obstacle", 18).move_to(obstacle))
        self.play(FadeIn(obstacle), FadeIn(start), Create(goal), FadeIn(labels))

        # --- 1. demos are multimodal ----------------------------------------
        self.caption("Human demos: half go left, half go right.")
        demos = VGroup(*[
            polyline(mode_path(side, 0.12, rng), BLUE, 2, 0.7)
            for side in [-1, 1] * 5
        ])
        self.play(LaggedStart(*[Create(d) for d in demos], lag_ratio=0.12), run_time=2.5)
        self.wait(0.5)

        # --- 2. MSE regression averages the modes ---------------------------
        self.caption("Regress the mean action ... and you average the modes.", YELLOW)
        mean_pts = np.mean([mode_path(s) for s in (-1, 1)], axis=0)
        mean_path = polyline(mean_pts, RED, 6)
        crash = Text("✗", font_size=60, color=RED).move_to(obstacle.get_bottom() + DOWN * 0.15)
        self.play(Create(mean_path), run_time=1.5)
        self.play(FadeIn(crash, scale=1.6))
        self.wait(0.8)
        self.play(FadeOut(mean_path), FadeOut(crash), demos.animate.set_stroke(opacity=0.15))

        # --- 3. diffusion: denoise K steps -----------------------------------
        self.caption("Diffusion: start from noise, denoise toward the data.", PURPLE)
        n, K = 6, 8
        noise = [np.stack([rng.normal(0, 1.6, H),
                           np.linspace(START[1], GOAL[1], H) + rng.normal(0, 0.6, H),
                           np.zeros(H)], axis=1) for _ in range(n)]
        # each sample commits to the mode its noise leans toward
        targets = [mode_path(1.0 if s[:, 0].mean() > 0 else -1.0) for s in noise]
        samples = VGroup(*[polyline(s, PURPLE, 3) for s in noise])
        counter = note("k = 8", 24, PURPLE).to_corner(UP + LEFT, buff=0.5)
        self.play(FadeIn(samples), FadeIn(counter))

        for k in range(K - 1, -1, -1):
            a = 1 - k / K                      # crude schedule: 0 -> 1
            a = a ** 1.5
            new = VGroup(*[
                polyline((1 - a) * s + a * t + (1 - a) * rng.normal(0, 0.15, s.shape) * [1, 1, 0],
                         PURPLE if k else GREEN, 3)
                for s, t in zip(noise, targets)
            ])
            self.play(Transform(samples, new),
                      Transform(counter, note(f"k = {k}", 24, PURPLE).move_to(counter)),
                      run_time=0.55)

        self.caption("Each sample lands in ONE valid mode. No averaging.", GREEN)
        self.wait(1.5)
        footer = note("Chi et al., RSS 2023 · arXiv:2303.04137", 16).to_corner(UP + LEFT, buff=0.5).shift(DOWN * 0.5)
        self.play(FadeIn(footer))
        self.wait(1)
