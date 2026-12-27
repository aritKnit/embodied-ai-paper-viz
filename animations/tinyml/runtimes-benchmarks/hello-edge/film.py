"""Hello Edge: keyword spotting: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/runtimes-benchmarks/hello-edge.md
Build:   python tools/build_film.py hello-edge -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "hello-edge"
    domain = "tinyml"


def wave(x0, x1, y, amp, color=DIM, w=3, seed=1, bumps=()):
    xs = np.linspace(x0, x1, int((x1 - x0) * 34))
    rng = np.random.default_rng(seed)
    env = .08 * np.ones_like(xs) + sum(a * np.exp(-((xs - c) / s) ** 2) for c, s, a in bumps)
    return poly([(x, y + amp * e * v) for x, e, v in zip(xs, env, rng.uniform(-1, 1, len(xs)))], color, w)


MF = np.clip(np.array([[np.exp(-((c - (7 - .14 * r if r < 26 else 3 + .2 * (r - 26))) / 1.4) ** 2) * (1 if 8 < r < 42 else .12) for c in range(10)] for r in range(49)]) + np.random.default_rng(1).random((49, 10)) * .16, 0, 1)


class S01(F):
    section, heading = 1, "The ear that never sleeps"

    def construct(self):
        with self.beat(0):
            self.show(chip((-5.4, 1.4), 1.5, TEAL))
            w = wave(-3.6, 6.4, 1.4, 1.1, DIM, 3, 2)
            self.cue("listening all the time", Create(w), t=1.5)
            self.show(*[tx("--", 34, DIM, (-3 + 1.3 * i, .3)) for i in range(5)])
        with self.beat(1):
            self.cue("one word, or for ten", FadeIn(wave(3.7, 6.2, 1.4, 1.3, YELLOW, 4, 3, ((4.9, .55, .8),)), tx("``hey''", 36, YELLOW, (5, .2)), Circle(radius=.18, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([-5.4, 1.4, 0])))
        with self.beat(2):
            self.cue("a hundred kilobytes", FadeIn(tx("about 100 KB", 32, at=(-4.6, -1))))
            self.cue("ten times a second", FadeIn(tx("10 answers a second", 32, at=(0, -1))))
            self.cue("nothing. That wasn't", FadeIn(tx("mostly: ``nothing''", 32, DIM, (4.6, -1))))
        with self.beat(3):
            self.cue("Which network", FadeIn(tx("which network do you put on it?", 38, YELLOW, (0, -2.1))))
            self.cue("You couldn't compare", FadeIn(tx("a dozen proposals, other data, other sizes: not comparable", 30, RED, (0, -2.9))))


class S02(F):
    section, heading = 2, "Sound becomes a picture"

    def construct(self):
        with self.beat(0):
            w = wave(-6.4, .6, 1.7, 1.4, BLUE, 3, 5, ((-3, 1.5, .8),))
            self.show(w)
            self.cue("sixteen thousand numbers", FadeIn(tx("1 second = 16{,}000 numbers", 28, DIM, (-2.9, .1))))
        with self.beat(1):
            r = Rectangle(width=.7, height=2.1, color=YELLOW, stroke_width=4, fill_color=YELLOW, fill_opacity=.12).move_to([-6, 1.7, 0])
            self.cue("forty milliseconds each", FadeIn(r, tx("40 ms, step 20 ms", 28, YELLOW, (-5, 2.95))))
            self.play(r.animate.move_to([.2, 1.7, 0]), run_time=1.4)
            self.cue("A thousand minus forty", FadeIn(eq(r"\frac{1000-40}{20}+1=49", size=48, color=YELLOW, at=(-3.6, -1))))
        M = heat(MF.tolist(), .115, (4.6, .1), TEAL, .015)
        with self.beat(2):
            self.cue("into ten numbers", LaggedStart(*[FadeIn(M[10 * i:10 * i + 10]) for i in range(49)], lag_ratio=.04), FadeIn(tx("10 pitches", 28, TEAL, (4.6, 3.1))), t=1.5)
            self.cue("They're called", FadeIn(tx("MFCC", 32, TEAL, (2.8, 2))))
        with self.beat(3):
            self.cue("Forty-nine by ten", FadeIn(tx("49 pieces", 28, TEAL, (6.1, .1))))
            self.cue("Four hundred and ninety", FadeIn(eq(r"49\cdot10=490", size=48, at=(-3.6, -2.1))))
            self.cue("calling a picture", FadeIn(tx("a table of numbers is a picture", 34, GREEN, (-2.9, -3.1))))


class S03(F):
    section, heading = 3, "First the budget"

    def construct(self):
        with self.beat(0):
            self.cue("They begin with the budget", FadeIn(tx("they begin with the budget", 38, YELLOW, (0, 2.7))))
        with self.beat(1):
            for i, (n, m, o, ph, s) in enumerate((("S", "80 KB", "6M operations", "Small: eighty", .9), ("M", "200 KB", "20M operations", "Medium: two hundred", 1.15), ("L", "500 KB", "80M operations", "Large: five hundred", 1.4))):
                x = -4.4 + 4.4 * i
                self.cue(ph, FadeIn(Circle(radius=.55 * s, color=TEAL, stroke_width=5).move_to([x, 1.2, 0]), tx(n, int(44 * s), TEAL, (x, 1.2)), tx(m, 34, INK, (x, .05)), tx(o, 28, DIM, (x, -.5))))
        with self.beat(2):
            self.cue("So divide", FadeIn(eq(r"\text{operations per answer}\le\frac{\text{operations per second of the chip}}{10\ \text{answers per second}}", size=42, at=(0, -1.6))))
        with self.beat(3):
            pass
        with self.beat(4):
            self.cue("if everybody's allowed to pay", FadeIn(tx("who's better, if everybody's allowed to pay the same?", 38, YELLOW, (0, -2.9))))


class S04(F):
    section, heading = 4, "The candidates"

    def construct(self):
        X = [-5.6, -2.8, 0, 2.8, 5.6]
        def pic(x):
            return heat(MF.tolist(), .068, (x, 1.1), DIM, .008)
        def fr(x, y, w, h, c):
            return Rectangle(width=w, height=h, color=c, stroke_width=4, fill_color=c, fill_opacity=.2).move_to([x, y, 0])
        with self.beat(0):
            self.show(*[pic(x) for x in X])
            self.cue("The plain fully connected", FadeIn(fr(X[0], 1.1, .8, 3.45, RED), tx("fully connected", 28, RED, (X[0], -1.1)), tx("everything at once", 24, DIM, (X[0], -1.6))))
        with self.beat(1):
            a = fr(X[1], 2.5, .5, .5, BLUE)
            self.cue("The convolutional network", FadeIn(a, tx("convolution", 28, BLUE, (X[1], -1.1)), tx("a sliding window", 24, DIM, (X[1], -1.6))))
            self.play(a.animate.shift(DOWN * 1.8), run_time=.8)
        with self.beat(2):
            b = fr(X[2], 2.75, .8, .12, YELLOW)
            self.cue("The recurrent network", FadeIn(b, tx("recurrent", 28, YELLOW, (X[2], -1.1)), tx("row by row, memory", 24, DIM, (X[2], -1.6))))
            self.play(b.animate.shift(DOWN * 3.2), run_time=.8)
        with self.beat(3):
            self.cue("A mixture of the two", FadeIn(fr(X[3], 2.2, .5, .5, BLUE), fr(X[3], 1.2, .8, .12, YELLOW), tx("mixed", 28, PURPLE, (X[3], -1.1)), tx("first patterns, then memory", 24, DIM, (X[3] + .1, -2.1))))
        with self.beat(4):
            c = VGroup(*[fr(X[4] - .3 + .068 * k, 2.4 - .25 * k, .05, .5, GREEN) for k in range(10)])
            self.cue("The depthwise separable", LaggedStart(*[FadeIn(k) for k in c], lag_ratio=.1), FadeIn(tx("separable", 28, GREEN, (X[4], -1.1)), tx("first look, then mix", 24, DIM, (X[4], -1.6))), t=.8)


class S05(F):
    section, heading = 5, "The race"

    def construct(self):
        D = {"S": (84.6, 91.6, 93.5, 94.0, 94.4), "M": (86.4, 92.2, 94.2, 94.4, 94.9), "L": (86.7, 92.7, 94.7, 95.0, 95.4)}
        C = [RED, BLUE, YELLOW, PURPLE, GREEN]
        N = ["fully connected", "convolution", "recurrent", "mixed", "separable"]
        def bar(g, k):
            x = -5.4 + 4.1 * "SML".index(g) + .62 * k
            h = 3.6 * (D[g][k] - 80) / 16
            return VGroup(Rectangle(width=.54, height=h, stroke_width=0, fill_color=C[k], fill_opacity=.9).move_to([x, -1.6, 0], aligned_edge=DOWN), tx(str(D[g][k]), 22, C[k], (x, -1.6 + h + .2)))
        ax = VGroup(Line([-6, -1.6, 0], [6.2, -1.6, 0], color=DIM, stroke_width=3), *[tx(g, 32, INK, (-4.16 + 4.1 * i, -1.95)) for i, g in enumerate("SML")], tx("accuracy in \\%, axis from 80", 24, DIM, (-4.6, 2.9)))
        lg = VGroup(*[VGroup(Square(.2, stroke_width=0, fill_color=c, fill_opacity=1), tx(n, 24, c)).arrange(RIGHT, buff=.12) for c, n in zip(C, N)]).arrange(RIGHT, buff=.4).move_to([0, -2.45, 0])
        with self.beat(0):
            self.show(ax, lg)
            for k, ph in enumerate(("Fully connected: eighty-four", "Convolution: ninety-one", "Recurrent: about", "Mixed: ninety-four", "The separable one")):
                self.cue(ph, FadeIn(bar("S", k)), t=.35)
        with self.beat(1):
            self.show(*[bar("M", k) for k in range(5)])
            self.cue("the separable one's at", FadeIn(*[bar("L", k) for k in range(5)]))
        with self.beat(2):
            self.cue("improves by two points", FadeIn(tx("6 times the memory: +2 points. The kind matters more than the size", 30, RED, (0, -3.05))))
        with self.beat(3):
            self.cue("build the knowledge in", FadeIn(tx("little capacity: build the knowledge in", 32, YELLOW, (0, -3.6))))


class S06(F):
    section, heading = 6, "Eight bits, for free"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            h = HBars([("before, 32 bits", 86.66, DIM, "86.7\\%"), ("after, 8 bits", 87.60, GREEN, "87.6\\%")], (-1.6, 2), 5, .5, .8, 87.6, 32)
            self.cue("eighty-six point seven", *h.grow(0), FadeIn(tx("fully connected", 28, DIM, (5.2, 2))))
            self.cue("eighty-seven point six", *h.grow(1))
        with self.beat(2):
            self.cue("like regularisation", FadeIn(tx("a small disturbance can work like regularisation", 32, at=(0, .7))))
            self.cue("a side effect, not a method", FadeIn(tx("a side effect, not a method", 32, RED, (0, .05))))
        with self.beat(3):
            b = Rectangle(width=6, height=.8, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([-3, -1.3, 0], aligned_edge=LEFT)
            fr = Rectangle(width=6, height=.8, color=INK, stroke_width=3).move_to([0, -1.3, 0])
            self.show(b, fr)
            self.cue("four times less memory", b.animate.stretch_to_fit_width(1.5, about_edge=LEFT))
            self.cue("four times as large", *[FadeIn(Rectangle(width=1.44, height=.74, stroke_width=0, fill_color=GREEN, fill_opacity=.75).move_to([-3 + 1.5 * i + .75, -1.3, 0])) for i in (1, 2, 3)])
            self.cue("They're part of the budget", FadeIn(tx("the eight bits are part of the budget from the start", 34, YELLOW, (0, -2.6))))


class S07(F):
    section, heading = 7, "On the device"

    def construct(self):
        with self.beat(0):
            self.show(chip((-5.4, 1.6), 1.5, TEAL), tx("Cortex-M7", 28, TEAL, (-5.4, .3)))
            tl = VGroup(*[VGroup(Rectangle(width=.98, height=.55, stroke_width=0, fill_color="#20262e", fill_opacity=1), Rectangle(width=.98 * .12, height=.55, stroke_width=0, fill_color=YELLOW, fill_opacity=1).shift(LEFT * .43)).move_to([-3 + 1.0 * i, 2, 0]) for i in range(10)])
            self.cue("about twelve milliseconds", FadeIn(tl[0], tx("12 ms working", 28, YELLOW, (-2.3, 2.7))))
            self.cue("Ten times a second", FadeIn(tl[1:], tx("88 ms sleeping", 28, DIM, (1, 2.7)), tx("one second", 28, DIM, (1.5, 1.35))))
        with self.beat(1):
            W = 11
            seg, x = VGroup(), -5.5
            for v, c in ((66, BLUE), (1, YELLOW), (2, GREEN)):
                seg.add(Rectangle(width=W * v / 70, height=.55, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x, -.4, 0], aligned_edge=LEFT))
                x += W * v / 70
            self.cue("about seventy kilobytes", FadeIn(seg))
            self.cue("Sixty-six of them", FadeIn(tx("66 KB weights", 28, BG, (-.5, -.4)), tx("1 KB activations, 2 KB sound", 26, DIM, (3.7, -1))))
        with self.beat(2):
            self.cue("What's running there", FadeIn(box("running: DNN", (-3.4, -2), 3.4, .85, RED, 32), box("winner: DS-CNN", (3.4, -2), 3.4, .85, GREEN, 32)))
        with self.beat(3):
            self.cue("write the fast routines", FadeIn(tx("somebody has to write the fast routines for the winner, too", 32, YELLOW, (0, -3.1))))


class S08(F):
    section, heading = 8, "A decision that lasts"

    def construct(self):
        rng = np.random.default_rng(9)
        t = np.arange(60)
        raw = np.clip(.12 + .1 * rng.random(60) + .75 * np.exp(-((t - 32) / 7.5) ** 4) * (rng.random(60) > .25) + .55 * (t == 11), 0, 1)
        sm = np.array([raw[max(0, i - 6):i + 1].mean() for i in t])
        p = Plot((0, 60), (0, 1), 8.6, 2.9, (-2.2, 1.1), x="time", y="``yes'' (illustration)")
        with self.beat(0):
            self.show(p)
        with self.beat(1):
            self.cue("the device flickers", Create(p.line(t, raw, DIM, 3)), t=1)
            self.cue("the last few answers are averaged", Create(p.line(t, sm, GREEN, 6)), t=1)
            self.cue("Only when the average", FadeIn(p.hline(.45, YELLOW), eq(r"\bar p_t>\theta", size=42, color=YELLOW, at=(3.4, 1.1))))
        with self.beat(2):
            self.cue("the calmer, and the slower", FadeIn(tx("longer filter:\\\\calmer, slower", 32, GREEN, (4.7, 2.3))))
        with self.beat(3):
            a, b = fill(.6, (-4.6, -2.4), 2.6, .4, 1, RED), fill(.3, (-.6, -2.4), 2.6, .4, 1, BLUE)
            self.cue("two kinds of mistake", FadeIn(a, b, tx("missed", 28, RED, (-4.6, -1.85)), tx("false alarm", 28, BLUE, (-.6, -1.85))))
            L = lambda f, v: f[1].animate.stretch_to_fit_width(2.6 * v, about_edge=LEFT)
            self.cue("So the threshold isn't", L(a, .25), L(b, .7), t=.6)
            self.play(FadeIn(eq(r"\theta^*=\frac{C_{FA}}{C_{FA}+C_{miss}}", size=44, color=YELLOW, at=(4.3, -2.2))), run_time=.4)


class S09(F):
    section, heading = 9, "Why it became a yardstick"

    def construct(self):
        with self.beat(0):
            self.cue("MLPerf benchmark", FadeIn(tx("DS-CNN: still the speech reference in MLPerf Tiny", 32, GREEN, (0, 2.7))))
        with self.beat(1):
            for i, (ph, n) in enumerate((("Fix the task", "task"), ("Fix the data", "data"), ("Fix the budget", "budget"))):
                self.cue(ph, FadeIn(box(n, (-3.6 + 3.6 * i, 1.6), 2.6, .85, (BLUE, TEAL, YELLOW)[i], 34)), t=.4)
        with self.beat(2):
            Q = ["how much memory?", "how many operations?", "how often per second?"]
            self.cue("start with the table", FadeIn(*[VGroup(Rectangle(width=6, height=.7, color=DIM, stroke_width=3).move_to([-3.4, .1 - .75 * i, 0]), tx(q, 30, INK, (-4.4, .1 - .75 * i))) for i, q in enumerate(Q)]))
            self.cue("How much memory", FadeIn(tx("...", 34, YELLOW, (-1.4, .1))), t=.2)
            self.cue("How many operations", FadeIn(tx("...", 34, YELLOW, (-1.4, -.65))), t=.2)
            self.cue("How often per second", FadeIn(tx("...", 34, YELLOW, (-1.4, -1.4))), t=.2)
            B = [box(f"net {i + 1}", (1.6 + 1.2 * (i % 5), .3 - .65 * (i // 5)), 1.05, .5, BLUE, 22) for i in range(20)]
            self.show(*B)
            keep = {3, 8, 11, 17}
            self.cue("how many candidates have disappeared", LaggedStart(*[FadeOut(b, shift=DOWN * 1.5) for i, b in enumerate(B) if i not in keep], lag_ratio=.04), t=1)
            self.play(FadeIn(tx("fill in the budget before you open a single paper", 36, YELLOW, (0, -2.9))), run_time=.4)
