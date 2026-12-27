"""MicroNets: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/efficient-architectures/micronets.md
Build:   python tools/build_film.py micronets -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "micronets"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "The long way through the cable"

    def construct(self):
        with self.beat(0):
            bs, ar = flow(["convert", "compile", "flash", "measure"], 2, 2.4, .9, .8, [BLUE, BLUE, YELLOW, GREEN], 32)
            for i, ph in enumerate(("convert the model", "Compile it", "Flash it", "stop the time")):
                self.cue(ph, FadeIn(bs[i], *([ar[i - 1]] if i else [])), t=.35)
            self.cue("a minute", FadeIn(tx("1 minute (our estimate)", 30, DIM, (0, 1))))
        with self.beat(1):
            self.cue("a hundred thousand", FadeIn(eq(r"100{,}000\ \text{min}\approx10\ \text{weeks}", size=50, color=RED, at=(0, .1))))
        with self.beat(2):
            self.cue("You count the operations", FadeIn(person((-4.8, -2), .9, TEAL), bubble("count!", (-3, -1.1), TEAL, 34)))
            self.cue("that isn't true", FadeIn(person((4.8, -2), .9, YELLOW), bubble("measure!", (2.8, -1.1), YELLOW, 34, tail=RIGHT)))
        with self.beat(3):
            self.cue("both sides are right", FadeIn(tx("both are right", 42, GREEN, (0, -2.4))))


class S02(F):
    section, heading = 2, "A single layer lies"

    def construct(self):
        rng = np.random.default_rng(6)
        p = Plot((0, 10), (0, 10), 5, 3.6, (-3.8, .9), x="operations (sketch)", y="time")
        with self.beat(0):
            self.show(p)
        with self.beat(1):
            x = rng.uniform(.5, 9.5, 90)
            y = np.clip(x * rng.lognormal(-.55, .6, 90), .1, 9.8)
            self.cue("scattered all over", LaggedStart(*[FadeIn(p.dot(a, b, BLUE, .05)) for a, b in zip(x, y)], lag_ratio=.02), t=1.2)
        with self.beat(2):
            h = HBars([("138 channels", 37.5, RED, "37.5 ms"), ("140 channels", 21.5, GREEN, "21.5 ms")], (3.2, 2), 2.8, .5, .8, 37.5, 30)
            self.cue("thirty-seven milliseconds", *h.grow(0))
            self.cue("Twenty-one", *h.grow(1))
        with self.beat(3):
            def fours(y, extra, c):
                g = VGroup()
                for k in range(5):
                    for j in range(4):
                        g.add(Square(.2, stroke_width=0, fill_color=TEAL, fill_opacity=.9).move_to([1.2 + 1.0 * k + .22 * j, y, 0]))
                for j in range(extra):
                    g.add(Square(.2, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([6.2 + .22 * j, y, 0]))
                return g
            self.cue("in groups of four", FadeIn(fours(.2, 0, GREEN), eq(r"140=4\cdot35", size=38, color=GREEN, at=(3.4, -.3))))
            self.cue("A hundred and thirty-eight isn't", FadeIn(fours(-1.1, 2, RED), eq(r"138=4\cdot34+2", size=38, color=RED, at=(3.4, -1.6))))
        with self.beat(4):
            self.cue("For a single layer", FadeIn(tx("for a single layer, counting is no use", 38, YELLOW, (0, -2.7))))


class S03(F):
    section, heading = 3, "The whole tells the truth"

    def construct(self):
        rng = np.random.default_rng(8)
        p = Plot((0, 10), (0, 10), 5.4, 3.7, (-3.5, .8), x="operations (sketch)", y="time")
        with self.beat(0):
            self.show(p)
        with self.beat(1):
            x = rng.uniform(1, 9.5, 45)
            self.cue("A straight line", Create(p.line([0, 10], [.3, 9.6], TEAL, 5)), *[FadeIn(p.dot(a, .3 + .93 * a + rng.normal(0, .22), TEAL, .05)) for a in x])
            self.cue("between ninety-five", FadeIn(eq(r"0.95<r^2<0.99", size=46, color=TEAL, at=(3.4, 2.4))))
        with self.beat(2):
            def trolley(at, c):
                g = VGroup(poly([(-.9, .5), (-.65, .5), (-.45, -.35), (.65, -.35)], INK, 5), *[Circle(radius=.09, color=INK, stroke_width=4).move_to([a, -.55, 0]) for a in (-.35, .55)])
                for i in range(9):
                    g.add(Square(.26, stroke_width=0, fill_color=c[i % len(c)], fill_opacity=.9).move_to([-.2 + .32 * (i % 3), -.15 + .3 * (i // 3), 0]))
                return g.shift([*at, 0])
            self.cue("two full trolleys", FadeIn(trolley((2.2, 1), (TEAL, BLUE, GREEN)), trolley((4.8, 1), (TEAL, GREEN, BLUE)), tx("same family, same price per kilo", 28, DIM, (3.6, -.1))))
        with self.beat(3):
            x = rng.uniform(1, 9.5, 45)
            self.cue("With a different slope", Create(p.line([0, 10], [.2, 6.6], YELLOW, 5)), *[FadeIn(p.dot(a, .2 + .64 * a + rng.normal(0, .18), YELLOW, .05)) for a in x])
            self.cue("forty percent faster", FadeIn(tx("the speech kit: 40\\% faster per operation", 28, YELLOW, (3.6, -.7))))
        with self.beat(4):
            self.cue("within one search space", FadeIn(tx("within one search space: count. Between two: don't", 36, YELLOW, (0, -2.6))))


class S04(F):
    section, heading = 4, "And the battery?"

    def construct(self):
        p = Plot((0, 400), (0, 1.3), 5.4, 2.1, (-3.5, 1.4), x="400 networks, from small to large", y="power")
        with self.beat(0):
            self.show(p)
        with self.beat(1):
            rng = np.random.default_rng(1)
            xs = np.linspace(2, 398, 140)
            self.cue("Always the same", Create(p.line(xs, 1 + rng.normal(0, .0073, 140), TEAL, 5)), t=1.2)
            self.cue("under one percent", FadeIn(tx("variation: 0.7\\%", 28, TEAL, (-3.5, 1.2))))
        with self.beat(2):
            self.cue("Energy is power times time", FadeIn(eq(r"E=P\cdot t\ \propto\ t\ \propto\ \text{operations}", size=48, color=YELLOW, at=(3.3, 1.8))))
            self.cue("half as much battery", FadeIn(tx("half the operations, half the battery", 30, at=(3.3, .9))))
        with self.beat(3):
            a = Rectangle(width=.426 * 9, height=.1 * 6, stroke_width=0, fill_color=GREEN, fill_opacity=.85).move_to([-5.6, -2, 0], aligned_edge=DL)
            b = Rectangle(width=.187 * 9, height=.3 * 6, stroke_width=0, fill_color=RED, fill_opacity=.85).move_to([1, -2, 0], aligned_edge=DL)
            self.cue("Compare two chips", FadeIn(a, b, tx("0.1 W $\\times$ 0.43 s: about 43 mJ", 28, GREEN, (-3.6, -2.4)), tx("0.3 W $\\times$ 0.19 s: about 56 mJ", 28, RED, (2.8, -2.4))))
            self.cue("take the slow one", FadeIn(tx("time to spare? take the slow one", 32, YELLOW, (-3.6, -.7))))
        with self.beat(4):
            self.cue("still calculate with a pencil", FadeIn(tx("on small chips, you can still calculate with a pencil", 32, at=(0, -3.2))))


class S05(F):
    section, heading = 5, "A network that contains all networks"

    def construct(self):
        with self.beat(0):
            self.cue("You can differentiate them", FadeIn(tx("you can differentiate operations, but not a stopwatch", 32, YELLOW, (0, 2.8))))
        V = [ValueTracker(.1) for _ in range(10)]
        X = lambda k: -5.6 + 1.05 * k
        with self.beat(1):
            fr = VGroup(*[Line([X(k), -.6, 0], [X(k), 1.7, 0], color=DIM, stroke_width=5) for k in range(10)])
            kn = VGroup(*[always_redraw(lambda k=k: RoundedRectangle(width=.55, height=.3, corner_radius=.06, stroke_width=0, fill_color=TEAL, fill_opacity=1).move_to([X(k), -.6 + 2.3 * V[k].get_value(), 0])) for k in range(10)])
            la = VGroup(*[tx(f"{10 * (k + 1)}\\%", 26, DIM, (X(k), -1.05)) for k in range(10)])
            self.cue("but ten candidates", FadeIn(fr, kn, la), t=.8)
            self.cue("The sliders add up", FadeIn(eq(r"\sum_kz_k=1", size=44, color=TEAL, at=(5.6, .5))))
        with self.beat(2):
            self.cue("is the mixture", FadeIn(eq(r"y=\sum_{k}z_k\,f_k(x,\theta_k)", size=48, at=(0, -2))))
            W = np.array([.01, .02, .05, .12, .3, .3, .12, .05, .02, .01])
            self.cue("two things are learned", *[v.animate.set_value(w) for v, w in zip(V, W)], t=1.2)
            self.cue("only one slider's left", *[v.animate.set_value(1.0 * (k == 4)) for k, v in enumerate(V)], t=1.2)
        with self.beat(3):
            self.cue("So a choice has been turned", FadeIn(tx("a choice has become a mixture, so that you can climb", 34, GREEN, (0, -3.1))))


class S06(F):
    section, heading = 6, "Paying the budgets"

    def construct(self):
        def bill(x, n, e, c):
            return FadeIn(tx(n, 34, c, (x, 2.75)), eq(e, size=38, color=c, at=(x, 1.9)))
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("Flash: the sum", bill(-4.8, "flash: a sum", r"\sum_n\sum_kz_{nk}|\theta_{nk}|", BLUE))
            self.cue("Time: the sum", bill(-.9, "time: a sum", r"\sum_n\sum_kz_{nk}c_{nk}", PURPLE))
        with self.beat(2):
            self.cue("The RAM is trickier", bill(4, "RAM: a maximum", r"\max_n\big(\textstyle\sum|x_n|+\sum|y_n|\big)", YELLOW))
        with self.beat(3):
            self.cue("Then a penalty", FadeIn(eq(r"\mathcal L=\mathcal L_{CE}+\sum_{i}\lambda_i\,[\,\text{bill}_i-\text{budget}_i\,]_+", size=44, at=(-1, .7)), tx("(form of the penalty: ours)", 24, DIM, (5.1, .7))))
        H = [2.3, 1.9, 2.1, 1.2, 1.4, .9, .8, .6]
        bars = [Rectangle(width=.8, height=h, stroke_width=0, fill_color=BLUE, fill_opacity=.85).move_to([-3.5 + 1 * i, -2.5, 0], aligned_edge=DOWN) for i, h in enumerate(H)]
        with self.beat(4):
            self.cue("The maximum has a peculiarity", FadeIn(*bars, Line([-4.2, -2.5, 0], [4.2, -2.5, 0], color=DIM, stroke_width=3)))
            self.until("So the search files down")
            for _ in range(5):
                i = int(np.argmax(H))
                H[i] = max(1.15, sorted(H)[-2] - .2)
                self.play(bars[i].animate.set_fill(RED), run_time=.2)
                self.play(bars[i].animate.stretch_to_fit_height(H[i], about_edge=DOWN).set_fill(BLUE), run_time=.45)
            self.cue("the memory profile from MCUNet", FadeIn(tx("one mountain after the other, until it's flat", 32, YELLOW, (0, -3.1))))


class S07(F):
    section, heading = 7, "Three tasks"

    def construct(self):
        with self.beat(0):
            for i, (n, ph, g) in enumerate((("a person?", "Is there a person", photo((-4.6, 1.8), 2.2, 1.6, [person((0, 0), .6)])),
                                            ("which of 12 words?", "Which of twelve", VGroup(bubble("``go''", (0, 1.8), BLUE, 40))),
                                            ("does it sound strange?", "Does this machine", VGroup(curve([(3.4 + .06 * k, 1.8 + .5 * np.sin(1.4 * k) * np.exp(-((k - 20) / 9) ** 2) + .08 * np.sin(2.3 * k)) for k in range(41)], YELLOW, 4))))):
                self.cue(ph, FadeIn(g, tx(n, 28, at=(-4.6 + 4.6 * i, .6))), t=.5)
        with self.beat(1):
            self.cue("costs about three dollars", FadeIn(tx("on a chip for about 3 dollars", 26, DIM, (0, .1))))
            h = HBars([("found", 103.3, GREEN, "103 KB, 95.8\\%"), ("known", 201.3, DIM, "201 KB, 95.9\\%")], (-1.5, -.9), 3.2, .4, .65, 201.3, 28)
            self.cue("ninety-five point eight", *h.grow(0))
            self.cue("twice as much", *h.grow(1))
        with self.beat(2):
            self.cue("scores eighty-five", FadeIn(tx("sound: 85", 32, DIM, (4.8, -.5))))
            self.cue("ninety-five to ninety-seven", FadeIn(tx("found: 95 to 97", 32, GREEN, (4.8, -1.2))))
        with self.beat(3):
            self.cue("it's less clear", FadeIn(tx("person in the picture: others reach more, on the largest chip", 32, RED, (0, -2.2))))
            self.cue("comes with its own", FadeIn(tx("MCUNet brings its own runtime", 28, DIM, (0, -2.9))))


class S08(F):
    section, heading = 8, "Four bits, on a chip that can't do that"

    def construct(self):
        B = VGroup(*[Square(.55, color=BG, stroke_width=3, fill_color=TEAL if i < 4 else YELLOW, fill_opacity=.85).move_to([-6 + .57 * i, 2.1, 0]) for i in range(8)])
        with self.beat(0):
            self.cue("from eight bits to four", FadeIn(B), t=.5)
            self.play(B[:4].animate.shift(LEFT * .1), B[4:].animate.shift(RIGHT * .3), FadeIn(tx("one byte, two weights", 28, at=(-3.8, 1.4))), run_time=.5)
        with self.beat(1):
            bs, ar = flow(["unpack", "calculate", "pack"], 2.1, 1.9, .8, .5, [RED, BLUE, RED], 28, 3)
            self.cue("It has to unpack", FadeIn(bs, ar))
        t = HBars([("8 bits", .59, DIM, "0.59 s"), ("4 bits", .76, RED, "0.76 s")], (-3.4, 0), 3, .42, .65, .76, 30)
        m = HBars([("8 bits", 208, DIM, "208 KB"), ("4 bits", 121, GREEN, "121 KB")], (3.4, 0), 3, .42, .65, 208, 30)
        with self.beat(2):
            self.play(*t.grow(0), *m.grow(0), run_time=.4)
            self.cue("twice as large a network", *t.grow(1), *m.grow(1), FadeIn(tx("time: $+29\\%$", 32, RED, (-3.4, -1.1)), tx("memory: $-42\\%$", 32, GREEN, (3.4, -1.1))))
            self.cue("half a point better", FadeIn(tx("at similar memory: larger with 4 bits beats smaller with 8, by half a point", 28, at=(0, -1.9))))
        with self.beat(3):
            self.cue("there's no", FadeIn(tx("there's no ``better'', only ``better for this chip''", 38, YELLOW, (0, -2.9))))


class S09(F):
    section, heading = 9, "When may you count?"

    def construct(self):
        rng = np.random.default_rng(3)
        a, b = Plot((0, 10), (0, 10), 3.4, 2.3, (-4, 1.3)), Plot((0, 10), (0, 10), 3.4, 2.3, (4, 1.3))
        with self.beat(0):
            x = rng.uniform(.5, 9.5, 50)
            self.cue("True, for a single layer", FadeIn(a, *[a.dot(u, float(np.clip(u * v, .1, 9.8)), RED, .05) for u, v in zip(x, rng.lognormal(-.55, .6, 50))], tx("a layer, other kits,\\\\a phone with 8 cores", 28, RED, (-4, -.6))))
        with self.beat(1):
            self.cue("Also true", FadeIn(b, *[b.dot(u, .3 + .92 * u + rng.normal(0, .2), GREEN, .05) for u in x], tx("whole networks, same kit,\\\\a simple chip", 28, GREEN, (4, -.6))))
        with self.beat(2):
            self.cue("ask first about the conditions", FadeIn(tx("two experts contradict each other? ask about the conditions", 34, YELLOW, (0, -1.8))))
        with self.beat(3):
            self.cue("Measure twenty random", FadeIn(tx("20 random networks", 32, at=(-4, -3))))
            self.cue("Draw the line", FadeIn(tx("draw the line", 32, at=(0, -3))))
            self.cue("throw away the cable", FadeIn(tx("throw away the cable", 32, at=(4, -3))))
