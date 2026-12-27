"""MLPerf Tiny: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/runtimes-benchmarks/mlperf-tiny.md
Build:   python tools/build_film.py mlperf-tiny -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "mlperf-tiny"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "Everybody's first"

    def construct(self):
        with self.beat(0):
            for i, (ph, n, v, c) in enumerate((("Company A says", "A", "10 ms", BLUE), ("Company B says", "B", "1 mJ", YELLOW), ("A research group says", "C", "90\\% in 50 KB", GREEN))):
                x = -4.5 + 4.5 * i
                self.cue(ph, FadeIn(person((x, 2.1), .7, c), Rectangle(width=1.7, height=.9, color=c, stroke_width=4).move_to([x, .85, 0]), tx("1", 40, c, (x, .85)), tx(v, 32, INK, (x, .05))))
        with self.beat(1):
            for i, (ph, n) in enumerate((("A used a small", "small picture"), ("B didn't count", "without the camera"), ("on a different data set", "own data"))):
                self.cue(ph, FadeIn(tx(n, 28, RED, (-4.5 + 4.5 * i, -.55))))
        with self.beat(2):
            self.cue("what they were good at", FadeIn(tx("none of them lied (three invented examples)", 26, DIM, (0, -1.15))))
        with self.beat(3):
            self.cue("a factor of a million", FadeIn(tx("a microwatt to a watt: a factor of a million", 32, YELLOW, (0, -1.8))))
        with self.beat(4):
            t = Ellipse(width=3.6, height=.8, color=TEAL, stroke_width=5).move_to([-3, -2.9, 0])
            self.cue("sat down at one table", FadeIn(t, *[Dot([-3 + 2.15 * np.cos(a), -2.9 + .62 * np.sin(a), 0], .1, color=INK) for a in np.linspace(0, TAU, 14, endpoint=False)], tx("more than 50 organisations, one race", 30, TEAL, (2.8, -2.9))))


class S02(F):
    section, heading = 2, "Four tasks from real life"

    def construct(self):
        X = [-5.2, -1.75, 1.75, 5.2]
        with self.beat(0):
            pass
        ic = [bubble("on!", (X[0], 1.9), BLUE, 36), photo((X[1], 1.9), 2.1, 1.5, [person((0, -.05), .55)]),
              VGroup(poly([(-.9, 0), (-.9, .3), (-.5, .35), (-.3, .7), (.4, .7), (.65, .35), (.9, .3), (.9, 0), (-.9, 0)], YELLOW, 5), *[Circle(radius=.17, color=YELLOW, stroke_width=4, fill_color=BG, fill_opacity=1).move_to([a, 0, 0]) for a in (-.5, .5)]).move_to([X[2], 1.9, 0]),
              VGroup(Circle(radius=.6, color=PURPLE, stroke_width=5), *[Line([.6 * np.cos(a), .6 * np.sin(a), 0], [.8 * np.cos(a), .8 * np.sin(a), 0], color=PURPLE, stroke_width=9) for a in np.linspace(0, TAU, 8, endpoint=False)]).move_to([X[3], 1.9, 0])]
        N = ["a word", "a person?", "one of ten classes", "about to break?"]
        with self.beat(1):
            for i, ph in enumerate(("Recognise a word", "See whether there's", "Sort a tiny picture", "And listen to a machine")):
                self.cue(ph, FadeIn(ic[i], tx(N[i], 28, INK, (X[i], .7))), t=.4)
        with self.beat(2):
            M = [("DS-CNN", "52.5 KB", "90\\%"), ("MobileNetV1", "325 KB", "80\\%"), ("ResNet", "96 KB", "85\\%"), ("autoencoder", "270 KB", "AUC 0.85")]
            self.cue("A model that serves", FadeIn(*[tx(f"{a}\\\\{b}", 28, DIM, (x, -.3)) for x, (a, b, _) in zip(X, M)]))
            self.cue("a mark that you have to reach", FadeIn(*[box(m, (x, -1.5), 2, .75, GREEN, 32) for x, (_, _, m) in zip(X, M)]))
        with self.beat(3):
            self.cue("first you have to show", FadeIn(tx("first show that you can do it. Only then does the clock count", 34, YELLOW, (0, -2.8))))


class S03(F):
    section, heading = 3, "How do you hear that something's broken?"

    def construct(self):
        with self.beat(0):
            pass
        glass = Polygon([-2.6, 1.5, 0], [-.35, .2, 0], [.35, .2, 0], [2.6, 1.5, 0], [2.6, -1.5, 0], [.35, -.2, 0], [-.35, -.2, 0], [-2.6, -1.5, 0], color=TEAL, stroke_width=5, fill_color=TEAL, fill_opacity=.12).shift(UP * 1)
        with self.beat(1):
            self.show(glass)
            self.cue("Six hundred and forty numbers", FadeIn(tx("640", 36, TEAL, (-1.9, 1))))
            self.cue("only room for eight", FadeIn(tx("8", 36, YELLOW, (0, 1))))
            self.cue("six hundred and forty should", FadeIn(tx("640", 36, TEAL, (1.9, 1))))
        n = lambda x: .35 * np.sin(5 * x) + .12 * np.sin(11 * x)
        sp = lambda x: n(x) + 1.1 * np.exp(-((x - 1.3) / .13) ** 2)
        def sig(f, x0, y, c):
            return curve([(x0 + x, y + f(x)) for x in np.linspace(0, 2.6, 90)], c, 4)
        with self.beat(2):
            self.cue("only with healthy machines", FadeIn(sig(n, -6.1, 1.7, GREEN), sig(n, 3.5, 1.7, GREEN), tx("healthy", 28, GREEN, (-4.8, 2.6))))
        with self.beat(3):
            self.cue("a strange sound", FadeIn(sig(sp, -6.1, -.1, RED), tx("strange", 28, RED, (-4.8, -.9))))
            self.cue("something healthy", FadeIn(sig(n, 3.5, -.1, GREEN)))
            self.cue("The difference is large", FadeIn(eq(r"s(x)=\frac1n\big\|x-D(E(x))\big\|^2>\theta", size=46, color=RED, at=(0, -1.8))))
        with self.beat(4):
            self.cue("what normal looks like", FadeIn(tx("you only have to know what normal looks like", 36, YELLOW, (0, -3))))


class S04(F):
    section, heading = 4, "Closed or open"

    def construct(self):
        with self.beat(0):
            self.cue("There's a dilemma", FadeIn(tx("same model for all, or everything allowed?", 34, YELLOW, (0, 2.7))))
        lane = lambda y, c: VGroup(Line([-6, y - .75, 0], [2.4, y - .75, 0], color=c, stroke_width=4), Line([-6, y + .85, 0], [2.4, y + .85, 0], color=c, stroke_width=4))
        with self.beat(1):
            self.cue("In the closed one", FadeIn(lane(1.1, BLUE), *[person((-5 + 1.7 * i, 1.15), .6, BLUE) for i in range(4)], tx("closed", 34, BLUE, (4.6, 1.7)), tx("reference model,\\\\no new training", 28, DIM, (4.6, 1))))
            self.cue("it's about chips and software", FadeIn(tx("compares chips and software", 28, INK, (4.6, .3))))
        with self.beat(2):
            bike = VGroup(Circle(radius=.3, color=YELLOW, stroke_width=4).move_to([-.4, 0, 0]), Circle(radius=.3, color=YELLOW, stroke_width=4).move_to([.4, 0, 0]), poly([(-.4, 0), (-.15, .4), (.3, .4), (.4, 0)], YELLOW, 4), poly([(.3, .4), (.25, .55)], YELLOW, 4))
            self.cue("In the open one", FadeIn(lane(-1, YELLOW), person((-5, -.95), .6, INK), person((-3.3, -.95), .6, INK), bike.move_to([-1.4, -1.35, 0]), person((-1.4, -.65), .5, YELLOW), tx("open", 34, YELLOW, (4.6, -.6)), tx("another model, other data", 28, DIM, (4.6, -1.15))))
            self.cue("say what you did", FadeIn(tx("say what you did", 28, INK, (4.6, -1.65))))
        with self.beat(3):
            self.cue("then keep the chip", FadeIn(tx("new network? keep the chip", 32, GREEN, (-3.4, -2.8))))
            self.cue("keep the network", FadeIn(tx("new chip? keep the network", 32, GREEN, (3.4, -2.8))))


class S05(F):
    section, heading = 5, "Stop the time, properly"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            self.cue("for at least ten seconds", FadeIn(tx("many in a row, at least 10 seconds, then divide. Five times", 32, at=(0, 2.7))))
        V = [98, 101, 102, 104, 130]
        B = [Rectangle(width=1, height=(v - 80) * .07, stroke_width=0, fill_color=RED if v == 130 else BLUE, fill_opacity=.88).move_to([-4.6 + 1.5 * i, -1.7, 0], aligned_edge=DOWN) for i, v in enumerate(V)]
        y = lambda v: -1.7 + (v - 80) * .07
        with self.beat(2):
            self.cue("Suppose you measure", LaggedStart(*[FadeIn(b, tx(str(v), 28, BG, (b.get_x(), y(v) - .35))) for b, v in zip(B, V)], lag_ratio=.2), FadeIn(tx("(our numbers, axis from 80)", 24, DIM, (-1.6, -2.05))), t=1.2)
            self.cue("The average is", Create(DashedLine([-5.4, y(107), 0], [2.6, y(107), 0], color=RED, stroke_width=4)), FadeIn(tx("average 107", 32, RED, (4.2, y(107) + .15))))
            self.cue("The middle one is", Create(DashedLine([-5.4, y(102), 0], [2.6, y(102), 0], color=GREEN, stroke_width=4)), FadeIn(tx("median 102", 32, GREEN, (4.2, y(102) - .25))))
        with self.beat(3):
            self.cue("take the median", FadeIn(tx("disturbed in one direction only? median or minimum, and say which", 32, YELLOW, (0, -3))))


class S06(F):
    section, heading = 6, "How do you measure a microjoule?"

    def construct(self):
        lap = VGroup(Rectangle(width=2, height=1.3, color=INK, stroke_width=4).shift(UP * .3), Line([-1.3, -.45, 0], [1.3, -.45, 0], color=INK, stroke_width=7)).move_to([-5.2, 1.7, 0])
        cable = Line([-3.8, 1.5, 0], [2.6, 1.5, 0], color=DIM, stroke_width=6)
        with self.beat(0):
            self.show(lap, chip((3.6, 1.5), 1.5, TEAL))
            self.cue("a cable goes to the computer", Create(cable))
            dots = VGroup(*[Dot([-3.6 + .5 * i, 1.5, 0], .08, color=RED) for i in range(13)], tx("current through the cable", 28, RED, (-.6, 2.1)))
            self.cue("Current flows through", LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=.05))
        with self.beat(1):
            self.cue("a second small board", FadeOut(dots), FadeIn(box("isolator", (-.6, 1.5), 2, .9, GREEN, 30)))
            self.cue("an energy meter supplies", FadeIn(box("energy meter", (3.6, -.7), 2.6, .85, YELLOW, 30), arrow((3.6, -.25), (3.6, .45), YELLOW)))
        with self.beat(2):
            self.cue("in microjoules per answer", FadeIn(eq(r"E=\frac1N\int P(t)\,dt\quad\text{in }\mu\text{J per answer}", size=46, color=YELLOW, at=(-2.8, -.8))))
            self.cue("energy is power times time", FadeIn(tx("low power for a long time can cost more", 30, at=(-2.8, -1.8))))
        with self.beat(3):
            self.cue("they expressly don't measure", FadeIn(tx("not measured, and they say so: the sensor and the sound preparation", 32, RED, (0, -2.9))))


class S07(F):
    section, heading = 7, "The first race"

    def construct(self):
        R = ["Arm chip", "RISC-V", "Raspberry Pi", "neural chip", "FPGA"]
        C = ["word", "person", "picture", "machine"]
        X, Y = [-1.2 + 2 * j for j in range(4)], [1.7 - .68 * i for i in range(5)]
        with self.beat(0):
            self.show(tx("June 2021", 30, DIM, (-4.5, 2.5)))
            self.show(*[tx(c, 30, INK, (x, 2.5)) for c, x in zip(C, X)])
            for ph, r, y in zip(("An ordinary Arm", "RISC-V", "A Raspberry Pi", "A special chip", "freely programmable"), R, Y):
                self.cue(ph, FadeIn(tx(r, 30, BLUE, (-4.5, y)), *[Rectangle(width=1.85, height=.58, color=DIM, stroke_width=2).move_to([x, y, 0]) for x in X]), t=.3)
        E = [(1, 3), (3, 1), (3, 3), (3, 0), (4, 1), (4, 3)]
        with self.beat(1):
            self.cue("over several orders of magnitude", FadeIn(*[Rectangle(width=1.7, height=.46, stroke_width=0, fill_color=TEAL, fill_opacity=.6).move_to([X[j], Y[i], 0]) for i in range(5) for j in range(4) if (i, j) not in E], tx("which fields are filled: illustration", 24, DIM, (1.8, -1.55))))
        with self.beat(2):
            self.cue("isn't even taking part", FadeIn(*[Ellipse(width=1.5, height=.46, color=RED, stroke_width=4).move_to([X[j], Y[i], 0]) for i, j in E]))
        with self.beat(3):
            self.cue("Empty fields in a table", FadeIn(tx("empty fields in a table are information, too", 36, YELLOW, (0, -2.7))))


class S08(F):
    section, heading = 8, "What a benchmark can't do"

    def construct(self):
        with self.beat(0):
            self.cue("Every yardstick bends", FadeIn(tx("every yardstick bends what it measures", 34, YELLOW, (0, 2.7))))
        with self.beat(1):
            g = VGroup(*[Square(.19, stroke_width=0, fill_color=GREEN if i % 7 else RED, fill_opacity=.85).move_to([-6.2 + .23 * (i % 20), 1.9 - .23 * (i // 20), 0]) for i in range(200)])
            self.cue("two hundred are used", FadeIn(g, tx("200 pictures", 26, DIM, (-4, -.55))))
            self.cue("a good two points", FadeIn(eq(r"\sqrt{\frac{0.865\cdot0.135}{200}}\approx0.024", size=44, at=(-3.9, -1.6))))
            self.cue("that's nothing", FadeIn(tx("1 point apart: nothing", 28, RED, (-3.9, -2.6))))
        with self.beat(2):
            p = Plot((0, 10), (0, 1), 6, 2.6, (3.5, .7), x="response time (sketch)")
            f = lambda x: (x / 1.6) ** 3 * np.exp(3 * (1 - x / 1.6)) + .09 * np.exp(-((x - 7.6) / .9) ** 2) if x > 0 else 0
            self.show(p)
            self.cue("No loop. No worst case", Create(p.fn(f, BLUE, 5)))
            self.cue("not the median counts", FadeIn(p.vline(1.95, GREEN), tx("median", 28, GREEN, (2.3, 2.3))))
            xs = np.linspace(5.6, 10, 30)
            tail = Polygon(*[p.p(x, f(x)) for x in xs], p.p(10, 0), p.p(5.6, 0), stroke_width=0, fill_color=RED, fill_opacity=.9)
            self.cue("the slowest of a thousand", FadeIn(tail, p.vline(7.5, RED), tx("$t_{99.9\\%}$", 32, RED, (5.7, 1.2))))
            self.cue("a nice project", FadeIn(tx("a yardstick for control loops: still missing", 30, YELLOW, (3.4, -2.6))))


class S09(F):
    section, heading = 9, "Your own small race"

    def construct(self):
        with self.beat(0):
            pass
        R = [("Fix the task", "fix the task and the mark"), ("Say what's allowed", "say what's allowed"), ("Measure for a long time", "measure long, often, take the median"), ("Measure at the place", "measure where it counts, say what's missing"), ("publish everything", "publish everything")]
        with self.beat(1):
            for i, (ph, n) in enumerate(R):
                y = 2.3 - .85 * i
                self.cue(ph, FadeIn(Circle(radius=.3, color=TEAL, stroke_width=4).move_to([-5, y, 0]), tx(str(i + 1), 30, TEAL, (-5, y)), VGroup(tx(n, 34)).move_to([-4.3, y, 0], aligned_edge=LEFT)), t=.4)
        with self.beat(2):
            m = VGroup(Ellipse(width=2, height=2.9, color=BLUE, stroke_width=6), person((0, -.1), .9, INK)).move_to([5, .6, 0])
            self.cue("Mainly against yourself", FadeIn(m))
            self.cue("nobody you can fool", FadeIn(tx("nobody is as easy to fool as yourself", 36, YELLOW, (0, -2.7))))
