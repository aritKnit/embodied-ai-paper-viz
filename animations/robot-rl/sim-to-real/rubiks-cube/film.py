"""Rubik's cube: the full film, one Scene class per section of the script.

Script:  scripts/robot-rl/sim-to-real/rubiks-cube.md
Build:   python tools/build_film.py rubiks-cube -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "rubiks-cube"


def grip(at=(0, 0), c=0.0, s=1.3, faces=(BLUE, YELLOW, RED)):
    return VGroup(hand(at, c, s), cube3((at[0], at[1] + .85 * s), .64 * s, faces, n=3))


def bar(x, lo, hi, y, u=1.6, c=YELLOW):
    """One randomisation range around the calibrated value at x."""
    return VGroup(Line([x - 1.7, y, 0], [x + 1.7, y, 0], color=FAINT, stroke_width=4), Rectangle(width=max(.05, u * (hi - lo)), height=.34, stroke_width=0, fill_color=c, fill_opacity=.75).move_to([x + u * (lo + hi) / 2, y, 0]), Dot([x, y, 0], radius=.07, color=INK))


class S01(F):
    section, heading = 1, "Forty-three things that must all go right"

    def construct(self):
        t = ValueTracker(0)
        H = always_redraw(lambda: grip((-4, -1.1), np.sin(3 * t.get_value()), 1.6))
        with self.beat(0):
            self.show(H)
            self.play(t.animate.set_value(1), run_time=1.5)
        with self.beat(1):
            fr, c = code("R U R' F2 D L' U2 B ...", size=34, at=(2.8, 1.6))
            self.cue("computes the moves", FadeIn(fr, c), FadeIn(tx("an old solver gives the list", 32, GREEN, (2.8, .7))))
        with self.beat(2):
            self.cue("One hand has to", t.animate.set_value(4), t=3)
            self.cue("twenty-six turns", FadeIn(tx("26 turns + 17 flips = 43", 44, YELLOW, (2.8, -.5))))
        with self.beat(3):
            self.wipe()
            p = Plot((0, 43), (0, 1.05), 9, 4.2, (0, -.3), "manoeuvre", "chance of still going, if each succeeds 98 times in 100", xt=(13, 43), yt=(1,))
            self.show(p)
            n = np.arange(44)
            self.play(Create(p.line(n, .98 ** n, YELLOW, 6)), run_time=2.2)
            self.cue("forty-two percent", FadeIn(p.dot(43, .98 ** 43, YELLOW, .15), tx("0.42", 44, YELLOW).next_to(p.p(43, .42), RIGHT, buff=.2)))
            self.cue("managed thirteen", FadeIn(p.vline(13, BLUE), tx("Dactyl's median: 13", 32, BLUE).move_to(p.p(21, .25))))


class S02(F):
    section, heading = 2, "The trouble with a fixed range"

    def construct(self):
        g = [Line([-6 + 4.3 * i, -2.4, 0], [-2.6 + 4.3 * i, -2.4, 0], color=DIM, stroke_width=5) for i in range(3)]
        W = lambda i, h, c: Rectangle(width=.6, height=h, stroke_width=0, fill_color=c, fill_opacity=.8).move_to([-3.4 + 4.3 * i, -2.4, 0], aligned_edge=DOWN)
        P = [walker((-5 + 4.3 * i, -1.35), .8, 1) for i in range(3)]
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("Too little", FadeIn(g[0], P[0], W(0, .35, DIM), tx("too easy:\\\\learns false details", 32, DIM, (-4.3, 1.9))))
            self.cue("Too much, and", FadeIn(g[1], P[1], W(1, 3.4, RED), tx("too hard:\\\\no signal at all", 32, RED, (0, 1.9))))
        with self.beat(2):
            self.cue("For months", FadeIn(tx("ranges set by hand, for months", 34, YELLOW, (0, -3.1))))
        with self.beat(3):
            v = ValueTracker(.35)
            w = always_redraw(lambda: W(2, v.get_value(), GREEN))
            self.show(g[2], P[2], w)
            self.cue("one that grows", v.animate.set_value(3), FadeIn(tx("one that grows\\\\with the student", 32, GREEN, (4.3, 1.9))), t=2)


class S03(F):
    section, heading = 3, "Let the policy set the exam"

    def construct(self):
        lo, hi = ValueTracker(0), ValueTracker(0)
        R = always_redraw(lambda: VGroup(Line([-5.5, 1.2, 0], [5.5, 1.2, 0], color=FAINT, stroke_width=5),
                                         Rectangle(width=max(.06, hi.get_value() + lo.get_value()), height=.5, stroke_width=0, fill_color=YELLOW, fill_opacity=.7).move_to([(hi.get_value() - lo.get_value()) / 2, 1.2, 0]),
                                         Dot([0, 1.2, 0], color=INK), tx("$\\phi^L$", 34, YELLOW).move_to([-lo.get_value() - .3, .55, 0]), tx("$\\phi^H$", 34, YELLOW).move_to([hi.get_value() + .3, .55, 0])))
        with self.beat(0):
            self.show(R, tx("one parameter: the weight of the cube", 34, DIM, (0, 2.4)))
        with self.beat(1):
            self.play(lo.animate.set_value(1.2), hi.animate.set_value(1.2), run_time=1)
            ex = Dot([1.2, 1.2, 0], color=RED, radius=.2)
            self.cue("exactly to its current", FadeIn(ex, scale=2), FadeIn(tx("exam at the edge", 32, RED, (3.6, 1.95))))
            m = VGroup(*[(tick if i != 4 else cross)((-2.6 + .75 * i, -.6), s=.8) for i in range(8)])
            self.cue("count the successes", LaggedStart(*[FadeIn(x) for x in m], lag_ratio=.25), t=1.6)
        with self.beat(2):
            a = eq(r"\bar p\ge t_H:\ \ \phi^H\leftarrow\phi^H+\Delta", size=42, color=GREEN, at=(-3.4, -1.9))
            b = eq(r"\bar p\le t_L:\ \ \phi^H\leftarrow\phi^H-\Delta", size=42, color=RED, at=(3.4, -1.9))
            self.cue("Push the limit", FadeIn(a), hi.animate.set_value(1.9), ex.animate.shift(RIGHT * .7))
            self.cue("the limit comes back", FadeIn(b), hi.animate.set_value(1.5), ex.animate.shift(LEFT * .4))
        with self.beat(3):
            self.wipe()
            k = ValueTracker(0)
            rng = np.random.default_rng(3)
            f = rng.uniform(.4, 1, (15, 4))
            B = always_redraw(lambda: VGroup(*[bar(-4.6 + 4.6 * (i % 3), -f[i, 0] * min(1, k.get_value() / 4) * (1 + .18 * np.sin(3 * k.get_value() * f[i, 2])), f[i, 1] * min(1, k.get_value() / 4) * (1 + .18 * np.sin(3 * k.get_value() * f[i, 3])), 2.3 - .95 * (i // 3), 1.5) for i in range(15)]))
            self.show(B)
            self.play(k.animate.set_value(5), run_time=4.5, rate_func=linear)
            self.cue("automatic domain", FadeIn(tx("automatic domain randomisation (ADR)", 40, YELLOW, (0, -2.7))))


class S04(F):
    section, heading = 4, "Measuring difficulty"

    def construct(self):
        with self.beat(0):
            self.cue("They measure it with", Write(eq(r"H=\frac1d\sum_i\log(\phi_i^H-\phi_i^L)", size=52, at=(0, 2.1))), t=1.2)
            self.cue("nats per dimension", FadeIn(tx("nats per dimension", 32, DIM, (0, 1))))
        with self.beat(1):
            a, b = Rectangle(width=1.5, height=.5, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([-3, -.1, 0], aligned_edge=LEFT), Rectangle(width=1.5 * 2.85, height=.5, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([-3, -1, 0], aligned_edge=LEFT)
            self.cue("The ranges set by hand", GrowFromEdge(a, LEFT), FadeIn(tx("by hand: $-0.57$", 32, BLUE, (-4.9, -.1))))
            self.cue("The largest automatic", GrowFromEdge(b, LEFT), FadeIn(tx("largest ADR: $+0.48$", 32, YELLOW, (-5.1, -1))))
            self.cue("a factor of two point", FadeIn(eq(r"e^{0.48+0.57}\approx2.9\times\text{ as wide}", size=42, at=(4, -.5))))
        with self.beat(2):
            self.cue("With only ten", FadeIn(eq(r"10\ \text{parameters:}\quad 2.85^{10}\approx35{,}000\times\ \text{the volume}", size=44, color=GREEN, at=(0, -2.3))))
        with self.beat(3):
            self.cue("does the real hand", FadeIn(tx("does the real hand get better with it?", 36, YELLOW, (0, -3.3))))


class S05(F):
    section, heading = 5, "Does it transfer?"

    def construct(self):
        p = Plot((0, 6), (0, 52), 9, 4.6, (-.8, -.3), "wider training worlds", "successes (mean)", xt=((1, "hand"), (2, "S"), (3, "M"), (4, "L"), (5, "XL"), (6, "XXL")), yt=(10, 30, 50))
        sim, real = (21, 34, 41, 45, 47), (1.4, 3.2, 13.3, 16, 32)
        with self.beat(0):
            self.show(p)
            self.play(Create(p.line([2, 3, 4, 5, 6], sim, BLUE, 6)), *[FadeIn(p.dot(i + 2, v, BLUE)) for i, v in enumerate(sim)], run_time=1.6)
            self.show(tx("simulation", 34, BLUE).move_to(p.p(5.2, 51)), t=.3)
        with self.beat(1):
            self.cue("fewer than three", FadeIn(p.dot(1, 2.7, RED, .13), tx("set by hand: under 3", 28, RED).move_to(p.p(1.05, 8.5))))
            pts = [p.dot(i + 2, v, YELLOW, .13) for i, v in enumerate(real)]
            for d, ph in zip(pts, ("one and a half", "Medium", "Large", "Extra large", "And the largest")):
                self.cue(ph, FadeIn(d, scale=2), t=.35)
            self.play(Create(p.line([2, 3, 4, 5, 6], real, YELLOW, 6)), FadeIn(tx("real hand: 32", 34, YELLOW).next_to(p.p(6, 32), RIGHT, buff=.4)), run_time=.8)
        with self.beat(2):
            br = Rectangle(width=p.p(6.2, 0)[0] - p.p(3.8, 0)[0], height=4.7, color=INK, stroke_width=3).move_to([p.p(5, 0)[0], -.25, 0])
            self.cue("you hardly see", Create(br))
            self.cue("a factor of more than", FadeIn(tx(r"simulation: 41 $\to$ 47, real: 13 $\to$ 32", 34, at=(0, 2.95))))
        with self.beat(3):
            self.cue("can't tell you when", FadeIn(tx("the simulator can't tell you when to stop", 36, RED, (0, -3.65))))


class S06(F):
    section, heading = 6, "The policy"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["observations", "layer: 2,048", "LSTM: 1,024", r"20 $\times$ 11 bins"], 1.7, 2.8, 1.1, .6, [DIM, BLUE, PURPLE, YELLOW], 36)
            for i, ph in enumerate(("Inside, it's like", "two thousand and forty-eight", "an LSTM", "eleven bins")):
                self.cue(ph, FadeIn(bs[i], *([ar[i - 1]] if i else [])), t=.4)
        with self.beat(1):
            for i, (n, ph, c) in enumerate((("progress to the goal", "Progress towards", YELLOW), ("reached: $+5$", "Plus five", GREEN), ("dropped: $-20$", "Minus twenty", RED))):
                self.cue(ph, FadeIn(tx(n, 36, c, (-4.4 + 4.4 * i, 0))))
            self.cue("a flip of the cube", FadeIn(tx("goals: flip the cube, or turn the top face", 32, DIM, (0, -.9))))
        with self.beat(2):
            self.wipe()
            self.cue("Sixty-four graphics", FadeIn(tx(r"64 GPUs, $\approx$ 30,000 CPU cores, months", 40, BLUE, (0, 2.1))))
            ln = Line([-5.5, 0, 0], [5.5, 0, 0], color=DIM, stroke_width=5)
            self.cue("Thirteen thousand years", Create(ln), FadeIn(tx("end of the last ice age", 30, DIM, (-4.1, -.6)), tx("today", 30, DIM, (5.3, -.6)), tx("13,000 years of simulated experience", 44, YELLOW, (0, .8))), t=1.4)
        with self.beat(3):
            a, b = box("old network", (-3, -2.4), 3, 1, DIM, 34), box("larger network", (3, -2.4), 3.6, 1.2, GREEN, 34)
            self.cue("imitate the old one", FadeIn(a, b, arrow(a, b), tx("imitates", 30, GREEN, (-.1, -2))))


class S07(F):
    section, heading = 7, "Is it learning while it acts?"

    def construct(self):
        p = Plot((0, 50), (0, 7), 7.6, 4, (-2.6, -.2), "flips in one attempt (sketch)", "seconds per flip", yt=(4, 5.5))
        with self.beat(0):
            self.show(tx("weights frozen on the robot", 38, YELLOW, (0, 2.8)))
        with self.beat(1):
            self.show(p, t=.4)
            self.cue("The first flip", Create(p.fn(lambda x: 4 + 1.6 * np.exp(-x / 6), BLUE, 6, 0, 28)), t=1.6)
            self.cue("secretly change", FadeIn(p.vline(28, RED), tx("physics changed", 28, RED).move_to(p.p(28, 7.1))))
            self.cue("then recovers", Create(p.fn(lambda x: 4 + 2 * np.exp(-(x - 28) / 5), BLUE, 6, 28, 50)), t=1.2)
        with self.beat(2):
            b = VBars([("", v, GREEN, f"{v:.2f}") for v in (.68, .75, .79, .83)], (4.6, -.4), .75, 3, 1.05, 1, 26)
            self.show(tx("reading ``larger than average?''\\\\from the memory", 28, DIM, (4.6, 2)), t=.3)
            self.cue("more than eighty percent", FadeIn(b.base), *[a for i in range(4) for a in b.grow(i)])
            self.cue("the wider the training", FadeIn(Arrow([3, -2.6, 0], [6.2, -2.6, 0], buff=0, color=DIM), tx("wider training world", 28, DIM, (4.6, -2.95))))
        with self.beat(3):
            self.cue("try, observe, adapt", FadeIn(tx("try, observe, adapt: emergent meta-learning", 38, YELLOW, (0, -3.5))))


class S08(F):
    section, heading = 8, "The cube, and a giraffe"

    def construct(self):
        b = VBars([("half,\\\\sensors", 60, GREEN, r"60\%"), ("full,\\\\sensors", 20, GREEN, r"20\%"), ("half,\\\\cameras only", 20, BLUE, r"20\%"), ("full,\\\\cameras only", 0, BLUE, r"0\%")], (0, -.4), 1.5, 4, 3, 72, 32)
        with self.beat(0):
            self.show(tx("a hard scramble, 10 attempts each", 32, DIM, (0, 2.9)), b.base, t=.4)
            self.cue("sixty percent", *b.grow(0))
            self.cue("in twenty percent", *b.grow(1))
        with self.beat(1):
            self.cue("twenty percent for", *b.grow(2))
            self.cue("zero for the whole", *b.grow(3))
        with self.beat(2):
            self.wipe()
            k = ValueTracker(0)
            H = always_redraw(lambda: grip((0, -1), .8 * np.sin(3 * k.get_value()), 1.5))
            self.show(H)
            for (n, ph, at, c) in (("rubber glove", "a rubber glove", (-4.6, 1.4), GREEN), ("two fingers tied", "tied two fingers", (4.6, 1.4), YELLOW), ("a blanket", "threw a blanket", (-4.6, -.6), BLUE), ("a plush giraffe", "plush giraffe", (4.6, -.6), RED)):
                self.cue(ph, FadeIn(box(n, at, 3.4, 1, c, 34)), t=.4)
            self.cue("None of this", k.animate.set_value(3), FadeIn(tx("none of this was in training", 36, at=(0, -3))), t=2.6)
        with self.beat(3):
            self.cue("one more strange", FadeIn(tx("shown, not measured", 32, DIM, (0, 2.8))))


class S09(F):
    section, heading = 9, "What remains"

    def construct(self):
        with self.beat(0):
            self.cue("One is the compute", FadeIn(tx("13,000 simulated years: who can afford that?", 38, RED, (0, .9))))
            self.cue("how the difficulty", FadeIn(tx("difficulty needs a success you can count", 38, YELLOW, (0, -.3))))
        with self.beat(1):
            self.wipe()
            n = 6
            hs = np.cumsum([.12, .18, .26, .36, .48, .6])
            X = [-3.4 + 1.6 * i for i in range(n)]
            St = VGroup(*[Rectangle(width=1.6, height=h, stroke_color=DIM, stroke_width=2, fill_color=PANEL, fill_opacity=1).move_to([x, -2.6, 0], aligned_edge=DOWN) for x, h in zip(X, hs)])
            G = lambda x: -2.6 + (0 if x < X[0] - .8 else hs[min(n - 1, int((x - X[0] + .8) // 1.6))])
            smooth_ = lambda x: np.mean([G(x + d) for d in np.linspace(-.9, .9, 13)])
            v = ValueTracker(-5.8)
            q = always_redraw(lambda: quad((v.get_value(), smooth_(v.get_value()) + .95), 7 * v.get_value(), 1.05, tilt=np.arctan((smooth_(v.get_value() + .4) - smooth_(v.get_value() - .4)) / .8), ground=G))
            self.show(Line([-6.6, -2.6, 0], [6.6, -2.6, 0], color=DIM), St, q)
            self.play(v.animate.set_value(2.6), run_time=5, rate_func=linear)
            self.cue("a few lines of code", FadeIn(tx("the same idea, a few lines of code, one GPU", 36, YELLOW, (0, 2.6))))
        with self.beat(2):
            self.wipe()
            self.cue("Ask how good", FadeIn(tx("Not: how hard should training be?", 42, DIM, (0, .7)), tx("But: how good is the student? Stay one step ahead.", 42, YELLOW, (0, -.4))))
