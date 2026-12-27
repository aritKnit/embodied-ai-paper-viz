"""TinyTL: the full film, one Scene class per section of the script.

Script:  scripts/tinyml/on-device-learning/tinytl.md
Build:   python tools/build_film.py tinytl -q h
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE)]
from animations.common.kit import *  # noqa: E402,F401,F403


class F(Film):
    paper_id = "tinytl"
    domain = "tinyml"


class S01(F):
    section, heading = 1, "The device that never learns"

    def construct(self):
        with self.beat(0):
            bell = VGroup(RoundedRectangle(width=1.3, height=2.2, corner_radius=.2, color=INK, stroke_width=4), Circle(radius=.35, color=BLUE, stroke_width=5).shift(UP * .5), Circle(radius=.22, stroke_width=0, fill_color=YELLOW, fill_opacity=.9).shift(DOWN * .55)).move_to([-5.6, 1.5, 0])
            self.show(bell)
            self.cue("your neighbour always wears", FadeIn(person((-3.3, 1.2), 1), Rectangle(width=.55, height=.12, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-3.3, 2.25, 0]), Rectangle(width=.32, height=.3, stroke_width=0, fill_color=RED, fill_opacity=1).move_to([-3.3, 2.42, 0])))
        with self.beat(1):
            cal = VGroup(*[Square(.42, color=DIM, stroke_width=2).move_to([-.6 + .48 * (i % 7), 2.4 - .48 * (i // 7), 0]) for i in range(28)])
            self.cue("the same mistake every evening", FadeIn(cal), t=.3)
            self.play(LaggedStart(*[FadeIn(cross(c.get_center()[:2], RED, .5)) for c in cal], lag_ratio=.05), run_time=1.2)
        with self.beat(2):
            self.cue("learned on the spot", FadeIn(tx("learn on the spot", 34, GREEN, (4.9, 1.7))))
        with self.beat(3):
            a = Rectangle(width=1, height=.35, stroke_width=0, fill_color=TEAL, fill_opacity=.9).move_to([-4, -1.1, 0], aligned_edge=LEFT)
            b = Rectangle(width=12, height=.35, stroke_width=0, fill_color=RED, fill_opacity=.9).move_to([-4, -1.9, 0], aligned_edge=LEFT)
            self.cue("when it's answering", FadeIn(a, tx("answer", 30, at=(-5, -1.1)), tx("learn", 30, at=(-5, -1.9))))
            self.cue("many times as much", GrowFromEdge(b, LEFT), t=1)
            self.cue("It's the same network", FadeIn(tx("why? It's the same network", 34, YELLOW, (0, -2.9))))


class S02(F):
    section, heading = 2, "What learning has to remember"

    def construct(self):
        def row(y, n, c):
            return [box(f"layer {i + 1}", (-5.4 + 1.9 * i, y), 1.6, .8, c, 26) for i in range(n)]
        A, B = row(2.1, 5, TEAL), row(.4, 5, YELLOW)
        with self.beat(0):
            self.show(tx("answer", 30, TEAL, (4.9, 2.1)))
            self.cue("you can forget", FadeIn(A[0]), t=.3)
            for i in range(1, 5):
                self.play(FadeIn(A[i]), A[i - 1].animate.set_opacity(.15), run_time=.3)
        with self.beat(1):
            self.show(tx("learn", 30, YELLOW, (4.9, .4)))
            self.cue("So everything has to be kept", LaggedStart(*[FadeIn(b) for b in B], lag_ratio=.3), t=1)
            self.cue("For every picture in the batch", FadeIn(*[Rectangle(width=1.6, height=.14, stroke_width=0, fill_color=YELLOW, fill_opacity=.6).move_to([-5.4 + 1.9 * i, -.25 - .2 * k, 0]) for i in range(5) for k in range(3)], tx("notes", 28, YELLOW, (4.9, -.45))))
        with self.beat(2):
            h = HBars([("parameters", 4.3, GREEN, "4.3 times smaller"), ("notes", 1.1, RED, "1.1 times smaller")], (-1.5, -1.9), 4, .45, .7, 4.3, 30)
            self.cue("over four times fewer", *h.grow(0), FadeIn(tx("MobileNetV2-1.4\\\\against ResNet-50", 26, DIM, (5, -1.9))))
            self.cue("Only one point one", *h.grow(1))
        with self.beat(3):
            self.cue("The memory's filled", FadeIn(tx("they saved on the numbers, but the notes fill the memory", 34, YELLOW, (0, -3.2))))


class S03(F):
    section, heading = 3, "Look closely at the formula"

    def construct(self):
        with self.beat(0):
            self.cue("Output equals weight", FadeIn(eq(r"a_{i+1}=a_iW_i+b_i", size=56, at=(0, 2.4))))
        with self.beat(1):
            a = VGroup(eq(r"\frac{\partial\mathcal L}{\partial W_i}=", size=52), eq(r"a_i^\top", size=58, color=RED), eq(r"\frac{\partial\mathcal L}{\partial a_{i+1}}", size=52)).arrange(RIGHT, buff=.15).move_to([-3.3, .7, 0])
            self.cue("times the input", FadeIn(a))
            self.cue("It has to have been stored", Create(Circle(radius=.42, color=RED, stroke_width=4).move_to(a[1])), FadeIn(tx("has to be stored", 30, RED, (-3.3, -.4))))
        with self.beat(2):
            b = VGroup(eq(r"\frac{\partial\mathcal L}{\partial b_i}=", size=52), Rectangle(width=.7, height=.7, color=GREEN, stroke_width=3), eq(r"\frac{\partial\mathcal L}{\partial a_{i+1}}", size=52)).arrange(RIGHT, buff=.15).move_to([3.3, .7, 0])
            self.cue("Full stop", FadeIn(b))
            self.cue("The input doesn't occur", FadeIn(tx("nothing to store", 30, GREEN, (3.3, -.4))))
        with self.beat(3):
            pass
        with self.beat(4):
            self.cue("Weight two", FadeIn(eq(r"2\cdot3+1=7", size=48, at=(-4.4, -1.8))))
            self.cue("the signal says", FadeIn(eq(r"\text{signal }-0.5", size=44, color=YELLOW, at=(-.4, -1.8))))
            self.cue("minus zero point five times three", FadeIn(VGroup(eq(r"\text{weight: }-0.5\cdot", size=44), eq("3", size=48, color=RED), eq("=-1.5", size=44)).arrange(RIGHT, buff=.12).move_to([4.2, -1.5, 0])))
            self.cue("The gradient for the bias", FadeIn(eq(r"\text{bias: }-0.5", size=44, color=GREEN, at=(4.2, -2.4))))


class S04(F):
    section, heading = 4, "So only the biases?"

    def construct(self):
        rng = np.random.default_rng(3)
        v = rng.normal(0, 1, (6, 6))
        v = (v + np.roll(v, 1, 0) + np.roll(v, 1, 1)) / 2
        with self.beat(0):
            self.cue("Only learn the biases", FadeIn(tx("freeze the weights, learn only the biases", 34, YELLOW, (0, 2.8))))
        with self.beat(1):
            f = heat(np.clip(v, 0, None).tolist(), .38, (-5, .9), BLUE)
            m = grid(6, 6, .38, (-1.8, .9), DIM, None, 0)
            on = VGroup(*[Square(.36, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([-1.8 + .38 * (j - 2.5), .9 + .38 * (2.5 - i), 0]) for i in range(6) for j in range(6) if v[i, j] > 0])
            self.show(f, tx("ReLU output", 26, BLUE, (-5, -.6)))
            self.cue("one bit per value", FadeIn(m, on, tx("yes or no: 1 bit", 26, INK, (-1.8, -.6))))
            self.cue("Thirty-two times smaller", FadeIn(tx("32 times smaller", 30, GREEN, (-3.4, -1.2))))
            self.cue("A sigmoid or a swish", FadeIn(tx("sigmoid, swish: the full value", 26, RED, (-3.4, -1.8))))
        with self.beat(2):
            p = Plot((0, 10), (-1, 3), 4.6, 2.2, (4.1, 1))
            g = lambda x: .5 + .5 * np.sin(1.4 * x) + .25 * np.sin(3.1 * x)
            self.show(p.fn(g, DIM, 4), p)
            self.cue("a bias can only shift", FadeIn(p.fn(lambda x: g(x) + 1.3, GREEN, 5), tx("bias: same pattern, shifted", 28, GREEN, (4.1, -.7))))
            self.cue("look out for hats", FadeIn(tx("a new pattern needs weights", 28, RED, (4.1, -1.4))))
        with self.beat(3):
            self.cue("something cheap", FadeIn(tx("cheap, but can do too little", 30, GREEN, (-4, -2.8))))
            self.cue("something expensive", FadeIn(tx("expensive, but can do everything", 30, RED, (3.9, -2.8))))
            self.cue("anything in between", FadeIn(tx("?", 56, YELLOW, (0, -2.8))))


class S05(F):
    section, heading = 5, "A small side road"

    def construct(self):
        main = Polygon([-5.6, 1.5, 0], [-4.2, 2.6, 0], [-.6, 2.6, 0], [.8, 1.5, 0], [-.6, .4, 0], [-4.2, .4, 0], color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.18)
        ins, out = Dot([-6.3, 1.5, 0], .12, color=INK), Dot([1.8, 1.5, 0], .12, color=INK)
        with self.beat(0):
            self.show(ins, out, arrow((-6.2, 1.5), (-5.6, 1.5)), main, arrow((.8, 1.5), (1.7, 1.5)), tx("main road: frozen, unfolds 6 times", 26, BLUE, (-2.4, 1.5)))
            side = poly([(-6.3, 1.5), (-5.2, -.6), (.6, -.6), (1.8, 1.5)], YELLOW, 14)
            self.cue("a small side road", Create(side), t=.8)
        with self.beat(1):
            self.cue("Halve the picture", FadeIn(tx("half the picture", 28, YELLOW, (-4, -1.05))))
            self.cue("doesn't unfold at all", FadeIn(tx("no unfolding", 28, YELLOW, (-.4, -1.05))))
        with self.beat(2):
            self.cue("Four times fewer points", FadeIn(eq(r"2^2\cdot6.5=26", size=48, color=GREEN, at=(4.8, 2.3))))
            u = .06
            self.cue("Twenty-six times smaller", FadeIn(Rectangle(width=1, height=26 * u, stroke_width=0, fill_color=BLUE, fill_opacity=.9).move_to([4.2, -.2, 0], aligned_edge=DOWN), Rectangle(width=1, height=u, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([5.7, -.2, 0], aligned_edge=DOWN), tx("notes", 28, DIM, (4.95, -.6))))
        with self.beat(3):
            self.cue("added to the result", FadeIn(eq(r"a_{i+1}=\mathcal F_W(a_i)+b+\mathcal F_{w_r}\big(\text{reduce}(a_i)\big)", size=46, at=(0, -2.1))))
            self.cue("plus a small correction", FadeIn(tx("``what you say, plus a small correction''", 32, YELLOW, (0, -3))))


class S06(F):
    section, heading = 6, "One picture at a time"

    def construct(self):
        def stack(at, n, c):
            return VGroup(*[Rectangle(width=1.7, height=1.7, color=BG, stroke_width=2, fill_color=c, fill_opacity=.85).move_to([at[0] + .2 * i, at[1] + .13 * i, 0]) for i in range(n)][::-1])
        with self.beat(0):
            self.show(stack((-5.4, 1), 8, BLUE), tx("8 pictures", 28, BLUE, (-4.7, -.4)))
            self.cue("With one picture", FadeIn(stack((2.2, 1), 1, YELLOW), tx("1 picture", 28, YELLOW, (2.2, -.4))))
        with self.beat(1):
            self.cue("averages over the batch", GrowArrow(Arrow([-5.6, 1, 0], [-3.2, 2.5, 0], buff=0, color=RED, stroke_width=6)), FadeIn(tx("batch norm: across the stack", 28, RED, (-4.4, -1.1))))
        with self.beat(2):
            self.cue("Group norm calculates", FadeIn(*[Rectangle(width=1.7, height=.4, color=BG, stroke_width=3, fill_color=c, fill_opacity=.95).move_to([2.2, 1.64 - .425 * i, 0]) for i, c in enumerate((YELLOW, GREEN, TEAL, PURPLE))], tx("group norm: within one picture", 28, GREEN, (2.6, -1.1))))
            self.cue("About sixteen megabytes", FadeIn(big("16 MB", "in total", GREEN, (5.4, 1.2), 52)))
        with self.beat(3):
            self.cue("one after the other", FadeIn(tx("a robot's data comes one after the other", 36, YELLOW, (0, -2.6))))


class S07(F):
    section, heading = 7, "What does it bring?"

    def construct(self):
        h = HBars([("everything", 391, RED, "391 MB"), ("last layer", 31, DIM, "31 MB"), ("TinyTL", 37, GREEN, "37 MB")], (-1.7, 2), 5.5, .45, .7, 391, 30)
        with self.beat(0):
            self.cue("three hundred and ninety-one", *h.grow(0))
            self.cue("Only the last layer", *h.grow(1))
            self.cue("TinyTL, with side roads", *h.grow(2))
        with self.beat(1):
            g = HBars([("cars", 34.1, YELLOW, "+34.1"), ("aeroplanes", 30.5, YELLOW, "+30.5"), ("CIFAR-100", 12.6, BLUE, "+12.6"), ("food", 11, BLUE, "+11.0")], (-3, -.9), 3.4, .4, .58, 34.1, 28)
            self.cue("With cars", *g.grow(0))
            self.cue("With aeroplane types", *g.grow(1))
            self.cue("With general pictures", *g.grow(2), *g.grow(3), FadeIn(tx("points better than the last layer alone", 26, DIM, (-3.2, -2.4))))
        with self.beat(2):
            def car(x, c):
                return VGroup(poly([(-1, 0), (-1, .35), (-.6, .4), (-.35, .75), (.4, .75), (.7, .4), (1, .35), (1, 0), (-1, 0)], INK, 4), *[Circle(radius=.17, color=INK, stroke_width=4, fill_color=BG, fill_opacity=1).move_to([a, 0, 0]) for a in (-.55, .55)], Rectangle(width=.12, height=.16, stroke_width=0, fill_color=c, fill_opacity=1).move_to([.94, .25, 0])).move_to([x, -.7, 0])
            self.cue("from this or that year", FadeIn(car(2.4, RED), car(5.3, YELLOW), Circle(radius=.3, color=YELLOW, stroke_width=4).move_to([3.33, -.75, 0]), Circle(radius=.3, color=YELLOW, stroke_width=4).move_to([6.23, -.75, 0])))
            self.cue("the eyes themselves", FadeIn(tx("the eyes themselves\\\\have to be adjusted", 32, YELLOW, (4, -2))))
        with self.beat(3):
            self.cue("The small print", FadeIn(tx("small print: 65 MB for larger pictures; calculated, not measured on a device", 28, DIM, (0, -3.2))))


class S08(F):
    section, heading = 8, "Choosing the network as well"

    def construct(self):
        C = [[(-5.6 + 1.1 * i, 2.2 - .6 * j) for j in range(5)] for i in range(5)]
        with self.beat(0):
            pass
        with self.beat(1):
            net_ = VGroup(*[Line([*p, 0], [*q, 0], color=DIM, stroke_width=1.2, stroke_opacity=.5) for a, b in zip(C, C[1:]) for p in a for q in b], *[Dot([*p, 0], .1, color=DIM) for c in C for p in c])
            self.cue("They take a super-network", FadeIn(net_))
            self.until("a small helper programme")
            for path, c, n in (((0, 1, 1, 2, 1), YELLOW, "cars"), ((3, 2, 4, 3, 4), GREEN, "food"), ((2, 0, 2, 1, 0), PURPLE, "flowers")):
                g = VGroup(poly([C[i][j] for i, j in enumerate(path)], c, 6), *[Dot([*C[i][j], 0], .13, color=c) for i, j in enumerate(path)], tx(n, 32, c, (.1, 1)))
                self.play(FadeIn(g), run_time=.3)
                self.wait(.35)
                if n != "flowers":
                    self.play(FadeOut(g), run_time=.2)
            self.cue("It tries out five hundred", FadeIn(tx("try 500, learn to guess,\\\\then evolve", 30, at=(4.4, 1.2))))
        with self.beat(2):
            h = HBars([("trained completely", 850, RED, "850 MB"), ("adapted", 66, GREEN, "66 MB")], (-.4, -1.4), 5, .5, .8, 850, 30)
            self.cue("sixty-six megabytes", *h.grow(1))
            self.cue("eight hundred and fifty", *h.grow(0), FadeIn(tx("same accuracy, almost 13 times less", 28, DIM, (3, -1.85))))
        with self.beat(3):
            self.cue("before delivery", FadeIn(tx("search: before delivery. Side roads: after it", 34, YELLOW, (0, -3))))


class S09(F):
    section, heading = 9, "From megabytes to kilobytes"

    def construct(self):
        X = lambda mb: 5.6 - 11.2 * (np.log10(mb) + 1) / 4
        with self.beat(0):
            self.show(Line([-5.9, 1.6, 0], [6, 1.6, 0], color=DIM, stroke_width=4), *[VGroup(Line([X(m), 1.5, 0], [X(m), 1.7, 0], color=DIM, stroke_width=4), tx(n, 26, DIM, (X(m), 1.15))) for m, n in ((1000, "1 GB"), (100, "100 MB"), (10, "10 MB"), (1, "1 MB"), (.1, "100 KB"))])
            d = Dot([X(391), 1.6, 0], .16, color=RED)
            self.show(d, tx("391 MB", 28, RED, (X(391), 2.1)))
            self.cue("Thirty-seven megabytes", d.animate.move_to([X(37), 1.6, 0]).set_color(YELLOW), FadeIn(tx("37 MB", 28, YELLOW, (X(37), 2.1))), t=.8)
            f = X(.256)
            self.cue("a quarter of one megabyte", FadeIn(Line([f, 1.6, 0], [f, 2.7, 0], color=GREEN, stroke_width=5), Polygon([f, 2.7, 0], [f + .7, 2.45, 0], [f, 2.2, 0], stroke_width=0, fill_color=GREEN, fill_opacity=1), tx("256 KB", 28, GREEN, (f + 1.1, 2.0))))
        with self.beat(1):
            self.cue("which numbers do I want", FadeIn(tx("not: which numbers do I want to change?", 32, DIM, (0, .1))))
            self.cue("which notes would I need", FadeIn(tx("but: which notes would I need for that?", 38, YELLOW, (0, -.7))))
        with self.beat(2):
            self.cue("what would I have to remember", FadeIn(tx("ask each parameter:\\\\what would I have to remember in order to learn you?", 34, INK, (0, -2.1))))
        with self.beat(3):
            pass
