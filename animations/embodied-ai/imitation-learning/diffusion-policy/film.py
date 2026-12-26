"""Diffusion Policy: the full film, one Scene class per section of the script.

Script:  scripts/embodied-ai/imitation-learning/diffusion-policy.md
Build:   python tools/build_film.py diffusion-policy -q h
One section: manim -pql <this file> S04
"""
import pathlib
import sys

import numpy as np
from manim import *

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
import model as M  # noqa: E402
from animations.common.narrated import NarratedScene, T  # noqa: E402
from animations.common.style import BG, BLUE, DIM, GREEN, INK, PURPLE, RED, YELLOW  # noqa: E402

# One colour, one meaning, for the whole film:
# BLUE demonstrations, RED the averaged answer, PURPLE noise, GREEN policy output, YELLOW "look here".
FAINT = "#374151"
PANEL = "#161b22"


def eq(*tex, size=40, color=INK, **kw):
    return MathTex(*tex, font_size=size, color=color, **kw)


def curve(pts, color=INK, width=4, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    return m.set_points_smoothly([np.array([*p[:2], 0.0]) for p in pts])


def axes(xr, yr, w, h, **kw):
    return Axes(x_range=xr, y_range=yr, x_length=w, y_length=h, tips=False,
                axis_config={"color": DIM, "stroke_width": 2, "include_ticks": False}, **kw)


def ticks(ax, xs=(), ys=(), size=24):
    g = VGroup()
    for x in xs:
        p = ax.c2p(x, 0)
        g.add(Line(p + UP * .06, p + DOWN * .06, color=DIM, stroke_width=2),
              eq(f"{x:g}", size=size, color=DIM).next_to(p, DOWN, buff=.14))
    for y in ys:
        p = ax.c2p(0, y)
        g.add(Line(p + LEFT * .06, p + RIGHT * .06, color=DIM, stroke_width=2),
              eq(f"{y:g}", size=size, color=DIM).next_to(p, LEFT, buff=.14))
    return g


class World(VGroup):
    """Top view: start below, goal above, obstacle between. Demos pass at a = -1 or +1."""

    def __init__(self, center=ORIGIN, sx=1.9, sy=2.3, labels=True):
        super().__init__()
        self.c, self.sx, self.sy = np.array(center, float), sx, sy
        self.obstacle = RoundedRectangle(width=sx * 1.0, height=sy * .55, corner_radius=.1, color=DIM,
                                         fill_color="#30363d", fill_opacity=1, stroke_width=2).move_to(self.c)
        self.start = Dot(self.at(0, -1), color=INK, radius=.09)
        self.goal = Circle(radius=.17, color=GREEN, stroke_width=4).move_to(self.at(0, 1))
        self.add(self.obstacle, self.start, self.goal)
        if labels:
            self.add(T("start", 24, DIM).next_to(self.start, DOWN, buff=.12),
                     T("goal", 24, DIM).next_to(self.goal, UP, buff=.1))

    def at(self, x, y):
        return self.c + np.array([x * self.sx, y * self.sy, 0.0])

    def path(self, xy, color=BLUE, width=4, opacity=1.0):
        return curve([self.at(x, y) for x, y in xy], color, width, opacity)

    def side(self, a, color=BLUE, width=5, opacity=1.0):
        t = np.linspace(0, 1, 24)
        return self.path(np.stack([a * np.sin(np.pi * t), 2 * t - 1], 1), color, width, opacity)


class Film(NarratedScene):
    paper_id = "diffusion-policy"
    domain = "embodied-ai"


# --------------------------------------------------------------------------------------------
def veil(mob, opacity):
    """Dim whatever is behind it. set_opacity would also fill in open curves."""
    return SurroundingRectangle(mob, buff=.05, stroke_width=0, fill_color=BG, fill_opacity=opacity)


class S01(Film):
    section, heading = 1, "The crash that minimises the loss"

    def construct(self):
        w = World([-3.6, -.35, 0])
        with self.beat(0):
            self.play(FadeIn(w), run_time=1)
            self.until("goes left")
            left = w.side(-1)
            self.play(Create(left), MoveAlongPath(hand := Dot(color=BLUE, radius=.12), w.side(-1)), run_time=1.6)
            self.until("goes right")
            right = w.side(1)
            self.play(Create(right), MoveAlongPath(hand, w.side(1)), run_time=1.6)
            self.play(FadeOut(hand), run_time=.3)
        with self.beat(1):
            la = eq("a=-1", size=34, color=BLUE).next_to(w.at(-1, 0), LEFT, buff=.15)
            ra = eq("a=+1", size=34, color=BLUE).next_to(w.at(1, 0), RIGHT, buff=.15)
            self.until("Left is")
            self.play(FadeIn(la), run_time=.6)
            self.until("right is")
            self.play(FadeIn(ra), run_time=.6)
            self.until("Now train")
            loss = eq(r"L(a)=\tfrac12(a-1)^2+\tfrac12(a+1)^2", size=38).move_to([3.4, 2.5, 0])
            self.play(Write(loss), run_time=2)
        ax = axes([-1.6, 1.6, 1], [0, 3.4, 1], 5, 3.6).move_to([3.4, -.5, 0])
        xl = eq("a", size=32, color=DIM).next_to(ax.x_axis, RIGHT, buff=.15)
        yl = T("loss", 26, DIM).next_to(ax.y_axis, UP, buff=.1)
        tk = ticks(ax, xs=(-1, 1), ys=(1, 2, 3))
        a = ValueTracker(1.0)
        L = lambda v: v * v + 1
        dot = always_redraw(lambda: Dot(ax.c2p(a.get_value(), L(a.get_value())), color=YELLOW, radius=.1))
        plan = always_redraw(lambda: w.side(a.get_value(), interpolate_color(ManimColor(YELLOW), ManimColor(RED), 1 - abs(a.get_value())), 7))
        with self.beat(2):
            self.play(FadeIn(ax, xl, yl, tk), run_time=.8)
            self.until("Suppose the network")
            self.play(FadeIn(plan), run_time=.5)
            row1 = eq(r"\text{demo }+1:\ (1-1)^2=0", size=32).move_to([3.4, -3.05, 0])
            self.until("Half the time")
            self.play(FadeIn(row1), run_time=.5)
            self.until("The other half")
            row2 = eq(r"\text{demo }-1:\ (1+1)^2=4", size=32).move_to(row1)
            self.play(FadeOut(row1, shift=UP * .2), FadeIn(row2, shift=UP * .2), run_time=.6)
            self.until("The average loss")
            row3 = eq(r"\tfrac12\cdot 0+\tfrac12\cdot 4=2", size=32, color=YELLOW).move_to(row1)
            self.play(FadeOut(row2, shift=UP * .2), FadeIn(row3, shift=UP * .2), FadeIn(dot), run_time=.7)
        with self.beat(3):
            trace = TracedPath(dot.get_center, stroke_color=YELLOW, stroke_width=4)
            self.add(trace)
            self.play(a.animate.set_value(0), FadeOut(row3), run_time=3.2)
            row4 = eq(r"\tfrac12\cdot 1+\tfrac12\cdot 1=1", size=32, color=RED).move_to(row1)
            self.until("The average loss")
            self.play(FadeIn(row4), w.obstacle.animate.set_stroke(RED, 5), run_time=.6)
        with self.beat(4):
            full = ax.plot(L, x_range=[-1.5, 1.5], color=INK, stroke_width=4)
            self.play(Create(full), run_time=1.5)
            self.bring_to_front(dot)
            good = VGroup(*[Dot(ax.c2p(v, 2), color=BLUE, radius=.09) for v in (-1, 1)])
            self.play(FadeIn(good), run_time=.4)
            self.until("Squared error asks")
            mean = eq(r"a^*=\mathbb E[a\mid o]=0", size=42, color=RED).move_to(loss)
            self.play(ReplacementTransform(loss, mean), run_time=1)
            self.play(Indicate(plan, color=RED, scale_factor=1.0), run_time=1)


class S02(Film):
    section, heading = 2, "Three repairs, and where each one breaks"

    def construct(self):
        xs = (-4.6, 0, 4.6)
        names = ("1. Mixture", "2. Bins", "3. Energy")
        boxes = VGroup(*[RoundedRectangle(width=4.2, height=5.4, corner_radius=.15, color=FAINT,
                                          fill_color=PANEL, fill_opacity=1, stroke_width=2).move_to([x, -.35, 0]) for x in xs])
        titles = VGroup(*[T(n, 34).move_to([x, 1.95, 0]) for n, x in zip(names, xs)])
        with self.beat(0):
            self.play(LaggedStart(*[FadeIn(b, t, shift=UP * .2) for b, t in zip(boxes, titles)], lag_ratio=.25), run_time=1.8)
        g = lambda x, m, s: np.exp(-(x - m) ** 2 / (2 * s * s))

        def ax_at(x):
            return axes([-2, 2, 1], [0, 1.3, 1], 3.5, 1.9).move_to([x, .25, 0])

        def fail(x, msg):
            return T(msg, 28, RED).move_to([x, -2.45, 0])
        with self.beat(1):
            ax = ax_at(xs[0])
            two = ax.plot(lambda x: g(x, -1, .3) + g(x, 1, .3), x_range=[-2, 2, .02], color=GREEN, stroke_width=4)
            self.play(FadeIn(ax), Create(two), run_time=1.6)
            k = eq(r"\sum_{i=1}^{K}w_i\,\mathcal N(\mu_i,\sigma_i^2)", size=34).move_to([xs[0], -1.5, 0])
            self.play(Write(k), run_time=1)
            self.until("but we have to")
            data = ax.plot(lambda x: .8 * g(x, -1.2, .2) + g(x, 0, .2) + .6 * g(x, 1.2, .2), x_range=[-2, 2, .02], color=BLUE, stroke_width=4)
            self.play(ReplacementTransform(two, data), run_time=1)
            f1 = fail(xs[0], "How many modes, $K$?")
            self.play(FadeIn(f1), run_time=.6)
        with self.beat(2):
            ax2 = ax_at(xs[1])
            c = np.linspace(-1.9, 1.9, 20)
            bars = VGroup(*[Rectangle(width=.145, height=max(.02, 1.4 * (g(v, -1, .3) + g(v, 1, .3))), stroke_width=0,
                                      fill_color=GREEN, fill_opacity=.9).move_to(ax2.c2p(v, 0), aligned_edge=DOWN) for v in c])
            self.play(FadeIn(ax2), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=.04), run_time=1.6)
            n1 = eq(r"100\ \text{bins}", size=38).move_to([xs[1], -1.5, 0])
            self.play(FadeIn(n1), run_time=.5)
            self.until("sixteen future")
            n2 = eq(r"16\ \text{steps}\times 2\ \text{dims}=32\ \text{numbers}", size=26).move_to(n1)
            self.play(ReplacementTransform(n1, n2), run_time=.7)
            self.until("The joint table")
            n3 = eq(r"100^{32}=10^{64}\ \text{entries}", size=38, color=RED).move_to(n1)
            f2 = fail(xs[1], "The table explodes")
            self.play(ReplacementTransform(n2, n3), FadeIn(f2), run_time=.8)
        E = lambda x: 1.15 - .55 * (g(x, -1, .45) + g(x, 1, .45)) * 1.8 + .02 * x ** 2
        with self.beat(3):
            ax3 = ax_at(xs[2])
            well = ax3.plot(E, x_range=[-2, 2, .02], color=GREEN, stroke_width=4)
            self.until("learn an energy")
            self.play(FadeIn(ax3), Create(well), run_time=1.5)
            el = eq("E(o,a)", size=30, color=GREEN).move_to([xs[2], 1.4, 0])
            self.play(FadeIn(el), run_time=.4)
            self.until("The probability is")
            p = eq(r"p(a\mid o)=\frac{e^{-E(o,a)}}{Z(o)}", size=38).move_to([xs[2], -1.55, 0])
            self.play(Write(p), run_time=1.6)
        with self.beat(4):
            z = eq(r"Z(o)=\int e^{-E(o,a')}\,da'", size=34, color=RED).move_to([xs[2], -1.55, 0])
            self.play(p.animate.shift(UP * 0).set_opacity(0), FadeIn(z), run_time=.8)
            self.until("We can't compute it")
            rng = np.random.default_rng(3)
            neg = VGroup(*[Dot(ax3.c2p(v, E(v)), color=RED, radius=.05) for v in rng.uniform(-1.9, 1.9, 26)])
            self.play(LaggedStart(*[FadeIn(d, scale=2) for d in neg], lag_ratio=.05), run_time=2)
            f3 = fail(xs[2], "$Z$ can only be guessed")
            self.play(FadeIn(f3), run_time=.5)
        with self.beat(5):
            self.play(FadeIn(veil(boxes[0], .88), veil(boxes[1], .88)), FadeOut(neg), run_time=.9)
            self.until("We like the energy")
            self.play(Indicate(VGroup(well, el), color=GREEN, scale_factor=1.05), run_time=1)
            self.until("We hate")
            self.play(Circumscribe(z, color=RED), run_time=1.2)


class S03(Film):
    section, heading = 3, "The constant disappears"

    def construct(self):
        y = 1.9
        e0 = eq(r"p(a\mid o)=\frac{e^{-E(o,a)}}{Z(o)}", size=48).move_to([0, y, 0])
        e1 = eq(r"\log p(a\mid o)", "=", "-E(o,a)", "-", r"\log Z(o)", size=48).move_to([0, y, 0])
        e2 = eq(r"\nabla_a\log p(a\mid o)", "=", r"-\nabla_a E(o,a)", "-", r"\nabla_a\log Z(o)", size=48).move_to([0, y - 1.6, 0])
        for e in (e1, e2):
            e[2].set_color(GREEN), e[4].set_color(RED)
        with self.beat(0):
            self.play(FadeIn(e0), run_time=.6)
            self.until("It becomes")
            self.play(FadeOut(e0, shift=UP * .3), FadeIn(e1, shift=UP * .3), run_time=1.2)
            self.until("Now differentiate")
            self.play(TransformFromCopy(e1, e2), run_time=1.5)
        with self.beat(1):
            why = T("no $a$ in here", 32, YELLOW).next_to(e2[4], DOWN, buff=.5)
            ar = Arrow(why.get_top(), e2[4].get_bottom(), buff=.08, color=YELLOW, stroke_width=4)
            self.play(FadeIn(why), GrowArrow(ar), run_time=1)
            self.until("So its derivative")
            zero = eq("0", size=52, color=RED).move_to(e2[4])
            self.play(Transform(e2[4], zero), run_time=.8)
            self.until("It's gone")
            left = VGroup(*e2[:3])
            self.play(FadeOut(VGroup(e2[3], e2[4], why, ar), scale=.4), left.animate.set_x(0), run_time=.8)
        with self.beat(2):
            keep = eq(r"\nabla_a\log p(a\mid o)=-\nabla_a E(o,a)", size=40).move_to([0, 2.65, 0])
            self.play(FadeOut(e1), FadeOut(VGroup(*e2[:3]), target_position=keep), FadeIn(keep), run_time=1)
            modes = np.array([[-2.6, -.6], [2.6, -.6]])
            s = 1.15
            field = VGroup()
            for gx in np.arange(-5.6, 5.7, .7):
                for gy in np.arange(-3.1, 1.95, .62):
                    v = M.score_2d(np.array([gx, gy]), modes, s)
                    n = np.linalg.norm(v)
                    if n < .05:
                        continue
                    u = v / n * min(.5, .16 + .13 * n)
                    field.add(Arrow([gx - u[0] / 2, gy - u[1] / 2, 0], [gx + u[0] / 2, gy + u[1] / 2, 0], buff=0, stroke_width=2.5,
                                    max_tip_length_to_length_ratio=.35, color=interpolate_color(ManimColor(FAINT), ManimColor(GREEN), min(1, .3 + n / 4))))
            peaks = VGroup(*[Circle(radius=.28, color=BLUE, stroke_width=4).move_to([*m, 0]) for m in modes])
            lab = VGroup(T("go left", 28, BLUE).next_to(peaks[0], DOWN, buff=.15), T("go right", 28, BLUE).next_to(peaks[1], DOWN, buff=.15))
            self.until("Think of it")
            self.play(LaggedStart(*[GrowArrow(f) for f in field], lag_ratio=.006), FadeIn(peaks), run_time=2.5)
            for l in lab:
                l.add_background_rectangle(opacity=.85, buff=.05)
            self.play(FadeIn(lab), run_time=.4)
            self.until("we can start anywhere")
            rng = np.random.default_rng(5)
            walkers, routes = VGroup(), []
            for q in np.stack([np.linspace(-4.8, 4.8, 8), rng.uniform(-2.9, 1.7, 8)], 1):
                pts = [q]
                for _ in range(70):
                    pts.append(pts[-1] + .07 * M.score_2d(pts[-1], modes, s))
                walkers.add(Dot([*q, 0], color=YELLOW, radius=.08))
                routes.append(curve(pts, YELLOW, 3, .7))
            self.play(FadeIn(walkers), run_time=.4)
            self.play(*[MoveAlongPath(d, r) for d, r in zip(walkers, routes)], *[Create(r) for r in routes], run_time=3, rate_func=rate_functions.ease_out_cubic)
        with self.beat(3):
            self.play(FadeOut(walkers, *routes), FadeIn(veil(VGroup(field, peaks, lab), .78)), run_time=.8)
            q = T("Who labels the arrows?", 54, YELLOW).move_to([0, -.4, 0]).add_background_rectangle(opacity=.85, buff=.25)
            self.play(FadeIn(q, scale=.9), run_time=.8)


class S04(Film):
    section, heading = 4, "Noise gives us the labels"

    def construct(self):
        with self.beat(0):
            y = .6
            nl = NumberLine([-2, 2, 1], length=5, color=DIM, include_ticks=True).move_to([-3.6, y, 0])
            nlab = VGroup(*[eq(f"{v}", size=26, color=DIM).next_to(nl.n2p(v), DOWN, buff=.2) for v in (-1, 0, 1)])
            clean = Dot(nl.n2p(1), color=BLUE, radius=.12)
            cl = T("real action", 28, BLUE).next_to(clean, UP, buff=.75)
            self.play(FadeIn(nl, nlab, clean, cl), run_time=.8)
            self.until("Add noise")
            noisy = Dot(nl.n2p(.3), color=YELLOW, radius=.12)
            arr = CurvedArrow(nl.n2p(1) + UP * .16, nl.n2p(.3) + UP * .16, angle=1.2, color=PURPLE, stroke_width=4, tip_length=.18)
            eps = eq(r"\varepsilon", size=40, color=PURPLE).next_to(arr, UP, buff=.05)
            self.play(Create(arr), FadeIn(noisy), FadeIn(eps), run_time=1)
            net = RoundedRectangle(width=2.2, height=1.3, corner_radius=.15, color=INK, fill_color=PANEL, fill_opacity=1).move_to([1.7, y, 0])
            nt = T("network", 30).move_to(net)
            out = eq(r"\hat\varepsilon", size=46, color=GREEN).move_to([4.2, y, 0])
            self.until("Now ask")
            self.play(FadeIn(net, nt), GrowArrow(i1 := Arrow([-.85, y, 0], net.get_left(), buff=.1, color=DIM)), run_time=.8)
            self.play(GrowArrow(i2 := Arrow(net.get_right(), out.get_left(), buff=.1, color=DIM)), FadeIn(out), run_time=.7)
            self.until("We know the answer")
            loss = eq(r"\text{loss}=\lVert\,", r"\varepsilon", "-", r"\hat\varepsilon", r"\,\rVert^2", size=50).move_to([0, -1.7, 0])
            loss[1].set_color(PURPLE), loss[3].set_color(GREEN)
            self.play(Write(loss), run_time=1.4)
        with self.beat(1):
            self.play(Circumscribe(loss, color=RED, run_time=1.4))
            warn = T("Same loss that hit the obstacle", 34, RED).next_to(loss, DOWN, buff=.5)
            self.play(FadeIn(warn), run_time=.5)
        self.play(FadeOut(VGroup(nl, nlab, clean, cl, arr, noisy, eps, net, nt, i1, i2, out, loss, warn)), run_time=.5)

        sig = ValueTracker(1.0)
        ax = axes([-3, 3, 1], [0, 1.15, 1], 6, 2.4).move_to([-3.5, .3, 0])
        g = lambda x, m, s: np.exp(-(x - m) ** 2 / (2 * s * s))
        wide = lambda m, c: always_redraw(lambda: ax.plot(lambda x: g(x, m, sig.get_value()), x_range=[-3, 3, .03], color=c, stroke_width=4))
        lm, lp = wide(-1, BLUE), wide(1, BLUE)
        tk = ticks(ax, xs=(-1, 1))
        with self.beat(2):
            self.play(FadeIn(ax, tk, lm, lp), run_time=.8)
            a0 = .3
            stem = always_redraw(lambda: Line(ax.c2p(a0, 0), ax.c2p(a0, max(g(a0, 1, sig.get_value()), g(a0, -1, sig.get_value()))), color=YELLOW, stroke_width=4))
            hp = always_redraw(lambda: Dot(ax.c2p(a0, g(a0, 1, sig.get_value())), color=YELLOW, radius=.08))
            hm = always_redraw(lambda: Dot(ax.c2p(a0, g(a0, -1, sig.get_value())), color=YELLOW, radius=.08))
            al = eq("a", size=34, color=YELLOW).next_to(ax.c2p(a0, 0), DOWN, buff=.14)
            self.until("look at a noisy")
            self.play(FadeIn(stem, hp, hm, al), run_time=.7)
            d1 = eq(r"w_\pm\propto e^{-(a\mp1)^2/2\sigma^2}", size=38).move_to([3.5, 2.1, 0])
            d2 = eq(r"\frac{w_+}{w_-}=e^{\,2a/\sigma^2}", size=42).move_to([3.5, .85, 0])
            d3 = eq(r"\mathbb E[a_0\mid a]=\frac{w_+-w_-}{w_++w_-}=\tanh\!\Big(\frac{a}{\sigma^2}\Big)", size=38).move_to([3.5, -.75, 0])
            self.until("Compare two")
            self.play(Write(d1), run_time=1.6)
            self.until("Their ratio")
            self.play(Write(d2), run_time=1.6)
            self.until("Work out the average")
            self.play(Write(d3), run_time=2.5)
            self.until("the hyperbolic")
            self.play(Circumscribe(d3, color=YELLOW), run_time=1.2)
        with self.beat(3):
            self.play(FadeOut(d1, d2), d3.animate.scale(.85).move_to([3.5, 2.5, 0]), run_time=.8)
            bx = axes([-1.6, 1.6, 1], [-1.2, 1.2, 1], 5, 3.4).move_to([3.5, -.55, 0])
            tb = VGroup(ticks(bx, xs=(-1, 1)), ticks(bx, ys=(-1, 1)))
            th = always_redraw(lambda: bx.plot(lambda x: np.tanh(x / sig.get_value() ** 2), x_range=[-1.6, 1.6, .01], color=GREEN, stroke_width=4))
            mk = always_redraw(lambda: Dot(bx.c2p(a0, np.tanh(a0 / sig.get_value() ** 2)), color=YELLOW, radius=.1))
            drop = always_redraw(lambda: DashedLine(bx.c2p(a0, 0), mk.get_center(), color=YELLOW, stroke_width=3))
            gl = T("best guess", 26, GREEN).next_to(bx.c2p(0, 1.2), UP, buff=.08)
            self.play(FadeIn(bx, tb, th, mk, drop, gl), run_time=.8)

            def note(s, v):
                return eq(rf"\sigma={s}\quad\Rightarrow\quad\text{{guess}}={v}", size=42, color=YELLOW).move_to([0, -3.2, 0])
            n = note("1.0", "0.29")
            self.until("With sigma equal")
            self.play(FadeIn(n), run_time=.6)
            for phrase, s, v in (("With sigma at one half", .5, "0.83"), ("With sigma at zero point two", .2, "1.00")):
                self.until(phrase)
                nn = note(s, v)
                self.play(sig.animate.set_value(s), FadeOut(n), FadeIn(nn), run_time=1.8)
                n = nn
        with self.beat(4):
            c1 = T("noisy: hedge", 32, INK).move_to([-3.5, 2.4, 0])
            c2 = T("clean: commit", 32, YELLOW).move_to(c1)
            self.until("Early on")
            self.play(sig.animate.set_value(1.0), FadeIn(c1), FadeOut(n), run_time=1.6)
            self.until("By the end")
            self.play(sig.animate.set_value(.2), FadeOut(c1), FadeIn(c2), run_time=2.2)
        for m in (lm, lp, stem, hp, hm, th, mk, drop):
            m.clear_updaters()
        self.play(FadeOut(Group(ax, tk, lm, lp, stem, hp, hm, al, bx, tb, th, mk, drop, gl, d3, c2)), run_time=.5)
        with self.beat(5):
            px = axes([0, 100, 50], [-2.8, 2.8, 1], 11, 5).move_to([.1, -.35, 0])
            xs = np.linspace(-2.8, 2.8, 220)
            img = np.zeros((220, 101))
            for k in range(101):
                s2, m = max(1 - M.ABAR[k], 4e-3), np.sqrt(M.ABAR[k])
                d = np.exp(-(xs - m) ** 2 / (2 * s2)) + np.exp(-(xs + m) ** 2 / (2 * s2))
                img[:, 100 - k] = d / d.max()
            rgb = (np.array([14, 17, 22]) + img[::-1, :, None] ** .8 * np.array([40, 62, 84])).astype(np.uint8)
            heat = ImageMobject(rgb).stretch_to_fit_width(11).stretch_to_fit_height(5).move_to(px.c2p(50, 0))
            labs = VGroup(T("pure noise", 28, PURPLE).move_to(px.c2p(4, -3.15)), T("clean action", 28, BLUE).move_to(px.c2p(95, -3.15)),
                          eq("+1", size=32, color=BLUE).next_to(px.c2p(100, 1), RIGHT), eq("-1", size=32, color=BLUE).next_to(px.c2p(100, -1), RIGHT))
            self.play(FadeIn(heat, labs), run_time=.6)
            rng = np.random.default_rng(11)
            demos = np.array([[-1.0], [1.0]])
            hist = M.ddpm(rng.normal(size=(40, 1)), demos, rng)[:, :, 0]
            ridge = DashedLine(px.c2p(0, 0), px.c2p(100, 0), color=YELLOW, stroke_width=3)
            self.play(Create(ridge), run_time=.8)
            self.until("It's a ball")
            ball = Dot(px.c2p(0, 0), color=YELLOW, radius=.12)
            self.play(FadeIn(ball, scale=2), run_time=.6)
            self.until("The random start")
            lines = VGroup()
            for j in range(40):
                m = VMobject(stroke_color=GREEN, stroke_width=2, stroke_opacity=.75)
                m.set_points_as_corners([px.c2p(i, hist[i, j]) for i in range(101)])
                lines.add(m)
            self.play(FadeOut(ball), *[Create(m) for m in lines], run_time=6, rate_func=linear)


class S05(Film):
    section, heading = 5, "The version you would actually code"

    def construct(self):
        mix = eq("x_k", "=", r"\sqrt{\bar\alpha_k}", "x_0", "+", r"\sqrt{1-\bar\alpha_k}", r"\varepsilon", size=52).move_to([0, 2.5, 0])
        mix[2:4].set_color(BLUE), mix[5:].set_color(PURPLE)
        ax = axes([0, 100, 50], [0, 1.1, 1], 5.6, 3.4).move_to([-3.6, -.8, 0])
        sg = ax.plot(lambda k: np.sqrt(np.interp(k, range(101), M.ABAR)), x_range=[0, 100, 1], color=BLUE, stroke_width=5)
        ns = ax.plot(lambda k: np.sqrt(1 - np.interp(k, range(101), M.ABAR)), x_range=[0, 100, 1], color=PURPLE, stroke_width=5)
        tk = VGroup(ticks(ax, xs=(50, 100), ys=(1,)), eq("0", size=24, color=DIM).next_to(ax.c2p(0, 0), DL, buff=.08),
                    T("noise level $k$", 26, DIM).next_to(ax, DOWN, buff=.5))
        with self.beat(0):
            simple = eq("x_k=x_0+\\sigma\\varepsilon", size=52).move_to(mix)
            self.play(FadeIn(simple), run_time=.6)
            self.until("Real implementations")
            self.play(FadeOut(simple, shift=UP * .3), FadeIn(mix, shift=UP * .3), run_time=1)
            self.until("The amount of signal")
            self.play(Circumscribe(mix[2], color=YELLOW), FadeIn(ax, tk), run_time=1.4)
        kt = ValueTracker(0)
        dax = axes([-3, 3, 1], [0, 1.1, 1], 5.6, 3.4).move_to([3.6, -.8, 0])
        dtk = ticks(dax, xs=(-1, 1))

        def dens():
            ab = np.interp(kt.get_value(), range(101), M.ABAR)
            s2, m = max(1 - ab, 2e-3), np.sqrt(ab)
            x = np.linspace(-3, 3, 500)
            d = np.exp(-(x - m) ** 2 / (2 * s2)) + np.exp(-(x + m) ** 2 / (2 * s2))
            c = interpolate_color(ManimColor(BLUE), ManimColor(PURPLE), 1 - np.sqrt(ab))
            out = VMobject(stroke_color=c, stroke_width=4, fill_color=c, fill_opacity=.25)
            return out.set_points_as_corners([dax.c2p(-3, 0), *[dax.c2p(a, b) for a, b in zip(x, d / d.max())], dax.c2p(3, 0)])
        with self.beat(1):
            dm = always_redraw(dens)
            bar = always_redraw(lambda: DashedLine(ax.c2p(kt.get_value(), 0), ax.c2p(kt.get_value(), 1.08), color=YELLOW, stroke_width=3))
            kl = always_redraw(lambda: eq(rf"k={int(round(kt.get_value()))}\quad\bar\alpha_k={np.interp(kt.get_value(), range(101), M.ABAR):.2f}", size=34, color=YELLOW).move_to([3.6, 1.35, 0]))
            dl = T("noisy action $x_k$", 26, DIM).next_to(dax, DOWN, buff=.5)
            self.play(FadeIn(dax, dtk, dl, dm, bar, kl), run_time=.6)
            self.until("At level one hundred")
            self.play(kt.animate.set_value(100), Create(sg), Create(ns), run_time=4.5, rate_func=linear)
            self.until("The square root of alpha bar multiplies")
            self.play(Indicate(mix[2:4], color=BLUE), run_time=1.2)
            self.until("the square root of one minus")
            self.play(Indicate(mix[5:], color=PURPLE), run_time=1.2)
        for m in (dm, bar, kl):
            m.clear_updaters()
        with self.beat(2):
            code = VGroup(*[Text(s, font="JetBrains Mono", font_size=24, color=INK) for s in (
                "k    = randint(1, K)", "eps  = randn_like(x0)", "xk   = sqrt(abar[k])*x0 + sqrt(1-abar[k])*eps", "loss = mse(net(xk, k, obs), eps)")])
            code.arrange(DOWN, aligned_edge=LEFT, buff=.42).move_to([0, -.7, 0])
            frame = SurroundingRectangle(code, color=FAINT, fill_color=PANEL, fill_opacity=1, buff=.45, corner_radius=.15)
            self.play(FadeOut(VGroup(ax, sg, ns, tk, dax, dtk, dl, dm, bar, kl)), FadeIn(frame), run_time=.5)
            for ph, line in zip(("Pick a random level", "Pick random noise", "Mix", "Ask the network"), code):
                self.until(ph)
                self.play(FadeIn(line, shift=RIGHT * .2), run_time=.45)
        with self.beat(3):
            self.play(FadeOut(code, frame), run_time=.5)
            nl = NumberLine([-1, 1.2, .5], length=10, color=DIM).move_to([0, .9, 0])
            nls = VGroup(*[eq(f"{v}", size=26, color=DIM).next_to(nl.n2p(v), DOWN, buff=.2) for v in (-1, 0, 1)])
            pt = Dot(nl.n2p(.3), color=YELLOW, radius=.12)
            pl = eq("0.3", size=34, color=YELLOW).next_to(pt, UP, buff=.18)
            rows = VGroup(
                eq(r"\hat x_0=\tanh\!\Big(\tfrac{\sqrt{0.5}\,\cdot 0.3}{0.5}\Big)=0.40", size=38, color=BLUE),
                eq(r"\hat\varepsilon=\frac{0.3-\sqrt{0.5}\cdot 0.40}{\sqrt{0.5}}=0.024", size=38, color=PURPLE),
                eq(r"x_{\text{new}}=\sqrt{0.9}\cdot 0.40+\sqrt{0.1}\cdot 0.024=0.39", size=38, color=GREEN)).arrange(DOWN, buff=.38).move_to([0, -1.75, 0])
            self.play(FadeIn(nl, nls, pt, pl), run_time=.7)
            self.until("gives a clean guess")
            gh = Dot(nl.n2p(.4005), color=BLUE, radius=.1, fill_opacity=.6)
            self.play(Write(rows[0]), FadeIn(gh), run_time=1.6)
            self.until("So the implied noise")
            self.play(Write(rows[1]), run_time=1.6)
            self.until("Now rebuild")
            self.play(Write(rows[2]), run_time=2)
            self.until("We land at")
            self.play(pt.animate.move_to(nl.n2p(.3875)), FadeOut(pl), FadeIn(eq("0.39", size=34, color=YELLOW).next_to(nl.n2p(.3875), UP, buff=.18)), run_time=1.2)
        with self.beat(4):
            keep = [m for m in self.mobjects if m not in (mix,) and m.get_center()[1] < 2.2]
            self.play(*[FadeOut(m) for m in keep], run_time=.5)
            sc = eq(r"\nabla\log p(x_k\mid o)", "=", r"-\,\frac{\hat\varepsilon}{\sqrt{1-\bar\alpha_k}}", size=60).move_to([0, .1, 0])
            self.until("The score is")
            self.play(Write(sc), run_time=1.8)
            self.until("The paper writes")
            pn = eq(r"\text{paper: }\ \nabla\log p\approx-\hat\varepsilon\quad\text{(scale dropped)}", size=36, color=DIM).move_to([0, -1.7, 0])
            self.play(FadeIn(pn), run_time=.7)
            self.until("In code")
            self.play(Circumscribe(sc[2], color=YELLOW), run_time=1.3)


class S06(Film):
    section, heading = 6, "From one number to a plan"

    def construct(self):
        w = World([0, -.35, 0], sx=2.3, sy=2.4)
        rng = np.random.default_rng(4)
        with self.beat(0):
            self.play(FadeIn(w), run_time=.7)
            self.until("At one step")
            pos, pts = np.array([0.0, -1.0]), [np.array([0.0, -1.0])]
            sides = [-1, 1, -1, 1, 1, -1, 1, -1, -1, 1, -1, 1, 1, -1]
            for s in sides:   # each step heads for an independently chosen side
                pos = pos + np.array([.2 * s, .024])
                pts.append(pos.copy())
            jag = VMobject(stroke_color=RED, stroke_width=5).set_points_as_corners([w.at(*p) for p in pts])
            d = Dot(w.at(0, -1), color=YELLOW, radius=.13)
            vote = T("left?", 36, RED).move_to([-4.6, -2.2, 0])
            vote2 = T("right?", 36, RED).move_to([4.6, -2.2, 0])
            self.play(FadeIn(vote), run_time=.4)
            self.until("At the next")
            self.play(FadeIn(vote2), run_time=.4)
            self.play(Create(jag), MoveAlongPath(d, jag), run_time=3.8, rate_func=linear)
        with self.beat(1):
            self.play(FadeOut(jag, d, vote, vote2), run_time=.4)
            demos = M.demo_paths(40, rng).reshape(40, -1)
            hist, lev = M.ddim(np.random.default_rng(2).normal(size=(6, demos.shape[1])), demos)
            paths = lambda h, c: VGroup(*[w.path(p.reshape(-1, 2), c, 4) for p in h])
            cur = paths(hist[0], PURPLE)
            kk = eq("k=100", size=38, color=PURPLE).move_to([-5.2, 2.2, 0])
            self.play(FadeIn(cur, kk), run_time=.5)
            for i in range(1, len(hist)):
                c = interpolate_color(ManimColor(PURPLE), ManimColor(GREEN), i / 10)
                self.play(Transform(cur, paths(hist[i], c)), Transform(kk, eq(f"k={lev[i]}", size=38, color=c).move_to(kk)), run_time=.55)
        self.play(FadeOut(w, cur, kk), run_time=.4)
        sx = .47
        x0 = -5.7
        box = lambda i, c, o, yy: Square(sx * .86, color=c, fill_color=c, fill_opacity=o, stroke_width=2).move_to([x0 + i * sx, yy, 0])
        with self.beat(2):
            def window(t0, yy):
                obs = VGroup(*[box(t0 + i, YELLOW, .5, yy) for i in range(2)])
                pred = VGroup(*[box(t0 + 1 + i, GREEN, 0.0, yy - .62) for i in range(16)])
                ex = VGroup(*[box(t0 + 1 + i, GREEN, .75, yy - .62) for i in range(8)])
                return obs, pred, ex
            o1, p1, e1 = window(0, 1.7)
            lo = T("observe 2", 30, YELLOW).next_to(o1, UP, buff=.18).align_to(o1, LEFT)
            self.until("Look at the last")
            self.play(FadeIn(o1, lo), run_time=.6)
            self.until("Predict sixteen")
            lp = T("predict 16", 30, GREEN).next_to(p1[12], UP, buff=.2)
            self.play(LaggedStart(*[FadeIn(b) for b in p1], lag_ratio=.05), FadeIn(lp), run_time=1.1)
            self.until("Execute eight")
            le = T("execute 8", 30, GREEN).next_to(e1[4], UP, buff=.2)
            self.play(LaggedStart(*[FadeIn(b) for b in e1], lag_ratio=.05), FadeIn(le), run_time=.8)
            self.until("throw the rest")
            self.play(p1[8:].animate.set_stroke(opacity=.2), lp.animate.set_opacity(.25), run_time=.6)
            o2, p2, e2 = window(8, -.7)
            self.play(FadeIn(o2), FadeIn(p2), FadeIn(e2), run_time=.9)
            self.until("If you know model")
            mpc = T("same loop as MPC, but the plan is sampled, not optimised", 32, INK).move_to([0, -2.6, 0])
            self.play(FadeIn(mpc), run_time=.7)
        with self.beat(3):
            self.play(FadeOut(VGroup(o1, p1, e1, lo, lp, le, o2, p2, e2, mpc)), run_time=.4)
            line = Line([-4.5, 0, 0], [4.5, 0, 0], color=DIM, stroke_width=5)
            p = lambda n: line.point_from_proportion((n - 1) / 15)
            mk = VGroup(*[VGroup(Dot(p(n), color=DIM, radius=.07), eq(str(n), size=32, color=DIM).next_to(p(n), DOWN, buff=.25)) for n in (1, 8, 16)])
            ttl = T("actions executed before replanning", 34).move_to([0, 1.7, 0])
            kn = Dot(p(8), color=YELLOW, radius=.17)
            lq, rq = T("reacts fast, may dither", 30).move_to([-4, -1.5, 0]), T("consistent, reacts late", 30).move_to([4, -1.5, 0])
            self.play(FadeIn(line, mk, ttl, kn), run_time=.6)
            self.until("Execute more")
            self.play(kn.animate.move_to(p(16)), FadeIn(rq), run_time=1.2)
            self.until("Execute less")
            self.play(kn.animate.move_to(p(1)), FadeIn(lq), run_time=1.4)
            self.until("In their ablation")
            self.play(kn.animate.move_to(p(8)).set_color(GREEN), run_time=1)
        self.play(FadeOut(VGroup(line, mk, ttl, kn, lq, rq)), run_time=.4)
        with self.beat(4):
            b = lambda t, x, c, wd=2.7: VGroup(RoundedRectangle(width=wd, height=1.3, corner_radius=.15, color=c, fill_color=PANEL, fill_opacity=1), T(t, 30)).move_to([x, .2, 0])
            im, enc, act, out = b("images", -5.2, YELLOW, 2.1), b("vision encoder", -2, INK, 2.9), b("action network", 2, PURPLE, 2.9), b("16 actions", 5.3, GREEN, 2.1)
            ars = VGroup(*[Arrow(a.get_right(), c.get_left(), buff=.08, color=DIM, stroke_width=4) for a, c in ((im, enc), (enc, act), (act, out))])
            self.play(FadeIn(im, enc, act, out, ars), run_time=.9)
            self.until("So the vision")
            one = T("once per plan", 32, YELLOW).next_to(enc, DOWN, buff=.45)
            self.play(FadeIn(one), Indicate(enc, color=YELLOW, scale_factor=1.05), run_time=1)
            self.until("only the small")
            loop = CurvedArrow(act.get_top() + RIGHT * .7, act.get_top() + LEFT * .7, angle=PI * 1.1, color=PURPLE, stroke_width=5)
            many = T("every denoising step", 32, PURPLE).next_to(act, DOWN, buff=.45)
            self.play(Create(loop), FadeIn(many), run_time=1)


class S07(Film):
    section, heading = 7, "What kind of policy is this?"

    def construct(self):
        cx, ry = (-4.3, -1, 1.9, 5), (2.2, 1.0, -.2)
        cols = VGroup(*[T(t, 32, DIM).move_to([x, ry[0], 0]) for t, x in zip(("sample", r"$\nabla\log\pi$", r"value of $\log\pi$"), cx[1:])])
        rows = VGroup(T("Gaussian policy", 34).move_to([cx[0], ry[1], 0]), T("Diffusion policy", 34, GREEN).move_to([cx[0], ry[2], 0]))
        rule = Line([-6.2, 1.65, 0], [6.4, 1.65, 0], color=FAINT)

        def yes(x, y):
            return VMobject(stroke_color=GREEN, stroke_width=8).set_points_as_corners([[x - .22, y, 0], [x - .05, y - .2, 0], [x + .28, y + .24, 0]])

        def no(x, y):
            return VGroup(Line([x - .2, y - .2, 0], [x + .2, y + .2, 0]), Line([x - .2, y + .2, 0], [x + .2, y - .2, 0])).set_stroke(RED, 8)
        with self.beat(0):
            self.play(FadeIn(cols, rule, rows[0]), run_time=.8)
            f = eq(r"\log\pi(a\mid s)=-\frac{(a-\mu(s))^2}{2\sigma^2}+c", size=44).move_to([0, -2.2, 0])
            self.until("gives you a formula")
            self.play(Write(f), run_time=1.5)
            self.play(LaggedStart(*[Create(yes(x, ry[1])) for x in cx[1:]], lag_ratio=.3), run_time=1.6)
        with self.beat(1):
            self.play(FadeIn(rows[1]), FadeOut(f), run_time=.6)
            self.until("You can sample")
            self.play(Create(yes(cx[1], ry[2])), run_time=.5)
            self.until("You can get the slope")
            self.play(Create(yes(cx[2], ry[2])), run_time=.5)
            self.until("But the value")
            x = no(cx[3], ry[2])
            self.play(Create(x), run_time=.6)
        with self.beat(2):
            bc = eq(r"\text{cloning:}\quad \mathbb E_{\text{expert}}\big[\nabla\log\pi\cdot 1\big]", size=44, color=BLUE).move_to([0, -2.1, 0])
            self.play(Write(bc), run_time=1.6)
        with self.beat(3):
            r = eq(r"\text{PPO:}\quad r=\frac{\pi_{\text{new}}(a\mid s)}{\pi_{\text{old}}(a\mid s)}", size=44, color=RED).move_to([0, -2.1, 0])
            self.play(FadeOut(bc), FadeIn(r), run_time=.7)
            self.until("we can't compute")
            self.play(Circumscribe(x, color=RED), run_time=1.1)
            self.until("Later work")
            self.play(FadeOut(r), run_time=.4)
            n = 6
            xs = np.linspace(-5.4, 5.4, n)
            nodes = VGroup(*[Circle(radius=.3, color=interpolate_color(ManimColor(PURPLE), ManimColor(GREEN), i / (n - 1)), fill_opacity=.3, stroke_width=4).move_to([v, -2, 0]) for i, v in enumerate(xs)])
            links = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=.08, color=DIM, stroke_width=4) for a, b in zip(nodes[:-1], nodes[1:])])
            ls = VGroup(*[eq(r"\mathcal N(\mu_k,\sigma_k^2)", size=26, color=YELLOW).next_to(l, UP, buff=.3) for l in links])
            self.play(LaggedStart(*[FadeIn(m) for m in nodes], lag_ratio=.12), FadeIn(links), run_time=1.3)
            self.until("a small Gaussian")
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * .15) for m in ls], lag_ratio=.12), run_time=1.3)
            src = T("DPPO, Ren et al., 2024", 26, DIM).move_to([0, -3.1, 0])
            self.play(FadeIn(src), run_time=.5)


class S08(Film):
    section, heading = 8, "Does it fit inside a control loop?"

    def construct(self):
        xs = np.linspace(-6, 6, 101)
        tick = VGroup(*[Line([x, .5, 0], [x, 1.3, 0], color=PURPLE, stroke_width=3) for x in xs])
        with self.beat(0):
            lab = T("100 network passes for one plan?", 40).move_to([0, 2.2, 0])
            self.until("If every action")
            self.play(LaggedStart(*[FadeIn(t) for t in tick], lag_ratio=.01), FadeIn(lab), run_time=2)
        with self.beat(1):
            l1 = T("train: 100 levels", 40, PURPLE).move_to([0, 2.2, 0])
            self.play(FadeOut(lab), FadeIn(l1), run_time=.6)
            self.until("DDIM")
            l2 = T("DDIM inference: 10 passes", 40, GREEN).move_to([0, 2.2, 0])
            keep = VGroup(*[tick[i] for i in range(10, 101, 10)])
            drop = VGroup(*[tick[i] for i in range(101) if i % 10 or i == 0])
            self.play(FadeOut(l1), FadeIn(l2), drop.animate.set_opacity(.08), keep.animate.set_stroke(GREEN, 7), run_time=1.4)
            hops = VGroup(*[ArcBetweenPoints(tick[i].get_bottom(), tick[i - 10].get_bottom(), angle=-PI / 2.2, color=GREEN, stroke_width=3) for i in range(100, 0, -10)])
            self.play(LaggedStart(*[Create(h) for h in hops], lag_ratio=.12), run_time=1.8)
            self.until("they report")
            ms = eq(r"\approx 0.1\ \text{s}", size=54, color=YELLOW).move_to([0, -1.6, 0])
            src = T("RTX 3080, Sec. 3.4", 26, DIM).next_to(ms, DOWN, buff=.25)
            self.play(FadeIn(ms, src), run_time=.7)
        self.play(FadeOut(VGroup(tick, l2, hops, ms, src)), run_time=.4)
        with self.beat(2):
            u = 1.6
            x0 = -4.8
            slots = VGroup(*[Rectangle(width=u * .94, height=.9, color=GREEN, fill_color=GREEN, fill_opacity=.55, stroke_width=2).move_to([x0 + u * (i + .5), .9, 0]) for i in range(6)])
            sl = T("6 actions at 10 Hz = 0.6 s of motion", 36, GREEN).move_to([0, 2.1, 0])
            self.until("actions come at")
            self.play(LaggedStart(*[FadeIn(s) for s in slots], lag_ratio=.15), FadeIn(sl), run_time=1.6)
            self.until("Inference takes")
            inf = Rectangle(width=u * .94, height=.9, color=PURPLE, fill_color=PURPLE, fill_opacity=.7, stroke_width=2).move_to([x0 + u * .5, -.35, 0])
            il = T("inference, 0.1 s", 34, PURPLE).next_to(inf, RIGHT, buff=.3)
            self.play(GrowFromEdge(inf, LEFT), FadeIn(il), run_time=.8)
            self.until("The ten hertz")
            f = lambda x: -2.3 + .45 * np.sin(1.1 * (x + 4.8))
            co = [x0 + u * i for i in range(7)]
            coarse = VGroup(*[Dot([x, f(x), 0], color=GREEN, radius=.11) for x in co])
            fine_x = np.linspace(co[0], co[-1], 76)
            fine = VGroup(*[Dot([x, np.interp(x, co, [f(c) for c in co]), 0], color=INK, radius=.035) for x in fine_x])
            hz = T(r"10 Hz $\to$ 125 Hz", 32).move_to([0, -3.3, 0])
            self.play(FadeIn(coarse), run_time=.5)
            self.play(LaggedStart(*[FadeIn(d) for d in fine], lag_ratio=.015), FadeIn(hz), run_time=1.5)
        self.play(FadeOut(VGroup(slots, sl, inf, il, coarse, fine, hz)), run_time=.4)
        with self.beat(3):
            ax = axes([0, 10, 5], [0, 1.1, 1], 9, 4).move_to([-.6, -.4, 0])
            al = VGroup(T("time", 28, DIM).next_to(ax.x_axis, DOWN, buff=.2), T("position error", 28, DIM).next_to(ax.y_axis, UP, buff=.12))
            self.play(FadeIn(ax, al), run_time=.6)
            self.until("An error in velocity")
            v = ax.plot(lambda t: .1 * t, x_range=[0, 10], color=RED, stroke_width=5)
            vl = T("velocity command", 30, RED).next_to(v.get_end(), RIGHT, buff=.15)
            self.play(Create(v), run_time=1.8)
            self.play(FadeIn(vl), run_time=.3)
            self.until("An error in position does")
            p = ax.plot(lambda t: .13, x_range=[0, 10], color=GREEN, stroke_width=5)
            pl = T("position command", 30, GREEN).next_to(p.get_end(), RIGHT, buff=.15)
            self.play(Create(p), FadeIn(pl), run_time=1.2)
            self.until("performance held up")
            d4 = T("position control keeps its peak with up to 4 steps of delay", 32, YELLOW).move_to([0, -3.35, 0])
            self.play(FadeIn(d4), run_time=.7)
        self.play(FadeOut(VGroup(ax, al, v, vl, p, pl, d4)), run_time=.4)
        with self.beat(4):
            sx_ = axes([-2, 2, 1], [-1.6, 1.6, 1], 7, 4.6).move_to([-1.6, -.4, 0])
            sl_ = VGroup(eq("s", size=34, color=DIM).next_to(sx_.x_axis, RIGHT), eq("a", size=34, color=DIM).next_to(sx_.y_axis, UP, buff=.1))
            law = sx_.plot(lambda s: -.7 * s, x_range=[-1.95, 1.95], color=BLUE, stroke_width=5)
            ll = eq("a=-Ks", size=46, color=BLUE).move_to([4.7, 1.6, 0])
            self.play(FadeIn(sx_, sl_), Create(law), FadeIn(ll), run_time=1.4)
            rng = np.random.default_rng(1)
            s0 = np.linspace(-1.8, 1.8, 25)
            y = rng.normal(0, .7, 25)
            pts = VGroup(*[Dot(sx_.c2p(a, b), color=PURPLE, radius=.08) for a, b in zip(s0, np.clip(y, -1.5, 1.5))])
            self.until("For a one-step")
            self.play(FadeIn(pts), run_time=.6)
            tl = T("denoised actions\\\\land on the law", 32, GREEN).move_to([4.7, .2, 0])
            for q in (.45, .15, 0):
                self.play(*[d.animate.move_to(sx_.c2p(a, -.7 * a + q * (b + .7 * a))).set_color(GREEN if q == 0 else PURPLE) for d, a, b in zip(pts, s0, np.clip(y, -1.5, 1.5))], run_time=1.1)
            self.play(FadeIn(tl), run_time=.5)


def t_shape(scale=1.0):
    p = np.array([[-1, .5], [1, .5], [1, 0], [.25, 0], [.25, -1.5], [-.25, -1.5], [-.25, 0], [-1, 0]]) * scale
    return p - p.mean(0)


def iou(dx, ang, n=500):
    """Overlap of the T block with a copy moved by dx and turned by ang, counted on a grid."""
    raw = np.array([[-1, .5], [1, .5], [1, 0], [.25, 0], [.25, -1.5], [-.25, -1.5], [-.25, 0], [-1, 0]])
    c = raw.mean(0)

    def inside(q):
        x, y = (q + c).T
        return ((abs(x) <= 1) & (y >= 0) & (y <= .5)) | ((abs(x) <= .25) & (y >= -1.5) & (y <= 0))
    gx, gy = np.meshgrid(np.linspace(-2.5, 2.5, n), np.linspace(-2.5, 2.5, n))
    q = np.stack([gx.ravel(), gy.ravel()], 1)
    r = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]])
    a, b = inside(q), inside((q - [dx, 0]) @ r)
    return (a & b).sum() / (a | b).sum()


class S09(Film):
    section, heading = 9, "Evidence, read carefully"

    def construct(self):
        with self.beat(0):
            self.until("the reported")
            big = T(r"+46.9\,\%", 110, GREEN).move_to([0, .9, 0])
            sub = T("average improvement, 15 tasks, 4 benchmarks", 36).next_to(big, DOWN, buff=.4)
            self.play(FadeIn(big, scale=.9), FadeIn(sub), run_time=1)
            self.until("that compares")
            fine = T("best diffusion variant vs.\\ best baseline, per task", 36, YELLOW).next_to(sub, DOWN, buff=.55)
            self.play(FadeIn(fine), run_time=.7)
        self.play(FadeOut(big, sub, fine), run_time=.4)
        with self.beat(1):
            # slide the block until its true overlap with the target is 0.80
            ds = np.linspace(.3, 0, 61)
            d80 = next(d for d in ds if iou(d, .4 * d, 250) >= .80)
            c = np.array([-3.7, -.6, 0])
            pts = [np.array([*p, 0]) * 1.25 for p in t_shape()]
            goal = Polygon(*pts, color=GREEN, stroke_width=5).shift(c)
            blk = Polygon(*pts, color=BLUE, fill_color=BLUE, fill_opacity=.55, stroke_width=3).shift(c)
            st = blk.copy().rotate(1.1, about_point=c).shift([1.4, 1.1, 0])
            self.play(FadeIn(goal, st), run_time=.7)
            end = blk.copy().rotate(.4 * d80, about_point=c).shift([d80 * 1.25, 0, 0])
            tgt = T("target", 28, GREEN).next_to(goal, LEFT, buff=.25)
            self.play(Transform(st, end, path_arc=-1.0), FadeIn(tgt), run_time=2.6)
            self.until("succeeds")

            def bar(y, v, name, col):
                return VGroup(T(name, 30).move_to([1.6, y + .5, 0], aligned_edge=LEFT),
                              Rectangle(width=4.4, height=.42, color=FAINT, stroke_width=2).move_to([1.6, y, 0], aligned_edge=LEFT),
                              Rectangle(width=4.4 * v, height=.42, stroke_width=0, fill_color=col, fill_opacity=.9).move_to([1.6, y, 0], aligned_edge=LEFT),
                              eq(f"{v:.2f}", size=36, color=col).move_to([6.1, y, 0], aligned_edge=LEFT))
            b1 = bar(1.4, .95, "success rate", GREEN)
            b2, b3 = bar(-.1, .80, "overlap, policy", GREEN), bar(-1.6, .84, "overlap, human", BLUE)
            for ph, b in (("succeeds", b1), ("with an overlap", b2), ("The human", b3)):
                self.until(ph)
                self.play(FadeIn(b[0], b[1]), GrowFromEdge(b[2], LEFT), FadeIn(b[3]), run_time=.9)
        self.play(FadeOut(VGroup(goal, st, tgt, b1, b2, b3)), run_time=.4)
        with self.beat(2):
            ax_y = -2.2
            data = (("ImageNet, frozen", .15, DIM), ("R3M, frozen", .80, DIM), ("end to end", .95, GREEN))
            ttl = T("Push-T success by vision encoder", 36).move_to([0, 2.4, 0])
            self.play(FadeIn(ttl), run_time=.4)
            for i, (n, v, c) in enumerate(data):
                x = -3.8 + 3.8 * i
                r = Rectangle(width=1.6, height=3.9 * v, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, ax_y, 0], aligned_edge=DOWN)
                self.play(GrowFromEdge(r, DOWN), FadeIn(T(n, 30).move_to([x, ax_y - .4, 0])), FadeIn(eq(f"{v:.2f}", size=38, color=INK).next_to(r, UP, buff=.12)), run_time=.8)


class S10(Film):
    section, heading = 10, "What it doesn't solve"

    def construct(self):
        w = World([0, -.35, 0], sx=2.3, sy=2.4)
        rng = np.random.default_rng(4)
        demos = M.demo_paths(40, rng)
        with self.beat(0):
            dp = VGroup(*[w.path(d, BLUE, 2.5, .5) for d in demos[:24]])
            self.play(FadeIn(w), LaggedStart(*[Create(p) for p in dp], lag_ratio=.03), run_time=2.2)
            self.until("If nobody showed")
            lost = Dot(w.at(2.1, .15), color=RED, radius=.15)
            q = T("no demo here", 32, RED).next_to(lost, DOWN, buff=.2)
            self.play(FadeIn(lost, scale=2), FadeIn(q), run_time=.8)
        with self.beat(1):
            self.play(FadeOut(lost, q, dp), run_time=.4)
            right = [d for d in demos if d[8, 0] > 0][0]
            plan = w.path(right, GREEN, 5)
            self.play(Create(plan), run_time=1)
            self.until("If something moves")
            new = w.obstacle.copy().shift(RIGHT * 1.9)
            seen = DashedVMobject(w.obstacle.copy().set_fill(opacity=0).set_stroke(YELLOW, 3), num_dashes=30)
            old = T("last seen here", 28, YELLOW).next_to(seen, LEFT, buff=.25)
            self.play(FadeIn(seen, old), Transform(w.obstacle, new), run_time=1.3)
            part = VMobject().pointwise_become_partial(plan, 0, .34)
            self.play(MoveAlongPath(d := Dot(color=YELLOW, radius=.13), part), run_time=1.6)
            self.play(Flash(d, color=RED), run_time=.6)
        with self.beat(2):
            home = World([0, -.35, 0], sx=2.3, sy=2.4)
            self.play(FadeOut(plan, seen, old, d, w), FadeIn(home), run_time=.6)
            mean = home.side(0, RED, 7)
            self.until("Don't ask a network")
            self.play(Create(mean), run_time=.9)
            self.until("Ask it which way")
            self.play(FadeOut(mean), run_time=.4)
            fl = demos.reshape(40, -1)
            hist, _ = M.ddim(np.random.default_rng(2).normal(size=(8, fl.shape[1])), fl)
            ps = lambda h, c: VGroup(*[home.path(p.reshape(-1, 2), c, 4) for p in h])
            cur = ps(hist[0], PURPLE)
            self.play(FadeIn(cur), run_time=.3)
            for i in range(1, 11):
                self.play(Transform(cur, ps(hist[i], interpolate_color(ManimColor(PURPLE), ManimColor(GREEN), i / 10))), run_time=.3)
            self.until("Pi-zero")
            nx = T(r"next idea: $\pi_0$, flow matching with a vision-language model", 32, YELLOW).move_to([0, 2.95, 0])
            self.play(FadeIn(nx), run_time=.7)
        cite = VGroup(T("Diffusion Policy", 56), T("Chi et al., RSS 2023 \\quad arXiv:2303.04137", 34, DIM),
                      T("Paths and samples use an exact denoiser on toy demonstrations, not the trained policy.", 26, DIM)).arrange(DOWN, buff=.35)
        self.play(FadeOut(home, cur, nx), run_time=.6)
        self.play(FadeIn(cite), run_time=.8)
        self.wait(3)
