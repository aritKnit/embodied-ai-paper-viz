"""TinyML: progress and futures: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/runtimes-benchmarks/tinyml-progress-futures.md
Build:   python tools/build_film.py tinyml-progress-futures -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "tinyml-progress-futures"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "The empty space"

    def construct(self):
        X = lambda kb: 6 - 12 * (np.log10(kb) - 2) / 6
        with self.beat(0):
            self.show(Line([-6.4, 1.2, 0], [6.4, 1.2, 0], color=DIM, stroke_width=4))
            self.cue("A graphics card in a data", FadeIn(Dot([X(4e7), 1.2, 0], .15, color=RED), tx("data centre\\\\tens of GB", 28, RED, (X(4e7) + .2, .4))))
            self.cue("A phone: several", FadeIn(Dot([X(5e6), 1.2, 0], .15, color=BLUE), tx("phone\\\\several GB", 28, BLUE, (X(5e6) + .4, .4))))
            self.cue("nothing for a long time", FadeIn(tx("?", 60, DIM, (1.1, 2))))
            self.cue("a quarter of a megabyte", FadeIn(Dot([X(256), 1.2, 0], .15, color=TEAL), tx("microcontroller\\\\0.25 MB", 28, TEAL, (X(256), .4))))
        with self.beat(1):
            self.cue("many more of these small chips", LaggedStart(*[FadeIn(chip((-6 + .75 * (i % 17), -1.1 - .7 * (i // 17)), .36, TEAL)) for i in range(34)], lag_ratio=.02), t=.9)
        with self.beat(2):
            self.cue("a hundred times too large", FadeIn(tx("everything we had was a hundred times too large", 32, YELLOW, (0, -2.6))))
        with self.beat(3):
            self.cue("So it's a map", FadeIn(tx("this paper is a map", 32, GREEN, (0, -3.2))))


class S02(F):
    section, heading = 2, "A trap that everybody falls into"

    def construct(self):
        with self.beat(0):
            pass
        a = HBars([("ResNet-50", 4.2, DIM, ""), ("MobileNetV2", 1, GREEN, "4.2 times smaller")], (-3.4, 1.4), 3.4, .5, .8, 4.2, 28)
        b = HBars([("ResNet-50", 1, DIM, ""), ("MobileNetV2", 2.3, RED, "2.3 times larger")], (3.4, 1.4), 2.6, .5, .8, 2.3, 28)
        with self.beat(1):
            self.show(tx("bookshelf: parameters", 32, BLUE, (-3.4, 2.7)), tx("desk: memory peak", 32, YELLOW, (3.4, 2.7)))
            self.cue("over four times fewer", *a.grow(0), *a.grow(1))
            self.cue("over twice as high", *b.grow(0), *b.grow(1))
        with self.beat(2):
            self.cue("shrinking the wrong thing", FadeIn(eq(r"\text{flash}\sim\sum_l|\theta_l|", size=48, color=BLUE, at=(-3.4, -.4)), eq(r"\text{RAM}\sim\max_l\big(|a_{l-1}|+|a_l|\big)", size=48, color=YELLOW, at=(3.2, -.4))))
        with self.beat(3):
            for i, (ph, n) in enumerate((("With SqueezeNet", "SqueezeNet"), ("With MCUNet", "MCUNet"), ("With TinyTL", "TinyTL"))):
                self.cue(ph, FadeIn(box(n, (-3.4 + 3.4 * i, -1.8), 2.7, .8, TEAL, 30)), t=.4)
        with self.beat(4):
            self.cue("the size of the desk", FadeIn(tx("not the size of the knowledge: the size of the desk", 38, YELLOW, (0, -2.9))))


class S03(F):
    section, heading = 3, "Lever one: the network"

    def construct(self):
        with self.beat(0):
            pass
        with self.beat(1):
            bs, ar = flow(["Fire module", "separable", "inverted block", "by machine"], 2.3, 2.5, .8, .5, [BLUE, BLUE, BLUE, TEAL], 28)
            self.cue("from the Fire module", FadeIn(bs[0]))
            self.cue("to separable", FadeIn(bs[1], ar[0]))
            self.cue("to the inverted block", FadeIn(bs[2], ar[1]))
            self.cue("Then by machine", FadeIn(bs[3], ar[2]))
        rng = np.random.default_rng(4)
        g = [Square(.42, color=BG, stroke_width=2, fill_color=TEAL, fill_opacity=.15 + .5 * rng.random()).move_to([-6.2 + .46 * j, .9 - .46 * i, 0]) for i in range(9) for j in range(12)]
        with self.beat(2):
            self.cue("A hundred and eight", FadeIn(*g, tx("$12\\times9=108$ spaces", 30, TEAL, (-3.7, -3.4))))
            p = Plot((0, 10), (0, 1), 5.6, 2.4, (3.6, -.6), x="computing that fits into the memory (sketch)", y="share of networks")
            self.show(p)
            for m, c in ((3, DIM), (4.6, DIM), (6.8, YELLOW)):
                self.play(Create(p.fn(lambda x, m=m: .85 * np.exp(-((x - m) / 1.2) ** 2), c, 6 if c == YELLOW else 4)), run_time=.35)
            self.cue("The space with the most", g[52].animate.set_fill(YELLOW, 1), FadeIn(tx("best space", 28, YELLOW, (6, .7))))
        with self.beat(3):
            self.cue("First choose the district", FadeIn(tx("first the district, then the street", 34, YELLOW, (3.3, -3.1))))


class S04(F):
    section, heading = 4, "Lever two: the engine"

    def construct(self):
        with self.beat(0):
            pass
        h = HBars([("general runtime", 587, RED, "587 ms"), ("tailor-made", 27, GREEN, "27 ms")], (-.8, 2.1), 7, .5, .8, 587, 32)
        with self.beat(1):
            self.cue("five hundred and eighty-seven", *h.grow(0))
            self.cue("twenty-seven. The same", *h.grow(1), FadeIn(tx("same network, same chip, 87\\%", 28, DIM, (3.4, 1.7))))
        with self.beat(2):
            for i, (ph, n) in enumerate((("Generated code", "generated code"), ("Loops that are cut", "loops cut to fit"), ("overwrite themselves", "results overwrite themselves"))):
                self.cue(ph, FadeIn(box(n, (-4.4 + 4.4 * i, .3), 4.1, .85, BLUE, 28)), t=.4)
        with self.beat(3):
            v = HBars([("TF-Lite Micro", 22, GREEN, "$22\\times$"), ("CMSIS-NN", 2.3, YELLOW, "$2.3\\times$"), ("X-Cube-AI", 1.5, RED, "$1.5\\times$")], (-.6, -1.6), 6.4, .42, .66, 22, 30)
            self.cue("Compared with the best commercial", *v.grow(0), *v.grow(1), *v.grow(2), FadeIn(tx("up to ... against:", 26, DIM, (-5, -.6))))
            self.cue("compared with whom", FadeIn(tx("compared with whom?", 38, YELLOW, (0, -3.1))))


class S05(F):
    section, heading = 5, "Lever three: the order"

    def construct(self):
        with self.beat(0):
            self.cue("Only the order", FadeIn(tx("same network, same arithmetic, another order", 34, YELLOW, (0, 2.7))))
        X = [-4.6, 0, 4.6]
        with self.beat(1):
            g = grid(4, 4, .45, (X[0], 1.1), BG, BLUE, .3)
            k = Square(.45, color=YELLOW, stroke_width=5).move_to(g[0])
            self.cue("patch by patch", FadeIn(g, k), t=.3)
            for i in (1, 2, 3, 7, 6):
                self.play(k.animate.move_to(g[i]), run_time=.15)
            self.cue("Eight times less", FadeIn(tx("patches: 8 times less", 30, BLUE, (X[0], -.4))))
        with self.beat(2):
            c = [Rectangle(width=.3, height=1.7, stroke_width=0, fill_color=PURPLE, fill_opacity=.35).move_to([X[1] - .9 + .36 * i, 1.1, 0]) for i in range(6)]
            self.show(*c)
            self.cue("write it over the old one", LaggedStart(*[r.animate.set_fill(GREEN, .95) for r in c], lag_ratio=.4), t=1)
            self.cue("One and a half times", FadeIn(tx("overwriting: 1.6 times less", 30, PURPLE, (X[1], -.4))))
        with self.beat(3):
            d = [box(f"$G_{4 - i}$", (X[2] - 1.2 + .8 * i, 1.1), .7, .7, YELLOW, 28) for i in range(4)]
            self.show(*d)
            self.cue("use each one immediately", LaggedStart(*[FadeOut(x, shift=DOWN * .4) for x in d[:3]], lag_ratio=.4), t=1)
            self.cue("Two to three times less", FadeIn(tx("gradients: 2.4 to 3.2 times less", 30, YELLOW, (X[2], -.4))))
        with self.beat(4):
            self.cue("needed for the last time", FadeIn(tx("when was this number needed for the last time?", 38, GREEN, (0, -1.5))))
            self.cue("its place belongs", FadeIn(eq(r"\text{RAM}=\max_t\sum_{x\ \text{alive at}\ t}|x|", size=48, at=(0, -2.7))))


class S06(F):
    section, heading = 6, "Lever four: learning"

    def construct(self):
        with self.beat(0):
            h = HBars([("answering", 1, TEAL, ""), ("learning", 6.9, RED, "6.9 times the memory")], (-1.2, 2.2), 5, .45, .7, 6.9, 30)
            self.cue("about seven times", *h.grow(0), *h.grow(1))
        with self.beat(1):
            bs, ar = flow(["303 MB", "select", "repair scales", "plan ahead", "149 KB"], .5, 2.1, .85, .45, [RED, YELLOW, BLUE, TEAL, GREEN], 28)
            self.show(bs[0])
            for ph, i in (("Only learn what's", 1), ("Repair the scales", 2), ("Do the planning", 3), ("a hundred and forty-nine", 4)):
                self.cue(ph, FadeIn(bs[i], ar[i - 1]), t=.4)
            self.play(FadeIn(tx("about 2{,}077 times less", 30, GREEN, (4.4, -.3))), run_time=.3)
        def house(x, c):
            return VGroup(poly([(-.9, 0), (-.9, .9), (0, 1.6), (.9, .9), (.9, 0), (-.9, 0)], c, 5), Rectangle(width=.5, height=.5, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).move_to([0, .55, 0])).move_to([x, -1.6, 0])
        with self.beat(2):
            self.cue("who owns the knowledge", FadeIn(house(-5, RED), arrow((-3.9, -1.4), (-2.6, -.95), RED), VGroup(*[Circle(radius=r, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([a, b, 0]) for a, b, r in ((-2.1, -.95, .28), (-1.7, -.8, .36), (-1.25, -.95, .28))])))
            self.cue("And that stays with it", FadeIn(house(3.6, GREEN), tx("the light stays inside", 28, GREEN, (5.4, -.95 - 1.7))))
        with self.beat(3):
            self.cue("at its best on its first day", FadeIn(tx("a machine that can't learn is at its best on its first day", 32, YELLOW, (0, -3.35))))


class S07(F):
    section, heading = 7, "Multiply, don't add"

    def construct(self):
        def gear(x, y, r, t, c, n=10):
            return VGroup(Circle(radius=r, color=c, stroke_width=5), *[Line([r * np.cos(a), r * np.sin(a), 0], [1.18 * r * np.cos(a), 1.18 * r * np.sin(a), 0], color=c, stroke_width=11) for a in np.linspace(0, TAU, n, endpoint=False)]).move_to([x, y, 0]), tx(t, 32, c, (x, y))
        with self.beat(0):
            self.cue("a factor of over a thousand", FadeIn(tx("the gap: more than $1000\\times$", 40, RED, (0, 2.6))))
        with self.beat(1):
            G = []
            for i, (ph, t, c) in enumerate((("But eight from the order", "8", BLUE), ("Four from whole numbers", "4", YELLOW), ("A few from the network", "a few", PURPLE), ("Twenty from the engine", "20", GREEN))):
                g = gear(-4.7 + 2.3 * i, .8 + .25 * (-1) ** i, .97, t, c)
                G.append(g[0])
                self.cue(ph, FadeIn(*g, tx(["order", "whole numbers", "network", "engine"][i], 26, c, (-4.7 + 2.3 * i, -.75))), t=.4)
        with self.beat(2):
            self.cue("they multiply", *[Rotate(g, (-1) ** i * TAU / 3) for i, g in enumerate(G)], FadeIn(tx("(orders of magnitude, ours)", 24, DIM, (4.9, 1.6))), t=1.6)
            a, b = gear(3.0 + 2.2, -.1, .7, "", RED), None
            self.cue("Two methods that remove", FadeIn(gear(5, .4, .55, "", RED)[0], gear(5, .4, .85, "", RED)[0], tx("the same surplus:\\\\the second finds nothing", 26, RED, (5, -1.1))))
        with self.beat(3):
            self.cue("do they work on the same", FadeIn(tx("ask first: do they work on the same thing?", 36, YELLOW, (0, -2.2))))
            self.cue("design the network, the engine", FadeIn(tx("design network, engine and learning together", 32, at=(0, -3))))


class S08(F):
    section, heading = 8, "And now?"

    def construct(self):
        with self.beat(0):
            self.cue("moved on to transformers", FadeIn(box("transformers", (-4.4, 1.8), 3.8, 1.1, BLUE, 36), tx("other bottlenecks,\\\\other tricks", 28, DIM, (-4.4, .6))))
        with self.beat(1):
            self.cue("learning without labels", FadeIn(box("without labels", (0, 1.8), 3.8, 1.1, TEAL, 36), tx("nobody presses\\\\buttons in real life", 28, DIM, (0, .6))))
        with self.beat(2):
            self.cue("help the very large", FadeIn(tx("a large language model on a graphics card is in the same position:\\\\too large for its desk", 32, INK, (0, -1))))
        with self.beat(3):
            self.cue("an entire continent missing", FadeIn(DashedVMobject(RoundedRectangle(width=3.8, height=1.1, corner_radius=.15, color=YELLOW, stroke_width=5), num_dashes=40).move_to([4.4, 1.8, 0]), tx("acting", 36, YELLOW, (4.4, 1.8)), tx("(added by us)", 26, DIM, (4.4, .85))))
            self.cue("if the output's a torque", FadeIn(tx("what if the output is a torque, and the next picture depends on it?", 32, YELLOW, (0, -2.7))))


class S09(F):
    section, heading = 9, "A question for you"

    def construct(self):
        with self.beat(0):
            pass
        Q = [("What's the real bottleneck", "What's the real bottleneck:\\\\shelf, desk, time, battery?", (-4.3, 1.9), BLUE), ("Did you measure it", "Did you measure it,\\\\or do you believe it?", (4.3, 1.9), TEAL), ("When's each number", "When's each number\\\\needed for the last time?", (-4.6, -.6), YELLOW), ("What could you decide", "What could you decide\\\\beforehand?", (4.6, -.6), PURPLE), ("And what do you compare", "What do you compare\\\\yourself with?", (0, -2.5), GREEN)]
        with self.beat(1):
            for ph, n, at, c in Q:
                self.cue(ph, FadeIn(tx(n, 32, c, at)), t=.4)
        with self.beat(2):
            self.cue("questions about scarcity", FadeIn(tx("scarcity only moves", 28, DIM, (0, 2.6))))
        with self.beat(3):
            self.cue("If you're building something", FadeIn(box("your project", (0, .4), 3.2, 1.2, INK, 38)))
